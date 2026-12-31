"""12-31, asked by the owner: a switch in battle was only "Pokémon" and "Press A" on the page, and nothing said who was on the field."""
import json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import screen

def plate(hp,name,level='20',x=134,y=1020):return [[hp,x,y],[name,x+1,y-66],['Lv.',x+211,y-58],[level,x+253,y-62]]
MENU=[['Fight',1730,663],['Pokémon',1730,779],['Bag',1730,895],['Run',1730,1011]]
def battle(*plates,menu=True):
    return dict(text=[t for p in plates for t in p]+(MENU if menu else []),hp_bar_percent=dict(own=100.0),pos=[0,0,0],cursor=['Fight',1730,663] if menu else None)
FIELD=dict(text=[],pos=[5,0,5],cursor=None)
LIST=['Can Battle','Type','60','/','60','Lv. 20','Dash']
def words(p):return [t[0] for t in p]
def ok(k,*a):return [k,list(a),dict(outcome='changed')]

class Switch(unittest.TestCase):
    def setUp(self):
        self.dir=tempfile.TemporaryDirectory();self.addCleanup(self.dir.cleanup)
        d=Path(self.dir.name);(d/'calls.jsonl').write_text('')
        self.f=screen.Feed(d)
        self.f.team={n:dict(name=n,level='20',hp='60/60',percent=False) for n in ('Dash','Oak','Tide')}
        self.oak,self.dash,self.tide=plate('60/60','Oak'),plate('60/60','Dash'),plate('60/60','Tide',x=634,y=1000)
    def play(self,state,code):self.f.row(dict(kind='play',n=1,t=1,reply='Words.\n```python\n'+code+'\n```',state=state))
    def result(self,state,commands,pages):self.f.row(dict(kind='result',n=1,t=2,state=state,result=dict(commands=commands),pages=[[0,0,p] for p in pages]))
    def out(self):
        self.f.show()
        return [p['name'] for p in self.f.s['party'] if p.get('out')]
    def rows(self):return [(r['t'],r['d']) for r in self.f.s['recent']]
    PRESSES=[ok('press','DOWN'),ok('press','A'),ok('wait',24),ok('press','DOWN'),ok('press','A'),ok('pick','Swap Pokémon',None),['battle_wait',[],dict(outcome='commands')]]
    def test_one_row_instead_of_the_presses(self):
        self.play(battle(self.oak),'press("DOWN")\npress("A")\npick("Swap Pokémon")')
        self.assertEqual(self.out(),['Oak'])
        self.assertEqual(self.f.s['now'],dict(k='switch',t='Switch',d=''))
        self.result(battle(self.dash),self.PRESSES,[words(self.oak)+LIST,words(self.oak),['Go! Dash!'],words(self.dash)])
        self.assertEqual(self.rows(),[('Switch','Oak → Dash')])
        self.assertEqual(self.out(),['Dash'])
    def test_named_beforehand_and_then_a_move(self):
        self.play(battle(self.oak),'pick("Pokémon")\nif screen()["cursor"][0]!="Dash": press("DOWN")\npick("Swap Pokémon")')
        self.assertEqual(self.f.s['now']['d'],'Oak → Dash')
        self.result(battle(self.dash),[*self.PRESSES,['move',['Ember'],{}]],[words(self.oak)+LIST,words(self.dash)])
        self.assertEqual([r[0] for r in self.rows()],['Ember','Switch'])
    def test_cut_off_turn_is_filled_in(self):
        self.play(battle(self.oak),'pick("Swap Pokémon")')
        self.result(battle(menu=False),self.PRESSES,[words(self.oak)+LIST,words(self.oak)])
        self.assertEqual(self.rows(),[('Switch','')])
        self.play(battle(self.dash),'move("Ember")')
        self.assertEqual(self.rows(),[('Switch','Oak → Dash')])
    def test_double_battle(self):
        self.play(battle(self.oak,self.tide),'pick("Pokémon")')
        self.assertEqual(self.out(),['Oak','Tide'])
        self.result(battle(self.oak,self.tide),[ok('pick','Pokémon',None)],[words(self.oak)+words(self.tide)+LIST,words(self.tide),words(self.oak)])
        self.assertEqual(self.rows(),[('Pokémon','')])
        self.play(battle(self.oak,self.tide),'pick("Swap Pokémon")')
        self.result(battle(self.dash,self.tide),self.PRESSES,[words(self.oak)+words(self.tide)+LIST,words(self.tide),words(self.dash)+words(self.tide)])
        self.assertEqual(self.rows()[0],('Switch','Oak → Dash'))
        self.assertEqual(self.out(),['Dash','Tide'])
    def test_nobody_is_out_in_the_field(self):
        self.play(battle(self.oak),'move("Ember")')
        self.result(FIELD,[['move',['Ember'],{}]],[])
        self.assertEqual(self.out(),[])
        self.play(FIELD,'press("A")\npick("Pokémon")')
        self.assertEqual(self.f.s['now']['t'],'Press A')
    def test_another_lead_in_the_next_battle_is_no_switch(self):
        self.play(battle(self.oak),'move("Ember")')
        self.result(battle(self.dash),[['move',['Ember'],{}],ok('press','A')],[words(self.oak),words(self.dash)])
        self.assertEqual([r[0] for r in self.rows()],['Press A','Ember'])

