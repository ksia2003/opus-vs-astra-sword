"""Frame-rate policy. Changes only the port's present_pace.fps variable."""
import struct,re,math,json,time
FPS=0x2f5780
STICK=0x195ddb0
NORMAL=30

class Control:
    """Whether the player can be taken to steer the character. Hulbury Stadium froze for good when both its door and the unsteered walk
    behind its desk ran at 4x, and going back to 30 afterwards did not free it (runs/hour6/STUCK.md), so both have to be slow in time."""
    SETTLE=90   # frames after a place change
    BATTLE=600  # frames after the last battle display: long move scenes show neither bars nor words
    AFTER=150   # frames after a speech page: that walk began about 120 frames after the last one
    def __init__(self):
        self.held=self.adrift=False
        self.pushing=self.armed=False
        self.at=None
        self.until=self.moved=self.released=self.drift=0
    def lose(self,f,hold):
        self.held=self.adrift=self.armed=False
        self.until=max(self.until,f+hold)
        self.moved=f
        self.drift=0
    def feed(self,f,pos,stick,covered,speech,battle,menu=False):
        old,self.at=self.at,(f,pos)
        gap=max(1,f-old[0]) if old else 1
        step=math.dist(pos,old[1]) if old and any(old[1]) and any(pos) else 0
        if not any(pos) or step>max(300,60*gap):return self.lose(f,self.SETTLE)
        if battle:return self.lose(f,self.BATTLE)
        if speech:return self.lose(f,self.AFTER)
        if covered:
            self.drift=0
            if menu and f>=self.until:self.held,self.adrift=True,False
            return
        if stick and not self.pushing:self.armed=f-self.moved>=4
        if self.pushing and not stick:self.released=f
        self.pushing=stick
        if step>1:
            self.moved=f
            if stick and self.armed:
                self.held,self.adrift=True,False
            elif not stick and f-self.released>=12:
                self.drift+=1
                if self.drift>=3:self.held,self.adrift=False,True
        else:self.drift=0
        if f>=self.until and not self.adrift:self.held=True

class Scene:
    def __init__(self,multiple=1,duo=False):
        self.duo=duo
        if multiple not in (1,3,4):raise ValueError('speed must be 1, 3 or 4')
        self.fast=NORMAL*multiple
        self.mode='unknown'
        self.control=Control()
        self.wild=set()
        self.menu=(-99,set())  # last frame the whole X menu was read, and its words
    def sample(self,s):
        f=s['frame']
        rows=[r[0] for r in s['text']]
        text=' '.join(rows)
        encounter=re.search(r'You encountered a wild (.+?)!',text)
        bars=s.get('hp_bar_percent')
        big=('You are challenged by' in text or 'Dynamax' in text or 'Gigantamax' in text or
             'Max Raid Battle' in text or '???' in rows or (bars and len(bars)>2))
        if {'BAG','SAVE','Quit'}<=set(rows):self.menu=f,set(rows)
        # The X menu's reminder of the next goal lies where speech does. Read as speech it dropped every unreadable frame
        # of the menu, and 150 frames after it, to 30 (hour7 frames 91122-106302). Opening the menu needs control anyway.
        own=bool(rows) and f-self.menu[0]<=30 and set(rows)<=self.menu[1]
        speech=not own and (bool(s.get('next_page')) or any(900<=x<=1020 and y>=880 for _,x,y in s['text']))
        covered=bool(rows or bars or s.get('cursor') or s.get('keyboard'))
        self.control.feed(f,s['pos'],bool(s.get('stick')),covered,speech,bool(bars or big or encounter or 'Fight' in rows),bool(rows and s.get('cursor')))
        if big:self.mode='major'
        elif encounter and self.mode!='major':
            name=encounter[1]
            if self.mode not in ('wild','first wild'):
                self.mode='wild' if name in self.wild else 'first wild'
                self.wild.add(name)
        elif (bars or 'Fight' in rows) and self.mode not in ('wild','first wild'):
            self.mode='major'
        if not covered:
            if self.control.held:self.mode='field'
            elif self.mode=='field':self.mode='scene'
        if self.mode in ('major','first wild') or s.get('keyboard'):return NORMAL
        if self.mode=='wild' or speech:return self.fast
        if self.duo and not covered and not s.get('stick') and self.control.moved!=f:return NORMAL
        if self.control.held:return self.fast
        return NORMAL

