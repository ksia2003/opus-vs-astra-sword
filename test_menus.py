"""use_item and swap against the screens recorded in hour7 (turns 98-111) and hour5 (turn 239).
A press shows what the game showed after the same press on the same screen, at the recorded frames, half drawn pages included."""
import gzip,json,sys,unittest
from pathlib import Path
from unittest.mock import patch,Mock
import host,menus,replay,safety
from test_link import Fake

with gzip.open(Path(__file__).parent/'menus-recorded.json.gz','rt') as f:RECORDED=json.load(f)

def scene(panes,frame):
    rows=[dict(name=n,of=o,x=x,y=y,w=w,h=h,text=t,kind='text' if t else 'picture',alpha=255) for n,o,x,y,w,h,t in panes]
    return host.describe(rows,None,[5,0,5],frame)

class Bag(Fake):
    """The recorded menus as a graph. blink: unreadable frames in every 40, as the menus are."""
    def __init__(self,run='hour7',blink=0,deaf=()):
        super().__init__()
        self.steps=[[k,rows] for k,rows in RECORDED[run]]
        self.before=[('field',None,[],'',[])]+[self.end(rows) for _,rows in self.steps[:-1]]
        self.at,self.since,self.rows=self.before[0],0,[[0,[]]]
        self.blink=blink
        self.deaf=list(deaf)
        self.pressed=[]
        self.f=1000
    def end(self,rows):
        marks=[self.mark(scene(p,0)) for _,p in rows]
        return next((m for m in reversed(marks) if m[0]),('field',None,[],'',[]))
    def mark(self,s):return (*menus.mark(s),menus.stock(s)) if menus.kind(s) else (None,)
    def screen(self):
        gone=self.f-self.since
        shown=[p for at,p in self.rows if at<=gone]
        panes=shown[-1] if shown else self.old
        if self.blink and self.f%40<self.blink:panes=[]
        return scene(panes,self.f)
    def wr(self,a,d):
        if d!=bytes(8):
            key=replay.KEYS[int.from_bytes(d,'little')]
            self.pressed.append(key)
            if len(self.pressed) in self.deaf:return True
            fits=[i for i,(k,_) in enumerate(self.steps) if k==key]
            pick=next((i for i in fits if self.before[i]==self.at),None)
            if pick is None:pick=next((i for i in fits if self.before[i][:2]==self.at[:2]),None)
            if pick is None and key=='B' and self.at[0]=='bag':pick=next(i for i in fits if self.before[i][0]=='bag')
            if pick is None and key=='B' and self.at[0]=='menu':
                self.old,self.at,self.rows,self.since=[],('field',None,[],'',[]),[[0,[]]],self.f+3
                return True
            if pick is None:raise AssertionError(f'{key} was never recorded on {self.at[:2]}')
            shown=[p for at,p in self.rows if at<=self.f-self.since]
            self.old=shown[-1] if shown else []
            self.rows=self.steps[pick][1]
            self.at=self.end(self.rows)
            self.since=self.f+3
        return True

def play(code,**kw):
    bag=Bag(**kw)
    g=host.Game(bag)
    g.raw=bag.screen
    g.keyboard=lambda:0
    with patch.dict(sys.modules,sw=replay.sw),patch('host.events',lambda since:([],[])),patch('travel.track'),patch('travel.attach',lambda s:s):
        return bag,g.execute(code)

