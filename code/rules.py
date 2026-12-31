"""Keeps the run's rules next to the game: the fallen stay fallen, one catch a place. Runs in the device program (bridge.py), so neither
the player's script nor a tool can press past it. It is told what the game shows, reads the game's own record of the party, and says
before a button is pressed why it may not be. Nothing is pressed and nothing chosen here. What it cannot read for certain it lets pass and writes down."""
import json,re,struct,time
from pathlib import Path
import battle,device,menus,nuzlocke,safety,toolkit
ROOT=Path(__file__).resolve().parent
HEAP=0x7240000000
PARTY,BOXES,SIZE=0x450C68B0,0x45075880,0x158
# The party at BOXES' neighbour PARTY is the save's copy: the game writes it only when it saves (12-27: a Potion, a swap and a
# deposit did not show in it until the next save, while the Box is written at once). The party being played is held in records of
# its own: the same data, with level and HP limit further along. They keep the order in which the save was loaded.
LIVE,STEP,STATS=0x4C429610,0x290,0x198
ORDER=['ABCD','ABDC','ACBD','ACDB','ADBC','ADCB','BACD','BADC','BCAD','BCDA','BDAC','BDCA','CABD','CADB','CBAD','CBDA','CDAB','CDBA','DABC','DACB','DBAC','DBCA','DCAB','DCBA']
REVIVE={'Revive','Max Revive','Revival Herb','Sacred Ash','Max Honey'}
NOT_THROWN={'Iron Ball','Light Ball','Smoke Ball'}
# Given by people in this story and never wild where they are given. Trades carry a met number of no place, eggs say they were eggs.
STARTERS={'Grookey','Thwackey','Rillaboom','Scorbunny','Raboot','Cinderace','Sobble','Drizzile','Inteleon'}
NEVER_WILD=STARTERS|{'Dracozolt','Arctozolt','Dracovish','Arctovish','Type: Null','Silvally','Kubfu','Urshifu','Cosmog'}  # fossils are revived on Route 6
GIVEN={('Route 5','Toxel'),('Route 5','Toxtricity')}
STUCK=re.compile(r'can’t be switched out|can’t escape!|can no longer escape|prevents escape|can’t flee or be switched')

def crypt(data,seed):
    out=bytearray()
    for v in struct.unpack(f'<{len(data)//2}H',data):
        seed=(seed*0x41C64E6D+0x6073)&0xffffffff
        out+=struct.pack('<H',v^seed>>16)
    return bytes(out)

def mon(raw):
    """One Pokemon as the game keeps it, or None: empty or not whole. key is the pair of constants it was born with; names, levels and places change."""
    if len(raw)<SIZE or raw[:4]==bytes(4) and not any(raw[8:0x148]):return
    constant,_,total=struct.unpack_from('<IHH',raw)
    sound=lambda d:sum(struct.unpack('<160H',d))&0xffff==total
    # At rest a record is always enciphered (24 million reads on two running games, party, save's copy and Boxes). The game takes the
    # cipher off for some microseconds and puts the four blocks in order after that. The sum does not depend on the order, so such a
    # record passes it with its blocks in the wrong places: Dash with his own key, no name and no HP, booked as lost (clean3, 12-30).
    # So only what is whole under its cipher counts, and one caught open is one that could not be read.
    mixed=crypt(raw[8:0x148],constant)
    order=ORDER[(constant>>13&31)%24]
    body=b''.join(mixed[80*order.index(c):80*order.index(c)+80] for c in 'ABCD')
    if not sound(body):return
    tail=crypt(raw[0x148:SIZE],constant)
    at=lambda p,kind:struct.unpack_from(kind,body,p-8)[0]
    species=at(8,'<H')
    if not 0<species<=898:return
    return dict(key=f"{constant:08x}{at(0x1C,'<I'):08x}",number=species,name=body[0x50:0x6A].decode('utf-16le','replace').split('\0')[0],hp=at(0x8A,'<H'),
                egg=bool(at(0x8C,'<I')>>30&1),hatched=bool(at(0x120,'<H')),gift=bool(at(0x22,'B')&1),met=at(0x122,'<H'),level=tail[0],max_hp=struct.unpack_from('<H',tail,2)[0])

