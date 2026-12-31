"""Run Opus on Sword. player.py <run folder> [--turns N]. Touch <folder>/stop to stop."""
import nextscreen,lane
import argparse, contextlib, json, os, re, select, subprocess, sys, time, uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
AUTH = Path.home() / ".config/bb2"
PC_PYTHON = "/mnt/c/Users/player/AppData/Local/Programs/Python/Python313/python.exe"
MODEL = "claude-opus-5-6"
PRICE = dict(input=4, output=20, read=.2, w5=5, w1=8)      # dollars a million tokens; reproduces the CLI's own bill of 12-22 to the last digit
# Whatever stands behind the closing fence is no code. Astra ends a reply with stray words ("``` end?") about once in thirty
# turns, and each of those turns was thrown away as having no code (clean1: 20 of 590).
CODE = re.compile(r"^```python[ \t]*\n(.*?)^```", re.S | re.M)


class Player:
    """One Claude CLI process per session, fed over stdin, so the conversation and its cache stay put."""

    def __init__(self, folder, system, effort):
        self.folder, self.system, self.effort, self.proc = folder, system, effort, None
        try: s = json.loads((folder / "session.json").read_text())
        except OSError: s = {}
        self.id, self.started, self.pictures, self.context = s.get("id") or str(uuid.uuid4()), s.get("started", False), s.get("pictures", 0), s.get("context", 0)
        self.usd, self.clock, self.since = s.get("usd", 0), s.get("clock", 0), time.time(); self.said = s.get("said", 0); self.slot = s.get("slot", 0)      # over the whole run, sessions and restarts included

    def save(self): (self.folder / "session.json").write_text(json.dumps(dict(id=self.id, started=self.started, pictures=self.pictures, context=self.context, said=self.said, slot=self.slot, usd=round(self.usd, 4), clock=round(self.clock + time.time() - self.since))))

    def close(self):
        if self.proc:
            self.proc.stdin.close()
            try: self.proc.wait(5)
            except subprocess.TimeoutExpired: self.proc.kill(); self.proc.wait()
            self.proc = None

    def fresh(self):
        self.close()
        self.id,self.started,self.context,self.pictures,self.said=str(uuid.uuid4()),False,0,0,0
        self.save()

    def open(self):
        env = {k: os.environ[k] for k in ("HOME", "PATH", "LANG", "USER") if k in os.environ}
        env.update(CLAUDE_CONFIG_DIR=str(AUTH / "claude-home"), CLAUDE_CODE_OAUTH_TOKEN=(AUTH / "claude-oauth-token").read_text().strip(), DISABLE_AUTO_COMPACT="1",
                   CLAUDE_CODE_PROMPT_CACHE_TTL="1h", CLAUDE_CODE_MESSAGES_PROMPT_CACHE_TTL="5m")
        cwd = self.folder / "cwd"; cwd.mkdir(exist_ok=True)
        self.proc = subprocess.Popen(["claude", "-p", "--model", MODEL, "--effort", self.effort, "--input-format", "stream-json", "--output-format", "stream-json", "--verbose", "--setting-sources", "",
                                      "--disable-slash-commands", "--no-chrome", "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}', "--tools", "", "--permission-mode", "dontAsk",
                                      "--system-prompt", self.system, "--resume" if self.started else "--session-id", self.id],
                                     cwd=cwd, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=open(self.folder / "cli.err", "ab"), bufsize=0)
        self.buffer = b""

    def _events(self, until):
        while True:
            while b"\n" in self.buffer:
                line, self.buffer = self.buffer.split(b"\n", 1)
                if line.startswith(b"{"): yield json.loads(line)
            left = until - time.time()
            if left <= 0: raise TimeoutError("no answer in time")
            if select.select([self.proc.stdout], [], [], min(left, 5))[0]:
                d = os.read(self.proc.stdout.fileno(), 1 << 16)
                if not d: raise RuntimeError("the CLI ended")
                self.buffer += d

    def ask(self, text, pictures=(), seconds=None):
        seconds = seconds or dict(max=1800, xhigh=900, high=480).get(self.effort, 300)      # it thinks as long as it needs: at 600 a plan for Ultra Necrozma was cut off and thrown away (12-24)
        content = [dict(type="text", text=text)]
        for label, data in pictures: content += [dict(type="text", text=f"[{label}]"), dict(type="image", source=dict(type="base64", media_type="image/jpeg", data=data))]
        self.asking = True      # an error from here on is the model's, not the game's
        if not self.proc: self.open()
        t0 = time.time(); said, use = [], {}
        try:
            self.proc.stdin.write((json.dumps(dict(type="user", message=dict(role="user", content=content))) + "\n").encode())
            if os.getenv('SWORD_EDGE_LOG'):
                import edge_clock
                edge_clock.sent()
            for e in self._events(t0 + seconds):
                if e["type"] == "assistant":
                    said += [c["text"] for c in e["message"]["content"] if c["type"] == "text"]; use = e["message"].get("usage") or use
                if e["type"] == "result":
                    if e.get("is_error"): raise RuntimeError(str(e.get("result"))[:500])
                    if os.getenv('SWORD_EDGE_LOG'):
                        import edge_clock
                        edge_clock.answered()
                    use = e.get("usage") or use; break
        except BaseException:
            if self.proc: self.proc.kill(); self.proc.wait(); self.proc = None
            if not self.started: self.id = str(uuid.uuid4())      # the CLI may already have filed the unanswered one under the old id
            raise
        self.started, self.asking = True, False; self.pictures += sum(len(d) for _, d in pictures)
        w = use.get("cache_creation") or {}; u = dict(input=use.get("input_tokens", 0), output=use.get("output_tokens", 0), read=use.get("cache_read_input_tokens", 0), w5=w.get("ephemeral_5m_input_tokens", 0), w1=w.get("ephemeral_1h_input_tokens", 0))
        usd = sum(u[k] * PRICE[k] for k in PRICE) / 1e6; self.context = sum(u.values()); self.said = u["output"]; self.usd += usd; self.save()
        return "".join(said).strip(), dict(u, seconds=round(time.time() - t0, 1), usd=round(usd, 4))


