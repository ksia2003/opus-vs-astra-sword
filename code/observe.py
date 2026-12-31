"""Continuous read-only record of visible text including auto-advancing pages."""
if __name__=='__main__' and __import__('sys').platform=='win32':
    import ctypes
    ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1),0x4000)  # BELOW_NORMAL_PRIORITY_CLASS
from pathlib import Path
import json, os, re, sys, time, struct
import safety,battle
from host import Game,arrow

def ready_key(s):
    msg=safety.message(s)
    if msg:return msg
    choice=safety.selection(s)
    if choice:return choice
    if battle.stats(s) or battle.experience(s):return ('results',tuple(battle.labels(s)))
    c=s.get('cursor')
    if c and s['text'] and c[0] not in ('L_cursor_00','L_loading_00'):
        if c[0]=='P_cursor_00' and not any(t.casefold() in ('yes','no','switch','bag','save','cancel') for t,x,y in s['text']):return
        return ('menu',c[0],tuple(sorted(battle.labels(s))))

from pace import Controller,Budget
ROOT=Path(__file__).resolve().parent
def requested_speed(path,ceiling):
    if isinstance(path,Path) and path.parent.name in ('lane-a','lane-b'):
        # A killed maintenance request cannot leave the game at 1x indefinitely.
        try:
            if time.time()-path.with_name('save.limit').stat().st_mtime<60:return 30
        except FileNotFoundError:pass
        except PermissionError:return 30
    try:value=path.read_text().strip()
    except FileNotFoundError:return ceiling
    except PermissionError:return 30
    if not value:return 30
    requested=int(value)
    if requested not in (1,3,4) or requested*30>ceiling:raise RuntimeError('bad limit')
    return requested*30

def words(state):
    return [v[0] for v in state['text']+state.get('bubbles',[])]

class Pages:
    def __init__(self):
        self.last=[]
        self.since=0
        self.last_frame=0
        self.sent=False
    def feed(self,state):
        now=words(state)
        f=state['frame']
        page=None
        if sorted(self.last)!=sorted(now):
            if self.last and not self.sent and self.last_frame-self.since>=3:
                page=[self.since,self.last_frame,self.last]
            self.since=f
            self.last=now
            self.sent=False
        self.last_frame=f
        if now and not self.sent and f-self.since>=12:
            page=[self.since,f,now]
            self.sent=True
        return page

class Challenge:
    """The moment a trainer's challenge comes up, left in challenge.json for the watcher's day.json: the sound (sound.py) goes to a
    big battle when it starts, and the record of the turn that meets it arrives half a minute later."""
    def __init__(self,path=ROOT/'challenge.json'):
        self.path,self.shown=path,False
    def feed(self,state,now):
        found=re.search(r'challenged by [^!]+!',' '.join(' '.join(words(state)).split()))
        if found and not self.shown:
            new=self.path.with_suffix('.tmp')
            try:
                new.write_text(json.dumps(dict(at=round(now,1),line=found[0])))
                os.replace(new,self.path)
            except OSError:return   # the watcher is reading it: the next frame writes again
        self.shown=bool(found)

class Meter:
    """How many frames Sword drew in the last second, for the page: {"fps","at"} once a second. Nothing is written while the picture stands still."""
    def __init__(self,path=ROOT/'overlay/data/fps.json'):
        self.path,self.at,self.frame=path,None,0
    def tick(self,frame,now):
        if self.at is None or frame<self.frame:self.at,self.frame=now,frame
        if now-self.at<1:return
        fps=round((frame-self.frame)/(now-self.at))
        self.at,self.frame=now,frame
        if not fps:return
        new=self.path.with_suffix('.tmp')
        try:
            new.write_text(json.dumps(dict(fps=fps,at=round(now,1))))
            os.replace(new,self.path)
        except OSError:pass  # the page is reading it this very moment, or the folder is not there; the next second writes again

