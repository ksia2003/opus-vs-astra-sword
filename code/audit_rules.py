"""Puts the rules (rules.py) to every A a recorded run pressed, on the screen that stood there at that moment, and prints what they would have
refused, let pass or been unsure of. The party in memory was not recorded: it is built here from the lists the game showed, so names,
levels and HP are the recorded ones and only the constants are made up.
usage: audit_rules.py RUN [RUN ...]   one journey, in this order"""
import json,re,struct,sys,tempfile,zlib
from pathlib import Path
import host,menus,nuzlocke,rules
HERE=Path(__file__).resolve().parent

def pack(name,number,level,hp,top,met=0,born=None):
    """A Pokemon as the game keeps it, for a made-up memory. born: what its constants are made from."""
    born=(born or name).encode()
    body=bytearray(0x140)
    put=lambda at,kind,v:struct.pack_into(kind,body,at-8,v)
    put(8,'<H',number)
    put(0x1C,'<I',zlib.crc32(born))
    body[0x50:0x6A]=name.encode('utf-16le')[:24].ljust(26,b'\0')
    put(0x8A,'<H',hp)
    put(0x122,'<H',met)
    constant=zlib.crc32(b'x'+born)|1
    total=sum(struct.unpack('<160H',body))&0xffff
    order=rules.ORDER[(constant>>13&31)%24]
    mixed=b''.join(bytes(body)[80*'ABCD'.index(c):80*'ABCD'.index(c)+80] for c in order)
    tail=struct.pack('<BBHHHHHH',level,0,top,0,0,0,0,0).ljust(16,b'\0')
    return struct.pack('<IHH',constant,0,total)+rules.crypt(mixed,constant)+rules.crypt(tail,constant)

class Memory:
    def __init__(self):self.party,self.boxes=b'',b''
    def rd(self,at,n):
        base,data=(rules.HEAP+rules.PARTY,self.party) if at>=rules.HEAP+rules.PARTY else (rules.HEAP+rules.BOXES,self.boxes)
        return data[at-base:at-base+n].ljust(n,b'\0')

def lines(run,name):
    with (HERE/'runs'/run/(name+'.jsonl')).open() as f:yield from f

def screens(run):
    """[frame, state] at every change, as describe() reads it."""
    for line in lines(run,'panes'):
        frame,rows=json.loads(line)
        panes=[dict(name=n,of=of,x=x,y=y,w=w,h=h,text=t,kind='text' if t else 'parts',alpha=255) for n,of,x,y,w,h,t in rows]
        state=host.describe(panes,None,[0,0,0],frame)
        bars=[p for p in panes if p['name']=='L_gauge_HP' and p['w']]
        if bars and not state.get('hp_bar_percent'):
            # The filled part was not recorded, only that the bar is there.
            state['hp_bar_percent']={('own' if p['y']>540 else 'opponent')+('' if i==0 else f'@{i}'):50.0 for side in (True,False) for i,p in enumerate(b for b in bars if (b['y']>540)==side)}
        yield state

class Audit:
    def __init__(self,on=True):
        self.folder=tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.root=Path(self.folder.name)
        self.memory=Memory()
        self.keeper=rules.Keeper(self.memory,self.root)
        self.names,self.levels,self.on={},{},on
        self.rows=[]
        self.presses=0
        self.caught=set()
    def fill(self,rows,own):
        """The party in memory is that of the last list shown. In a battle the game writes it down only at the end; the difference is not made here."""
        dex=nuzlocke.wild()['species']
        self.memory.party=b''.join(pack(p['name'],dex.index(own[p['name']]) if own.get(p['name']) in dex else 1,p['level'],p['hp'],p['max_hp'],born=own.get(p['name'])) for p in rows)
    def catch(self,species):
        """Into a Box, so that it is found among ours. One of each species was caught in the recordings."""
        dex=nuzlocke.wild()['species']
        self.memory.boxes+=pack(species,dex.index(species),5,20,20,born=species)
    def run(self,run):
        calls=list(map(json.loads,lines(run,'calls')))
        press=[]
        for r in calls:
            if r['kind']!='result':continue
            result=r.get('result',{})
            buttons=[b[1] if b[0]=='press' else b[0] for b in result.get('buttons',[]) if b[0] in ('press','stick','spin','pad')]
            for b,i in zip(buttons,result.get('inputs',[])):
                if b=='A':press.append((i[2],r['n']))
        # Zeros in a battle, as in the game.
        where=[(r[2],r[3]) for r in map(json.loads,lines(run,'progress')) if r[0]=='sample' and r[2]]
        press.sort()
        pages=sorted(map(json.loads,lines(run,'pages')),key=lambda p:p[1])
        log=(self.root/'pages.jsonl').open('w')
        k=self.keeper
        k.start(dict(run='audit',on=self.on,turn=0,place=None))
        k.book.armed=True  # these hours were recorded well after the first ball
        i=j=w=0
        state=None
        def feed(s):
            nonlocal j
            while j<len(pages) and pages[j][1]<=s['frame']:
                log.write(json.dumps(pages[j])+'\n')
                held=re.search(r'Gotcha! (.+) was caught!',' '.join(pages[j][2]))
                if held and held[1] not in self.caught:
                    self.caught.add(held[1])
                    self.catch(held[1])
                j+=1
            log.flush()
            rows=menus.team(s)
            if len(rows)>=len(self.names) and rows:
                self.names={p['name']:p for p in rows}
                self.fill(rows,k.book.own)
            k.look(s)
        def at(frame):
            nonlocal w
            while w+1<len(where) and where[w+1][0]<=frame:w+=1
            return where[w][1] if where else [0,0,0]
        def ask(until):
            nonlocal i
            while i<len(press) and press[i][0]<until and state:
                frame,n=press[i]
                i+=1
                self.presses+=1
                k.turn=n
                k.events=[]
                s=dict(state,frame=max(frame,state['frame']),pos=at(frame))
                feed(s)
                why=k.refuse(s)
                for e in k.events:self.rows.append((run,n,frame,e['what'],(s.get('cursor') or [None])[0],e['why']))
                k.events=[]
        for s in screens(run):
            ask(s['frame'])
            state=s
            feed(dict(s,pos=at(s['frame'])))
            for e in k.events:self.rows.append((run,k.turn,s['frame'],e['what'],'',e['why']))
            k.events=[]
        ask(float('inf'))
        k.report()
        log.close()
        return self

if __name__=='__main__':
    a=Audit()
    for run in sys.argv[1:]:a.run(run)
    print(a.presses,'presses of A')
    for r in a.rows:print(*r,sep=' | ')
    print(json.dumps({k:v for k,v in a.keeper.book.data().items() if k in ('fallen','places')},ensure_ascii=False,indent=1))