class Live(Switch):
    """The same day: a turn lasted 128 seconds, and HP and the switch only came at its end. Now they come with the game's own text."""
    def hp(self,name):return self.f.team[name]['hp']
    def test_hit_and_switch_in_the_middle_of_a_turn(self):
        s=battle(self.oak);s['frame']=100
        self.play(s,'pick("Swap Pokémon")')
        self.f.live(110,120,words(self.oak)+LIST)
        self.f.live(121,130,['Oak, switch out!','Come back!'])
        self.assertEqual(self.out(),['Oak'])
        self.f.live(150,160,['60/60','Dash','Lv.','21'])
        self.assertEqual(self.out(),['Dash'])
        self.f.live(170,180,['31/60','Dash','Lv.','21','The opposing Carkol used Smack Down!'])
        self.assertEqual((self.hp('Dash'),self.f.team['Dash']['level']),('31/60','21'))
    def test_record_of_the_turn_does_not_bring_back_the_old_number(self):
        s=battle(self.oak);s['frame']=100
        self.play(s,'move("Ember")')
        self.f.live(150,160,['20/60','Oak','Lv.','20'])
        late=dict(battle(self.oak),frame=140)
        self.result(late,[['move',['Ember'],dict(state=late)]],[])
        self.assertEqual(self.hp('Oak'),'20/60')
        done=dict(battle(plate('5/60','Oak')),frame=200)
        self.result(done,[['move',['Ember'],dict(state=late)]],[])
        self.assertEqual(self.hp('Oak'),'5/60')
    def test_party_list_and_experience_page(self):
        self.f.live(1,2,['60/60','Oak','Lv.','20','Can Battle','Type','12','/','60','Lv. 20','Oak','7','/','61','Lv. 22','Dash','48','Confirm','/','54','Lv. 18','Tide'])
        self.assertEqual([self.hp(n) for n in ('Oak','Dash','Tide')],['60/60','7/61','60/60'])
        self.f.live(3,4,['Lv. 23','Dash','+310','Lv. 9','Stranger','+4'])
        self.assertEqual((self.f.team['Dash']['level'],self.hp('Dash')),('23','7/61'))
        self.assertNotIn('Stranger',self.f.team)
    def test_box_page_with_loose_words_changes_no_level(self):
        self.f.live(1,2,['Lv. 14','Oak','Lv. 22','Dash','BOX 1'])
        self.assertEqual([self.f.team[n]['level'] for n in ('Oak','Dash')],['20','20'])
    def test_healed_and_battle_over(self):
        self.f.live(1,2,['3/60','Oak','Lv.','20'])
        self.f.live(3,4,['Your Pokémon should be all better now!'],now=1)
        self.assertEqual(self.hp('Oak'),'60/60')
        self.assertEqual(self.out(),['Oak'])
        self.f.poll();self.f.show()
        self.assertEqual(self.out(),[])
        self.f.live(5,6,['3/60','Oak','Lv.','20'])
        self.f.live(7,8,['POKÉDEX','BAG','SAVE'])
        self.assertEqual(self.f.out,())
    def test_restarted_game_counts_frames_from_the_beginning(self):
        self.f.live(90000,90010,['3/60','Oak','Lv.','20'])
        self.f.live(50,60,['Hello.'])
        self.assertEqual(self.f.seen,{})
        self.result(dict(FIELD,frame=100),[],[])
        self.assertEqual(self.out(),[])   # race1 a 1194: Sage stayed lit in the stadium lobby

    def test_after_a_loss(self):
        s=battle(self.oak);s['frame']=100
        self.play(s,'move("Ember")')
        self.f.live(110,120,['0/60','Oak','Lv.','20'])
        self.f.live(121,130,['Oak fainted!'],now=1)
        self.f.live(131,140,LIST,now=1)
        chosen=dict(text=[['Can Battle',9,9]],pos=[0,0,0],cursor=None,frame=150)
        self.result(chosen,[['move',['Ember'],{}]],[])
        self.f.poll()
        self.assertEqual(self.out(),[])
        self.play(chosen,'press("DOWN")\nif screen()["cursor"][0]=="Dash":\n    press("A")\n    pick("Swap Pokémon")')
        self.assertEqual(self.f.s['now']['d'],'Oak → Dash')
        self.f.live(200,210,words(self.dash))
        self.result(dict(battle(self.dash),frame=300),self.PRESSES,[LIST,['Go! Dash!'],words(self.dash)])
        self.assertEqual(self.rows()[0],('Switch','Oak → Dash'))

    def test_eternatus_is_in_the_box_before_the_book_knows_it(self):
        """race1 b 2437: the story goes on at once, without a word about the Box, and the book only hears of it when it joins the team."""
        def boxed():
            self.f.show();return [(m['name'],m['dex']) for m in self.f.s['boxed']]
        self.result(FIELD,[],[['This is it! Hurry, Ace! Try to catch Eternatus NOW!']])
        self.assertEqual(boxed(),[])
        self.result(FIELD,[],[['Wyndon','Three days later...']])
        self.assertEqual(boxed(),[('Eternatus',890)])
        (Path(self.dir.name)/'ledger.json').write_text(json.dumps(dict(mons=dict(k=dict(name='Nova',species='Eternatus')))))
        self.assertEqual(boxed(),[('Nova',890)])
    def test_no_eternatus_after_a_closed_game(self):
        self.result(FIELD,[],[['This is it! Hurry, Ace! Try to catch Eternatus NOW!']])
        self.result(FIELD,[],[['Head for the roof of Hammerlocke Stadium!']])
        self.f.show();self.assertEqual(self.f.s['boxed'],[])

