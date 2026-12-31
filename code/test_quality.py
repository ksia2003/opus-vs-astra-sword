from unittest import TestCase
from unittest.mock import patch
from pathlib import Path
from types import SimpleNamespace
import host,battle,safety,player
from test_link import Fake

def menu(label="Buy",price="500"):
    return dict(frame=1,pos=[0]*3,text=[['Buy',20,40],['Sell',20,80],[price,200,40]],cursor=[label,20,40 if label=='Buy' else 80])

@patch.dict('sys.modules',sw=SimpleNamespace(AT=dict(buttons=8,stick=16),BTN={'A':1,'DOWN':2,'UP':4}))
class Confirm(TestCase):
    def test_fresh_menu(self):
        for changed in [menu('Sell'),menu(price='501'),dict(menu(),keyboard=7),dict(menu(),cursor=None),dict(menu(),text=[['Fight',20,40]])]:
            g=host.Game(Fake())
            g.read=lambda:changed
            self.assertTrue(g.action('press','A',expected={'token':safety.token(menu())})['withheld'])
            self.assertFalse(g.s.writes)
    def test_pick(self):
        g=host.Game(Fake())
        g.read=menu
        for label,price in [('Use',None),('Buy','600')]:
            self.assertEqual(safety.pick(g,label,price)['outcome'],'inspect')
            self.assertFalse(g.s.writes)
        self.assertEqual(safety.pick(g,'Sell')['outcome'],'inspect')
        self.assertEqual(len(g.s.writes),2)
        self.assertEqual(g.s.writes[0][0],2)
        self.assertEqual(safety.pick(g,'Buy','500')['outcome'],'inspect')
        self.assertEqual(len(g.s.writes),4)
    def test_questions(self):
        for msg in ['Buy','NO','Yes','Switch','Send to a Box','Do you\nwant to?', 'is about to send out']:
            s=dict(menu(),text=[['Hello!',960,905],[msg,100,150]],cursor=['L_cursor_00',1410,995])
            self.assertIsNone(battle.page(s))
            g=host.Game(Fake())
            g.read=lambda:dict(s,next_page=True)
            self.assertFalse(g.advance()['log'])
            self.assertFalse(g.s.writes)
    def test_keyboard(self):
        g=host.Game(Fake())
        g.read=lambda:menu()
        with self.assertRaises(ValueError):g.action('type_name','Name')
        g.read=lambda:dict(menu(),keyboard=10)
        g.action('press','A')
        self.assertFalse(g.s.writes)
    def test_bound(self):
        g=host.Game(Fake())
        r=g.execute("for i in range(100): wait(90)")
        self.assertIn('stopped',r)
        self.assertLess(g.s.f,250)
        self.assertIn('pos',r['state'])
        with patch('safety.time.monotonic',side_effect=[0,1,8.2]):
            p=safety.Progress()
            p.check(menu())
            with self.assertRaises(safety.Stale):p.check(menu())
    def test_current_bars(self):
        def pair(x,w):
            return [dict(kind='picture',name=name,x=u,y=80,h=12,w=v) for name,u,v in [('L_gauge_HP',x,400),('P_body_00',x-200+w/2,w)]]
        parsed=host.describe(pair(400,.1)+pair(1200,300),None,[],1)
        self.assertEqual(parsed['hp_bar_percent'],{'opponent':0,'opponent@1200,80':75})
        self.assertNotIn('fainted',parsed)
        self.assertNotIn('hp_bar_percent',host.describe([],None,[],2))
    def test_watch(self):
        w=Path('watch.ps1').read_text()
        for clause in ['fps -lt 100','low -ge 60','free -lt 2','ram -lt 3','Test-Confirmation $reading8','$room -ge 3','emergency room=$room','PrivateMemorySize64','FreeVirtualMemory','StarRail','Stop-Process -InputObject $game','LARECOMP_FPS=30']:self.assertIn(clause,w)
        self.assertNotRegex(w,r'(?i)\$(?:v|gpu)\s+-(?:gt|ge)')
        for old in ('11264','11776'):self.assertNotIn(old,w)
        self.assertEqual(w.count('run.ps1 link1'),1)
    def test_scope(self):
        g=host.Game(Fake())
        self.assertEqual(g.execute('alias=screen\ndef f():\n global alias\n print(alias()["pos"])\nf()')['printed'].strip(),'[5, 0, 5]')
        self.assertIn('error',g.execute('alias()'))

