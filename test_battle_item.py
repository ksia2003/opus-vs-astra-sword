"""use_item from the battle command screen, against the screens recorded in gym4 (b 269 Weezing, b 829 Malamar) and night1 (b 1373).
The screens and their rows are recorded. The moves between them are modelled: rows and pockets wrap round and are remembered, as recorded.
Invented, because never recorded: a Ball's submenu, the "no effect" message, a pocket long enough to scroll."""
import copy,json,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import host,menus,replay,rules,safety,swift,device,bridge
from test_link import Fake

DATA=json.loads((Path(__file__).parent/'battle-recorded.json').read_text())
COMMANDS=['Fight','Pokémon','Bag','Run']
NEEDS_TARGET=('Medicine','Berries')

def put(s,x,y,value):
    for r in s['text']:
        if r[1]==x and r[2]==y:r[0]=value

class Battle(Fake):
    """blink: unreadable frames in every 40, as the menus are. deaf: presses, counted from 1, the game ignores."""
    def __init__(self,case='A',pocket=0,rows=None,cursor='Fight',mode='commands',blink=0,deaf=(),refusal=None,lists=None,target=0,empty=(),length=150,lag=3):
        super().__init__()
        self.d=copy.deepcopy(DATA[case])
        if lists:self.d['lists'].update(lists)
        self.ring=self.d['ring']
        for p in empty:self.d['lists'][p]={None:DATA['empty']['screen']}
        self.pocket=pocket
        self.row={p:0 for p in self.ring}
        for p,name in (rows or {}).items():self.row[p]=list(self.d['lists'][p]).index(name)
        self.cursor=COMMANDS.index(cursor)
        self.mode,self.blink,self.deaf,self.refusal=mode,blink,list(deaf),refusal
        self.target=target
        self.pressed=[]
        self.used=None
        self.f=1000
        self.since=10**9 if mode=='turn' else 0  # a turn put there by the test never ends
        self.length,self.lag=length,lag
        self.old=None

    def name(self):return list(self.d['lists'][self.ring[self.pocket]])[self.row[self.ring[self.pocket]]]
    def listed(self):return copy.deepcopy(self.d['lists'][self.ring[self.pocket]][self.name()])

    def dressed(self,like):
        """A recorded submenu or target screen, with the rows of the pocket and item now open."""
        s=self.listed()
        extra=[r for r in like['text'] if r[0] in ('Use this item','Cancel') or r[1]==1412 or r[0] in ('Confirm','Back')]
        s['text']=[r for r in s['text'] if r[0] not in ('Confirm','Back','Favorite')]+copy.deepcopy(extra)
        s['cursor']=list(like['cursor'])
        return s

    def now(self):
        m=self.mode
        if m=='commands':
            s=copy.deepcopy(self.d['commands'] if 'commands' in self.d else DATA['A']['commands'])
            s['cursor']=next([t,x,y] for t,x,y in s['text'] if t==COMMANDS[self.cursor])
        elif m=='pack':s=self.listed()
        elif m=='item':s=self.dressed(self.d.get('item') or DATA['A']['item'])
        elif m in ('target','message'):
            screens=self.d['target'] or DATA['B']['target']
            s=self.dressed(screens[list(screens)[self.target]])
            # The team of this battle, in the order drawn: Riff, Amp, Ash at the top.
            if m=='message':
                s['text']=[r for r in s['text'] if r[1]!=1412 and r[0] not in ('Confirm','Back')]+[['It won’t have any effect.',1412,908],['Back',1989,1057]]
                s['cursor']=['L_cursor_00',1852,975]
        else:
            s=copy.deepcopy(self.d.get('hud') or DATA['A']['hud'])
            if self.f-self.since>=self.length:
                self.mode='commands'
                return self.now()
        return s

    def screen(self):
        s=self.old if self.f<self.since and self.old else self.now()
        s=dict(copy.deepcopy(s),frame=self.f)
        s.setdefault('pos',[20000,0,20000])
        # Below the first row the arrow bobs sideways, as recorded: no two looks need agree on x.
        if s['cursor'] and s['cursor'][0]=='P_cursor_00':s['cursor'][1]=(996,1018,1004,1013,998,1010,1001)[self.f%7]
        if self.blink and self.mode!='commands' and self.f%40<self.blink:s.update(text=[],cursor=None)
        return s

    def wr(self,a,d):
        if d!=bytes(8):
            key=replay.KEYS[int.from_bytes(d,'little')]
            self.pressed.append(key)
            if len(self.pressed) not in self.deaf and not (self.old and self.f<self.since):  # no input while a menu animates
                self.old=self.now()
                was=self.mode
                self.press(key)
                self.since=self.f+(self.lag if key=='A' and was in ('commands','pack') else 3)
        return True

    def press(self,key):
        m=self.mode
        step={'DOWN':1,'UP':-1}.get(key,0)
        if m=='commands':
            if step:self.cursor=(self.cursor+step)%4
            elif key=='A' and self.cursor==2:self.mode='pack'
            else:raise AssertionError(f'{key} on the command screen at {COMMANDS[self.cursor]}')
        elif m=='pack':
            p=self.ring[self.pocket]
            if step:self.row[p]=(self.row[p]+step)%len(self.d['lists'][p])
            elif key in ('LEFT','RIGHT'):self.pocket=(self.pocket+(1 if key=='RIGHT' else -1))%len(self.ring)
            elif key=='A' and self.name():self.mode='item'
            elif key=='B':self.mode='commands'
        elif m=='item':
            if key=='B':self.mode='pack'
            elif key=='A':
                if self.ring[self.pocket] in NEEDS_TARGET:self.mode='target'
                else:self.take()
        elif m=='target':
            screens=self.d['target'] or DATA['B']['target']
            if step:self.target=(self.target+step)%len(screens)
            elif key=='B':self.mode='pack'
            elif key=='A':
                if self.refusal=='no effect':self.mode='message'
                else:self.take(list(screens)[self.target])
        elif m=='message' and key=='A':self.mode='target'
        else:raise AssertionError(f'{key} while {m}')

    def take(self,who=None):
        self.used=(self.name(),who)
        self.mode='turn'
        self.cursor=2

