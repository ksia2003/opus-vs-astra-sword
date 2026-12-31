"""Fixed device boundary. No candidate source is loaded by this process."""
import json,struct,time,base64,io,math,sys,re
from pathlib import Path
import safety,capture,evidence
ROOT=Path(__file__).resolve().parent
KBD,TEXT,LIMIT=0x2a77d78,0x2a77860,0x2f5c4c
SPIN=8  # game frames for one turn of the stick
BUTTONS='A B X Y LSTICK RSTICK L R ZL ZR PLUS MINUS LEFT UP RIGHT DOWN'.split()
CONFIRM={'A','ZL'}  # both press what the cursor is on: the run's rules are asked for either
STALL=20  # s without a single new frame before the game counts as standing still (the longest hitch on record: 16 s)
PAD=300   # frames one pad() may last
SETTLE=12 # frames between two confirm presses, so that what the first one opens is on screen before the next

class Forbidden(ValueError):
    """The run's rules do not allow this. No button was pressed."""

def overdue(wall,seconds,frames):
    """Whether a time limit has run out. On a busy PC the game draws fewer frames a second, so the wall clock counts only
    once the game has had the frames of that time (30 a second), or when it drew none at all."""
    return wall>=seconds and (frames<=0 or frames>=seconds*30)

def pad_steps(steps):
    """[[frames,[lx,ly],buttons,[rx,ry]],...] as (frames,names,(lx,ly,rx,ry)). Raises before anything is pressed."""
    if not isinstance(steps,(list,tuple)) or not 1<=len(steps)<=100:raise ValueError('pad takes a list of 1 to 100 steps')
    plan=[]
    total=0
    down,edge=set(),None
    for step in steps:
        if not isinstance(step,(list,tuple)) or not 2<=len(step)<=4:raise ValueError('a step is [frames,[x,y],buttons,[rx,ry]]')
        n,left,held,right=[*step,*(None,[0,0])[len(step)-2:]]
        if type(n)!=int or n<1:raise ValueError('frames')
        for stick in (left,right if right is not None else [0,0]):
            if (not isinstance(stick,(list,tuple)) or len(stick)!=2
                    or not all(type(v) in (int,float) and math.isfinite(v) and abs(v)<=1 for v in stick)):
                raise ValueError('stick direction')
        names=held.split('+') if isinstance(held,str) and held else list(held or ())
        if not all(isinstance(b,str) and b.upper() in BUTTONS for b in names):raise ValueError('button')
        names=[b.upper() for b in names]
        pressed=set(names)&CONFIRM
        if pressed-down:
            if edge is not None and total-edge<SETTLE:raise ValueError(f'A and ZL presses need {SETTLE} frames between them')
            edge=total
        down=pressed
        total+=n
        plan.append((n,names,(*left,*(right or (0,0)))))
    if total>PAD:raise ValueError(f'pad is at most {PAD} frames')
    return plan

