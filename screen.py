"""Reduce real player records to the existing overlay. Never include player code."""
import os,select,ast,base64,json,math,re,signal,subprocess,sys,time
from pathlib import Path
import menus
from daily import load,allowed
from workshop import put
import nuzlocke

def image(path):
    return 'data:image/jpeg;base64,'+base64.b64encode(path.read_bytes()).decode() if path.is_file() else None

def engineering(folder):
    root=folder/'engineering'
    for item in load(root/'desk.json').get('items',{}).values():
        if item['status']=='working':
            stage=load(root/item['job']/'stage.json')
            if not isinstance(stage,str):stage='working'  # shared engineer has no lane-local stage
            return 'Engineer #'+str(item['id'])+' · '+{'repair':'Testing','review':'Review','reproduce':'Checking'}.get(stage,'Working')
    return ''

QUIET={'screen','wait','engineer','moves','notice','battle_wait','party','print'}  # looking and waiting are not things done
WALKS={'go','walk','walk_path','follow','approach','stick'}
ENDS={'blocked':'the way is blocked','no path':'no way there','partway':'part of the way','target lost':'lost sight of it','wild alert':'a wild Pokémon noticed'}

def listed(v):return [str(x) for x in (v if isinstance(v,(list,tuple)) else [v]) if isinstance(x,(str,int))]

def words(k,a):
    """What a command is in plain words: icon, title, detail. None for looking and waiting, and for anything not known here."""
    a=list(a)
    if k in QUIET:return None
    if k=='spin' and a:return 'nav','Spin '+str(a[0]),''
    if k=='pad':return 'nav','Buttons in one go',''
    if k in WALKS:
        way=str(a[0]) if k=='walk' and a else ''
        if k=='stick' and len(a)>1 and all(isinstance(v,(int,float)) for v in a[:2]) and any(a[:2]):
            way=('east','northeast','north','northwest','west','southwest','south','southeast')[round(math.atan2(a[1],a[0])/math.pi*4)%8]
        return 'nav',('Walk '+way).strip(),''
    if k=='press' and a:return 'menu','Press '+' '.join(listed(a[0])),''
    if k=='move' and a:return 'battle',str(a[0]),''
    if k=='pick' and a:return 'menu',str(a[0])[:54],''
    if k=='use_item' and a:return 'item',str(a[0]),', '.join(listed(a[1])) if len(a)>1 else ''
    if k=='swap' and len(a)>1:return 'switch','Change the order',f'{a[0]} ↔ {a[1]}'
    if k=='advance':return 'talk','Read on',''
    return None

def asked(code):
    """The first thing a turn is going to do, from the words of its known commands. The code itself is never shown."""
    try:tree=ast.parse(code)
    except (SyntaxError,ValueError):return None
    calls=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name)]
    for n in sorted(calls,key=lambda n:(n.lineno,n.col_offset)):
        a=[]
        for v in n.args:
            try:a.append(ast.literal_eval(v))
            except ValueError:break
        w=words(n.func.id,a)
        if w:return w

LISTED={'Can Battle','In Battle','Can’t Battle'}   # words of the party list while a battle goes on
HEALED=re.compile('should be all better now!|heal your team up for you!').search
def plates(lines):
    """The names on the own side's plate: HP, name, level, one after another."""
    return [b for a,b,c in zip(lines,lines[1:],lines[2:]) if c=='Lv.' and re.fullmatch(r'\d+/\d+',a)]

def listing(lines):
    """Name, level and HP of every party member a page spells out: a list row is HP, slash, full HP, level, name."""
    out={}
    for i,(level,name) in enumerate(zip(lines,lines[1:])):
        found=re.fullmatch(r'Lv\. (\d+)',level)
        if not found:continue
        whole=i>2 and lines[i-2]=='/' and lines[i-3].isdigit() and lines[i-1].isdigit()
        gained=re.fullmatch(r'\+\d+',(lines[i+2:i+3] or [''])[0])   # the page after a battle: level, name, points
        if whole or gained:out.setdefault(name,(f'{lines[i-3]}/{lines[i-1]}' if whole else None,found[1]))   # a Box page lists levels and names loosely
    for hp,name,mark,level in zip(lines,lines[1:],lines[2:],lines[3:]):
        if mark=='Lv.' and level.isdigit() and re.fullmatch(r'\d+/\d+',hp):out[name]=(hp,level)
    return out

def field(out,names,whole=False):
    """Who is on the field after a page. In a double battle a plate can be away for a moment, so one of two known names changes nothing."""
    new=tuple(dict.fromkeys(names))
    return new if new and (whole or not set(new)<=set(out)) else out