def play(code,quick=None,keeper=None,protect=False,events=None,**kw):
    bag=Battle(**kw)
    g=host.Game(bag)
    g.raw=bag.screen
    g.keyboard=lambda:0
    g.protect=protect
    if quick is not None:g.quick=swift.Frames(quick)
    seen=[None]
    def looked():
        seen[0]=bag.screen()
        return seen[0]
    g.raw=looked
    send=g.send
    def checked(*args):
        """What bridge.py does before a button: a fresh look, the same screen and row, then the run's rules."""
        old=seen[0]
        bag.f+=1
        now=bag.screen()
        for _ in range(6):  # the bridge looks again at a page caught between two drawings
            if bridge.unchanged(old,now):break
            bag.f+=2
            now=bag.screen()
        if not bridge.unchanged(old,now):raise safety.Stale('Screen changed before input')
        if keeper and args[0]=='press' and args[1][0].upper() in device.CONFIRM:
            why=keeper.refuse(now)
            if why:raise device.Forbidden(why)
        if quick and args[0]=='press' and args[1][0].upper()=='A' and not safety.message(now) and now.get('cursor') and swift.row(old)!=swift.row(now):
            raise safety.Stale('Selection moved')
        send(*args)
    g.send=checked
    with patch.dict(sys.modules,sw=replay.sw),patch('host.events',events or (lambda since:([],[]))),patch('travel.track'),patch('travel.attach',lambda s:s):
        return bag,g.execute(code)

SHOW='r=use_item({!r},{!r})\nprint(r["outcome"],r.get("item"),r.get("pokemon"),r.get("had"),r.get("reason"),r.get("note"))'
def use(item,pokemon,**kw):
    bag,r=play(SHOW.format(item,pokemon),**kw)
    assert 'error' not in r,(r['error'],bag.pressed,bag.mode)
    return bag,r['printed'],r