class history:
    # High-volume UI diagnostics only. Keep a whole-line tail in the current file.
    def __init__(self,path,mode,limit=64*1024**2):
        self.stream=path.open(mode+'b+')
        self.limit=limit
    def __enter__(self):return self
    def __exit__(self,*args):self.stream.close()
    def flush(self):self.stream.flush()
    def write(self,text):
        data=text.encode()
        f=self.stream
        if f.tell()+len(data)>self.limit:
            f.seek(max(0,f.tell()-self.limit//2))
            f.readline()
            rest=f.read()
            f.seek(0)
            f.truncate()
            f.write(rest)
        f.write(data)
        return len(text)

def read_failed(exc):
    try:print(time.time(),'read retry',type(exc).__name__,str(exc)[:90] if isinstance(exc,RuntimeError) else '',file=sys.stderr,flush=True)
    except OSError:pass
    time.sleep(.08)

def main():
    import msvcrt
    from sw import Sword
    lock=(ROOT/'observe.lock').open('a+b')
    msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
    g=Game(Sword())
    pages=Pages()
    meter=Meter()
    challenge=Challenge()
    key=os.getenv('SWORD_LANE')
    budget=Budget(ROOT,key,int(os.getenv('SWORD_BUDGET','120')),sys.argv[sys.argv.index('--target')+1]) if key else None
    speed=Controller(g.s,int(sys.argv[sys.argv.index('--speed')+1]) if '--speed' in sys.argv else 1,budget)
    if '--resume' in sys.argv and speed.enabled:speed.resume()
    from live_fast import Monitor
    monitor=Monitor()
    if '--fast-trial' in sys.argv:
        import ctypes
        ctypes.windll.winmm.timeBeginPeriod(1)
        from live_fast import fps
        speed.rate=fps(g.s)
        if budget is not None:raise RuntimeError('private trial only')
        speed.enabled=True
    ceiling=speed.scene.fast
    check_at=0
    last=None
    mode='a' if '--resume' in sys.argv else 'w'
    previous={}
    last_frame=None
    changed=time.time()
    sampled=0
    previous_ready=None
    area=None
    areas=history(ROOT/'areas.jsonl',mode)
    decisions=history(ROOT/'decisions.jsonl',mode)
    health=(ROOT/'health.jsonl').open(mode)
    progress=(ROOT/'progress.jsonl').open(mode)
    with (ROOT/'pages.jsonl').open(mode,encoding='utf8') as log, history(ROOT/'panes.jsonl',mode) as detail:
        while not (ROOT/'stop').exists():
            try:
                state=g.raw()
                monitor.sample(state,g.s)
                now=time.time()
                f=state['frame']
                meter.tick(f,now)
                challenge.feed(state,now)
                if state['text']:
                    for pane in g.visible:
                        if pane.get('name')=='T_main_00' and pane.get('of')=='N_anim_root_00' and pane.get('alpha') and pane.get('text') and pane['text']!=area:
                            area=pane['text']
                            print(json.dumps([now,f,area]),file=areas,flush=True)
                key=ready_key(state)
                if key!=previous_ready:
                    print(json.dumps([now,f,key],ensure_ascii=False),file=decisions,flush=True)
                    previous_ready=key
                if arrow(state):state['next_page']=True
                if ceiling>30 and now>=check_at:
                    check_at=now+.3
                    speed.scene.fast=requested_speed(ROOT/'speed.limit',ceiling)
                # Private single-machine measurement only. The production pacing policy stays intact.
                if '--fast-trial' in sys.argv and monitor.cfg.get('trial'):
                    if budget is not None:raise RuntimeError('private speed test requires a dedicated device')
                    change=None
                    if monitor.cfg['testing']!=['direction']:
                        speed.apply(30*monitor.cfg['speed'])
                elif '--fast-trial' in sys.argv:
                    change=None
                    speed.apply(30)
                else:change=speed.tick(state)
                if change:print(json.dumps(change),file=progress,flush=True)
                if last_frame is not None and f-last_frame>2:
                    print(json.dumps(['gap',last_frame,f]),file=progress,flush=True)
                if f!=last_frame:
                    if last_frame is not None and now-changed>=1:
                        print(json.dumps(["stall",changed,now,last_frame,f]),file=progress,flush=True)
                    last_frame,changed=f,now
                if now-sampled>=.5:
                    print(json.dumps(["sample",now,f,state["pos"],bool(state['cursor'] or g.keyboard()),bool(state['text'])]),file=progress,flush=True)
                    sampled=now
                values=dict(state.get('hp_bar_percent',{}))
                for item in g.visible:
                    if item["name"]=="T_HPNum_00" and item.get("text") and item['alpha']:
                        values["hp"]=item["text"]
                if values and any(previous.get(k)!=v for k,v in values.items()):
                    print(json.dumps([f,values]),file=health,flush=True)
                previous=values
                p=pages.feed(state)
                if p:
                    print(json.dumps(p),file=log,flush=True)
                key=words(state),state['cursor'] and state['cursor'][0]
                if key!=last and words(state) and state['frame']-pages.since>=3:
                    last=key
                    print(json.dumps([state['frame'],[[v['name'],v['of'],v['x'],v['y'],v['w'],v['h'],v.get('text','')] for v in g.visible if v['alpha'] and (v.get('text') or v['kind']=='parts' or any(k in v['name'].lower() for k in ['gauge','hp','cursor','life','bar']))]]),file=detail,flush=True)
                if g.s.frame()==f:g.s.frames(1,tmax=.1)
            except (ValueError,OverflowError,IndexError,struct.error,OSError,RuntimeError) as exc:
                read_failed(exc)
if __name__=='__main__': main()