def parse(reply):
    """(thought, code, seconds, error)"""
    m = CODE.search(reply)
    if not m: return reply[:500], None, 0, "No Python code block was found, so nothing was run."
    code = m[1]; s = re.search(r"^# seconds:[ \t]*(\d+)", code, re.M)
    return reply[:m.start()].strip(), code, min(270, max(5, int(s[1]))) if s else 180, None


DEVICE=["pc-run",PC_PYTHON,lane.root()+r"\bridge.py"]

PATIENCE=(100,200,None)
def patient(ask,text,pictures,late=lambda:None):
    """The answer to one turn. Now and then a request is never answered (12-29: Astra, 7 m 45 s, cut off by hand and answered at once),
    and the limit of eight minutes was made for long plans. Of 8605 answers of Astra 11 took over 100 s without being long, of 2744 of
    Opus none did. So the first try gets 100 s and the second 200. Nothing has been pressed in between, and `late` hears of each one."""
    for seconds in PATIENCE:
        try:return ask(text,pictures,seconds)
        except TimeoutError:
            if seconds is None:raise
            late()

def strip(folder,kept,state):
    """The party as the game's own records have it, left for the picture and never told to the player. Only from the field: in a
    battle or a message what the screen shows is the newer word. No file of an earlier turn may stand."""
    import toolkit
    from workshop import put
    rows=kept.get('strip')
    try:put(folder/'party.json',dict(rows,stamp=time.time_ns()) if rows and toolkit.field(state) else {})
    except OSError:pass  # someone is reading it: next turn