class Device:
    def __init__(self,s):
        self.s=s
        self.progress=safety.Progress()
        self.inputs=[]
        self.buttons=[]
        self.save_path=None
        self.photo_frame=None

    def watch_save(self,path):
        self.save_path=path
        self.save_frame=None
        self.stamp=0
        self.sample_save(self.s.frame())
        self.before=self.stamp

    def sample_save(self,frame):
        if self.save_path is None:return
        try:stamp=self.save_path.stat().st_mtime_ns
        except FileNotFoundError:return
        if stamp!=self.stamp:
            self.save_frame=frame
            self.stamp=stamp

    def sample(self):
        frame=self.s.frame()
        self.sample_save(frame)
        result=dict(before=self.before,after=self.stamp,photo=self.photo_frame if self.photo_frame is not None else frame)
        if self.save_frame is not None:result['save_frame']=self.save_frame
        for key in ('before','after'):
            if result[key]:result[key+'_age']=max(0,time.time()-result[key]/1e9)
        return result

    def keyboard(self):
        if self.s.rd(self.s.base+KBD,1)==bytes([1]):
            return int.from_bytes(self.s.rd(self.s.base+LIMIT,4),"little")
        return 0

    def sense(self):
        panes=self.s.panes()
        pos=struct.unpack("<3f",self.s.rd(0x7240000000+0x880ad550,12))
        return panes,self.s.chosen(panes) if panes else None,[x if math.isfinite(x) else 0 for x in pos],self.s.frame()

    def raw(self):
        from host import describe
        return describe(*self.sense())

    def frames(self,n):
        f=self.s.frame()
        # Allow a loading transition without ever resending the button.
        last=f
        while last-f<n:
            cutoff=getattr(self.progress,'cutoff',8)
            wall=time.monotonic()-self.progress.at
            if overdue(wall,cutoff,last-getattr(self.progress,'frame',f)):
                raise safety.Stale("Device inactivity cutoff. No new text, menu, position or HP.")
            self.s.frames(min(30,n-(last-f)),tmax=1.5)
            now=self.s.frame()
            if now==last:
                if self.keyboard(): return
                self.s.frames(1,tmax=5)
                if self.s.frame()==last and not self.keyboard():self.s.frames(1,tmax=STALL-5)
                now=self.s.frame()
                if now==last and not self.keyboard(): raise safety.Stale("frame counter stalled")
                if self.keyboard(): return
            self.sample_save(now)
            last=now
            if last-f<n: self.progress.check(self.raw())

    def type_text(self,value):
        limit=self.keyboard()
        if not isinstance(value,str) or not value.isascii() or not value.isprintable() or not 1<=len(value)<=min(limit,23):
            raise ValueError("Check keyboard and length")
        if not self.s.wr(self.s.base+TEXT,value.encode()+bytes(1)): raise RuntimeError("typing failed")
        if self.s.rd(self.s.base+TEXT,len(value)+1)!=value.encode()+bytes(1): raise RuntimeError("name not written")
        if self.save_path is not None:start=self.s.frame()
        if not self.s.wr(self.s.base+KBD,bytes([2])): raise RuntimeError("confirm failed")
        self.buttons.append(["type_name",value])
        if self.save_path is not None:self.inputs.append(["type_name",0,start,self.s.frame()])

    def send(self,name,args,hold):
        from sw import AT,BTN
        if self.keyboard():raise ValueError("keyboard active")
        if name=="spin":return self.spin(*args,hold)
        if name=="pad":return self.pad(*args)
        if name=="stick":
            x,y,n=args
            if not all(type(a) in (int,float) and math.isfinite(a) for a in args):raise ValueError("stick")
            data=struct.pack("<ii",*(round(max(-1,min(1,v))*32767) for v in (x,y)))
            key="stick"
        elif name=="press" and len(args)==1:
            data=struct.pack("<Q",BTN[args[0].upper()])
            key="buttons"
        else:raise ValueError("invalid control")
        if type(hold)!=int or not 1<=hold<=(180 if name=="stick" else 30):raise ValueError("hold")
        addr=self.s.base+AT[key]
        try:
            start=self.s.frame()
            if getattr(self,'probe',None):self.probe.pushed(start)
            if not self.s.wr(addr,data): raise RuntimeError("input failed")
            if name=='stick':self.buttons.append([name,*struct.unpack('<ii',data),hold])
            else:self.buttons.append([name,args[0].upper(),hold])
            if name=='stick' and getattr(self,'probe',None) and self.probe.cfg.get('trial'):
                while self.s.frame()-start<hold:
                    self.probe.observe(self.raw())
                    if self.s.frame()-start<hold:self.frames(1)
            else:self.frames(hold)
        finally:
            if not self.s.wr(addr,bytes(8)): raise RuntimeError("release failed")
        self.inputs.append([key,hold,start,self.s.frame()])
        if getattr(self,'probe',None):self.probe.released(self.inputs[-1][-1])

    def spin(self,sense,hold):
        """Turn the stick round without letting go: separate holds leave neutral frames, and a cup or wheel ignores those."""
        if type(sense)!=int or sense not in (1,-1):raise ValueError("spin")
        if type(hold)!=int or not 1<=hold<=180:raise ValueError("hold")
        start=self.s.frame()
        def step():
            now=self.s.frame()-start
            if now>=hold:return 'done'
            view=self.raw()
            if getattr(self,'probe',None):self.probe.observe(view)
            # A Trainer or a message ends it. The next button must not meet a turning stick.
            if view['text'] or view.get('cursor') or self.keyboard():return 'screen changed'
            turn=sense*math.tau*now/SPIN
            return math.sin(turn),math.cos(turn)
        was=getattr(self,'continuous',False)
        inputs,buttons=len(self.inputs),len(self.buttons)
        self.continuous=True
        try:self.steer(step)
        finally:
            self.continuous=was
            # One input, not one for every frame.
            if self.inputs[inputs:]:
                end=self.inputs[-1][-1]
                self.inputs[inputs:]=[['stick',end-start,start,end]]
                self.buttons[buttons:]=[['spin',sense,end-start]]
        if len(self.inputs)==inputs:self.inputs.append(['stick',0,start,start])

    def pad(self,steps):
        """Several steps of sticks and buttons with no release in between. Field only: it stops and lets go of everything at a message or a menu."""
        from sw import AT,BTN
        plan=pad_steps(steps)
        addr,keys=self.s.base+AT['stick'],self.s.base+AT['buttons']
        def field():
            view=self.raw()
            if getattr(self,'probe',None):self.probe.observe(view)
            # The inactivity cutoff is for a screen nobody is driving. A held stick is driven, and PAD bounds it.
            self.progress.at=time.monotonic()
            return not (view['text'] or view.get('cursor') or self.keyboard())
        start=self.s.frame()
        pushed=False
        done=[]
        try:
            for n,names,sticks in plan:
                if not field():break
                begin=self.s.frame()
                if not pushed and getattr(self,'probe',None):self.probe.pushed(begin)
                pushed=True
                if not self.s.wr(addr,struct.pack('<4i',*(round(v*32767) for v in sticks))):raise RuntimeError('input failed')
                self.tap(sum(BTN[b] for b in set(names)))
                done.append([n,[*sticks[:2]],'+'.join(names),[*sticks[2:]]])
                while self.s.frame()-begin<n:
                    self.frames(1)
                    if not field():break
                else:continue
                break
        finally:
            end=start
            if pushed:
                released=self.s.wr(addr,bytes(16))
                self.tap(0)
                if not released:raise RuntimeError('release failed')
                end=self.s.frame()
                if getattr(self,'probe',None):self.probe.released(end)
            self.inputs.append(['stick',end-start,start,end])
            self.buttons.append(['pad',done,end-start])

    def steer(self,step):
        """Sample the field during a hold. Always release on a scene change or exception."""
        from sw import AT
        addr=self.s.base+AT['stick']
        active=None
        def record(end):
            if active is not None:
                self.inputs.append(['stick',end-begin,begin,end])
                self.buttons.append(['stick',*active,end-begin])
        try:
            while True:
                v=step()
                if isinstance(v,str):return v
                if v is not None:
                    if not all(math.isfinite(x) and abs(x)<=1 for x in v):raise ValueError('stick direction')
                    raw=tuple(round(x*32767) for x in v)
                    if raw!=active:
                        now=self.s.frame()
                        if active is None and getattr(self,'probe',None):self.probe.pushed(now)
                        if not self.s.wr(addr,struct.pack('<ii',*raw)):raise RuntimeError('input failed')
                        record(now)
                        active,begin=raw,now
                self.frames(1 if getattr(self,'continuous',False) else 2)
        finally:
            if active is not None:
                if not self.s.wr(addr,bytes(8)):raise RuntimeError('release failed')
                record(self.s.frame())
                if getattr(self,'probe',None):self.probe.released(self.inputs[-1][-1])

    def tap(self,mask):
        from sw import AT
        if not self.s.wr(self.s.base+AT['buttons'],struct.pack('<Q',mask)):raise RuntimeError('input failed')

    def photo(self,latest=False):
        from PIL import Image
        if self.keyboard():return None
        f=getattr(self,'needed',None)
        if f is None:f=self.s.frame()
        for _ in range(15):
            try:record=capture.read()
            except OSError:record=None
            if record and (latest or record[0]>=f):
                self.photo_frame=record[0]
                (ROOT/'last.rgb').write_bytes(record[1])
                buf=io.BytesIO()
                Image.frombytes("RGB",(480,270),record[1]).save(buf,"JPEG",quality=92)
                return base64.b64encode(buf.getvalue()).decode()
            if latest: break
            self.frames(1 if self.photo_frame is None and hasattr(self,'needed') else 2)
        return None