class Controller:
    def __init__(self,sword,multiple,budget=None):
        self.budget=budget
        self.s=sword
        self.scene=Scene(multiple,budget is not None)
        self.enabled=multiple!=1
        self.rate=NORMAL
        self.addr=sword.base+FPS
    def resume(self):
        # An observer may die while the port is still paced at the last allocation.
        raw=self.s.rd(self.addr,4)
        if not raw or len(raw)!=4:raise RuntimeError('short pace read')
        rate=struct.unpack('<i',raw)[0]
        if not NORMAL<=rate<=self.scene.fast:raise RuntimeError('unexpected resumed pace')
        self.rate=rate
    def apply(self,rate):
        if not self.enabled or rate==self.rate:return
        old=self.s.rd(self.addr,4)
        if old!=struct.pack('<i',self.rate): raise RuntimeError('unexpected present_pace.fps')
        value=struct.pack('<i',rate)
        if not self.s.wr(self.addr,value) or self.s.rd(self.addr,4)!=value:raise RuntimeError('speed write failed')
        self.rate=rate
    def tick(self,state):
        before=self.rate
        want=self.scene.sample(dict(state,stick=any(self.s.rd(self.s.base+STICK,8))))
        if self.budget:self.budget.tick(self,want)
        else:self.apply(want)
        if self.rate!=before:return ['speed',state['frame'],self.scene.mode,self.rate]

def share(total,want,peer):
    """Reserve normal speed for each lane. Give a walking lane all unused headroom."""
    if total<60:raise ValueError('two games require at least 60 fps')
    return max(30,min(want,120,total-30 if peer<=30 else total//2))

class Budget:
    """Each observer advertises demand and reserved frames, never writes the other's game.
    Reserve before raising speed, release only after the lower speed took effect."""
    def __init__(self,root,key,total,tag=None):
        self.tag=tag or self.identity(root)
        self.gate=root.parent/'duo-rate.lock'
        self.total=total
        self.path=root/'rate.txt'
        self.peer=root.parent/('lane-b' if key=='a' else 'lane-a')/'rate.txt'
        self.last=None
        self.sent=0

    def tick(self,control,want):
        import time
        now=time.monotonic()
        if want==self.last and now-self.sent<.08:return
        self.sent=now
        self.last=want
        import os
        with self.gate.open('a+b') as gate:
            if os.name=='nt':
                import msvcrt
                gate.seek(0)
                try:msvcrt.locking(gate.fileno(),msvcrt.LK_NBLCK,1)
                except OSError:
                    self.last=None
                    if want==30:control.apply(30)
                    return
            else:
                import fcntl
                fcntl.flock(gate,fcntl.LOCK_EX)
            self.allocate(control,want)

    @staticmethod
    def identity(root):
        path=root/'game.json'
        if not path.exists():return root.name
        r=json.loads(path.read_text(encoding='utf-8-sig'))
        return f"{r['lane']}-{r['pid']}-{r['born']}"

    def allocate(self,control,want):
        # Keep the 30 fps startup floor available even before a new observer
        # is ready. A dead or replaced observer cannot reserve any extra frames.
        try:
            tag,demand,used=self.peer.read_text().split()
            if tag==self.identity(self.peer.parent) and 0<=time.time()-self.peer.stat().st_mtime<3:
                demand,used=int(demand),int(used)
            else:demand=used=30
        except FileNotFoundError:
            demand=used=30
        except (OSError,ValueError,KeyError):
            demand=used=30
        rate=max(30,min(share(self.total,want,demand),self.total-used))
        if rate<control.rate:control.apply(rate)
        tmp=self.path.with_suffix('.tmp')
        try:
            tmp.write_text(f'{self.tag} {want} {rate}')
            tmp.replace(self.path)
        except OSError:
            self.last=None
            return
        control.apply(rate)
