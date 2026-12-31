"""One sandbox per turn and a trusted device stream, here or next to the game (near.py). The line to the game stays
open from turn to turn; nothing on it is started while the player waits, unless it died or the game changed."""
import atexit,contextlib,json,os,select,shutil,subprocess,tempfile,threading,time
from pathlib import Path
from workshop import HERE,isolated,install,snapshot,put
from near import stream,receive,write,session,unpack,longest,ANSWER
import guard,lane

FILES=('swift.py','turn.py','device.py','extensions.py','evidence.py','guard.py','capture.py','menus.py','locations.json')
NEAR=['pc-run','python3','-B',f'/mnt/d/swsh/{lane.directory()}/near.py']

START=180  # s for the near side to be ready. A full PC took 30 s (12-27); nothing is pressed while waiting.
SILENT=90  # s without a sign of life in a turn before the line counts as dead

class Warm:
    """The line to the program next to the game, started once and kept for all turns of one game."""
    def __init__(self,command,source,near=NEAR):
        self.key=json.dumps([command,near])
        self.p=subprocess.Popen(near,stdin=subprocess.PIPE,stdout=subprocess.PIPE,bufsize=0)
        self.ready=False
        self.files=files(source)
        # On the PC itself the device program is started directly.
        first=dict(command=command[1:] if command[0]=='pc-run' else command,files=self.files)
        self.sync=bool(os.getenv('SWORD_EDGE_LOG'))
        self.offset=None
        self.pending=bytearray()
        first['sync']=self.sync
        def send():
            with contextlib.suppress(OSError,ValueError,RuntimeError,subprocess.TimeoutExpired):
                write(self.p,first)
                if self.sync:
                    deadline=time.monotonic()+START
                    if self.line(deadline)!='sync':return
                    samples=[]
                    for _ in range(3):
                        t=time.perf_counter_ns()
                        self.p.stdin.write(b'clock\n')
                        remote=int(self.line(deadline))
                        u=time.perf_counter_ns()
                        samples.append((u-t,(t+u)//2-remote))
                    span,delta=min(samples)
                    self.offset=(delta,span//2)
        # More than a pipe holds. The player's question must not wait for the connection.
        self.sending=threading.Thread(target=send,daemon=True)
        self.sending.start()
    def line(self,end):
        buf=self.pending
        while b'\n' not in buf:
            if not select.select([self.p.stdout],[],[],max(0,end-time.monotonic()))[0]:raise subprocess.TimeoutExpired('device turn',0)
            block=os.read(self.p.stdout.fileno(),1<<20)
            if not block:raise RuntimeError('Turn stream interrupted')
            buf.extend(block)
        line,_,rest=buf.partition(b'\n')
        self.pending=rest
        return line.decode().strip()
    def alive(self):return self.p.poll() is None
    def wait(self):
        """Nothing has been pressed yet, so a failure here may still be tried again."""
        if self.ready:return True
        end=time.monotonic()+START
        self.sending.join(START)
        try:self.ready=not self.sending.is_alive() and self.line(end)=='ready'
        except (RuntimeError,subprocess.TimeoutExpired,OSError):self.ready=False
        return self.ready
    def turn(self,q,seconds,since,source):
        """The turn's result, or None if the near side wants to be started again and has done nothing."""
        self.ready=False
        new=files(source)
        try:write(self.p,dict(q=q,seconds=seconds,since=since,**({'files':new} if new!=self.files else {})))
        except OSError:return  # the line broke before the whole request was through: nothing was done with it
        self.files=new
        end=time.monotonic()+longest(seconds)+ANSWER+60
        reply='.'
        while reply=='.':reply=self.line(min(end,time.monotonic()+SILENT))
        answer=unpack(reply)
        if 'again' in answer:return
        if 'late' in answer:raise subprocess.TimeoutExpired('device turn',0)
        if 'error' in answer:raise RuntimeError(answer['error'])
        result=answer['value']
        result[2]['_waited']=answer.get('waited',0)
        edges=result[2].pop('_edges',None)
        if edges and self.offset:
            import edge_clock
            edge_clock.device([*edges,*self.offset])
        return result
    def close(self):
        if self.p.poll() is None:self.p.kill()
        self.p.wait()
        self.sending.join(5)
        with contextlib.suppress(OSError):self.p.stdin.close()
        self.p.stdout.close()

waiting=None

def cool():
    global waiting
    if waiting:waiting.close()
    waiting=None
atexit.register(cool)

def current(desk):
    source=desk.source if desk else snapshot()
    return dict(snapshot(),**{'toolkit.py':source}) if isinstance(source,str) else source

def files(source):return {**{n:(HERE/n).read_text() for n in FILES},**source}

def warm(command,desk,near=NEAR):
    """Open the line now, if it is not open. Harmless: the other side only waits."""
    global waiting
    if waiting and waiting.key==json.dumps([command,near]) and waiting.alive():return
    cool()
    waiting=Warm(command,current(desk),near)

def near_turn(command,desk,near,q,seconds,since):
    """(result or None if the near side never became ready, seconds the player waited for it)."""
    waited=0
    for _ in range(3):
        warm(command,desk,near)
        began=time.monotonic()
        ready=waiting.wait()
        waited+=time.monotonic()-began
        if ready:
            try:answer=waiting.turn(q,seconds,since,current(desk))
            except BaseException:
                cool()  # its state is unknown; the next turn opens a new line
                raise
            if answer is not None:return answer,waited
        cool()
    return None,waited

def far(command,source,q,seconds,since):
    with tempfile.TemporaryDirectory() as tmp,contextlib.ExitStack() as stack:
        folder=Path(tmp)
        for name in FILES:shutil.copyfile(HERE/name,folder/name)
        install(folder,source)
        worker=stack.enter_context(stream(isolated(folder,'turn.py')))
        pc=stack.enter_context(stream(command))
        return session(worker,pc,q,seconds,since)

def run(command,code,seconds,since,desk,near=None):
    global waiting
    guard_error=None
    try:guard.check(code)
    except (guard.NotAllowed,SyntaxError) as exc:
        guard_error=str(exc)[:300]
        code=''
    source=current(desk)
    wallfile=desk.root/'walls.json' if desk else None
    walls=json.loads(wallfile.read_text()) if wallfile and wallfile.exists() else []
    q=dict(code=code,first_id=desk.db['next'] if desk else 1,walls=walls,**({'rules':desk.rules} if getattr(desk,'rules',None) else {}))
    if desk and getattr(desk,'strategy_read',False) is True and not code:q['strategy_read']=True
    if desk and isinstance(getattr(desk,'known_field',None),list):
        q['known_field']=desk.known_field
    if desk and isinstance(getattr(desk,'shown',None),dict):q['shown']=desk.shown
    waited=0
    if near:
        answer,waited=near_turn(command,desk,near,q,seconds,since)
        if answer is None:print('relay: near side not ready, using the far one',flush=True)
    if lane.selected() and (not near or answer is None):raise RuntimeError('lane connection unavailable')
    if not near or answer is None:answer=far(command,source,q,seconds,since)
    args,tape,official=answer
    waited+=official.pop('_waited',0)  # getting ready next to the game
    automatic=args['result'].pop('_automatic',0)
    # Waiting for our own line to the game is not the player's time (RACE.md: faults of the tools are not counted).
    if waited>1:automatic+=waited
    if automatic and 'race_sample' in official:official['race_sample']['automatic']=automatic
    for k in ('buttons','inputs'):args['result'][k]=official.pop(k)
    if guard_error:args['result']['error']=guard_error
    if wallfile:put(wallfile,args.pop('walls'))
    if 'state' in tape and code:args['replay']=tape
    return dict(args,**official)