def host(code="",seconds=30,since=0,desk=None):
    # Never retry an input if the reply was lost.
    import relay
    held=contextlib.nullcontext()
    if os.getenv('SWORD_PID'):
        import daily
        held=daily.lock(desk.folder)
    with held:
        if os.getenv('SWORD_PID') and str(daily.allowed(desk.folder))!=os.environ['SWORD_PID']:raise RuntimeError('Different game generation')
        racing=lane.selected() and desk
        if racing:
            import race
            started=race.active(desk.folder)
        try:out=relay.run(DEVICE+lane.target(),code,seconds,since,desk,relay.NEAR)
        except (RuntimeError,subprocess.TimeoutExpired,ValueError):
            if racing:race.interrupted(desk.folder,started)
            raise
        if racing:
            rules=getattr(desk,'rules',None)
            race.observe(desk.folder,os.environ['SWORD_PID'],out,bool(code),started,
                         rules.get('turn') if isinstance(rules,dict) else None)
    # Not for the player or the engineer: it holds constants the game never shows.
    kept=out.pop('rules',None) or {}
    if desk and getattr(desk,'folder',None):strip(desk.folder,kept,out['state'])
    if desk and getattr(desk,'strategy_read',False) is True and kept.get('board'):
        out['_board']=kept['board']
    if desk and kept.get('book'):desk.book=kept['book']
    if desk and kept.get('events'):desk.kept=getattr(desk,'kept',[])+kept['events']
    return out

HANDOFF="Write your own continuation note in English under 6000 characters, no code. Include progress, current objective, locations, party and recent observations, what you learned about controls, and what remains uncertain. The next session gets this note, your last results and a fresh screen. Previous note: "

def large(me):
    return (isinstance(me.context,int) and me.context>120000) or (isinstance(me.pictures,int) and me.pictures>16000000)

def empty(v): return v is None or v is False or v in ("",[],{})

def screen_of(value): return value["state"] if isinstance(value.get("state"),dict) else value

def thin(screen,after):
    """(what is sent, what the reader restores). A field left out reads the same as in the next screen."""
    out,whole={},{}
    for k,v in screen.items():
        if k in ("frame","changed","withheld"): out[k]=v; continue
        whole[k]=v
        if empty(v) and empty(after.get(k)): continue
        if v!=after.get(k): out[k]=None if empty(v) else v
    for k,v in after.items():
        if k in screen or empty(v): continue
        # These follow from the position alone. Only some commands look them up.
        if k in ("place","exits","candidates","blocked") and screen.get("pos")==after.get("pos"): whole[k]=v
        else: out[k]=None
    return out,whole

def runs(changes):
    """[[frame,{side:percent}],...] as {side:[[first frame,percent,percent,...],...]}, one percent a frame."""
    out={}
    for f,sides in changes:
        for side,v in sides.items():
            rows=out.setdefault(side,[])
            if rows and rows[-1][0]+len(rows[-1])-1==f: rows[-1].append(v)
            else: rows.append([f,v])
    frames=[f for f,_ in changes]
    return out if len(set(frames))==len(frames) and all(sides for _,sides in changes) else changes

def refer(printed,commands,final):
    """Replace what the script printed word for word from a result with a pointer to that result."""
    if "<#" in printed or "<state" in printed: return printed
    parts=[(final.get("text"),"<state.text>")]
    for i,v in enumerate(commands,1):
        parts+=[(v,f"<#{i}>"),(v.get("returned"),f"<#{i}.returned>"),(v.get("state"),f"<#{i}.state>"),(screen_of(v).get("text"),f"<#{i}.text>")]
    parts=[(str(v),name) for v,name in parts if v]
    for text,name in sorted(parts,key=lambda p:-len(p[0])):
        if len(text)>40: printed=printed.replace(text,name)
    return printed

