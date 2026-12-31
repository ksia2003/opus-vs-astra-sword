"""Who has fallen and who was met first in each place. The book (ledger.json) is always kept. While a run goes on it is kept next to the
game (rules.py), from the words on the screen and the game's own record of the party, and copied here after every turn. This file alone
can still write it from a recording.
When the run's rules.json says {"nuzlocke": true} the player reads nuzlocke.md and the nuzlocke field, the fallen go to the screen
(fallen.json), and rules.py holds back what the rules do not allow.
usage: nuzlocke.py <run folder>  prints the book of a recorded run without writing it."""
import json,math,re,sys
from functools import lru_cache
from pathlib import Path
from travel import AREA
HERE=Path(__file__).resolve().parent
NOWHERE={None,'','unknown','Pokémon Center','Indoor (unidentified)'}
# Parts of a route with a second name. A catch carries the route's.
PART={'Circhester Bay':'Route 9','Outer Spikemuth':'Route 9','Steamdrift Way':'Route 8'}
MET=re.compile(r'(?:You encountered a|(?:Whoa! |Oh! )?A) (?:wild|very strong-looking) (.+?)(?: appeared| leaped out)?!|Whoa! The (.+?) you stepped on attacked!')
# The game itself allows no catch of this one (btl_std.dat 471, 472, 475, 507, 532).
NO_BALL=re.compile(r'You can’t throw a Poké Ball|You don’t have enough Gym Badges to catch a Pokémon this strong|You can’t catch them!')

def load(path):
    try:return json.loads(path.read_text(encoding='utf8'))
    except (OSError,ValueError):return {}

def put(path,data):
    tmp=path.with_name(path.name+'.new')
    tmp.write_text(json.dumps(data,ensure_ascii=False),encoding='utf8')
    tmp.replace(path)

@lru_cache(1)
def wild():
    """From the game's files: species by number, places by the number a catch carries, points of each zone of the Wild Area (build/zones.py)."""
    return load(HERE/'wild.json')

def on(folder):return load(folder/'rules.json').get('nuzlocke') is True
def manual(folder):return '\n'+(HERE/'nuzlocke.md').read_text(encoding='utf8') if on(folder) else ''

def screens(v):
    if isinstance(v,dict):
        if 'pos' in v and 'frame' in v:yield v
        for x in v.values():yield from screens(x)
    elif isinstance(v,(list,tuple)):
        for x in v:yield from screens(x)

def parties(v):
    if isinstance(v,dict):
        if isinstance(v.get('party'),list):yield v['party']
        for x in v.values():yield from parties(x)
    elif isinstance(v,(list,tuple)):
        for x in v:yield from parties(x)

def ground(pos):
    """Names the map gives this ground. The Wild Area is one ground with many names (zone)."""
    import navigator
    key=navigator.locate(pos)[0]
    return [name for name,p in navigator.places().items() if key and key.rsplit('.',1)[0] in p['areas']]

def zone(pos):
    """The zone of the Wild Area whose own things stand twice as near as those of any other, or None."""
    near=sorted((min(math.hypot(x-pos[0],z-pos[2]) for x,z in points),name) for name,points in wild().get('zones',{}).items())
    return near[0][1] if near and near[1][0]>=2*near[0][0] else None

STORY={'Eternatus'}  # the story stops until it is caught, after it was beaten once in the same place

def roster(folder,box,team):
    """(name to species, names in the Box) by the book of the run. It reads the game's own record, so it has everyone and
    nobody else; the words on the screen, from which box was gathered, do not. Without a book: nothing known, box as given."""
    mons=load(Path(folder)/'ledger.json').get('mons',{}).values()
    species={m['name']:m['species'] for m in mons}
    if species:box=[*(n for n in box if n in species),*(n for n in species if n not in box)]
    return species,[n for n in dict.fromkeys(box) if n not in team]

