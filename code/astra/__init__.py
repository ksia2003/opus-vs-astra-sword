"""Sword conversation. Only the local relay has the recorded input and login."""
import json
import os
import re
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
import uuid

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'bb2-repo'))
try:
    from games.bb2.codex_wire import ASTRA, RelayRejected, classify_error, status_kind
finally:
    sys.path.pop(0)

from .stream import checked_stream
from .relay import endpoint

BB2 = Path.home() / '.config/bb2'

BLOCK = re.compile(r'^```python[ \t]*\n.*?^```', re.S | re.M)
def tidy(text):
    """An answer as its own conversation keeps it: nothing behind the code. Astra now and then lets stray words follow ("``` end?").
    Left in, it copied and lengthened them turn by turn, control characters included, until 79 of 99 answers had them and the
    server refused the conversation ("Request blocked", 12-30 02:41 to 03:33)."""
    found = BLOCK.search(text)
    return text[:found.end()] if found else text


def usage(raw):
    # DCCB src/dccb/contract/prices.ts. Cached tokens are included in input_tokens.
    total, out = raw['input_tokens'], raw['output_tokens']
    read = raw['cached_input_tokens'] or 0
    a, b, c = (16, .8, 60) if total > 272000 else (8, .4, 40)
    return dict(input=total-read, read=read, output=out, w1=0, w5=0,
                usd=round(((total-read)*a + read*b + out*c)/1e6, 8))


def message(role, text, pictures=()):
    parts = [dict(type='output_text' if role == 'assistant' else 'input_text', text=text)]
    for label, data in pictures:
        parts.extend([dict(type='input_text', text=f'[{label}]'),
                      dict(type='input_image', image_url='data:image/jpeg;base64,'+data)])
    return dict(type='message', role=role, content=parts)


class RejectedAnswer(RuntimeError):
    pass


def invoke(payload, seconds):
    until=time.monotonic()+seconds
    for attempt in range(3):
        try:return once(payload,max(0.1,until-time.monotonic()))
        except RejectedAnswer:
            if attempt==2 or time.monotonic()>=until:raise


def keep(payload, audit, took):
    """What the server refused and why, in runs/astra-refused: the last 30, for looking into it later (12-30: 45 refusals in one
    hour that no log explained). It holds the conversation and pictures, no login."""
    if not os.getenv('SWORD_SAVE'): return  # only from a run
    try:
        folder = Path(__file__).resolve().parents[1]/'runs/astra-refused'
        folder.mkdir(exist_ok=True)
        with (folder/'log.jsonl').open('a') as f:
            f.write(json.dumps(dict(at=time.time(), took=round(took,1), key=payload.get('prompt_cache_key'), effort=payload['reasoning']['effort'],
                                    items=len(payload.get('input',())), **{k:audit.get(k) for k in ('failure','error_kind','detail','said')}))+'\n')
        (folder/f'{time.time():.0f}.json').write_text(json.dumps(payload))
        for old in sorted(folder.glob('*.json'))[:-30]: old.unlink()
    except Exception: pass  # a log never stops the game


def once(payload, seconds):
    audit = {}
    began = time.monotonic()
    with TemporaryDirectory() as home, endpoint(payload, audit) as url:
        cmd = [str(BB2/'bin/codex'), 'exec', '--ephemeral', '--ignore-user-config',
               '--ignore-rules', '--skip-git-repo-check', '-s', 'read-only', '-m', ASTRA, '--json']
        settings = {'model_provider':'sword', 'model_providers.sword.name':'Sword',
                    'model_providers.sword.base_url':url, 'model_providers.sword.wire_api':'responses',
                    'model_providers.sword.request_max_retries':0, 'model_providers.sword.stream_max_retries':0,
                    'web_search':'disabled', 'approval_policy':'never', 'project_doc_max_bytes':0,
                    'analytics.enabled':False, 'model_reasoning_effort':payload['reasoning']['effort']}
        for key, value in settings.items():
            cmd.extend(['-c', key+'='+json.dumps(value)])
        for name in ('shell_tool unified_exec apps hooks plugins memories multi_agent image_generation '
                     'view_image browser_use computer_use shell_snapshot enable_request_compression').split():
            cmd.extend(['--disable', name])
        env = dict(HOME=home, CODEX_HOME=home, PATH=os.environ['PATH'], LANG='C.UTF-8')
        try:
            proc = subprocess.run(cmd+['--','-'], cwd=home, env=env, input='turn', text=True,
                                  capture_output=True, timeout=seconds)
        except subprocess.TimeoutExpired:
            raise TimeoutError('no answer in time') from None
    if 'failure' in audit:
        keep(payload, audit, time.monotonic()-began)
        failure=audit['failure']
        if failure in ('blocked event','blocked tool','stream error','incomplete','empty answer','malformed stream','model mismatch'):
            exc=RejectedAnswer(failure)
        else:exc=RuntimeError(failure)
        exc.detail=audit.get('detail')
        exc.kind=audit.get('error_kind')
        raise exc
    if audit.get('completed') and audit.get('answer'):
        return audit['answer'], usage(audit['turn_usage'])
    raise RejectedAnswer('empty answer')