class Menus(unittest.TestCase):
    def test_recorded_heal(self):
        for blink in (0,6,12):
            bag,r=play('r=use_item("Potion",["Rivet","Bandit"])\nprint(r["outcome"],[(u["name"],u["hp"],u["left"]) for u in r["used"]],r["left"])',blink=blink)
            self.assertNotIn('error',r)
            self.assertEqual(r['printed'],"done [('Rivet', [43, 63], 7), ('Bandit', [43, 63], 6)] 6\n",(blink,bag.pressed))
            self.assertEqual(bag.pressed,'X RIGHT A A A DOWN DOWN A A DOWN DOWN A A B B B'.split())
            self.assertEqual(bag.at[0],'field')
            self.assertEqual(len(r['commands']),1)
    def test_other_row_and_message(self):
        bag,r=play('r=use_item("super potion","Snapper")\nprint(r["outcome"],r["used"])')
        self.assertIn("'hp': [11, 49], 'max_hp': 49, 'left': 13",r['printed'])
        self.assertIn('restored by 38 points.',r['printed'])
        self.assertEqual(bag.pressed,'X RIGHT A DOWN DOWN A A DOWN DOWN DOWN A A B B B'.split())
    def test_same_pokemon_twice(self):
        bag,r=play('r=use_item("Potion",["Cinder","Cinder"])\nprint([u["hp"] for u in r["used"]],r["left"])',run='hour5')
        self.assertEqual(r['printed'],'[[30, 50], [50, 64]] 8\n')
    def test_recorded_swap(self):
        for blink in (0,6,12):
            bag,r=play('r=swap("Cinder","Bandit")\nprint(r["outcome"],r["order"])',blink=blink)
            self.assertEqual(r['printed'],"done ['Bandit', 'Acorn', 'Rivet', 'Snapper', 'Cinder', 'Saffron']\n",r)
            self.assertEqual(bag.pressed,'X A Y DOWN DOWN DOWN DOWN A B B'.split())
    def test_swap_confirms_under_the_question_guard(self):
        # Live turns run protected: "Which Pokémon do you want to swap with?" stopped every swap on its A (night1, gym4, air2).
        with patch.object(host.Game,'protect',True):
            for blink in (0,6,12):
                bag,r=play('r=swap("Cinder","Bandit")\nprint(r["outcome"],r.get("reason"))',blink=blink)
                self.assertEqual(r['printed'],'done None\n',r)
                self.assertEqual(bag.pressed,'X A Y DOWN DOWN DOWN DOWN A B B'.split())
            bag,r=play('r=use_item("Potion",["Rivet","Bandit"])\nprint(r["outcome"],r.get("reason"))')
            self.assertEqual(r['printed'],'done None\n',r)
    def test_half_drawn_second_look_is_looked_at_again(self):
        """12-27 under load: the helper had read "Which Pokémon will you use it on?" and the look before its A caught the
        arrow before it sat on a row. Nothing is pressed on such a page; it is read again."""
        ask=['Which Pokémon will you use it on?',1412,908]
        names=[['Back',1989,1057],['YOUR MONEY',1608,37],ask,['Lv. 17',548,263],['Cinder',363,195],['42',276,262],['/',272,262],['53',337,262]]
        whole=dict(frame=10,pos=[5,0,5],text=names,cursor=['Cinder',363,195])
        half=dict(whole,cursor=['P_cursor_00',120,190])
        for helper,looks,sent in (('using_item',[half,half,whole,whole],1),('using_item',[half]*8,0),(None,[half,whole],0)):
            g=host.Game(Fake())
            g.protect=True
            if helper:setattr(g,helper,True)
            seen=list(looks)
            g.read=lambda:dict(seen.pop(0) if len(seen)>1 else seen[0])
            g.frames=lambda n:None
            g.send=Mock()
            with patch('travel.track'),patch('travel.attach',lambda s:s):
                if sent:g.action('press','A')
                else:
                    with self.assertRaisesRegex(safety.Stale,'visible choice'):g.action('press','A')
            self.assertEqual(g.send.call_count,sent,(helper,looks))
    def test_one_digit_hp(self):
        # hour8 turn 33: with 8/53 the numbers are set closer together, and Snapper was "not in the party".
        # Rows of 68/68 and 8/53 as read there. 102/102 is the same rule one digit further, not yet seen.
        rows=[['Lv. 22',548,263],['Bandit',363,195],['68',276,262],['/',272,262],['68',337,262],
              ['Lv. 21',548,695],['Snapper',363,627],['8',276,694],['/',248,694],['53',313,694],
              ['Lv. 40',548,839],['Cinder',363,771],['102',276,838],['/',296,838],['102',361,838]]
        self.assertEqual([(m['name'],m['hp'],m['max_hp']) for m in menus.team(dict(text=rows))],
                         [('Bandit',68,68),('Snapper',8,53),('Cinder',102,102)])
    def test_quiet_frames_before_it_do_not_count(self):
        # hour8 turn 34: two presses that did nothing left 20 of the 210 quiet frames, and the opening menu took them.
        for before in (150,170,185):
            for blink in (0,12):
                bag,r=play(f'wait({before})\nr=use_item("Potion",["Rivet","Bandit"])\nprint(r["outcome"],r.get("reason"))',blink=blink)
                self.assertEqual(r.get('printed'),'done None\n',(before,blink,r.get('error')))
    def test_standing_still_is_still_noticed(self):
        bag,r=play('for i in range(9):wait(60)\nprint("never")')
        self.assertIn('No new position',r['error'])
    def test_ignored_press_is_repeated_once(self):
        bag,r=play('print(swap("Cinder","Bandit")["outcome"])',deaf=[2])
        self.assertEqual(r['printed'],'done\n')
        self.assertEqual(bag.pressed,'X A A Y DOWN DOWN DOWN DOWN A B B'.split())
    def test_nothing_is_used_when_the_choice_is_not_there(self):
        # The recording has one pocket. RIGHT does nothing there, so the search over the pockets ends with it (since 12-30).
        bag,r=play('r=use_item("Hyper Potion","Rivet")\nprint(r["outcome"],r["reason"],r["items"])',deaf=[4,5])
        self.assertIn('stopped Hyper Potion was not found in any Bag pocket with usable items',r['printed'])
        self.assertIn("'Potion': 8",r['printed'])
        self.assertEqual([k for k in bag.pressed if k!='RIGHT'],'X A B B'.split())
        bag,r=play('r=use_item("Potion","Pikachu")\nprint(r["outcome"],r["reason"],r["used"])')
        self.assertIn('stopped Pikachu is not in the party. []',r['printed'])
        self.assertNotIn('Use this item',str(bag.at))
        self.assertEqual(bag.pressed,'X RIGHT A B B'.split())
    def test_not_from_a_battle(self):
        bag=Bag()
        g=host.Game(bag)
        g.raw=lambda:dict(frame=bag.f,pos=[5,0,5],text=[['Fight',1,1]],cursor=['Fight',1,1],hp_bar_percent=dict(own=50))
        g.keyboard=lambda:0
        with patch('travel.track'):r=menus.use_item(g,'Potion','Rivet')
        self.assertEqual(r['outcome'],'unavailable')
        self.assertFalse(bag.pressed)

