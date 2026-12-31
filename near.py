"""One turn next to the game: the sandboxed script and the fixed device stream, both on the game PC.

Every question the script asked used to cross the network (90 ms each way and back, 5 to 10 a command) while the
character stood still. Run as a program this file waits in WSL, takes one turn as a line and answers with one line,
over and over. Starting processes on a fully loaded PC took up to 30 s (12-27), so the device program stays for all
turns (it builds its state anew for each) and each turn's sandbox is started while the player is still thinking.
Any turn that fails ends this program, and the server opens a new one.
The sandbox and the device protocol are the same ones relay.py always used.
"""
if __name__=='__main__':
    import os
    os.nice(5)  # WSL, inherited by the sandboxed turn
import base64,contextlib,json,os,queue,select,shutil,subprocess,sys,tempfile,threading,time,zlib
from pathlib import Path
from device import overdue

# Two looks at the screen used to lie at least one round trip apart, and menus go blank for up to about 15 frames at a
# time (IDLE.md). Looks that confirm something, or that follow an input, keep that distance.
APART=.09

# Wall-clock limits for a device or script that does not answer at all. A slow PC stays far inside them.
QUIET=60    # s without a word from the script's process
ANSWER=180  # s for one device request: 300 frames take this long only below 2 frames a second
BOOT=150    # s for a process to start and give its first answer
BEAT=15     # s between the signs of life sent during a turn
def longest(seconds):
    """The most a whole turn may take. seconds: the script's own budget."""
    return max(4*(seconds+15),600)

def isolated(folder,*args):
    # The PC is x86-64: its loader lives here. This server has no such folder.
    loader=['--ro-bind','/lib64','/lib64'] if os.path.isdir('/lib64') else []
    return ['prlimit','--cpu=8','--as=536870912','--fsize=4194304','--nofile=64','--','bwrap','--unshare-all','--die-with-parent','--new-session','--cap-drop','ALL','--ro-bind','/usr','/usr','--ro-bind','/lib','/lib',*loader,'--dev','/dev','--tmpfs','/tmp','--ro-bind',str(folder.resolve()),'/case','--chdir','/case','--clearenv','--setenv','HOME','/tmp','--setenv','PATH','/usr/bin','/usr/bin/python3','-B',*args]

@contextlib.contextmanager
def stream(cmd,grace=0):
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.PIPE,bufsize=0)
    try:yield p
    finally:
        with contextlib.suppress(OSError):p.stdin.close()
        # The device releases a held stick by itself once its input ends.
        with contextlib.suppress(subprocess.TimeoutExpired):p.wait(grace)
        if p.poll() is None:p.kill()
        p.wait()
        p.stdout.close()

def receive(p,end):
    buf=bytearray()
    while len(buf)<8*1024**2:
        if not select.select([p.stdout],[],[],max(0,end-time.monotonic()))[0]:
            raise subprocess.TimeoutExpired('device turn',0)
        block=os.read(p.stdout.fileno(),65536)
        if not block:raise RuntimeError('Turn stream interrupted')
        buf.extend(block)
        if b'\n' in block:return json.loads(buf)
    raise ValueError('oversize message')

def write(p,data):
    block=memoryview((json.dumps(data)+'\n').encode())
    while block:block=block[os.write(p.stdin.fileno(),block):]

class Pace:
    """Which requests must keep their distance from the previous answer."""
    def __init__(self,apart):
        self.apart=apart
        self.at=0
        self.after=0
    def before(self,key,args):
        look=key in ('frames','sense')
        if self.apart and look and (self.after or key=='frames' and args==[1]):
            time.sleep(max(0,self.at+self.apart-time.monotonic()))
    def answered(self,key):
        # The first two looks after an input: the wait that lets the game react, and the one that reads it.
        if key in ('send','type','drive'):self.after=2
        elif key in ('frames','sense'):self.after=max(0,self.after-1)
        self.at=time.monotonic()

def session(worker,pc,q,seconds,since,apart=0):
    """(what the script's process sent at the end, the recording of the turn, the device's own report)."""
    import host
    budget,began=seconds+15,time.monotonic()
    cap=began+longest(seconds)
    first=None          # the first and the latest game frame this turn has seen
    latest=None
    moved=began         # when the latest one was last seen to have changed
    def ask(key,args):
        write(pc,[key,args])
        return receive(pc,min(cap,time.monotonic()+ANSWER))
    tape=dict(code=q['code'],timeline=[],targets=[],walls=q['walls'])
    count=0
    enabled=q.get('quick') or ()
    pace=Pace(0 if enabled else apart)
    last=None
    q=dict(q)
    # What the rules know, with constants no player sees. For the device program only.
    known=q.pop('rules',None)
    if known:
        ask('rules',[known])
    write(worker,q)
    while True:
        # The budget is game time: a slow PC gets the frames the script asked for. Standing still, the wall clock counts.
        wall,now=time.monotonic()-began,time.monotonic()
        if wall>=budget and (overdue(wall,budget,(latest or 0)-(first or 0)) or now-moved>=budget):raise subprocess.TimeoutExpired('device turn',budget)
        key,args=receive(worker,min(cap,time.monotonic()+QUIET))
        if key=='done':break
        if key not in ('frame','sense','frames','send','type','tracker','track','drive','route','events') or not isinstance(args,list):
            raise ValueError('invalid device request')
        if enabled and key in ('send','drive','route','type'):
            # Keep the slower confirmation spacing for unverified actions.
            if key=='send':
                import swift
                button=args[1][0].upper() if args[0]=='press' else 'stick'
                fast=last is not None and swift.key_for(last,button) in enabled
                if last and button=='A' and swift.scene(last)=='stick' and 'dialog' in enabled:fast=True
            else:
                fast=key in ('drive','route') and 'stick' in enabled
            pace.apart=0 if fast else apart
        pace.before(key,args)
        response=ask(key,args)
        if response.get('_slow'):
            enabled=()
            pace.apart=apart
        pace.answered(key)
        if 'value' in response:
            if key in ('send','type'):count+=1
            if key=='route':count+=1
            if key=='drive':
                tape.setdefault('drives',[]).append([args[:2],response['value']])
                count+=1
            if key=='track':tape['targets'].append(response['value'])
            if key in ('frames','sense'):
                data,keyboard=response['value']
                s=host.describe(*data)
                if s['frame']!=latest:moved=time.monotonic()
                latest=s['frame']
                if first is None:first=latest
                if keyboard:s['keyboard']=keyboard
                if 'state' not in tape:tape['state']=s
                elif len(tape['timeline'])<500 and dict(last,frame=s['frame'])!=s:
                    tape['timeline'].append([s['frame']-tape['state']['frame'],count,s])
                last=s
        write(worker,response)
    film=args['result'].get('film')
    official=ask('finish',[since,args['result'].pop('film')] if type(film)==int else [since])
    note=official.pop('film_note',None)
    if note:args['result']['film']=note
    return [args,tape,official]