class Player:
    def __init__(self, folder, system, effort):
        self.folder, self.system, self.effort = Path(folder), system, effort
        self.path = self.folder/'session.json'
        s = json.loads(self.path.read_text()) if self.path.exists() else {}
        if s and s.get('model') != ASTRA:
            raise ValueError('Use a separate Astra run folder')
        self.id = s.get('id') or str(uuid.uuid4())
        self.started = s.get('started', False)
        for name in ('context','pictures','said','slot','usd','clock','refused'):
            setattr(self, name, s.get(name, 0))
        self.since, self.history, self.asking = time.time(), None, False

    def open(self):
        if self.history is None:
            self.history = json.loads(self.path.read_text())['history'] if self.started else [message('developer',self.system)]
            for m in self.history:
                if m['role'] == 'assistant':
                    for part in m['content']: part['text'] = tidy(part['text'])

    def close(self):
        self.history = None

    def save(self):
        self.open()
        state = dict(model=ASTRA, id=self.id, started=self.started, pictures=self.pictures,
                     context=self.context, said=self.said, slot=self.slot, usd=self.usd,
                     clock=round(self.clock+time.time()-self.since), refused=self.refused, history=self.history)
        tmp = self.path.with_suffix('.new')
        tmp.write_text(json.dumps(state))
        tmp.replace(self.path)

    def fresh(self):
        self.close()
        self.id, self.started = str(uuid.uuid4()), False
        self.context = self.pictures = self.said = 0
        self.save()

    def shorten(self):
        """The server turned this very conversation down, three times in a row. Sent again as it is, it would be turned down for good.
        The second time only the last six turns stay, behind the player's own note; the fourth time it starts anew from the note."""
        self.refused += 1
        if self.refused == 2 and len(self.history) > 14:
            note = self.folder/'note.md'
            said = [message('user',json.dumps(dict(note=note.read_text()),ensure_ascii=False))] if note.exists() else []
            self.history = self.history[:1]+said+self.history[-12:]
        elif self.refused >= 4:
            self.refused = 0
            self.fresh()
            return
        self.save()

    def ask(self, text, pictures=(), seconds=None):
        self.asking = True
        t = time.monotonic()
        self.open()
        obs = message('user', text, pictures)
        payload = dict(model=ASTRA, instructions='', input=self.history+[obs], tools=[],
                       parallel_tool_calls=False, reasoning=dict(effort=self.effort),
                       store=False, stream=True, prompt_cache_key=self.id)
        try:
            reply, use = invoke(payload, seconds or dict(max=1800,xhigh=900,high=480).get(self.effort,300))
        except RejectedAnswer as exc:
            if getattr(exc,'kind',None) == 'permanent': self.shorten()
            raise
        self.refused = 0
        if os.getenv('SWORD_EDGE_LOG'):
            import edge_clock
            edge_clock.answered()
        self.history.extend([obs, message('assistant',tidy(reply))])
        self.started = True
        self.pictures += sum(len(data) for _,data in pictures)
        self.said = use['output']
        self.context = self.said+use['input']+use['read']
        self.usd += use['usd']
        self.save()
        self.asking = False
        return reply, dict(use, seconds=round(time.monotonic()-t,2))