def recent(path,since,column):
    chunks=[]
    with path.open('rb') as stream:
        end=stream.seek(0,2)
        while end:
            size=min(end,65536)
            end-=size
            stream.seek(end)
            block=stream.read(size)
            chunks.append(block)
            if end:
                try:
                    if json.loads(block.splitlines()[1])[column]<=since:break
                except (ValueError,IndexError,UnicodeError):pass
    return b''.join(reversed(chunks)).decode('utf8','replace').splitlines()[int(bool(end)):]

def event_ages(frames,root=ROOT):
    from bisect import bisect_left
    if not frames:return {}
    samples=[]
    try:
        with (root/'progress.jsonl').open('rb') as stream:
            stream.seek(max(0,stream.seek(0,2)-262144))
            for line in stream:
                try:row=json.loads(line)
                except ValueError:continue
                if row[0]=='sample' and (not samples or row[2]>samples[-1][0]):
                    samples.append((row[2],row[1]))
    except OSError:return {}
    if not samples:return {}
    ages={}
    now=time.time()
    for frame in frames:
        i=bisect_left(samples,(frame,))
        if 0<i<len(samples):
            a,t=samples[i-1]
            b,u=samples[i]
            when=t+(u-t)*(frame-a)/(b-a)
        else:when=samples[min(i,len(samples)-1)][1]
        ages[str(frame)]=max(0,now-when)
    return ages

