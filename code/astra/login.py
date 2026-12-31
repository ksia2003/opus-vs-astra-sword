"""Only the pinned CLI may update the BB2 login."""
import base64
import fcntl
import json
import os
import subprocess
import tempfile
import time

from . import ASTRA, RelayRejected


def credentials(root):
    try:
        data = json.loads((root/'codex-home/auth.json').read_bytes())['tokens']
        token = data['access_token']
        if isinstance(token,str) and token:
            return token, data.get('account_id','')
    except (OSError,ValueError,KeyError,TypeError):
        pass
    raise RelayRejected('401 authentication required')


def expires(token):
    # Scheduling hint only. The server checks the actual credentials.
    try:
        part = token.split('.')[1]
        return int(json.loads(base64.urlsafe_b64decode(part+'==='))['exp'])
    except (IndexError,ValueError,KeyError,TypeError,OverflowError):
        return None


def direct(root):
    cmd = [str(root/'bin/codex'), 'exec', '--ephemeral', '--ignore-user-config',
           '--ignore-rules','--skip-git-repo-check','-s','read-only','-m',ASTRA,
           '-c','cli_auth_credentials_store="file"', '-c','web_search="disabled"',
           '-c','model_reasoning_effort="medium"', '-c','approval_policy="never"']
    for feature in 'shell_tool unified_exec apps plugins hooks memories multi_agent browser_use computer_use view_image image_generation'.split():
        cmd.extend(['--disable',feature])
    with tempfile.TemporaryDirectory() as home:
        env = dict(PATH=os.environ['PATH'],HOME=home,CODEX_HOME=str(root/'codex-home'),LANG='C.UTF-8')
        try:
            p = subprocess.run(cmd+['--','Reply only OK.'],env=env,cwd=home,timeout=60,
                               stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        except (OSError,subprocess.TimeoutExpired):
            raise RelayRejected('401 authentication refresh failed') from None
        if p.returncode:
            raise RelayRejected(f'401 authentication refresh failed (CLI {p.returncode})')


def login(rejected=None):
    from . import BB2
    current = credentials(BB2)
    exp = expires(current[0])
    if rejected is None and (exp is None or exp-time.time() >= 3*3600):
        return current
    # Separate from Codex's own locks. Recheck after waiting for another player.
    with (BB2/'sword-refresh.lock').open('a+') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        latest = credentials(BB2)
        if latest[0] != (rejected or current[0]):
            return latest
        # The CLI can succeed without rotating a still usable token.
        stat = os.fstat(lock.fileno())
        if rejected is None and exp > time.time() and stat.st_size and time.time()-stat.st_mtime < 900:
            return latest
        direct(BB2)
        lock.seek(0)
        lock.truncate()
        lock.write('ok\n')
        lock.flush()
        return credentials(BB2)