import travel,tempfile
class Walk(TestCase):
    def setUp(self):
        d=tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        w=patch.object(travel,'WALLS',Path(d.name)/'walls')
        w.start()
        self.addCleanup(w.stop)
        self.g=SimpleNamespace()
        self.pos=[25050,913,52484]
        self.g.read=lambda:dict(frame=100,text=[],pos=self.pos[:])
        self.sent=[]
        def step(k,x,y,n):
            self.sent.append((x,y))
            self.pos[0]+=round(x*18*n)
            self.pos[2]-=round(y*18*n)
            return self.g.read()
        self.g.action=step
    def test_door(self):
        door=next(r for r in travel.nearby(self.pos) if r[1]=='door')
        self.assertEqual(door[2:],[24928,917,52440])
        self.assertEqual(travel.approach(self.g,door[0])['outcome'],'arrived')
        self.assertLess(self.sent[0][1],0)
        self.assertGreater(self.sent[-1][1],0)
        self.assertTrue({'actor','person','item','door'}<={r[0] for r in travel.POINTS})
    def test_obstacle(self):
        self.g.action=lambda *a:self.g.read()
        r=travel.go(self.g,26000,52484)
        self.assertEqual(r['outcome'],'blocked')
        self.assertTrue(travel.walls(self.g.read()))
        self.assertLessEqual(len(r['trail']),4)
        self.pos[1]+=500
        self.assertFalse(travel.walls(self.g.read()))
        dx,dz,o=travel.aim([0,0,0],[500,0],[([200,0,0],160)])
        self.assertNotEqual(o,0)
    def test_transition(self):
        for new in [dict(text=[['Fight',0,0]]),dict(pos=[0,0,0]),dict(pos=[100,0,50]),dict(cursor=['L_cursor_00',0,0])]:
            self.g.action=lambda *a:dict(self.g.read(),**new)
            self.assertEqual(len(travel.go(self.g,26000,52484,True)['trail']),1)
        self.assertEqual(travel.go(self.g,0,0,True,tracker=lambda p:None)['outcome'],'target lost')

class Capture(TestCase):
    def test_complete_frame(self):
        import capture,struct
        with tempfile.TemporaryDirectory() as d,patch.object(capture,'RAW',Path(d)/'field.rgb'):
            capture.RAW.write_bytes(struct.pack('<I',12)+bytes(capture.SIZE-4)+b'part')
            self.assertEqual(capture.read()[0],12)
            self.assertIsNone(capture.read(1))

class Gate(TestCase):
    def test_narrow_entry(self):
        s=dict(frame=100,pos=[18704,1820,55373],text=[])
        door=next(r[0] for r in travel.nearby(s['pos']) if r[1]=='door')
        def push(k,x,y,n):
            self.assertLess(x,-.9)
            self.assertLess(abs(y),.4)
            return dict(s,pos=[13995,-111,22268])
        g=SimpleNamespace(read=lambda:s,action=push)
        with patch.object(travel,'go',return_value=dict(outcome='blocked',state=s,trail=[])):
            self.assertEqual(travel.approach(g,door)['outcome'],'transition')

class Video(TestCase):
    def test_frame_order(self):
        import capture,stills,json,struct
        with tempfile.TemporaryDirectory() as d,patch.object(capture,'RAW',Path(d)/'field.rgb'),patch.object(stills,'ROOT',Path(d)):
            capture.RAW.write_bytes(b''.join(struct.pack('<I',i)+bytes([i*10])*(capture.SIZE-4) for i in [2,4,6]))
            stills.main(limit=3)
            rows=list(map(json.loads,Path(d,'stills.jsonl').read_text().splitlines()))
            self.assertEqual([r[1:3] for r in rows],[[2,0],[4,1],[6,2]])
            self.assertEqual(rows[-1][4],14400)

class Speaker(TestCase):
    def test_question_arrow(self):
        s=dict(next_page=True,cursor=['L_cursor_00',1511,1010],text=[['That Wooloo...',950,918],['Where do you think it got off to?',950,996],['Hop',536,823]])
        self.assertTrue(battle.page(s))
        self.assertFalse(battle.page(dict(s,text=s['text']+[['Yes',1600,702]])))
        g=host.Game(Fake())
        rows=iter([s,dict(s,cursor=['Yes',1600,702])])
        g.read=lambda:next(rows)
        self.assertEqual(g.advance()['log'],[])

class LiveEvidence(TestCase):
    def test_bubble(self):
        pane=dict(name='T_00',of='N_window_x1',kind='text',alpha=255,x=981,y=502,text='Deeeeeew!')
        self.assertTrue(travel.field(host.describe([pane],None,[1,2,3],1)))
        self.assertFalse(travel.field(host.describe([pane,dict(pane,of='other')],None,[1,2,3],1)))
    def test_pickup_distance(self):
        s=dict(frame=1,pos=[24662,-58,46086],text=[])
        g=SimpleNamespace(read=lambda:s,frames=lambda n:None)
        calls=[]
        def step(key,*args,**kwargs):
            calls.append(key)
            if key=='stick':s.update(pos=[24631,-66,46056])
            return s
        g.action=step
        with patch.object(travel,'WALLS',Path('/dev/null')):
            travel.approach(g,27,True)
        self.assertEqual(calls,['stick','stick','press'])