def brief(obs):
    # The unabridged log stays on disk. Nothing the player reads is lost here: manual.md says how to
    # read what is left out, and test_cost.py restores every recorded turn from this form.
    out={k:v for k,v in obs.items() if k not in ("panes","still","input_checks","counted_frames")}
    r={k:v for k,v in out.get("result",{}).items() if k not in ("inputs","buttons","fault")}
    commands=[]
    for name,args,value in r.pop("commands",[]):
        same=commands and name in ("screen","wait") and name==commands[-1][0] and all(value.get(k)==commands[-1][2].get(k) for k in ("pos","text","cursor","hp_bar_percent","keyboard","pending"))
        if same: commands[-1]=[name,args,value]
        else: commands.append([name,args,value])
    if r.get("printed"): r["printed"]=refer(r["printed"],[v for _,_,v in commands],obs["state"])
    after=obs["state"]
    if isinstance(r.get("state"),dict): r["state"],after=thin(r["state"],after)
    sent=[]
    for name,args,value in reversed(commands):
        v={k:x for k,x in value.items() if not (k in ("hp_changes","pages") and k in obs)}
        if "returned" not in v:
            if isinstance(v.get("state"),dict):
                small,after=thin(v["state"],after)
                v=dict({k:x for k,x in v.items() if k=="changed" or not empty(x)},state=small)
            elif "frame" in v: v,after=thin(v,after)
        sent.append([name,args,v])
    out["result"]=dict(commands=sent[::-1],**{k:v for k,v in r.items() if not empty(v)})
    if not sent: del out["result"]["commands"]
    out["state"]={k:v for k,v in obs["state"].items() if not empty(v)}
    if obs.get("hp_changes"): out["hp_changes"]=runs(obs["hp_changes"])
    pages,last=[],[]
    for start,end,lines in obs.get("pages",[]):
        k=next((i for i,(a,b) in enumerate(zip(last,lines)) if a!=b),min(len(last),len(lines)))
        pages.append([start,end,[k,*lines[k:]] if k>1 else lines])
        last=lines
    if pages: out["pages"]=pages
    return {k:v for k,v in out.items() if not empty(v)}

def thoughts(path,count=12):
    said=[]
    for line in path.read_text().splitlines()[-4*count:] if path.exists() else []:
        r=json.loads(line)
        if r['kind']=='play':said.append(f"{r['n']}: {parse(r['reply'])[0]}")
    return '\nYour last turns:\n'+'\n'.join(said[-count:]) if said else ''

