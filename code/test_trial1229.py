"""Three faults of the 12-29 trial (air3). The bytes and positions were read from the running game (fix1229). No game, no model."""
import base64,json,tempfile,unittest,zlib
from pathlib import Path
from unittest.mock import patch
import player,rules,screen,travel
from test_roster import ACE,HUGS,SNAP,Records
from workshop import put

# The six records of the party being played (6 x 0x290) and the save's copy (6 x 0x158), after deposits made in the game itself.
# Saved: Ace Hugs Jet Ruckus Ash Snap. One: Hugs to a Box. Two: then Ace as well. Three: then Hugs taken back.
MEASURED=dict(
    one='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',
    two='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',
    three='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',
)

class Bytes:
    def __init__(self,blob):
        raw=zlib.decompress(base64.b64decode(blob))
        self.live,self.saved=raw[:6*rules.STEP],raw[6*rules.STEP:]
    def rd(self,a,n):
        data={rules.HEAP+rules.LIVE:self.live,rules.HEAP+rules.PARTY:self.saved}.get(a,b'')
        return data[:n].ljust(n,b'\0')

def keeper(case,game):
    tmp=tempfile.TemporaryDirectory()
    case.addCleanup(tmp.cleanup)
    k=rules.Keeper(game,Path(tmp.name))
    k.start(dict(run='x',on=True,turn=1,place=None))
    k.book.armed=True  # well under way: it has had balls
    k.read_party()
    return k

class Holes(unittest.TestCase):
    """A deposit leaves its hole where the member was, not at the end, and the party was then unreadable for the rest of the run."""
    def names(self,blob):
        k=keeper(self,Bytes(MEASURED[blob]))
        self.assertTrue(k.live,k.events)
        self.assertNotIn('unsure',[e['what'] for e in k.events])
        return [m['name'] for m in k.party]
    def test_one_from_the_middle(self):self.assertEqual(self.names('one'),['Ace','Jet','Ruckus','Ash','Snap'])
    def test_the_lead_too(self):self.assertEqual(self.names('two'),['Jet','Ruckus','Ash','Snap'])
    def test_taken_back_into_another_place(self):self.assertEqual(self.names('three'),['Hugs','Jet','Ruckus','Ash','Snap'])
    def test_a_death_after_a_deposit_counts_before_the_next_save(self):
        empty=bytes(8)+rules.crypt(bytes(0x140),0)+rules.crypt(bytes(16),0)
        from audit_rules import pack
        dead=pack('Snap',834,45,0,124)
        k=keeper(self,Records([ACE,HUGS,SNAP],[ACE,empty,dead]))
        self.assertEqual([f['name'] for f in k.book.fallen],['Snap'])

GREETING=['Hello, and welcome to the Pokémon Center.','Would you like to rest your Pokémon?']
def at(frame,pos):return dict(frame=frame,pos=list(pos),text=[],cursor=None)

class Door(unittest.TestCase):
    """Spikemuth lies so close to the origin that leaving its Center looked like walking. The room's name stayed outdoors."""
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.pages=[]
        events=lambda since:([p for p in self.pages if p[1]>since],[])
        for p in (patch.object(travel,'WALLS',Path(tmp.name)/'walls.json'),patch('host.events',events)):
            p.start()
            self.addCleanup(p.stop)
        self.place=lambda frame,pos:travel.attach(at(frame,pos))['place']

    def visit(self):
        self.place(6023,[3287,0,3046])
        self.place(6205,[3243,5,2457])
        self.place(6302,[1030,2,1380])
        self.place(7303,[998,2,870])
        self.pages.append([7370,7389,GREETING])

    def test_outside_again(self):
        self.visit()
        self.assertEqual(self.place(8482,[998,2,870]),'Pokémon Center')
        self.assertEqual(self.place(8549,[1109,2,1397]),'Pokémon Center')
        self.assertEqual(self.place(8716,[3285,0,2487]),'unknown')
        self.pages.append([9000,9060,['Spikemuth']])
        self.assertEqual(self.place(9100,[3400,0,2600]),'Spikemuth')

    def test_out_in_the_same_command_as_the_greeting(self):
        self.visit()
        self.assertEqual(self.place(8716,[3285,0,2487]),'unknown')

    def test_banner_between_greeting_and_exit(self):
        self.visit()
        self.pages.append([8670,8700,['Spikemuth']])
        import race_progress
        outside=travel.attach(at(8716,[3285,0,2487]))
        self.assertEqual(outside['place'],'Spikemuth')
        self.assertEqual(list(race_progress.arrivals(outside,{})),[(8716,'Spikemuth')])
        self.assertEqual(self.place(9100,[3400,0,2600]),'Spikemuth')

    def test_banner_before_greeting_stays_behind(self):
        self.visit()
        self.pages.insert(0,[7310,7340,['Wedgehurst']])
        self.assertEqual(self.place(8716,[3285,0,2487]),'unknown')
        self.assertEqual(self.place(9100,[3400,0,2600]),'unknown')