def switches(out,pages,after):
    """Who left the field for whom: a plate shows another name after the party list was open."""
    seen,opened=[],False
    for lines in [*(p[2] for p in pages),after]:
        new=field(out,plates(lines),'Fight' in lines)
        gone,came=[n for n in out if n not in new],[n for n in new if n not in out]
        if opened and len(new)==len(out) and len(came)==1:
            seen.append((gone[0],came[0]))
            opened=False
        if len(new)>=len(out) or 'Fight' in lines:out=new
        if LISTED&set(lines):opened=True
    return seen

ROOT=Path(__file__).resolve().parent
DEX=json.loads((ROOT/'overlay/dex.json').read_text())   # species to the number of its picture; the Galar form where there is one
LAST=ROOT/'runs/last-page.json'                         # what the page of the latest run knew, for the first minutes of the next

def away(folder,now=None):
    """Nobody plays: the model has not answered for half a minute and is being tried again."""
    p=load(folder/'player.json')
    return p.get('state')=='waiting' and (now or time.time())-p.get('since',0)>30

def slots(names):
    """Private keys for repeated names. Only the original names go on screen."""
    seen={}
    for name in names:
        i=seen.get(name,0)
        seen[name]=i+1
        yield name if not i else f'{name}\0{i}'

class Feed:
    def __init__(self,folder,last=None):
        self.folder=folder
        self.pos=0
        self.s=dict(model='Opus 5.6',effort='high',map=None,recent=[],party=[],clock=0,usd=0)
        self.team={}
        self.foe=self.caught=self.own=self.hit=self.naming=None
        self.story=()        # the one the story makes them catch: named once the ball is asked for, sure once the story goes on
        self.out=()          # who is on the field; nobody outside a battle
        self.seen={}         # HP and level as the running game last showed them: name -> (HP, level, frame)
        self.last_frame=0
        self.stood=((),0)    # who was on the field when a plate was last seen, and the frame
        self.began=()        # who was on the field when this turn began
        self.gone=None       # since when no plate has been seen
        self.left=None       # who was called back in a turn that ended before the next one was out
        self.species={}
        self.box=[]
        self.saved=None      # the order of the save's copy when last heard of
        self.fighting=False
        self.page=folder/'page.json'
        self.last=last
        self.written=None
        old=load(self.page) or (load(last) if last else {})
        self.team,self.species,self.box=old.get('team',{}),old.get('species',{}),old.get('box',[])
        self.saved=old.get('saved')
        # During log replay, wait for the result before applying its field record.
        self.until=0 if (folder/'calls.jsonl').exists() else math.inf
        self.stamp=None if self.until==0 else old.get('stamp')
        if old.get('map'):self.s['map']=old['map']
        self.show()
    def show(self):
        """Party, box and the fallen with their pictures. The game never says a species beside a nickname, so it is kept from the catch on."""
        self.records()
        known,box=nuzlocke.roster(self.folder,self.box,self.team)
        dex=lambda name:DEX.get(known.get(name) or self.species.get(name,name))
        self.s['party']=[dict(p,dex=dex(p['name']),**({'out':True} if p['name'] in self.out else {})) for p in self.team.values()][:6]
        fallen=load(self.folder/'fallen.json').get('names',[])  # only a run with that rule writes it (nuzlocke.py)
        self.s['boxed']=[dict(name=n,dex=dex(n)) for n in box if n not in fallen]
        if self.story[1:] and self.story[0] not in known.values():self.s['boxed'].append(dict(name=self.story[0],dex=DEX.get(self.story[0])))
        self.s['fallen']=[dict(name=n,dex=dex(n)) for n in fallen]
    def records(self):
        """What the game's own records said at the end of the last turn (player.strip): who is in the party, level and HP. They do not
        keep the party's order, so that stays as last listed, until the game is saved in another one."""
        live=load(self.folder/'party.json')
        rows=live.get('party')
        if not rows:return
        stamp=live.get('stamp',0)
        if stamp==self.stamp or stamp>self.until:return
        self.stamp=stamp
        order=list(self.team)
        if self.saved is not None and live['saved']!=self.saved:order=list(slots(live['saved']))
        self.saved=live['saved']
        self.know(rows,True,order)
    def keep(self):
        data=dict(team=self.team,species=self.species,box=self.box,map=self.s.get('map'),saved=self.saved,stamp=self.stamp)
        if data==self.written:return
        put(self.page,data)
        if self.last:put(self.last,data)
        self.written=json.loads(json.dumps(data))
    def know(self,rows,whole,order=None):
        """rows: name, level, hp, max_hp from the game's own lists. A whole list also says who is in the party, and in which order.
        An empty one is a list that could not be read (air1 turn 20), not an empty party."""
        if not rows:return
        keys=slots(p['name'] for p in rows)
        fresh={k:dict(name=p['name'],level=str(p['level']),hp=f"{p['hp']}/{p['max_hp']}",percent=False) for k,p in zip(keys,rows)}
        if not whole:
            if len(rows)<6:
                self.team.update(fresh)
                return
            # A full battle list proves membership. Fill vacated slots without moving survivors.
            new=iter(k for k in fresh if k not in self.team)
            order=[k if k in fresh else next(new,None) for k in self.team]
        names={p['name'] for p in rows}
        self.box=[n for n in self.box if n not in names]
        for p in self.team.values():
            if p['name'] not in names and p['name'] not in self.box:self.box.append(p['name'])
        self.team={k:fresh[k] for k in [*(order or []),*fresh] if k in fresh}
    def observe(self,state):
        texts=state.get('text',[])
        foe=next((t for t,x,y in texts if x==1580 and y<110),None)
        level=next((t for t,x,y in texts if x==1832 and y<110 and t.isdigit()),None)
        hp=state.get('hp_bar_percent',{}).get('opponent')
        if foe and level and hp is not None:self.foe=(foe,level,hp)
        # A battle lists the party in its own order, the one on the field first, and gives the old one back when it ends.
        if state.get('hp_bar_percent') or LISTED&{t for t,x,y in texts} or (state.get('cursor') or [''])[0]=='Fight':self.fighting=True
        elif not texts and not state.get('cursor') and any(state.get('pos') or ()):self.fighting=False
        page=menus.team(state) if texts else []
        if page:self.know(page,len(page)>=max(2,len(self.team)) and not self.fighting)
        low={x:t for t,x,y in texts if y>900 and x<500}
        name=low.get(135)
        hp=low.get(134,'')
        if name and re.fullmatch(r'\d+/\d+',hp):
            lv=next((t for t,x,y in texts if 372<x<420 and y>900 and t.isdigit()),None)
            old=self.team.get(name,{})
            self.team[name]=dict(old,name=name,hp=hp,level=lv or old.get('level'),percent=False)
            self.own=name
        lines=[t for t,x,y in texts]
        self.out=field(self.out,plates(lines),'Fight' in lines) if self.fighting else ()
        self.show()
    def live(self,start,end,lines,now=None):
        """One page of text the moment the game shows it. A turn can last two minutes, and its record only comes at the end."""
        if end<self.last_frame-1000:    # the game was started again: its frames count from the beginning
            self.seen.clear()
            self.stood,self.out,self.began,self.gone=((),0),(),(),None
        self.last_frame=end
        for name,(hp,level) in listing(lines).items():
            if name in self.team:
                old=self.seen.get(name)
                self.seen[name]=(hp or (old[0] if old else None),level,end)
        if HEALED(' '.join(lines)):
            self.heal()
            self.seen.update({n:(m['hp'],m['level'],end) for n,m in self.team.items()})
        names=plates(lines)
        if names:
            self.fighting,self.gone=True,None
            self.out=field(self.out,names,'Fight' in lines)
            self.stood=self.out,end
        elif {'POKÉDEX','BAG','SAVE'}<=set(lines):self.fighting,self.out,self.gone=False,(),None
        else:self.gone=self.gone or now or time.time()
        self.freshen(0)
    def freshen(self,frame):
        """What was seen after this frame is newer than the record of the turn."""
        for name,(hp,level,at) in self.seen.items():
            if at>frame and name in self.team:self.team[name].update(level=level,**(dict(hp=hp,percent=False) if hp else {}))
        if frame and self.stood[1]>frame:self.out=self.stood[0]
    def heal(self):
        for m in self.team.values():m['hp']='100/100' if m.get('percent') else m['hp'].split('/')[1]+'/'+m['hp'].split('/')[1]
    def outcome(self,k,v,detail):
        """How a command turned out, in a few words."""
        end=str(v.get('outcome',''))
        if k=='move':
            mine=[h['opponent'] for _,h in v.get('hp_changes',[]) if h.get('opponent') is not None]
            if self.foe and mine:return f"{self.foe[0]}   {max(self.hit or 0,mine[0]):.0f}% → {mine[-1]:.0f}%"
            return f'{self.own} → {self.foe[0]}' if self.own and self.foe else ''
        if k in ('use_item','swap'):return detail+(' · stopped' if end=='stopped' else '')
        return ENDS.get(end,detail)
    def row(self,r):
        s=self.s
        state=r.get('state',{})
        if r['kind']=='play' and 't' in r:
            self.until=r['t']*1e9
            self.records()
        self.observe(state)
        if self.left:
            first=s['recent'][0] if s['recent'] else {}
            if len(self.out)==1 and self.out[0]!=self.left and first.get('t')=='Switch':first['d']=f'{self.left} → {self.out[0]}'
            if self.out or not self.fighting:self.left=None
        for _,_,lines in r.get('pages',[]):
            line=' '.join(lines)
            if self.foe and self.foe[0]+' was caught!' in line:self.caught=self.foe
            question=re.search(r'Would you like to give (.+?) a nickname\?',re.sub(r' (Yes|No)\b','',line))
            if question:self.naming=question[1]
            grown=re.search(r'Your (.+?) evolved into (.+?)!',line)
            if grown:self.species[grown[1]]=grown[2]
            added=re.search(r'(\S[^!?]*?) has been added to your party\.',line)
            boxed=re.search(r'(\S[^!?]*?) has been sent to a Box!',line)
            for new in filter(None,(added,boxed)):
                if self.naming:self.species[new[1]]=self.naming
                self.naming=None
            if boxed and boxed[1] not in self.box:self.box.append(boxed[1])
            if added and self.caught:
                species,lv,percent=self.caught
                name=added[1]
                self.team[name]=dict(name=name,level=lv,hp=f'{percent}/100',percent=True)
                self.caught=None
            if HEALED(line):self.heal()
            if 'Try to catch Eternatus NOW!' in line:self.story=('Eternatus',)
            elif self.story and 'Three days later' in line:self.story=('Eternatus',True)
            for name,lv in re.findall(r'(\S[^!]*?) grew to Lv\. (\d+)!',lines[-1] if lines else ''):
                if name in self.team:self.team[name]['level']=lv
        self.show()
        if r['kind']=='strategy':
            s.update(thought=r['thought'],busy=False,now=None)
        if r['kind']=='play':
            thought,_,rest=r['reply'].partition('```')
            w=asked(rest.removeprefix('python').split('```')[0])
            now=self.began=(self.out or self.stood[0]) if self.fighting else ()   # one that fainted has no plate any more
            if self.fighting and w and w[0] in ('menu','talk') and ('Swap Pokémon' in rest or w[1] in ('Pokémon','Switch Pokémon')):
                named=[n for n in dict.fromkeys(p['name'] for p in self.team.values()) if n not in now and re.search(r'["\']'+re.escape(n)+r'["\']',rest)]
                w='switch','Switch',f'{now[0]} → {named[0]}' if len(now)==len(named)==1 else ''
            now=dict(k=w[0],t=w[1],d=w[2] or (f'{self.own} → {self.foe[0]}' if w[0]=='battle' and self.own and self.foe else '')) if w else None
            s.update(thought=thought.strip(),effort=r.get('effort','high'),busy=False,now=now)
            seen={t for t,x,y in state.get('text',[])}
            if {'Re-center','Next Destination'}<=seen and not {'Yes','No'}&seen:  # not with a question lying over it
                data=image(self.folder/f"view-{r['n']}.jpg")
                if data:s['map']=data
        elif r['kind']=='result':
            commands=r.get('result',{}).get('commands',[])
            swaps,hidden=self.swaps(commands,switches(self.began,r.get('pages',[]),[t for t,x,y in state.get('text',[])]),self.began)
            for i,(k,a,v) in enumerate(commands):
                if not isinstance(v,dict):continue
                self.hit=self.foe[2] if self.foe else None
                back=v.get('returned') if isinstance(v.get('returned'),dict) else v
                w=None if i in hidden else words(k,a)
                for d in swaps.get(i,()):
                    s['recent'].insert(0,dict(k='switch',t='Switch',d=d[:60]))
                    del s['recent'][9:]
                # These three are refused in a battle, so their list is in the party's own order.
                if isinstance(back.get('party'),list):self.know(back['party'],k in ('party','swap','inventory') or not self.fighting)
                if w and (s['recent'][0]['t'] if s['recent'] else None)!=w[1]:
                    s['recent'].insert(0,dict(k=w[0],t=w[1],d=self.outcome(k,back,w[2])[:60]))
                    del s['recent'][9:]
                elif w and s['recent'] and self.outcome(k,back,w[2]):s['recent'][0]['d']=self.outcome(k,back,w[2])[:60]
                self.observe(back.get('state',back))
            self.observe(state)   # the commands were older
            s['now']=None
            self.until=r.get('t',math.inf)*1e9
        self.freshen(state.get('frame',math.inf))
        self.show()
    def swaps(self,commands,seen,was):
        """A switch in battle is a row of button presses to the player. For the viewer it is one thing: who came in for whom.
        Says at which command to show it, and which presses it stands for."""
        at=[i for i,(k,a,v) in enumerate(commands) if k=='pick' and listed(a[:1])==['Swap Pokémon'] and isinstance(v,dict)]
        if len(at)!=len(seen):
            if not seen:
                if not at or len(was)!=1:return {},set()
                at,seen,self.left=at[-1:],[None],was[0]
            else:
                at=at[:len(seen)]
                last=max((i for i,(k,a,v) in enumerate(commands) if k in ('press','pick') and isinstance(v,dict)),default=None)
                if not at and last is None:return {},set()
                at+=[at[-1] if at else last]*(len(seen)-len(at))
        rows,hidden={},set()
        for i,pair in zip(at,seen):
            rows.setdefault(i,[]).append(f'{pair[0]} → {pair[1]}' if pair else '')
            while i>=0 and commands[i][0] in ('press','pick','wait','screen'):
                hidden.add(i)
                i-=1
        return rows,hidden
    def poll(self):
        file=self.folder/'calls.jsonl'
        if file.exists():
            with file.open('rb') as f:
                f.seek(self.pos)
                for line in f:
                    if not line.endswith(b'\n'):break
                    self.pos+=len(line)
                    try:self.row(json.loads(line))
                    except ValueError:continue
            self.keep()
        if self.gone and time.time()-self.gone>20:self.out,self.gone=(),None   # the battle is over
        session=load(self.folder/'session.json')
        self.s.update(nuzlocke=nuzlocke.on(self.folder),clock=session.get('clock',0),usd=session.get('usd',0),engineer=engineering(self.folder),
                      at=time.time(),rest=not allowed(self.folder) or away(self.folder))
        if session:self.s['clock']+=max(0,time.time()-(self.folder/'session.json').stat().st_mtime)
        return self.s