def pack(value):return base64.b64encode(zlib.compress(json.dumps(value).encode(),1)).decode()
def unpack(text):return json.loads(zlib.decompress(base64.b64decode(text)))

class Worker:
    """One turn's sandbox: its own folder and process, used once."""
    def __init__(self,files):
        self.files=files
        self.stack=contextlib.ExitStack()
        folder=Path(self.stack.enter_context(tempfile.TemporaryDirectory()))
        for name,data in files.items():
            if Path(name).name!=name:raise ValueError('file name')
            (folder/name).write_text(data)
        self.p=self.stack.enter_context(stream(isolated(folder,'turn.py')))
    def close(self):self.stack.close()

def code(folder=Path(__file__).resolve().parent):
    """What the device program was loaded from. A change means it must be loaded again."""
    stamps={}
    for pattern in ('*.py','terrain.zip','wild.json','locations.json'):
        for path in folder.glob(pattern):
            with contextlib.suppress(OSError):stamps[path.name]=path.stat().st_mtime_ns
    return stamps

@contextlib.contextmanager
def beating():
    """While a turn runs, a '.' now and then: the server can tell a long turn from a dead line."""
    done=threading.Event()
    def beat():
        while not done.wait(BEAT):print('.',flush=True)
    thread=threading.Thread(target=beat,daemon=True)
    thread.start()
    try:yield
    finally:
        done.set()
        thread.join()

def listen(lines,gone):
    """The server's lines. The end of them means it has gone: in the middle of a turn nothing more may be pressed."""
    buf=bytearray()
    while True:
        block=os.read(0,1<<20)
        if not block:break
        buf.extend(block)
        while b'\n' in buf:
            line,_,rest=buf.partition(b'\n')
            buf=bytearray(rest)
            lines.put(line.decode())
    lines.put(None)
    gone()

def main():
    lines=queue.Queue()
    worker=None
    left=threading.Event()
    def gone():
        left.set()  # before the kill: a sandbox made after it must not be used either
        if worker:worker.p.kill()
    threading.Thread(target=listen,args=(lines,gone),daemon=True).start()
    line=lines.get()
    if line is None:return
    first=json.loads(line)
    loaded=code()
    with contextlib.ExitStack() as stack:
        worker=Worker(first['files'])
        stack.callback(lambda:worker.close())
        pc=stack.enter_context(stream(first['command'],3))
        def ask(key,args=(),seconds=60):
            write(pc,[key,list(args)])
            return receive(pc,time.monotonic()+seconds)
        import host
        if 'value' not in ask('frame',seconds=BOOT) or worker.p.poll() is not None:raise RuntimeError('not ready')
        if first.get('sync'):
            print('sync',flush=True)
            for _ in range(3):
                if lines.get()!='clock':return
                print(ask('clock')['value'],flush=True)
        while True:
            print('ready',flush=True)
            line=lines.get()
            if line is None:return
            q=json.loads(line)
            received=time.monotonic()
            with beating():
                # Nothing has been pressed yet: a device program that is gone or out of date is the server's to replace.
                try:fresh=code()==loaded and pc.poll() is None and 'value' in ask('frame',seconds=BOOT)
                except (RuntimeError,ValueError,OSError,subprocess.TimeoutExpired):fresh=False
                if not fresh:
                    print(pack(dict(again=True)),flush=True)
                    return
                if q.get('files') and q['files']!=worker.files or worker.p.poll() is not None:
                    files=q.get('files') or worker.files
                    worker.close()
                    worker=Worker(files)
                try:
                    if first.get('sync') or Path(__file__).with_name('fast-policy.json').is_file():
                        q['q']['quick']=ask('profile').get('value',[])
                        if 'stick' in q['q']['quick']:q['q']['known_field']=ask('stationary').get('value')
                    if left.is_set():return  # the server has gone: nothing may be pressed any more
                    waited=time.monotonic()-received  # getting ready: ours, not the player's time
                    answer=dict(waited=waited,value=session(worker.p,pc,q['q'],q['seconds'],q['since'],APART))
                except subprocess.TimeoutExpired:answer=dict(late=True)
                except (RuntimeError,ValueError,OSError) as exc:answer=dict(error=str(exc)[:200])
            print(pack(answer),flush=True)
            if 'value' not in answer:return
            worker.close()
            worker=Worker(worker.files)

if __name__=='__main__':main()