class Strip(unittest.TestCase):
    """The strip under each game knew only what the screen had shown: a battle's order, and the HP from before a heal."""
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder=Path(tmp.name)
        put(self.folder/'ledger.json',dict(mons={}))
        self.feed=screen.Feed(self.folder)

    def rows(self,names,hp=100):return [dict(name=n,level=40,hp=hp,max_hp=100) for n in names]
    def command(self,name,value):
        self.feed.row(dict(kind='result',n=1,state={},result=dict(commands=[[name,[],value]])))
    def battle_list(self,rows):
        text=[['Can Battle',1020,32]]
        for i,(name,hp) in enumerate(rows):
            y=135+144*i
            text+=[[name,361,y],['Lv. 40',546,y+68],[str(hp),274,y+67],['/',270,y+67],['100',335,y+67]]
        self.feed.row(dict(kind='result',n=2,state=dict(text=text,cursor=None,pos=[0,0,0]),result=dict(commands=[])))
    def strip(self):return [(p['name'],p['hp']) for p in self.feed.s['party']]
    def game(self,state,party,saved):
        player.strip(self.folder,dict(strip=dict(party=party,saved=saved)),state)
        self.feed.show()
    FIELD=dict(text=[],cursor=None,pos=[5,0,5])
    FIGHT=dict(text=[],cursor=['Fight',1,1],pos=[0,0,0])

    def test_equal_names_keep_their_slots(self):
        names=['Ace','Egg','Jet','Egg','Ace','Snap']
        rows=[dict(p,hp=i+1) for i,p in enumerate(self.rows(names))]
        expected=[(n,f'{i+1}/100') for i,n in enumerate(names)]
        self.game(self.FIELD,rows,names)
        self.assertEqual(self.strip(),expected)
        self.command('party',dict(party=rows))
        self.assertEqual(self.strip(),expected)

    def test_full_battle_list_replaces_missing_member(self):
        self.command('party',dict(party=self.rows('ABCDEF')))
        self.battle_list([(n,70) for n in 'GABDEF'])
        self.assertEqual(self.strip(),[(n,'70/100') for n in 'ABGDEF'])
        self.assertIn('C',self.feed.box)

    def test_feed_open_before_first_play_waits_for_result(self):
        self.feed.row(dict(kind='play',n=1,t=1,reply=''))
        with patch('player.time.time_ns',return_value=1500000000):
            player.strip(self.folder,dict(strip=dict(party=self.rows(['Ace']),saved=['Ace'])),self.FIELD)
        self.feed.show()
        self.assertEqual(self.strip(),[])
        self.feed.row(dict(kind='result',n=1,t=2,result=dict(commands=[
            ['party',[],dict(party=self.rows(['Ace'],30))]])))
        self.assertEqual(self.strip(),[('Ace','100/100')])

    def test_replay_applies_record_after_its_commands_only(self):
        (self.folder/'calls.jsonl').touch()
        with patch('player.time.time_ns',return_value=1500000000):
            player.strip(self.folder,dict(strip=dict(party=self.rows(['Ace']),saved=['Ace'])),self.FIELD)
        self.feed=screen.Feed(self.folder)
        for t,expected in [(1,30),(2,100),(3,30)]:
            self.feed.row(dict(kind='result',n=t,t=t,result=dict(commands=[
                ['party',[],dict(party=self.rows(['Ace'],30))]])))
            self.assertEqual(self.strip(),[('Ace',f'{expected}/100')])

    def test_failed_replace_cannot_repeat_a_record(self):
        self.game(self.FIELD,self.rows(['Ace']),['Ace'])
        with patch.object(Path,'replace',side_effect=PermissionError) as replace:
            player.strip(self.folder,{},self.FIGHT)
            replace.assert_called_once()
        self.battle_list([('Ace',30)])
        self.feed.show()
        self.assertEqual(self.strip(),[('Ace','30/100')])
        self.feed.keep()
        self.feed=screen.Feed(self.folder)
        self.assertEqual(self.strip(),[('Ace','30/100')])
        self.game(self.FIELD,self.rows(['Ace']),['Ace'])
        self.assertEqual(self.strip(),[('Ace','100/100')])

    def test_a_battle_does_not_reorder_the_party(self):
        self.command('party',dict(returned=dict(party=self.rows(['Ace','Hugs','Jet']))))
        self.battle_list([('Jet',60),('Ace',100),('Hugs',90)])
        self.assertEqual(self.strip(),[('Ace','100/100'),('Hugs','90/100'),('Jet','60/100')])

    def test_the_games_own_records_overrule_what_was_last_seen(self):
        self.command('party',dict(returned=dict(party=self.rows(['Jet','Ace','Hugs'],60))))
        self.game(self.FIELD,self.rows(['Ace','Hugs','Jet']),['Ace','Hugs','Jet'])
        self.assertEqual(self.strip(),[('Jet','100/100'),('Ace','100/100'),('Hugs','100/100')])  # order: the list was seen later than that save
        self.game(self.FIELD,self.rows(['Jet','Ace','Hugs']),['Jet','Ace','Hugs'])
        self.game(self.FIELD,self.rows(['Ace','Hugs','Jet']),['Ace','Hugs','Jet'])       # saved again in another order
        self.assertEqual([n for n,_ in self.strip()],['Ace','Hugs','Jet'])

    def test_one_put_in_a_box_leaves_the_strip(self):
        self.command('party',dict(returned=dict(party=self.rows(['Ace','Hugs','Jet']))))
        put(self.folder/'ledger.json',dict(mons={n:dict(name=n,species='Bewear') for n in ('Ace','Hugs','Jet')}))
        put(self.folder/'fallen.json',dict(names=['Ace']))
        self.game(self.FIELD,self.rows(['Hugs','Jet']),['Ace','Hugs','Jet'])
        self.assertEqual([n for n,_ in self.strip()],['Hugs','Jet'])
        self.assertEqual([m['name'] for m in self.feed.s['fallen']],['Ace'])

    def test_in_a_battle_the_screen_is_the_newer_word(self):
        self.command('party',dict(returned=dict(party=self.rows(['Ace'],30))))
        self.game(self.FIGHT,self.rows(['Ace']),['Ace'])
        self.assertEqual(self.strip(),[('Ace','30/100')])

    def test_unreadable_records_leave_no_old_word(self):
        self.game(self.FIELD,self.rows(['Ace']),['Ace'])
        player.strip(self.folder,{},self.FIELD)
        self.command('party',dict(returned=dict(party=self.rows(['Ace'],30))))
        self.assertEqual(self.strip(),[('Ace','30/100')])

    def test_the_device_sends_the_strip_from_the_records(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        k=keeper(self,Records([ACE,HUGS,SNAP],[HUGS,ACE]))
        self.assertEqual(k.report()['strip'],dict(party=[dict(name='Ace',level=45,hp=140,max_hp=140),dict(name='Hugs',level=45,hp=142,max_hp=142)],
                                                  saved=['Ace','Hugs','Snap']))

if __name__=='__main__':unittest.main()