class Line(unittest.TestCase):
    def test_pages_of_both_lanes_and_a_lost_line(self):
        import duo_screen,time
        text="==> lane-a/pages.jsonl <==\n[1, 2, [\"x\"]]\n\n==> lane-b/pages.jsonl <==\nbroken\n[3, 4, [\"y\"]]\n"
        p=duo_screen.Pages(['printf','%s',text]);self.addCleanup(p.close)
        got=[]
        class F:
            def __init__(self,k):self.k=k
            def live(self,*a):got.append((self.k,*a))
        for _ in range(50):
            p.give(dict(a=F('a'),b=F('b')))
            if len(got)>1:break
            time.sleep(.05)
        self.assertEqual(got,[('a',1,2,['x']),('b',3,4,['y'])])
        self.assertTrue(p.thread.is_alive())
    def test_strategy_times_are_numbered(self):
        import duo_screen
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'a').mkdir();(root/'race.json').write_text('{}')
            (root/'a/calls.jsonl').write_text(json.dumps(dict(kind='strategy',n=5,t=1,thought='x'))+'\n')
            with patch.object(duo_screen.race,'names',return_value=dict(a='Opus 5.6',b='x')):f=duo_screen.Feed(root/'a')
            f.poll()
            lane=dict(strategy={});f.numbered(lane);self.assertEqual(lane['strategy']['number'],2)
            f.row(dict(kind='strategy',n=9,t=2,thought='y'))
            f.numbered(lane);self.assertEqual(lane['strategy']['number'],2)
            f.numbered({});f.numbered(lane);self.assertEqual(lane['strategy']['number'],3)
if __name__=='__main__':unittest.main()