def members(found):
    """The party from six entries, or None: nothing, or a list with a hole, caught while it was written."""
    n=next((i for i,m in enumerate(found) if not m),len(found))
    return found[:n] if n and not any(found[n:]) else None

def playing(data):
    """The one of a live record, or None if it is not whole or its numbers cannot be."""
    m=mon(data[:0x148]+data[STATS:STATS+0x10])
    if m and 1<=m['level']<=100 and m['hp']<=m['max_hp'] and m['max_hp']:return m

def blank(data):
    """An empty place: nothing at all, or a whole record of nobody (species 0). Zeros with numbers left behind them are a record
    caught while the game writes it, not an empty place. A deposit leaves a record with every field zero; a place that was never
    filled, as most are in a new game, holds one with a field set (12-29). It stays where the one put away was, also in the middle or
    at the front, until the save is loaded again."""
    if not any(data):return True
    constant,_,total=struct.unpack_from('<IHH',data)
    body=crypt(data[8:0x148],constant)
    return not constant and sum(struct.unpack('<160H',body))&0xffff==total and not any(body[:2])

class Keeper:
    def __init__(self,s,root=ROOT):
        self.s,self.root=s,root
        self.book=None
        self.party=None      # None: could not be read
        self.raw=None
        self.saved=[]        # names in the order of the save's copy
        self.live=False      # the records of the game being played have been read in this turn
        self.fresh=False     # and the last look at them gave the party
        self.doubted={}      # steady(): what had to be seen twice
        self.events=[]
        self.swept=None
        self.on=False
        self.board=False

    # ------------------------------------------------ start and end of a turn
    def start(self,q):
        """q: run, on, turn, place and pos as last shown, book as the server has it. The later one of the two books counts, so nothing that
        happened is lost with a turn whose answer did not arrive."""
        if not re.fullmatch(r'[A-Za-z0-9_-]+',q['run']):raise ValueError('run name')
        folder=self.root/'nuzlocke'
        folder.mkdir(exist_ok=True)
        self.file=folder/(q['run']+'.json')
        self.book=nuzlocke.Ledger(folder,keep=False)
        self.book.take(max(nuzlocke.load(self.file),q.get('book') or {},key=lambda b:b.get('more',{}).get('saved',0)))
        self.book.who=self.who
        self.more=self.book.more
        self.board=q.get('board') is True
        self.on,self.turn=q['on'] is True,q['turn']
        save=self.root.parent/('save-'+q['run'])/'save_0'/'main'
        def stamp():
            try:return save.stat().st_mtime_ns
            except OSError:return None
        self.book.save_stamp=stamp
        game=nuzlocke.load(self.root/'game.json')
        if game.get('born') and game.get('pid'):
            generation=[game['pid'],str(game['born'])]
            if self.more.get('generation',generation)!=generation:self.book.restored()
            self.more['generation']=generation
        # In the Wild Area the last name shown can be that of a zone long left.
        if q.get('place') not in nuzlocke.NOWHERE and q['place'] not in nuzlocke.wild()['zones']:self.book.place,self.book.sure=q['place'],True
        self.written=None
        self.swept=None      # who of the party has been asked where it was met

    def save(self):
        data=self.book.data()
        if data==self.written:return
        self.more['saved']=self.more.get('saved',0)+1
        try:nuzlocke.put(self.file,self.book.data())
        except OSError:return  # someone is reading it: next time
        self.written=json.loads(json.dumps(self.book.data()))

    def report(self):
        """For the server, after the turn."""
        if not self.book:return {}
        if self.swept is not None:self.sweep()  # the Boxes too, once more, before the book goes to the server
        self.book.team=None  # never taken over from an earlier turn
        if self.party and not self.living():
            known=self.boxed()
            if known is None:
                self.book.more['box_pending']=True
                self.note('unsure','Box read incomplete; checking again')
                return dict(book=self.book.data(),events=self.events)
            boxed=[m for m in known if m['key'] not in self.book.dead() and not m['egg']]
            team='whiteout' if boxed else 'over' if self.book.dead() else None
            if team=='over' and not self.sure_over():
                self.book.more['box_pending']=True
                self.note('unsure','nobody seems to be left; checking again')
                return dict(book=self.book.data(),events=self.events)
            self.book.team=team
        if self.party:self.book.more.pop('box_pending',None)
        self.save()
        report=dict(book=self.book.data(),events=self.events)
        # For the picture alone (player.strip): who is in the party now and how they are.
        if self.live and self.party:report['strip']=dict(party=[{k:m[k] for k in ('name','level','hp','max_hp')} for m in self.party],saved=self.saved)
        if self.board and self.party:
            try:report['board']=self.roster()
            except (ValueError,OSError,RuntimeError,struct.error):pass
        return report

    def whole(self):
        """The party being played and the Box as they are now, or None if either could not be read whole."""
        live=self.read_live()[1]
        box=self.boxed()
        if live and box is not None:return [(m['key'],m['hp'],m['egg']) for m in live],[(m['key'],m['egg']) for m in box]

    def sure_over(self):
        """The end of a run is taken only from the live records and the Box, both whole and the same twice, with nobody left in them.
        Not from the save's copy, nor from what was read before."""
        now=self.whole()
        dead=self.book.dead()
        if not now or not all(m[-1] or m[0] in dead for m in now[0]+now[1]):
            self.doubted.pop('over',None)
            return False
        return self.steady('over',now,self.whole)

    def roster(self):
        # Only the overlay gets this list. No identities, moves or stats.
        boxed=self.boxed()
        if boxed is None:return
        dead=self.book.dead()
        def card(m):
            return dict(name=m['name'],species=nuzlocke.wild()['species'][m['number']],
                        level=m['level'] if 1<=m['level']<=100 else None)
        def group(rows):return [card(m) for m in rows if m['key'] not in dead]
        fallen={m['key']:card(m) for m in self.party+boxed if m['key'] in dead}
        return dict(party=group(self.party),boxed=group(boxed),
                    fallen=[fallen.get(m.get('key'),dict(name=m['name'],species=m.get('species')))
                            for m in self.book.fallen])

    def note(self,what,why):
        row=dict(what=what,why=why)
        if row not in self.events[-3:]:self.events.append(row)

    def fault(self,text):
        self.note('fault',text)
        if self.book:self.more['fault']=[self.turn,text]

    # ------------------------------------------------ what the game shows
    def look(self,s):
        if not self.book:return
        b=self.book
        gist=lambda:(len(b.fallen),b.now and list(b.now),[(p,e['end']) for p,e in b.places.items()])
        before=gist()
        b.started(s['frame'])
        moved=all(isinstance(v,(int,float)) for v in s['pos']) and any(s['pos'])
        if moved:b.pos=s['pos']
        self.read_party()
        # In a battle the hero stands still, though the screen can look like the field between two messages.
        # The party is read first: one swapped into a full team arrives only as the battle ends.
        if moved and toolkit.field(s) and self.more.get('at') and max(abs(p-q) for p,q in zip(s['pos'],self.more['at']))>20:self.over()
        if self.party and self.swept!={m['key'] for m in self.party}:self.sweep()
        if len(b.fallen)>before[0]:self.more['loss_frame']=s['frame']
        self.pages()
        self.lists(s)
        if gist()!=before:self.save()  # the turn may never come to its end

    def over(self):
        """The hero walks again: the battle has ended, whether or not its last words were seen."""
        b=self.book
        self.more['at']=None
        self.more.pop('stuck',None)
        b.rivals=[]
        if b.now:b.close('gone')
        if b.taken:
            # Held by the ball but never ours: only shown to us.
            found=self.party is not None and self.newcomers()
            if found is False:return
            # A nickname and a party/box confirmation can arrive before the
            # party reader sees the newcomer. Keep that catch through the next encounter.
            if not found and b.taken and b.taken not in b.own.values():
                for place,p in list(b.places.items()):
                    if p['end']=='caught' and p['species']==b.taken and not p.get('key') and not p.get('ours'):del b.places[place]
                b.taken=None

    def read_live(self):
        """(the bytes, the party being played or None). Looked at again when a record is caught while the game writes it."""
        for _ in range(3):
            raw=self.s.rd(HEAP+LIVE,6*STEP)
            if not isinstance(raw,bytes) or len(raw)!=6*STEP:return raw,None
            rows=[raw[i:i+STEP] for i in range(0,6*STEP,STEP)]
            found=[playing(r) for r in rows]
            # One that cannot be read is not one who is not there.
            # Unlike the save's copy this list is not closed up after a deposit, so a gap says nothing.
            if all(m or blank(r) for m,r in zip(found,rows)):return raw,[m for m in found if m] or None
            time.sleep(.01)
        return raw,None

    def frame(self):
        frame=getattr(self.s,'frame',None)
        value=frame() if callable(frame) else None
        return value if isinstance(value,int) else None

    def settled(self):
        """True once the game has drawn further frames, so that a second read is not the same moment again."""
        start=self.frame()
        if start is None:  # no frame counter to watch: a short wait is all there is
            time.sleep(.05)
            return True
        end=time.monotonic()+.25  # two of these can meet in one turn, and a turn may lose 0.6 s at most
        while time.monotonic()<end:
            time.sleep(.01)
            if self.frame()-start>=2:return True
        return False

    def steady(self,kind,first,read):
        """Whether the game says `first` twice, some frames apart. The same thing is not waited for again: what was borne out stays
        so, and on a standing game it is answered once the frames have moved."""
        was=self.doubted.get(kind)
        if was and was[0]==first:
            if was[1] is None:return True
            now=self.frame()
            if now is None or now-was[1]<2:return False
        else:
            if not self.settled():
                self.doubted[kind]=first,self.frame()
                return False
            if read()!=first:return False
        self.doubted[kind]=first,None
        return True

    def able(self,m):return not m['egg'] and m['hp'] and not self.fallen(m)

    def sure(self,saved,live):
        """The list, or None. One in which somebody known a moment ago is missing, in which nobody can fight any more, or which holds
        nobody of our own counts only when it reads the same again some frames later."""
        keys={m['key'] for m in live}
        own={*(m['key'] for m in saved or ()),*self.book.mons}
        if all(m['key'] in keys for m in self.party or ()) and any(map(self.able,live)) and (not saved or keys&own):
            self.doubted.pop('party',None)
            return live
        for m in live:  # a death seen once is kept, whatever the second look shows
            if not m['hp'] and m['key'] in self.book.mons:self.ours(m)
        brief=lambda rows:rows and [(m['key'],m['hp'],m['egg']) for m in rows]
        if self.steady('party',brief(live),lambda:brief(self.read_live()[1])):return live

    def read_party(self):
        saved_raw=self.s.rd(HEAP+PARTY,6*SIZE)
        live_raw,live=self.read_live()
        if (saved_raw,live_raw)==self.raw and self.party is not None:return
        saved=members([mon(saved_raw[i:i+SIZE]) for i in range(0,6*SIZE,SIZE)]) if len(saved_raw or b'')==6*SIZE else None
        if saved:self.saved=[m['name'] for m in saved]
        # Before any death is booked: one caught in the wild says that there have been balls.
        if any(map(self.caught_at,[*(saved or ()),*(live or ())])):self.book.arm()
        if live:live=self.sure(saved,live)
        # A list that could not be read is looked at again, also when the bytes stay as they are.
        self.raw=(saved_raw,live_raw) if live else None
        self.fresh=bool(live)
        if live:
            order={m['key']:i for i,m in enumerate(saved or ())}
            self.party=sorted(live,key=lambda m:order.get(m['key'],6))
            self.live=True
        else:
            # What was read last stays, or else the save's copy stands in. Neither may hide a death: each record that
            # reads whole and is one of ours still counts, and it is written down that the list could not be read.
            own={*(m['key'] for m in saved or ()),*self.book.mons}
            # An untouched place (all zeros) before anything was ever read is how a made-up or not yet built list looks.
            if own and (self.live or any(live_raw or b'')):
                how='keeping what was read last' if self.live else 'using the copy of the last save' if saved else 'nothing to go by'
                self.note('unsure','the party being played cannot be read; '+how)
            if not self.live:self.party=saved
        for m in self.party or ():self.ours(m)
        if not live:
            for i in range(0,len(live_raw or b''),STEP):
                m=playing(live_raw[i:i+STEP])
                if m and m['key'] in own:self.ours(m)

    def ours(self,m):
        b=self.book
        species=nuzlocke.wild()['species'][m['number']]
        new=m['key'] not in b.mons
        b.mons[m['key']]=dict(name=m['name'],species=species)
        if new and b.taken==species:self.placed(m)
        for f in b.fallen:
            if not f.get('key') and f['name']==m['name'] and self.who(m['name'])==m['key']:f['key']=m['key']
        if m['hp'] and self.fresh:b.stood(m['key'],m['name'])
        if m['hp']==0 and not m['egg'] and m['max_hp']:
            # The story has Eternatus beaten first and caught then, so it comes to us with no HP (12-29: booked as a loss the moment it was
            # caught). Nobody of ours has fallen. Once seen with HP, or said to faint, it counts like any other.
            if new and species in nuzlocke.STORY:b.more['spared']=[*b.more.get('spared',[]),m['key']]
            b.lose(m['key'],self.turn)

    def placed(self,m):
        """The catch says itself where it was met, and that is the truth."""
        b=self.book
        place=nuzlocke.wild()['met'].get(str(m['met']))
        place=nuzlocke.PART.get(place,place)
        was=next((p for p,e in reversed(b.places.items()) if e['species']==b.taken and e['end']=='caught' and not e.get('key')),None)
        b.taken=None
        row=b.places[was] if was else b.encounter(b.mons[m['key']]['species'],self.turn,'caught')
        row['key']=m['key']
        if place and place==was:row['sure']=True  # said by the catch itself
        if not place or place==was:return
        if was:del b.places[was]
        if place in b.places:self.note('place',f"caught in {place}, which was used already")
        else:b.places[place]=dict(row,sure=True)

    def caught_at(self,m):
        """Where one of ours was caught in the wild, or None: given, hatched, or from nowhere."""
        if m['egg'] or m['hatched'] or m['gift']:return
        place=nuzlocke.wild()['met'].get(str(m['met']))
        place=nuzlocke.PART.get(place,place)
        species=nuzlocke.wild()['species'][m['number']]
        if place and species not in NEVER_WILD and species not in nuzlocke.STORY and (place,species) not in GIVEN:return place

    def sweep(self):
        """Everyone of our own says where it was met. A place one of them came from is used, whatever was or was not seen.
        Only adds: what takes a place away again is a return to an older save."""
        b=self.book
        if not self.party:return
        boxed=self.boxed()
        self.swept={m['key'] for m in self.party}
        held={e.get('key') for e in b.places.values()}
        for m in self.party+(boxed or []):
            place=self.caught_at(m)
            if not place:continue
            b.arm()
            if m['key'] in held:continue
            species=nuzlocke.wild()['species'][m['number']]
            old=b.places.get(place)
            # A row already there stays as it is: it is used, and it keeps its own answer to an older save.
            if old and (old.get('key') or old['end']!='caught'):continue
            b.mons.setdefault(m['key'],dict(name=m['name'],species=species))
            if old:old.update(key=m['key'],sure=True)
            else:
                b.places[place]=dict(b.encounter(species,self.turn,'caught'),sure=True,key=m['key'])
                self.note('place',f"{place} was used: {m['name']} was met there")
            held.add(m['key'])

    def boxed(self):
        raw=self.s.rd(HEAP+BOXES,960*SIZE)
        if not raw or len(raw)!=960*SIZE:return None
        found=[]
        for i in range(0,len(raw),SIZE):
            if raw[i:i+4]==bytes(4):continue
            m=mon(raw[i:i+SIZE])
            if not m:return None
            found.append(m)
        return found

    def newcomers(self):
        """Look for the last catch in the Boxes. False if they gave no answer."""
        raw=self.s.rd(HEAP+BOXES,4)
        if not raw:return False
        known=self.boxed()
        if known is None:return False
        found=[m for m in known if m['key'] not in self.book.mons]
        for m in found:self.ours(m)
        return found

    def pages(self):
        """Everything the recorder has written since the last look, also what passed between two turns."""
        path=self.root/'pages.jsonl'
        try:
            with path.open('rb') as f:
                first=f.readline(400).decode('utf8','replace')
                old,at=self.more.get('pages',['',0])
                size=f.seek(0,2)
                f.seek(at if old==first and at<=size else 0)
                data=f.read()
                data=data[:data.rfind(b'\n')+1]
                self.more['pages']=[first,(at if old==first and at<=size else 0)+len(data)]
        except OSError:return
        for line in data.decode('utf8','replace').splitlines():
            try:start,_,lines=json.loads(line)
            except ValueError:continue
            now=self.book.now
            old_losses=len(self.book.fallen)
            self.book.page(self.turn,start,lines)
            if len(self.book.fallen)>old_losses:self.more['loss_frame']=start
            if self.book.now!=now and self.book.now and self.book.pos:self.more['at']=self.book.pos
            text=' '.join(lines).replace('\n',' ')
            if 'sent out ' in text and self.book.pos:self.more['at']=self.book.pos
            if STUCK.search(text):self.more['stuck']=True

    def lists(self,s):
        """The party as the battle shows it, the entry pointed at, and whose moves are whose."""
        c=s.get('cursor') or ['',0,0]
        if not self.choices(s):
            row=next((p for p in menus.team(s) if menus.near(c[1],362,4) and menus.near(c[2],p['y'])),None)
            if row:self.more['row']=[row['name'],row['y']]
            # Not when nothing can be read: open menus go blank for up to 24 frames between two drawings (IDLE.md), which looks like the field.
            elif battle.ready(s):self.more.pop('row',None)
        if self.in_list(s):
            for p in menus.team(s):
                if p['hp']==0 and p['max_hp']:self.book.fall(p['name'],self.turn)
        mine=self.active(s)
        if len(mine)==1 and mine[0] and s.get('moves'):self.more.setdefault('moves',{})[mine[0]['key']]=sorted(s['moves'])

    # ------------------------------------------------ who is meant
    def named(self,name,row=None):
        """The one of the party with this name, or None. row: level and highest HP, for two of the same name."""
        found=[m for m in self.party or () if m['name']==name]
        if len(found)>1 and row:found=[m for m in found if (m['level'],m['max_hp'])==(row['level'],row['max_hp'])]
        return found[0] if len(found)==1 else None

    def who(self,name):
        m=self.named(name)
        if not m:return None if self.party is None else False
        # A list that is not of this moment may hold one of the name who has since given way to another. Memory charges that one.
        if not self.fresh and sum(x['name']==name for x in self.book.mons.values())>1:
            self.note('unsure',f'{name}: there have been two of the name and the party cannot be read')
            return False
        return False if name in self.book.rivals else m['key']  # an ally's falls with the same words as our own

    def fallen(self,m):return m['key'] in self.book.dead()
    def living(self):return [m for m in self.party or () if not m['egg'] and m['hp'] and not self.fallen(m)]
    def in_list(self,s):return bool({'In Battle','Can Battle','Can’t Battle'}&set(battle.labels(s))) or any(x==361 for _,x,_ in s['text'])
    def choices(self,s):
        """The rows of the small menu beside a party entry."""
        rows=[r for r in s['text'] if r[0]=='Check summary']
        return [r for r in s['text'] if menus.near(r[1],rows[0][1],3) and abs(r[2]-rows[0][2])<=300] if len(rows)==1 else []

    def active(self,s):
        """Our own on the battlefield, left to right, from the names beside their HP. None for one that is not ours."""
        if not s.get('hp_bar_percent'):return []
        return [self.named(t) for t,x,y in sorted(s['text'],key=lambda r:r[1]) if (menus.near(x,135,6) or menus.near(x,635,6)) and 925<=y<=965 and not re.fullmatch(r'[\d/]+|Lv\.',t)]

    def beside(self,s,rows):
        """The party entry the small menu belongs to: it stands 84 below the entry's name, or ends 26 above it. The entry last pointed at must be the same."""
        team=menus.team(s)
        ys=[r[2] for r in rows]
        fits=sorted((min(abs(min(ys)-84-p['y']),abs(max(ys)+26-p['y'])),i) for i,p in enumerate(team))
        row=self.more.get('row')
        if not fits or fits[0][0]>1 or not row or row!=[team[fits[0][1]]['name'],team[fits[0][1]]['y']]:return
        return team[fits[0][1]]

    # ------------------------------------------------ may A be pressed here? None, or why not
    def refuse(self,s):
        if not self.on or not self.book:return
        why=self.ask(s)
        if why:self.note('refused',why)
        return why

    def ask(self,s):
        c=s.get('cursor')
        names=set(battle.labels(s))
        if not c:return
        pointed=menus.pointed(s)
        rows=self.choices(s)
        if rows:
            at=min(rows,key=lambda r:abs(r[2]-c[2]))
            if abs(at[2]-c[2])>24 or at[0] not in ('Restore','Swap Pokémon') or at[0]=='Swap Pokémon' and not self.in_list(s):return
            row=self.beside(s,rows) if self.in_list(s) else dict(name=self.more['row'][0]) if self.more.get('row') else None
            if not row:return self.note('unsure',f'{at[0]}: which Pokémon was not clear')
            why=self.lost(row,at[0])
            if why and at[0]=='Swap Pokémon' and 'Back' not in names:
                # The one before has fallen and somebody must come. The first rows are on the field already.
                out=2 if len([k for k in s.get('hp_bar_percent') or {} if k.startswith('own')])>1 else 1
                able=[p for p in menus.team(s)[out:] if p['hp'] and not self.lost(p)]
                if not able:return self.note('let pass',why+', but nobody else can come')
            return why
        if any(t.startswith('Which Pokémon will you use it on') for t in names):
            row=next((p for p in menus.team(s) if menus.near(c[2],p['y'],30) and c[1]<700),None)
            return self.lost(row,pointed) if row else self.note('unsure','item: which Pokémon was not clear')
        if c[0]=='Use this item' and pointed:
            if pointed in REVIVE:return f'{pointed} would bring back the fallen. Not in this run.'
            if pointed.endswith(' Ball') and pointed not in NOT_THROWN:return self.ball()
            return
        if 'Use' in names and any(re.search(r'Balls?$',t) and menus.near(y,704) for t,_,y in s['text']):return self.ball()
        if c[0]=='Catch' and any(t.startswith('Don') and t.endswith('t Catch') for t in names):return self.raid()
        if battle.ready(s) and c[0]=='Fight' or s.get('moves') and c[0] in s['moves']:return self.fight(s)

    def lost(self,row,what=None):
        m=self.named(row['name'],row if 'level' in row else None)
        if not m:return self.note('unsure',f"{row['name']} could not be told apart in the party") if what else None
        return f"{m['name']} has fallen and is out of this run." if self.fallen(m) else None

    def fight(self,s):
        """The game heals everyone at the Pokemon Center, so a fallen one can stand in front again. It may not fight."""
        mine=self.active(s)
        if len(mine)>1:
            # Two of ours: only the moves on show tell whose turn it is.
            known=self.more.get('moves',{})
            m=[x for x in mine if x and known.get(x['key'])==sorted(s.get('moves') or {})]
            if len(m)!=1:
                if s.get('moves') and any(x and self.fallen(x) for x in mine):self.note('unsure','whose move this is was not clear')
                return
            mine=m
        if len(mine)!=1 or not mine[0] or not self.fallen(mine[0]):return
        name=mine[0]['name']
        if not [m for m in self.living() if m['key']!=mine[0]['key']]:return self.note('let pass',name+' has fallen, but nobody else can come')
        if self.more.get('stuck') or battle.ready(s) and 'Pokémon' not in battle.labels(s):return self.note('let pass',name+' has fallen, but cannot be switched out')
        return f'{name} has fallen and is out of this run. Switch to another.'

    def used(self,place):
        p=self.book.places.get(place)
        return p and f"{place} is used up: the first one met there was {p['species']} ({p['end']})."

    def ball(self):
        b=self.book
        last=b.others[-1] if b.others else {}
        if not b.now:return self.raid()  # a den's Pokémon is never "encountered"; the place decides
        if b.now[0] or last.get('species')!=b.now[1]:return
        if last['why']=='already owned':return f"You already own {last['species']}, so it is not this place's catch and may not be caught."
        if last['why']=='not the first':
            if last.get('sure') and last['place'] in b.places:return self.used(last['place'])
            return self.note('unsure',f"ball: {last['place']} was only the last place known")
        if last['why']=='place unknown':self.note('unsure','ball: the place is not known')

    def raid(self):
        b=self.book
        if b.others and b.others[-1]['why']=='story':return
        place=b.where()
        if place=='Tower Summit':return  # only the story's own battle is there
        if not place or not b.sure:return self.note('unsure','ball or raid: the place is not known')
        return self.used(place) if place in b.places else None

    def name(self,value):
        """Everyone is called differently, or the words on the screen would not say who fell."""
        if self.on and self.book and any(str(value).strip().casefold()==m['name'].casefold() for m in self.book.mons.values()):
            why=f'Another one of yours is already called {value}.'
            self.note('refused',why)
            return why