def since_frame(folder,tag):
    from care import load
    c=load(folder/'cursor.json')
    return c.get('frame',0) if c.get('tag')==tag else 0

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("folder",type=Path)
    parser.add_argument("--turns",type=int,default=20)
    parser.add_argument("--minutes",type=float,default=1e6)
    parser.add_argument('--field-window',action='store_true')
    parser.add_argument('--astra',action='store_true')
    parser.add_argument('--astra-effort',choices=('high','medium'),default='high')
    args=parser.parse_args()
    folder=args.folder
    folder.mkdir(exist_ok=True,parents=True)
    factory, model = Player, MODEL
    if args.astra:
        from astra import Player as factory, ASTRA as model
    me=factory(folder,(HERE/"manual.md").read_text(),args.astra_effort if args.astra else "high")
    from engineering import Desk,version
    from workshop import snapshot
    if lane.selected():from shared_tools import SharedDesk as Desk
    desk=Desk(folder)
    desk.refresh(snapshot())
    from nuzlocke import Ledger,manual
    ledger=Ledger(folder)
    def tell(state):desk.rules=dict(run=os.environ["SWORD_SAVE"] if lane.selected() else folder.resolve().name,on=ledger.on,turn=n+1,place=state.get('place'),book=ledger.data())
    me.system+=manual(folder)
    if lane.selected():
        import race,strategy,finish
        strategy.resume(folder)
        me.system+=race.instructions(folder)
    path=folder/"calls.jsonl"
    n=0
    if path.exists():
        with path.open() as lines:n=max((json.loads(line)["n"] for line in lines),default=0)
    def record(kind,**data):
        row=dict(n=n,t=time.time(),kind=kind,**data)
        with path.open('a') as f: f.write(json.dumps(row,ensure_ascii=False)+'\n')
        print(json.dumps(row,ensure_ascii=False)[:1800],flush=True)
    def look(since):
        try:return host(desk=desk,since=since)
        except (RuntimeError,subprocess.TimeoutExpired,ValueError) as exc:
            before=desk.source
            desk.boundary(n,type(exc).__name__)
            if before==desk.source:raise
            record('interrupted',reason=type(exc).__name__)
            return host(desk=desk,since=since)

    def refresh_strategy(since):
        desk.strategy_read=True
        desk.rules['board']=True
        try:return look(since)
        finally:
            desk.rules.pop('board',None)
            desk.strategy_read=False

    tell({})
    try:
        if lane.selected():
            if finish.close(folder,n,me.ask,record,parse):return
            desk.boundary(n)
        obs=look(since_frame(folder,os.environ["SWORD_PID"]) if os.getenv("SWORD_PID") else 0 if not n or os.getenv("SWORD_NEW_BOOT") else max((json.loads(line).get("state",{}).get("frame",0) for line in path.read_text().splitlines()),default=0))
        clock=time.time()
        deadline=clock+args.minutes*60
        (folder/"time.json").write_text(json.dumps(dict(start=clock,end=deadline)))
        note=folder/'note.md'
        lost=os.getenv('SWORD_LOST')
        if os.getenv('SWORD_FRESH'):
            # The conversation could not be continued. Its own last thoughts go over to the next one.
            if me.started:note.write_text((note.read_text() if note.exists() else '')[-5000:]+thoughts(path))
            me.fresh()
        # On a live rule change let the old conversation write its own normal hand-over.
        changed=False
        if lane.selected() and args.astra and me.started:
            me.open()
            changed=me.history[0]['content'][0]['text']!=me.system
        remaining=args.turns
        while remaining>0:
            if args.field_window and (folder/'interval.json').exists():
                deadline=min(deadline,json.loads((folder/'interval.json').read_text())['end'])
            if (folder/'stop').exists() or time.time()>=deadline: break
            if lane.selected() and finish.close(folder,n,me.ask,record,parse):break
            desk.boundary(n)
            if nextscreen.handoff(obs["state"],90000 if changed else me.context,me.pictures,obs.get("pages",[])):
                # A fresh read avoids writing a note over a late menu or text box.
                check=look(obs["state"]["frame"])
                for key in ("pages","hp_changes"):
                    obs[key]=obs.get(key,[])+check.get(key,[])
                obs.update(image=check["image"],state=check["state"])
            if nextscreen.handoff(obs["state"],90000 if changed else me.context,me.pictures,obs.get("pages",[])):
                if lane.selected() and finish.close(folder,n,me.ask,record,parse):break
                memo,use=me.ask(HANDOFF+(note.read_text() if note.exists() else ''))
                record("handoff",reply=memo,use=use)
                if memo: note.write_text(memo)
                me.fresh()
                changed=False
                fresh=look(obs["state"]["frame"])
                for key in ("pages","hp_changes"):
                    obs[key]=obs.get(key,[])+fresh.get(key,[])
                obs.update(image=fresh['image'],state=fresh['state'])
            if not me.started and note.exists(): obs["note"]=note.read_text()
            if time.time()>=deadline: break
            if lane.selected():
                if not me.started and strategy.plan(folder):obs['plan']=strategy.plan(folder)
                if not changed and not finish.state(folder).get('end'):
                    strategy.run(folder,n,obs,refresh_strategy,me.ask,record,parse)
                    if (folder/'stop').exists() or time.time()>=deadline:break
                if finish.close(folder,n,me.ask,record,parse):break
            started=time.time()
            image,sheet=obs.pop('image'),obs.pop('film',None)
            for name,data in (('view',image),('film',sheet)):
                if data:
                    import base64
                    (folder/f"{name}-{n+1}.jpg").write_bytes(base64.b64decode(data))
            obs['engineer']=desk.lines()
            try:
                # Kept next to the game. Read from the words alone only where the device program gave no book.
                book,desk.book=getattr(desk,'book',None),None
                if book:
                    ledger.take(book)
                    ledger.save()
                else:ledger.see(n,obs)
                tell(obs['state'])
            except Exception as exc:record('ledger',error=type(exc).__name__+' '+str(exc)[:200])  # bookkeeping never stops the game
            if ledger.on:obs['nuzlocke']=ledger.view()
            if lost:obs['game'],lost='The game closed and was started again. It goes on from its last save, so what was done after that save has not happened.',None
            if lane.selected():obs['race'],revision=race.message(folder,n+1)
            if lane.selected():
                from workshop import put,log
                log(folder/'race-input.jsonl',dict(at=time.time(),n=n+1,model=model,race=obs['race'],rules=race.instructions(folder) in me.system))
                began=race.active(folder)
            def late():
                nonlocal began
                record('late',model=model)
                if lane.selected():
                    # The rules count at most a minute of an answer the model's own side never gave.
                    race.failed_call(folder,began)
                    began=race.active(folder)
            try:reply,use=patient(me.ask,json.dumps(brief(obs),ensure_ascii=False,separators=(',',':')),[(name,data) for name,data in (('screen',image),('film',sheet)) if data],late)
            except Exception:
                if lane.selected():race.failed_call(folder,began)
                raise
            if os.getenv('SWORD_PID'):
                from workshop import put
                put(folder/'cursor.json',dict(tag=os.environ['SWORD_PID'],frame=obs['state']['frame']))
            if (folder/'stop').exists() or time.time()>=deadline:
                record("deadline",use=use)
                break
            if lane.selected() and finish.ready(folder):
                record('deadline',use=use)
                finish.close(folder,n,me.ask,record,parse)
                break
            _,code,seconds,error=parse(reply)
            if lane.selected():
                code,notes=race.progress.extract(code)
                race.acknowledge(folder,revision)
                feedback='Letters are available only at strategy time.' if notes else None
            n+=1
            remaining-=1
            record("play",tools=version(desk.source),engineer=obs["engineer"],context=me.context,model=model,effort=me.effort,use=use,state=obs['state'],reply=reply)
            try:
                desk.sent()
                desk.shown=obs['state']
                obs=host(code or "",seconds,obs["state"].get("frame",0),desk)
            except (RuntimeError, subprocess.TimeoutExpired, ValueError) as exc:
                record("interrupted",reason=type(exc).__name__)
                before=desk.source
                desk.boundary(n,type(exc).__name__)
                if before==desk.source:raise
                # A changed version failed. Reobserve only. Never repeat its input.
                obs=host(since=obs["state"].get("frame",0),desk=desk)
                obs['result']['error']='The previous action was interrupted. Tools were rolled back.' 
                if code and re.search(r'\bfilm\(',code):obs['result']['film']='unavailable'
            if lane.selected():
                strategy.remember(folder,n,obs['result'])
                if feedback:obs['line']=feedback
            if error: obs["error"]=error
            current=version(desk.source)
            desk.finish(n,reply,obs)
            if getattr(desk,'kept',None):record('rules',events=desk.kept)
            desk.kept=[]
            record("result",tools=current,elapsed=round(time.time()-started,2),**{k:v for k,v in obs.items() if k not in ('image','film')})
            if lane.selected() and finish.close(folder,n,me.ask,record,parse):break
            if getattr(me,'done',False) is True and 'TRIAL_COMPLETE' in obs['result'].get('printed',''):break

    except Exception as exc:
        # For daily.py, which decides when to try again.
        (folder/'player-error.json').write_text(json.dumps(dict(at=time.time(),call=getattr(me,'asking',False) is True,type=type(exc).__name__,text=str(exc)[:300])))
        raise
    finally:
        desk.close()
        me.close()
        (folder/'ended').write_text(str(time.time()))

if __name__=="__main__": main()