class Ledger:
    def __init__(self,folder,keep=True):
        self.folder,self.keep=Path(folder),keep
        self.on=on(self.folder)
        self.save_stamp=lambda:None
        self.who=lambda name:None             # the one of our own with this name: its key, None if not known, False if it could be another's
        self.take(load(self.folder/'ledger.json') if keep else {})

    def take(self,d):
        self.own=d.get('own',{})              # name to species, or null where the game has not said it
        self.fallen=d.get('fallen',[])
        self.places=d.get('places',{})        # place to the one met first there: species, turn, end, and sure=False if the place was only the last one known
        self.others=d.get('others',[])        # met without using up a place: before the first ball, a species already owned, or no place known
        # A faint counts from the first Poké Ball on. A book that already has places or losses is past it.
        self.armed=bool(d.get('armed') or d.get('places') or d.get('fallen'))
        self.place=d.get('place')
        # Kept from turn to turn: a wild one often comes up between two turns, and in a battle the game gives no position to tell from.
        self.sure=bool(d.get('sure'))
        self.pos=d.get('pos')
        self.now=d.get('now')                 # the wild battle going on: [place or null, species]
        self.asked=d.get('asked')
        self.recent=d.get('recent',[])
        self.last=d.get('last',-1)
        self.signed=d.get('signed')           # where the hero stood when the game last showed the name of the place
        self.mons=d.get('mons',{})            # everyone who was ever ours, by the constant the game gave them: name, species
        self.taken=d.get('taken')             # species the ball has just held, until it is seen among ours
        self.rivals=d.get('rivals',[])        # who others have sent out in this battle
        self.team=d.get('team')               # whiteout: only boxed ones are left. over: nobody is
        self.more=d.get('more',{})            # what rules.py keeps for itself

    def data(self):
        return dict(own=self.own,fallen=self.fallen,places=self.places,others=self.others[-200:],armed=self.armed,place=self.place,now=self.now,asked=self.asked,recent=self.recent[-60:],last=self.last,
                    signed=self.signed,sure=self.sure,pos=self.pos,mons=self.mons,taken=self.taken,rivals=self.rivals,team=self.team,more=self.more)

    def save(self):
        if not self.keep:return
        put(self.folder/'ledger.json',self.data())
        if self.on:put(self.folder/'fallen.json',dict(names=[f['name'] for f in self.fallen]))

    def shown(self,e):
        """A catch of which nothing is known to be ours yet is not told: Leon's demonstration on Route 2 stood in the player's list until
        the hero walked on (rules.over takes it out then), and Opus wrote to the engineer about it in two runs out of two."""
        return e['end']!='caught' or bool(e.get('key') or e.get('ours')) or e['species'] in self.own.values()
    def view(self):
        return dict(fallen=[f['name'] for f in self.fallen],places_used={p:f"{e['species']} ({e['end']})" for p,e in self.places.items() if self.shown(e)},**({'team':self.team} if self.team else {}))

    def owned(self):return {m['species'] for m in self.mons.values()} or set(self.own.values())
    def dead(self):return {f['key'] for f in self.fallen if f.get('key')}

    def new(self,kind,who,frame):
        """The same page comes again when it stood across two turns, or when the player's program started again."""
        for k,w,f in self.recent:
            if (k,w)==(kind,who) and abs(f-frame)<90:return False
        self.recent.append([kind,who,frame])
        return True

    def where(self):
        """The place shown when it is known for certain, else the name of the ground under the hero, else the last one shown, marked as not sure."""
        if self.pos:
            try:names=ground(self.pos)
            except Exception:names=[]  # no map here: only what the screen said counts
            here=bool(self.signed) and math.dist(self.signed[::2],self.pos[::2])<1500
            if 'Rolling Fields' in names:
                if not (self.sure and here):
                    found=zone(self.pos)
                    if found or self.place not in names or self.place=='Wild Area':self.place=found
                    # Between two zones the ground does not tell. The game names every zone as it is entered, so the name last shown
                    # holds: it was the true one in 9 of 9 catches, and the ground never spoke against it (443 of 443, 12-30). Before,
                    # a ball was let through there, and Opus caught a second one in Rolling Fields (clean3).
                    self.sure=bool(found) or self.signed is not None and self.place in names
            elif len(names)==1:self.place,self.sure=names[0],True
            elif names and self.place not in names:self.place,self.sure=None,False
            elif names:self.sure=self.sure or self.signed is not None  # of the names of this ground, the one the game showed last
            elif self.signed and not here:self.sure=False
        self.place=PART.get(self.place,self.place)
        return self.place

    def sign(self,name):
        self.place,self.sure,self.signed=PART.get(name,name),True,self.pos

    def fall(self,name,n):
        key=self.who(name)
        if key:return self.lose(key,n)
        if key is None and name in self.own and all(f['name']!=name for f in self.fallen):
            if self.counts(name):self.fallen.append(dict(name=name,species=self.own[name],turn=n,place=self.place))

    def lose(self,key,n):
        """This very one has fallen, whatever it is called and wherever it is put later."""
        if key in self.dead() or not self.counts(key):return
        mon=self.mons[key]
        row=next((f for f in self.fallen if not f.get('key') and f['name']==mon['name']),None)  # written down before its key could be read
        if row:row['key']=key
        else:self.fallen.append(dict(name=mon['name'],species=mon['species'],turn=n,place=self.place,key=key))

    def counts(self,who):
        """Whether this faint is a loss. One before the first ball is not, also not later while it has not stood up since."""
        spared=self.more.get('spared',[])
        if not self.balls():
            if who not in spared:self.more['spared']=[*spared,who]
            return False
        return who not in spared

    def stood(self,*who):
        """Seen with HP again, or said to faint anew: what happens to it from now on is new."""
        if self.more.get('spared'):self.more['spared']=[w for w in self.more['spared'] if w not in who]

    def balls(self):return self.armed or 'balls_after' in self.more

    def got_balls(self):
        """Faints count from here. balls_after: the save that was there when the first ball came."""
        if not self.balls():self.more['balls_after']=self.save_stamp()

    def arm(self):
        """A ball has been seen in use or in the Bag, or a catch: places count from here too."""
        self.got_balls()
        self.armed=True

    def close(self,end):
        if self.now and self.now[0] in self.places and self.places[self.now[0]]['end']=='open':self.places[self.now[0]]['end']=end
        self.now=None

    def see(self,n,obs):
        frame=obs.get('state',{}).get('frame',0)
        self.started(frame)
        seen=sorted(screens([obs.get('result',{}).get('commands',[]),obs.get('state',{})]),key=lambda s:s['frame'])
        events=[(s['frame'],0,s) for s in seen]+[(p[0],1,p[2]) for p in obs.get('pages',[])]
        for at,page,data in sorted(events,key=lambda e:e[:2]):
            if page:self.page(n,at,data)
            else:
                if all(isinstance(v,(int,float)) for v in data['pos']) and any(data['pos']):self.pos=data['pos']
                if data.get('place') is not None:
                    self.sure=data['place'] not in NOWHERE
                    if self.sure:self.place=data['place']
        for rows in parties(obs.get('result',{})):
            for m in rows:
                if not isinstance(m,dict) or not m.get('name'):continue
                self.own.setdefault(m['name'],None)
                if m.get('hp')==0:self.fall(m['name'],n)
        self.save()

    def encounter(self,species,turn,end='open'):
        row=dict(species=species,turn=turn,end=end,sure=self.sure)
        stamp=self.save_stamp()
        if stamp is not None:row['after_save']=stamp
        return row

    def restored(self):
        # Only a matching file revision proves the encounter was after the loaded save.
        stamp=self.save_stamp()
        for place,row in list(self.places.items()):
            if stamp is None or row.get('after_save')!=stamp or row['end'] not in ('open','caught'):continue
            del self.places[place]
            if row['end']=='caught':
                mon=self.mons.pop(row.get('key'),None)
                for name,species in list(self.own.items()):
                    if (mon and name==mon['name']) or species==row['species']:
                        if not any(m['name']==name for m in self.mons.values()):del self.own[name]
        self.close('gone')
        # The loaded save is the one the ball came after: it has none yet. Never once a place or a loss stands on it.
        if 'balls_after' in self.more and self.more['balls_after']==stamp and not self.places and not self.fallen:
            self.armed=False
            del self.more['balls_after']
        self.recent,self.place,self.sure,self.signed,self.rivals,self.taken=[],None,False,None,[],None
        self.last,self.asked,self.pos=-1,None,None
        for key in ('at','stuck','pages','loss_frame'):self.more.pop(key,None)

    def started(self,frame):
        if frame<self.last-300:self.restored()
        self.last=frame

    def catch(self,species):
        """A catch always uses its place, whatever was known when the battle began. A raid says nothing at its start."""
        thrown=self.more.pop('thrown',False)
        if species not in STORY and self.now is None and self.where() and self.place not in self.places:
            self.places[self.place]=self.encounter(species,None)
            self.now=[self.place,species]
        elif self.now is None:self.now=[None,species]
        self.asked=self.taken=species
        self.close('caught')
        if thrown:self.ours_for_good(species)

    def ours_for_good(self,species):
        """A catch shown to be our own keeps its place, whether or not it has been seen among ours."""
        row=next((e for e in reversed(self.places.values()) if e['species']==species and e['end']=='caught'),None)
        if row:row['ours']=True

    def page(self,n,at,lines):
        t=' '.join(x.replace('\n',' ') for x in lines)
        if 1<=len(lines)<=2 and all(AREA.fullmatch(x) for x in lines):
            # Shown on entering. Two lines are a place and what it is part of: a zone of the Wild Area, or a stretch of a route.
            self.sign(next((x for x in lines if x!='Wild Area'),lines[0]))
        # Mum hands over the first five without a word about them: her line about the money is all the game says (12-29).
        if 'A bit of pocket money for your journey' in t:self.got_balls()
        ball=(re.search(r'You (?:obtained|put|used) .*?\bBalls?\b',t) or ' was caught!' in t
              or 'gave you those Poké Balls' in t or 'device for catching wild' in t and re.search(r'Balls? ?×',t))
        if ball and not self.armed:
            self.arm()
            self.where()
            if self.now and self.now[0] is None and self.others and self.others[-1]['why']=='no ball yet' and self.place:
                # thrown at one met before any ball had been seen: a run that began in the middle
                first=self.others.pop()
                self.places[self.place]=self.encounter(first['species'],first['turn'])
                self.now[0]=self.place
        if re.search(r'You used an? (?:\S+ )?Ball\.',t):self.more['thrown']=True  # someone who shows how is named instead
        met=MET.search(t)
        species=met and (met[1] or met[2])
        if met and wild() and species not in wild()['species']:met=None  # only talk
        if met and self.new('met',species,at):
            self.more.pop('thrown',None)
            self.close('gone')
            self.rivals=[]
            self.where()
            why='story' if species in STORY else 'no ball yet' if not self.armed else 'already owned' if species in self.owned() else 'place unknown' if not self.place else None
            if why:self.others.append(dict(species=species,place=self.place,turn=n,why=why))
            elif self.place not in self.places:self.places[self.place]=self.encounter(species,n)
            else:
                why='not the first'
                self.others.append(dict(species=species,place=self.place,turn=n,why=why,sure=bool(self.sure and self.places[self.place].get('sure'))))
            self.now=[None if why else self.place,species]
        if 'You are challenged by' in t:
            self.close('gone')
            self.more['challenged']=at
        # Booked as gone, but the last wild one met still stands there with its plate: the battle never ended.
        row=self.places.get(self.place)
        last=next(((w,f) for k,w,f in reversed(self.recent) if k=='met'),None)
        if (not self.now and row and row['end']=='gone' and last and last[0]==row['species'] and 'Fight' in lines
                and not last[1]<=self.more.get('challenged',-1)<=at and any(a==row['species'] and b=='Lv.' for a,b in zip(lines,lines[1:]))):
            row['end'],self.now='open',[self.place,row['species']]
        sent=re.search(r'\bsent out (.+?)!',t)
        if sent:
            # A trainer's battle now. In Kabu's Gym a trainer joins the wild one's battle, 72 to 158 frames after it came (night1), or as
            # late as the player's next turn (race1 a 807): that one is still there to be caught.
            came=next((f for w,_,f in reversed(self.recent) if w=='met'),None)
            if self.now and not (came is not None and 0<=at-came<(20000 if self.place=='Motostoke Stadium' else 300)):self.close('gone')
            self.rivals=(self.rivals+re.split(r', and |, | and ',sent[1]))[-24:]
        held=re.search(r'Gotcha! (.+) was caught!',t)
        if held and self.new('held',held[1],at) and self.taken!=held[1]:self.catch(held[1])
        if self.now:
            if NO_BALL.search(t):
                # It was never this place's chance.
                if self.now[0]:del self.places[self.now[0]]
                self.others.append(dict(species=self.now[1],place=self.place,turn=n,why='no catch allowed'))
                self.now=[None,self.now[1]]
            elif f'The wild {self.now[1]} fainted!' in t:self.close('fainted')
            elif 'got away safely!' in t or f'The wild {self.now[1]} fled!' in t:self.close('got away')
        question=re.search(r'Would you like to give (.+?) a nickname\?',re.sub(r' (Yes|No)\b','',t))
        if question:
            self.asked=question[1]
            self.ours_for_good(question[1])  # only our own are offered a name
        # With a full team the player chooses a place for it, and the words are "will be added".
        for got in (re.search(r'(\S[^!?]*?) (?:has been|will be) added to your party\b',t),re.search(r'(\S[^!?]*?) has been sent to a Box!',t)):
            if got and self.new('got',got[1],at) and (self.asked or got[1] not in self.own):self.own[got[1]],self.asked=self.asked,None
        grown=re.search(r'Your (.+?) evolved into (.+?)!',t)
        if grown and grown[1] in self.own and self.new('grown',grown[1],at):
            old=self.own.pop(grown[1])
            self.own[grown[2] if old==grown[1] else grown[1]]=grown[2]  # without a nickname the name changes too
        for line in lines:
            gone=re.fullmatch(r'(.+) fainted!',line.replace('\n',' '))
            # An ally's is written the same way as our own, so only names we hold count.
            if gone and (gone[1] in self.own or self.who(gone[1])) and self.new('fell',gone[1],at):
                if self.balls():self.stood(gone[1],self.who(gone[1]))  # said anew with a ball: it had stood up
                self.fall(gone[1],n)

if __name__=='__main__':
    book=Ledger(sys.argv[1],keep=False)
    for line in (Path(sys.argv[1])/'calls.jsonl').open():
        r=json.loads(line)
        if r['kind']=='result':book.see(r['n'],r)
    print(json.dumps(dict(own=book.own,fallen=book.fallen,places=book.places,others=book.others),ensure_ascii=False,indent=1))