def events(since,root=ROOT):
    health=[]
    hp=root/'health.jsonl'
    if hp.exists():
        number=None  # the last HP number read whole
        for line in recent(hp,since,0):
            try: f,values=json.loads(line)
            except ValueError: continue
            if f<=since: continue
            # The number is caught half drawn ("/") on every other look: that is no reading, and no change.
            if 'hp' in values:
                if re.fullmatch(r'\d+/\d+',str(values['hp'])):number=values['hp']
                elif number is None:values.pop('hp')
                else:values['hp']=number
            if values and (not health or health[-1][1]!=values): health.append([f,values])
    pages=[]
    span=None
    if root.name in ('lane-a','lane-b') and '--target' in sys.argv:
        try:
            record=json.loads((root/'checkpoint.json').read_text())
            if record['tag']==sys.argv[sys.argv.index('--target')+1]:span=record
        except (OSError,ValueError,KeyError):pass
    source=root/'pages.jsonl'
    if source.exists():
        for line in recent(source,since,1):
            try: start,end,lines=json.loads(line)
            except ValueError: continue
            if end<=since: continue
            if span and span['first']<=start<=span['last'] and (
                    'Last saved' in lines or {'BAG','SAVE','TOWN MAP'}<=set(lines)):continue
            if pages and sorted(pages[-1][2])==sorted(lines) and start-pages[-1][1]<60:
                pages[-1][1]=end
            elif pages and start-pages[-1][1]<6 and len(pages[-1][2])<=len(lines) and all(b.startswith(a) for a,b in zip(pages[-1][2],lines)):
                pages[-1]=[start,end,lines]
            else: pages.append([start,end,lines])
    return pages,health