LOOP="""cd /mnt/d/swsh/link1/overlay/data || exit 1
while IFS= read -r line; do
  printf %s "$line" > state.tmp
  for i in 1 2 3 4 5 6 7 8; do mv -f state.tmp state.json 2>/dev/null && break; sleep .03; done
done"""
class Pipe:
    """One open line to the PC instead of one connection for each picture. OBS reads the file at any moment and Windows then refuses to
    replace it (12-25: that refusal ended this program), so the PC tries again, and a page that is not replaced waits for the next."""
    timeout=3
    def __init__(self,loop=LOOP):self.p=None;self.loop=loop
    def send(self,s,prefix=''):
        try:
            if self.p is None or self.p.poll() is not None:
                self.p=subprocess.Popen(['pc-run','bash','-c',self.loop],stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,text=True)
            fd=self.p.stdin.fileno()
            os.set_blocking(fd,False)
            data=memoryview((prefix+json.dumps(s)+'\n').encode())
            end=time.monotonic()+self.timeout
            while data:
                left=end-time.monotonic()
                if left<=0 or not select.select([],[fd],[],left)[1]:raise TimeoutError()
                try:data=data[os.write(fd,data):]
                except BlockingIOError:continue
            return True
        except OSError:
            if self.p and self.p.poll() is None:self.p.kill()
            self.close()
            return False
    def close(self):
        if self.p:
            try:self.p.stdin.close()
            except OSError:pass
            try:self.p.wait(timeout=5)
            except subprocess.TimeoutExpired:self.p.kill();self.p.wait()
        self.p=None

def main(folder):
    feed=Feed(folder,LAST)
    pipe=Pipe()
    last,sent=None,0
    try:
        while not (folder/'stop').exists():
            s=feed.poll()
            key={k:v for k,v in s.items() if k not in ('at','clock')}
            # The page counts the clock on by itself and covers the game after ten seconds without a new one.
            if key!=last or time.time()-sent>=2.5:
                if pipe.send(s):
                    last=json.loads(json.dumps(key))
                    sent=time.time()
                    put(folder/'screen.json',dict(at=s['at'],rest=s['rest']))
            time.sleep(.4)
    finally:
        # The last word is the cover, so that a stopped page never stays up as if it went on.
        feed.s.update(rest=True,at=time.time())
        pipe.send(feed.s)
        pipe.close()
if __name__=='__main__':
    signal.signal(signal.SIGTERM,lambda *a:sys.exit(0))
    main(Path(sys.argv[1]))
