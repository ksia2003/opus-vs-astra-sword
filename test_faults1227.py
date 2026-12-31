"""Defects of the gym4 test run (12-27). Screens are the recorded ones. No game, no model."""
import math,tempfile,unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock,patch
import bridge,drive,host,safety,travel
from test_link import Fake

def screen(text=(),cursor=None,pos=(20000,0,20000),frame=0,**more):
    return dict(frame=frame,pos=list(pos),text=[list(r) for r in text],cursor=cursor and list(cursor),**more)

FIELD=(2425,1,2100)
MESSAGE=[['The opposing Weavile fainted!',950,918]]
ARROW=['L_cursor_00',1511,1010]
ASKS=[['So you think that you can start collecting',950,918],['Wishing Stars now and get in the chairman’s favor?',950,996],['Bede',536,823]]
OPTIONS=[['Yes',1713,729],['No',1713,789]]

class Stops(unittest.TestCase):
    def held(self,s,frames):
        """The same screen seen again that many frames later."""
        with patch('safety.time.monotonic',return_value=0):
            p=safety.Progress()
            p.check(s)
            p.check(dict(s,frame=s['frame']+frames))
    def test_silent_animation_is_waited_out(self):
        for pos in [(0,0,0),(20000,0,20000),(19950,0,20000)]:
            self.held(screen(pos=pos),1150)
            with self.assertRaises(safety.Stale):self.held(screen(pos=pos),1200)
    def test_field_and_waiting_screens_keep_the_short_limit(self):
        for s in [screen(pos=FIELD),screen(MESSAGE,ARROW),screen(MESSAGE,pos=(0,0,0))]:
            self.held(s,200)
            with self.assertRaises(safety.Stale):self.held(s,240)
    def test_device_cutoff_allows_the_wait_the_script_allows(self):
        with patch('bridge.time.monotonic',side_effect=[0,0,0,30,60]):
            w=bridge.Watch()
            w.check(screen(pos=(0,0,0)))
            w.check(screen(pos=(0,0,0)))
            with self.assertRaisesRegex(safety.Stale,'inactivity'):w.check(screen(pos=(0,0,0)))
        for s in [screen(MESSAGE,ARROW),screen(pos=FIELD)]:
            with patch('bridge.time.monotonic',side_effect=[0,0,0,9]):
                w=bridge.Watch()
                w.check(s)
                with self.assertRaisesRegex(safety.Stale,'inactivity'):w.check(s)
    def test_message_read_between_two_blanks_counts(self):
        """b 764-813: whole battle messages passed inside one read, so both blanks looked like one still screen."""
        g=host.Game(Fake())
        views=[screen(frame=0)]
        g.raw=lambda:dict(views[0],frame=g.s.f)
        g.keyboard=lambda:0
        frames=g.frames
        def play(n):
            frames(n)
            views[0]=screen(MESSAGE) if 402<=g.s.f<406 else screen()
        g.frames=play
        g.read()
        g.s.f=400
        views[0]=screen()
        g.progress.frame=0
        def later(n):
            frames(n)
            views[0]=screen([['Ash used',950,918]]) if g.s.f<408 else screen()
        g.frames=later
        g.read()
        g.s.f=1300
        views[0]=screen()
        g.frames=frames
        g.read()

class Questions(unittest.TestCase):
    def test_slow_device_agrees_with_the_script(self):
        for s,ok in [(screen(ASKS,ARROW),True),(screen(ASKS+OPTIONS,ARROW),False),(screen(ASKS+OPTIONS,['Yes',1713,729]),None)]:
            end=bridge.Endpoint(None)
            end.last=s
            end.d=Mock(inputs=[1])
            end.d.keyboard.return_value=0
            end.view=lambda:None
            end.downgraded=True
            # The Yes row under the pointer is the chosen row pick() confirms: that stays allowed.
            if ok is not False:end.call('send',['press',['A'],3])
            else:
                with self.assertRaisesRegex(safety.Stale,'still waiting'):end.call('send',['press',['A'],3])
    def test_move_figure_taken_for_the_pointer(self):
        """a 701 and 704: over a new machine move the chosen pane flips between the arrow and the accuracy."""
        text=[['Accuracy',1733,952],['100',1870,952],['Please choose a move that will be replaced',1412,908],['with Revenge.',1412,968]]
        arrow=screen(text,['L_cursor_00',1852,975])
        figure=screen(text,['100',1870,952])
        self.assertTrue(bridge.unchanged(figure,arrow))
        self.assertTrue(bridge.unchanged(arrow,figure))
        self.assertFalse(bridge.unchanged(figure,dict(arrow,text=text[:-1])))
        self.assertFalse(bridge.unchanged(figure,screen(text,['Revenge',1238,686])))

class Scripts(unittest.TestCase):
    def test_modules_named_in_the_manual_need_no_import(self):
        r=host.Game(Fake()).execute('print(re.sub("a","b","a"),json.dumps(1),random.choice([2]),time.time()>0)')
        self.assertEqual(r.get('printed'),'b 1 2 True\n',r.get('error'))

class Reversed(unittest.TestCase):
    """Stow-on-Side cup rooms (gym4 b 11): the camera looks the other way, so a push moves the opposite way."""
    def test_route_turns_round_on_the_first_step(self):
        course=drive.Course([3180,17480])
        p,f=[3500,2551,17915],0
        moves=[]
        v=course.steer(p,f)
        for step in range(5):
            # The first frames of a hold mostly turn the character: the recorded first step was 57 units.
            length=57 if not step else 90
            a=math.atan2(-v[1],v[0])+math.pi
            p,f=[p[0]+length*math.cos(a),p[1],p[2]+length*math.sin(a)],f+9
            moves.append(math.dist((p[0],p[2]),(3180,17480)))
            v=course.steer(p,f)
            if not isinstance(v,list):break
        self.assertLess(moves[1],moves[0])
        self.assertLess(moves[-1],math.dist((3500,17915),(3180,17480))-150)
    def test_short_steps_stop_at_once(self):
        with tempfile.TemporaryDirectory() as tmp,patch.object(travel,'WALLS',Path(tmp)/'walls'):
            pos=[25050,913,52484]
            g=SimpleNamespace(read=lambda:dict(frame=100,text=[],pos=pos[:]))
            def step(k,x,y,n):
                pos[0]-=round(x*18*n)
                pos[2]+=round(y*18*n)
                return g.read()
            g.action=step
            r=travel.go(g,26000,52484)
        self.assertEqual(r['outcome'],'position changed')
        self.assertIn('opposite',r['why'])
        self.assertEqual(len(r['trail']),1)

if __name__=='__main__':unittest.main()