class Speed(unittest.TestCase):
    def test_x_menu_is_not_speech(self):
        import pace
        scene_=pace.Scene(4)
        for f in range(1,200):scene_.sample(dict(frame=f,pos=[5,0,5],text=[],stick=False))
        menu=next(s for s in (scene(p,0) for _,p in RECORDED['hour7'][0][1]) if menus.kind(s)=='menu')
        self.assertIn(938,[y for _,x,y in menu['text'] if x==960])
        # Unreadable for 3 frames in every 12, then closed.
        rates=[scene_.sample(dict(frame=200+k,pos=[5,0,5],stick=False,**(dict(text=menu['text'],cursor=menu['cursor']) if k<120 and k%12>2 else dict(text=[])))) for k in range(160)]
        self.assertEqual(set(rates),{120})
    def test_speech_still_slows_the_walk_after_it(self):
        import pace
        scene_=pace.Scene(4)
        for f in range(1,200):scene_.sample(dict(frame=f,pos=[5,0,5],text=[],stick=False))
        for f in range(200,230):scene_.sample(dict(frame=f,pos=[5,0,5],text=[['Welcome!',950,918]],stick=False))
        self.assertEqual({scene_.sample(dict(frame=f,pos=[5,0,5],text=[],stick=False)) for f in range(230,350)},{30})

if __name__=='__main__':unittest.main()
