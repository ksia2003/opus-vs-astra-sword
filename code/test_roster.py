"""The team and Box shown and told come from the book of the run (air2, 12-27). Recorded names. No game, no model."""
import json,tempfile,unittest
from pathlib import Path
import rules,screen,strategy
from audit_rules import pack
from workshop import put

PARTY=['Ace','Hugs','Jet','Ruckus','Ash','Snap']
MONS={'Ace':'Cinderace','Snap':'Drednaw','Spade':'Bunnelby','Frost':'Vanillite','Jet':'Skuntank','Ash':'Coalossal','Volt':'Electrike',
      'Puff':'Swirlix','Beacon':'Lanturn','Ruckus':'Scraggy','Wick':'Vulpix','Hugs':'Bewear'}
# What page.json had: no species for Ruckus and Puff, and a Rookidee that was never there.
PAGE=dict(team={n:dict(name=n,level='40',hp='9/9') for n in PARTY},species={n:s for n,s in MONS.items() if n not in ('Ruckus','Puff')},
          box=['Rookidee','Spade','Volt','Frost','Wick','Puff','Beacon'],map=None)
BOXED={'Spade','Volt','Frost','Wick','Puff','Beacon'}

class Book(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder=Path(tmp.name)
        put(self.folder/'page.json',PAGE)
        put(self.folder/'fallen.json',dict(names=['Spade','Beacon']))
    def book(self):put(self.folder/'ledger.json',dict(mons={str(i):dict(name=n,species=s) for i,(n,s) in enumerate(MONS.items())}))
    def test_the_screen(self):
        self.book()
        s=screen.Feed(self.folder).s
        self.assertEqual([p['dex'] for p in s['party']],[screen.DEX[MONS[n]] for n in PARTY])
        self.assertEqual({m['name']:m['dex'] for m in s['boxed']},{n:screen.DEX[MONS[n]] for n in BOXED-{'Spade','Beacon'}})
    def test_the_strategy_sheet(self):
        self.book()
        sheet=strategy.inventory(self.folder,dict(party=[dict(name=n,level=40) for n in PARTY],bag={}))
        self.assertEqual({m['name']:m['species'] for m in sheet['team']+sheet['box']},MONS)
        self.assertEqual({m['name'] for m in sheet['box']},BOXED)
    def test_without_a_book_as_before(self):
        s=screen.Feed(self.folder).s
        self.assertIn('Rookidee',[m['name'] for m in s['boxed']])

def live(entry):
    """The record of the game being played: the same data, level and HP limit further along."""
    return (entry[:0x148].ljust(rules.STATS,b'\0')+entry[0x148:]).ljust(rules.STEP,b'\0')

class Records:
    """The save's copy of the party and the party being played, as on the PC (12-27)."""
    def __init__(self,saved,now):self.saved,self.now=saved,now
    def rd(self,a,n):
        data={rules.HEAP+rules.PARTY:b''.join(self.saved),rules.HEAP+rules.LIVE:b''.join(map(live,self.now))}.get(a,b'')
        return data[:n].ljust(n,b'\0')

ACE,HUGS,SNAP=(pack(n,d,45,h,h) for n,d,h in (('Ace',815,140),('Hugs',760,142),('Snap',834,124)))

class Live(unittest.TestCase):
    def read(self,saved,now):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        k=rules.Keeper(Records(saved,now),Path(tmp.name))
        k.start(dict(run='x',on=True,turn=1,place=None))
        k.book.armed=True  # well under way: it has had balls
        k.read_party()
        return k
    def test_what_happened_since_the_save_counts(self):
        ace=pack('Ace',815,47,0,145)
        k=self.read([ACE,HUGS],[ace,HUGS])
        self.assertEqual([(m['name'],m['level'],m['hp']) for m in k.party],[('Ace',47,0),('Hugs',45,142)])
        self.assertEqual([f['name'] for f in k.book.fallen],['Ace'])
    def test_someone_put_away_or_taken_in_since_the_save(self):
        self.assertEqual([m['name'] for m in self.read([ACE,HUGS,SNAP],[ACE,HUGS]).party],['Ace','Hugs'])
        self.assertEqual([m['name'] for m in self.read([ACE],[HUGS,ACE]).party],['Ace','Hugs'])
    def test_a_new_game_before_its_first_save(self):
        self.assertEqual([m['name'] for m in self.read([],[ACE]).party],['Ace'])
    def test_an_emptied_place_is_empty_and_a_damaged_one_is_not(self):
        # What a deposit leaves (measured 12-27): a whole record of nobody, its zeros encrypted.
        empty=bytes(8)+rules.crypt(bytes(0x140),0)+rules.crypt(bytes(16),0)
        self.assertEqual([m['name'] for m in self.read([ACE,HUGS],[ACE,empty]).party],['Ace'])
        # The last record damaged must not read as a party without him.
        torn=HUGS[:100]+b'\1\2'+HUGS[102:]
        self.assertEqual([m['name'] for m in self.read([ACE,HUGS],[ACE,torn]).party],['Ace','Hugs'])
    def test_unreadable_records_fall_back_to_the_save_and_say_so(self):
        k=self.read([ACE],[])
        k.s.now=[b'\7'*rules.SIZE]
        k.read_party()
        self.assertEqual([m['name'] for m in k.party],['Ace'])
        self.assertIn('unsure',[e['what'] for e in k.events])
    def test_a_record_caught_while_written_does_not_bring_back_the_old_copy(self):
        k=self.read([ACE,HUGS],[HUGS])
        k.s.now=[b'\7'*rules.SIZE]
        k.read_party()
        self.assertEqual([m['name'] for m in k.party],['Hugs'])

if __name__=='__main__':unittest.main()