class BattleItem(unittest.TestCase):
    def test_x_item_from_every_pocket_row_and_blink(self):
        for pocket in (0,1,2):
            for rows in ({},{'Medicine':'Hyper Potion','Poké Balls':'Net Ball','Battle Items':'X Sp. Atk'}):
                for blink in (0,12):
                    bag,out,_=use('X Sp. Atk',None,pocket=pocket,rows=rows,blink=blink)
                    self.assertEqual(bag.used,('X Sp. Atk',None),(pocket,rows,blink,out))
                    self.assertEqual(out,'commands X Sp. Atk None 3 None None\n')

    def test_one_command_and_exact_presses(self):
        bag,out,r=use('X Attack','Amp',pocket=0,rows={'Medicine':'Super Potion'})
        self.assertEqual(bag.pressed,'DOWN DOWN A RIGHT RIGHT A A'.split())
        self.assertIn('The game did not ask for a Pokémon.',out)
        self.assertEqual([c[0] for c in r['commands']],['use_item'])

    def test_named_pokemon_and_remembered_target(self):
        for blink in (0,12):
            for start in (0,2):
                bag,out,_=use('hyper potion','Ash',case='B',rows={'Medicine':'Burn Heal'},blink=blink,cursor='Bag',target=start)
                self.assertEqual(bag.used,('Hyper Potion','Ash'),(blink,start,bag.pressed))
                self.assertTrue(out.startswith('commands Hyper Potion Ash '),out)

    def test_bag_already_open(self):
        bag,out,_=use('Cheri Berry','Ash',case='C',mode='pack',pocket=1)
        self.assertEqual(bag.used,('Cheri Berry','Ash'))

    def test_messages_and_hp_come_back(self):
        def events(since):
            return [[since+100,since+130,['You used an X Attack.']],[since+240,since+270,['Ace’s Attack rose sharply!']]],[[since+300,dict(own=61.0)]]
        bag,r=play('r=use_item("X Attack",None)\nprint([p[2] for p in r["pages"]],r["state"]["cursor"][0])',events=events)
        self.assertIn("You used an X Attack.",r['printed'])
        self.assertIn("Bag",r['printed'])
        self.assertIn('pages',r['commands'][0][2])

    def test_missing_item_backs_out(self):
        bag,out,r=use('Max Potion','Ash',pocket=1)
        self.assertIn('stopped Max Potion None None Max Potion is not in the battle Bag.',out)
        self.assertEqual((bag.mode,bag.used),('commands',None))
        self.assertNotIn('A',bag.pressed[3:])
        self.assertEqual(sorted(r['commands'][0][2]['items']),['Battle Items','Medicine','Poké Balls'])

    def test_only_one_pocket(self):
        for blink in (0,12):
            bag,out,_=use('Max Potion','Ash',case='B',blink=blink)
            self.assertIn('stopped Max Potion None None Max Potion is not in the battle Bag.',out)
            self.assertEqual((bag.mode,bag.used),('commands',None),bag.pressed)

    def test_part_of_a_name_is_not_the_item(self):
        bag,out,_=use('Potion','Ash')
        self.assertIn('Potion is not in the battle Bag',out)
        self.assertEqual(bag.used,None)

    def test_unlisted_pokemon_backs_out(self):
        bag,out,_=use('Super Potion','Pikachu',case='B')
        self.assertIn('Pikachu is not in the party.',out)
        self.assertEqual((bag.mode,bag.used),('commands',None))
        self.assertEqual(bag.pressed,'DOWN DOWN A B'.split())

    def test_item_that_asks_without_a_name_backs_out(self):
        bag,out,_=use('Super Potion',None,case='B')
        self.assertIn('asks which Pokémon it is for',out)
        self.assertEqual((bag.mode,bag.used),('commands',None))

    def test_no_effect_backs_out_with_the_words(self):
        bag,out,_=use('Super Potion','Amp',case='B',refusal='no effect')
        self.assertIn('The game did not take it: It won’t have any effect.',out)
        self.assertEqual((bag.mode,bag.used),('commands',None))

    def test_ignored_press_is_repeated_once(self):
        for deaf in range(1,8):
            bag,out,_=use('X Attack',None,deaf=[deaf])
            self.assertEqual(bag.used,('X Attack',None),(deaf,bag.pressed,out))

    def test_long_pocket_is_walked_down(self):
        base=DATA['B']['lists']['Medicine']['Revive']
        names=['Potion','Antidote','Revive','Super Potion','Burn Heal','Full Heal','Max Potion']
        lists={}
        for i,name in enumerate(names):
            # Six rows on screen at most: the list scrolls with the arrow.
            top=max(0,i-5)
            s=copy.deepcopy(base)
            s['text']=[r for r in s['text'] if r[1] not in (1238,1612,1672) and r[1:]!=[1036,848]]+[[name,1036,848]]
            for k,n in enumerate(names[top:top+6]):s['text']+=[[n,1238,256+86*k],['×',1612,256+86*k],['2',1672,256+86*k]]
            s['cursor']=['P_cursor_00',1000,200+86*(i-top)]
            lists[name]=s
        for start in ('Potion','Max Potion','Revive'):
            bag,out,_=use('Max Potion','Ash',case='B',lists=dict(Medicine=lists),rows={'Medicine':start})
            self.assertEqual(bag.used,('Max Potion','Ash'),(start,bag.pressed,out))

    def test_protected_and_fast_path(self):
        fast=json.loads((Path(swift.__file__).parent/'fast-policy.json').read_text())['by_speed']
        for enabled in (None,fast['4'],fast['1']):  # None: protected, fast path off
            for item,who in (('X Attack',None),('Super Potion','Ash')):
                bag,out,_=use(item,who,case='A' if who is None else 'B',quick=enabled,protect=True)
                self.assertEqual(bag.used,(item,who),(enabled,bag.pressed,out))

    def test_bobbing_arrow_on_a_lower_row(self):
        fast=json.loads((Path(swift.__file__).parent/'fast-policy.json').read_text())['by_speed']
        for enabled in (None,fast['4'],fast['1']):
            for pocket in (0,1,2):
                rows={'Medicine':'Super Potion','Poké Balls':'Net Ball','Battle Items':'X Sp. Atk'}
                for item,who,case in (('Super Potion','Ash','B'),('Poké Ball',None,'A')):
                    if case=='B' and pocket:continue
                    bag,out,_=use(item,who,case=case,pocket=pocket,rows={p:n for p,n in rows.items() if p in DATA[case]['ring']},quick=enabled,protect=True)
                    self.assertEqual(bag.used,(item,who),(enabled,pocket,bag.pressed,out))

    def test_empty_pocket(self):
        # Live: after the last X item its pocket stays, with the word Empty and neither rows nor arrow.
        fast=json.loads((Path(swift.__file__).parent/'fast-policy.json').read_text())['by_speed']
        for enabled in (None,fast['4'],fast['1']):
            for pocket in (0,1,2):
                bag,out,_=use('Poké Ball',None,pocket=pocket,empty=['Battle Items'],quick=enabled,protect=True)
                self.assertEqual(bag.used,('Poké Ball',None),(enabled,pocket,bag.pressed,out))
                bag,out,r=use('X Attack',None,pocket=pocket,empty=['Battle Items'],quick=enabled,protect=True)
                self.assertIn('X Attack is not in the battle Bag',out,(enabled,pocket,bag.pressed))
                self.assertEqual(bag.mode,'commands')

    def test_ignored_press_on_the_fast_path(self):
        # Live: the A that opens the Bag, on a command screen which had only just appeared.
        for deaf in range(1,8):
            bag,out,_=use('X Attack',None,deaf=[deaf],cursor='Bag',quick=['dialog','direction','stick'],protect=True)
            self.assertEqual(bag.used,('X Attack',None),(deaf,bag.pressed,out))

    def test_long_item_animation(self):
        # Live: the battle display stood unchanged for 220 frames and more while a Hyper Potion played.
        fast=json.loads((Path(swift.__file__).parent/'fast-policy.json').read_text())['by_speed']
        for length in (150,260,450):
            for enabled in (None,fast['1']):
                bag,out,r=use('X Attack',None,length=length,quick=enabled,protect=True)
                self.assertTrue(out.startswith('commands X Attack '),(length,enabled,out))

    def test_menu_which_opens_late(self):
        # The second A must not give up on the menu, nor fall through onto the page which has just opened.
        fast=json.loads((Path(swift.__file__).parent/'fast-policy.json').read_text())['by_speed']
        for lag in (44,58,62,63,90):
            for enabled in (None,fast['1']):
                bag,out,_=use('Super Potion','Ash',case='B',lag=lag,quick=enabled,protect=True)
                self.assertEqual(bag.used,('Super Potion','Ash'),(lag,enabled,bag.pressed,out))

    def test_protect_still_refuses_the_players_own_A(self):
        bag,r=play('press("A")',protect=True,mode='item')
        self.assertIn('Question',r['error'])
        self.assertFalse(bag.pressed)

    def test_not_started_from_other_battle_screens(self):
        for mode in ('item','target','turn'):
            bag,out,_=use('X Attack',None,mode=mode)
            self.assertIn('unavailable',out,mode)
            self.assertFalse(bag.pressed)

    def test_no_name_outside_a_battle(self):
        # Live: called once more on the Pokedex page after a catch.
        bag,r=play('print(use_item("Ultra Ball",None)["outcome"])',mode='turn')
        self.assertEqual(r.get('printed'),'unavailable\n',r.get('error'))
        import test_menus
        bag,r=test_menus.play('print(use_item("Potion",None)["outcome"])')
        self.assertEqual(r.get('printed'),'unavailable\n',r.get('error'))
        self.assertFalse(bag.pressed)

    def test_swap_is_still_not_for_battle(self):
        for mode in ('commands','pack'):
            bag,r=play('print(swap("Riff","Amp")["outcome"])',mode=mode)
            self.assertEqual(r['printed'],'unavailable\n')
            self.assertFalse(bag.pressed)

