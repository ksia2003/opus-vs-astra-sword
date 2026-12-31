"""OBS from the server: call([("GetSceneList", {}), ...]) runs the requests on the PC in order and returns the replies."""
import atexit, contextlib, json, os, select, subprocess, threading, time, uuid
PS = "/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe"; T = "/mnt/d/swsh/link1"


def use_duo():
    global T
    T='/mnt/d/swsh/lane-a'


def pc(*args, data=None, seconds=60): return subprocess.run(["pc-run", *args], input=data, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=seconds).stdout


def once(requests):
    name = f"_obs-{uuid.uuid4().hex[:8]}.json"
    pc("tee", f"{T}/{name}", data=json.dumps([dict(type=r[0], data=r[1] if len(r) > 1 else {}, save=r[2] if len(r) > 2 else None) for r in requests], ensure_ascii=False))
    root = 'D:\\swsh\\' + T.rsplit('/',1)[1]
    try:
        out = pc(PS, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", root+r"\obs.ps1", "-Requests", root+'\\'+name, data="", seconds=130)
    finally:
        pc("unlink", f"{T}/{name}", data="")
    rows = [json.loads(x) for x in out.splitlines() if x.startswith("{")]
    if len(rows) != sum(r[0] != "Sleep" for r in requests): raise RuntimeError("incomplete OBS response")
    return [r["reply"] for r in rows]

ANSWER=150  # s for one list of requests; a slow PC needs tens of seconds only for the first, which starts PowerShell

class Unreachable(RuntimeError):
    """No answer came: says nothing about what OBS shows or does."""

class Link:
    """One PowerShell and one websocket connection on the PC for all requests of this process."""
    def __init__(self):
        root='D:\\swsh\\'+T.rsplit('/',1)[1]
        self.root=T
        self.p=subprocess.Popen(['pc-run',PS,'-NoProfile','-ExecutionPolicy','Bypass','-File',root+r'\obs.ps1','-Stay'],
                                stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,bufsize=0)
        self.buf=b''
    def ask(self,requests):
        data=memoryview((json.dumps([dict(type=r[0],data=r[1] if len(r)>1 else {},save=r[2] if len(r)>2 else None) for r in requests])+'\n').encode())
        end=time.monotonic()+ANSWER
        fd=self.p.stdin.fileno()
        os.set_blocking(fd,False)
        while data:
            if not select.select([],[fd],[],max(0,end-time.monotonic()))[1]:raise Unreachable('OBS request not taken')
            data=data[os.write(fd,data):]
        rows=[]
        while True:
            while b'\n' not in self.buf:
                if not select.select([self.p.stdout],[],[],max(0,end-time.monotonic()))[0]:raise Unreachable('OBS gives no answer')
                block=os.read(self.p.stdout.fileno(),1<<20)
                if not block:raise Unreachable('incomplete OBS response')
                self.buf+=block
            line,self.buf=self.buf.split(b'\n',1)
            if not line.startswith(b'{'):continue
            row=json.loads(line.decode('utf-8','replace'))
            if row.get('done'):return rows
            rows.append(row)
    def close(self):
        if self.p.poll() is None:self.p.kill()
        self.p.wait()
        for f in (self.p.stdin,self.p.stdout):
            with contextlib.suppress(OSError):f.close()

link=None
lock=threading.Lock()
def close():
    global link
    if link:link.close()
    link=None
atexit.register(close)

stay=False  # set by a program that asks for as long as it lives (duo_air.py)

def call(requests):
    """A list that fails is not asked again: StartStream and the like must never go twice."""
    global link
    if not stay:return once(requests)
    with lock:
        if link and (link.p.poll() is not None or link.root!=T):close()
        if not link:link=Link()
        try:rows=link.ask(requests)
        except BaseException as exc:
            close()
            if isinstance(exc,OSError):raise Unreachable('OBS line broke') from exc
            raise
    if len(rows)!=sum(r[0]!='Sleep' for r in requests):raise RuntimeError('incomplete OBS response')
    return [r['reply'] for r in rows]
