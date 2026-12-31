"""The server's word on which of the two games is heard (both sit on one cable). It demands a side only for a big battle or when
the other game is not playing; otherwise the games take turns by themselves (audio/cable.c). Server side only: it reads the
players' own records and writes nothing a player can see. runs/sound.off keeps lane a, as before there were two."""
import re
from pathlib import Path
from care import load
from workshop import put,log

DOWN=3          # s a game must be reported gone before the sound is sent to the other
BIG_MOST=1800   # s after which a battle whose end was never seen no longer holds the sound
OFF=Path(__file__).resolve().parent/'runs/sound.off'

# The game's own words (build/game-text-en.txt.gz): trainer class and name in "You are challenged by ...!"
NAMED=r'\b(?:Hop|Bede|Marnie|Leon|Rose|Oleana|Raihan|Sordward|Shielbert)\b'
BIG=re.compile(r'Gym Leader |Champion |'+NAMED)
CHALLENGE=re.compile(r'challenged by (.+?)!')
SENT=re.compile(r'((?:Gym Leader|Champion|Pokémon Trainer|Chairman|Macro Cosmos’s) \w+) (?:sent out|is about to send|withdrew)')
END=re.compile(r'You defeated |You lost to |battled to a draw|no more Pokémon that can fight|You got \S+ for winning|was caught!|Got away safely')
# daily.py says these of a game that is there, when its watcher or its sample is late: they tell nothing about the sound.
LATE=('no fresh watcher','stale helper sample')
BOSSES={'Eternatus','Zacian','Zamazenta'}   # story fights without a challenge: the name over the opponent's bar

class Lane:
    """What one side's records say: a big battle going on, and since when."""
    def __init__(self):
        self.big=None
        self.battle=False
    def over(self):
        self.big=None
        self.battle=False
    def text(self,line,t):
        """True if the line starts or ends a battle."""
        found=CHALLENGE.search(line)
        if found:
            self.battle=True
            if BIG.search(found[1]):self.big=self.big or t
        elif END.search(line):self.over()
        else:return False
        return True
    def row(self,r):
        if r.get('kind') not in ('play','result'):return
        t=r['t']
        state=r.get('state') or {}
        seen=False
        for page in r.get('pages') or []:           # in the order they were read
            seen=self.text(' '.join(page[2]),t) or seen
        if not seen:
            states=[]
            for command in (r.get('result') or {}).get('commands') or []:
                v=command[2]
                if isinstance(v,dict):
                    v=v['returned'] if isinstance(v.get('returned'),dict) else v
                    states.append(v['state'] if isinstance(v.get('state'),dict) else v)
            for s in [*states,state]:
                self.text(' '.join(x[0] for x in s.get('text') or []),t)
        texts=state.get('text') or []
        if state.get('hp_bar_percent'):
            self.battle=True
            if any(name in BOSSES and x==1580 and y<110 for name,x,y in texts):self.big=self.big or t
            joined=SENT.search(' '.join(x[0] for x in texts))
        else:
            joined=SENT.search(' '.join(x[0] for x in texts)) if state.get('place') is None else None
        if joined and BIG.search(joined[1]):
            self.battle=True
            self.big=self.big or t
        # A place is only named where one can walk: no battle, no menu.
        if isinstance(state.get('place'),str) and not state.get('hp_bar_percent') and not (self.big and t<self.big):self.over()

def choose(now,heard,up,lanes,known='ab'):
    """('a' or 'b' demanded, or '-' free: the games take turns by themselves; why). up: the sides whose game is there, known:
    those which have been there at all."""
    if not up:return heard,None
    big={k:lanes[k].big for k in up if lanes[k].big and now-lanes[k].big<BIG_MOST}
    if heard in big:return heard,'big battle'                # nothing interrupts it
    if big:return min(big,key=big.get),'big battle'          # the one that started first
    if len(up)==1 and len(known)==2:return min(up),'other side gone'
    return '-','free'

class Mixer:
    def __init__(self,folder,off=OFF):
        self.folder,self.off=folder,off
        self.heard=load(folder/'sound.json').get('heard')
        if self.heard not in ('a','b','-'):self.heard='-'
        self.gone={}
        self.seen=set()
        self.generation={}
        self.challenge={}
    def step(self,now,lanes,controls):
        """lanes: {k: Lane}; controls: {k: that side's control.json}. Nothing known about a side counts as there."""
        up=set()
        for k in 'ab':
            c=controls.get(k) or {}
            tag=c.get('generation')
            if tag:
                if self.generation.get(k,tag)!=tag:lanes[k].big,lanes[k].battle=None,False
                self.generation[k]=tag
            if c:   # the live note of a challenge (observe.py); what was there before this program looked is old
                note=c.get('challenge')
                if k not in self.challenge:self.challenge[k]=note
                elif note and note!=self.challenge[k]:
                    self.challenge[k]=note
                    if BIG.search(note):lanes[k].big,lanes[k].battle=lanes[k].big or now,True
            if c.get('reason') not in LATE:
                if c.get('ready') is False:self.gone.setdefault(k,now)
                else:self.gone.pop(k,None)
            if now-self.gone.get(k,now)>=DOWN:
                lanes[k].big,lanes[k].battle=None,False
                continue
            up.add(k)
            if c.get('ready'):self.seen.add(k)
        remaining=[k for k,s in load(self.folder/'race.json').get('lanes',{}).items() if not s.get('final')]
        if len(remaining)==1:side,why=remaining[0],'other side finished'
        elif self.off.exists():side,why='a','switched off'
        else:side,why=choose(now,self.heard,up,lanes,self.seen)
        if side!=self.heard:
            self.heard=side
            put(self.folder/'sound.json',dict(heard=side))
            log(self.folder/'sound.jsonl',dict(at=now,heard=side,why=why,big={k:lanes[k].big for k in 'ab'}))
        return self.heard