class Health(unittest.TestCase):
    def test_half_drawn_number_is_no_change(self):
        # lane b, item1: the HP number reads "/" on every other look.
        bars=dict(own=100.0,opponent=100.0)
        rows=[[f,dict(bars,hp='/' if f%2 else '145/145')] for f in range(10,200)]
        rows+=[[200,dict(bars,hp='/')],[201,dict(bars,own=61.0,hp='/')],[230,dict(bars,own=61.0,hp='88/145')],[231,dict(bars,own=61.0,hp='/')]]
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/'health.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in rows))
            with patch.object(host,'events',lambda since:device.events(since,Path(d))):
                self.assertEqual(host.hp_changes(9),[[201,dict(own=61.0)],[230,dict(hp='88/145')]])
                self.assertEqual(len(device.events(9,Path(d))[1]),3)

class Nuzlocke(unittest.TestCase):
    """The real refusal of rules.py, asked before every A as bridge.py asks it."""
    def keeper(self,why):
        k=rules.Keeper(None)
        k.on=True
        k.book=type('Book',(),dict(now=[False,'Weezing'],places={},others=[dict(species='Weezing',why=why,place='Route 1',sure=True)]))()
        return k

    def test_refused_ball_is_not_thrown(self):
        bag,out,_=use('Poké Ball',None,keeper=self.keeper('already owned'))
        self.assertTrue(out.startswith('refused Poké Ball '),out)
        self.assertIn('You already own Weezing',out)
        self.assertEqual((bag.mode,bag.used),('commands',None))

    def test_allowed_ball_is_thrown(self):
        k=self.keeper('already owned')
        k.book.others=[]
        bag,out,_=use('Net Ball',None,keeper=k)
        self.assertEqual(bag.used,('Net Ball',None),out)

    def test_revive_stays_refused(self):
        bag,out,_=use('Revive','Ash',case='B',keeper=self.keeper('already owned'))
        self.assertIn('would bring back the fallen',out)
        self.assertEqual((bag.mode,bag.used),('commands',None))

if __name__=='__main__':unittest.main()
