"""hour4 turn 3 and its unnamed place, from the recorded positions and frames. No game."""
import json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import safety,travel,turn

POS=[4620,57,4166]
VISIT=dict(seen=45452,since=45452,jump=44154,last=[45452,POS],name='Galar Mine',home=None)

def state(frame,pos=POS):return dict(frame=frame,pos=list(pos),text=[],cursor=None)

class Resume(unittest.TestCase):
    def setUp(self):
        d=tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.file=Path(d.name)/'walls.json'
        for p in (patch.object(travel,'WALLS',self.file),patch('host.events',return_value=([],[]))):
            p.start()
            self.addCleanup(p.stop)

    def load(self,pos):
        self.file.write_text(json.dumps([0,[0,0,0],[],VISIT]))
        travel.track(state(300,[0,0,0]))
        travel.track(state(900,[0,0,0]))
        return travel.attach(state(4261,pos))['place']

    def test_loaded_save_keeps_its_place_only_at_the_same_spot(self):
        self.assertEqual(self.load(POS),'Galar Mine')
        self.assertEqual(self.load([4620,57,4200]),'unknown')

    def drive(self,cost,after=5):
        clock=dict(frame=5636)
        def call(key,*args):
            if key=='drive':
                clock['frame']+=cost
                return dict(outcome='no path',nearest=[4550,2850],closest=None,trail=[])
            if key=='frames':clock['frame']+=args[0]
            if key=='frame':return clock['frame']
            if key=='events':return [],[]
            return [[],None,POS,clock['frame']],0
        with patch.object(turn,'call',call):
            g=turn.Remote()
            r=travel.walk(g,'north',1500)
            g.frames(after)
            g.read()
            return r

    def test_slow_planning_does_not_discard_the_answer(self):
        r=self.drive(240)
        self.assertEqual((r['outcome'],r['nearest'],r['goal']),('no path',[4550,2850],[4620,2666]))

    def test_idle_frames_outside_the_drive_still_count(self):
        with self.assertRaises(safety.Stale):self.drive(240,after=230)

class CaveMouth(unittest.TestCase):
    """hour8 turns 16 to 18: go and walk_path said "blocked" inside Galar Mine No. 2 without pushing the stick."""
    HERE=[5890,0,1489]
    MEMO=dict(seen=7811,since=7811,jump=6720,last=[7811,HERE],name='Galar Mine No. 2',home=[[11422,-288,13580],'Hulbury'],
              walk=7757,scene=False,entry=None,inside=[5463,0,1445],room=None)
    def go(self,**memo):
        asked=[]
        class Game:
            trust=False
            def read(self):return state(8319,CaveMouth.HERE)
            def frames(self,n):pass
            def drive(self,goal,visual):
                asked.append(goal)
                return dict(outcome='blocked',trail=[])   # no floor plan here, so no distance
            def action(self,*a,**k):raise AssertionError('stepwise')
        with tempfile.TemporaryDirectory() as d,patch.object(travel,'WALLS',Path(d)/'w'),patch('host.events',return_value=([],[])):
            travel.WALLS.write_text(json.dumps([7797,self.HERE,[],dict(self.MEMO,**memo)]))
            return travel.go(Game(),6697,2088),asked

    def test_walk_is_tried_past_the_place_of_entry(self):
        r,asked=self.go()
        self.assertEqual(asked,[[6697,2088]])
        self.assertNotIn('why',r)

    def test_buildings_keep_the_exit_line(self):
        for memo in (dict(name=None),dict(name='Hulbury'),dict(name='Rose Tower')):
            r,asked=self.go(**memo)
            self.assertNotIn([6697,2088],asked,memo)
            self.assertEqual((r['outcome'],r.get('why')),('blocked','the indoor exit line ended this walk'),memo)

class PlaceForThePlan(unittest.TestCase):
    """The device needs the shown name to tell apart floors which share coordinates (hour8, Galar Mine No. 2)."""
    def sent(self,**memo):
        got=[]
        def call(key,*args):
            if key=='drive':
                got.append(args)
                return dict(outcome='arrived',closest=None,trail=[])
            return 5 if key=='frame' else [[[],None,CaveMouth.HERE,5],0]
        with tempfile.TemporaryDirectory() as d,patch.object(travel,'WALLS',Path(d)/'w'),patch.object(turn,'call',call):
            travel.WALLS.write_text(json.dumps([0,CaveMouth.HERE,[],dict(CaveMouth.MEMO,**memo)]))
            turn.Remote().drive([6697,2088])
        return got[0]
    def test_name_goes_with_the_walk(self):
        self.assertEqual(self.sent(),([6697,2088],None,['Galar Mine No. 2','Hulbury']))
        self.assertEqual(self.sent(name=None),([6697,2088],None,[None,'Hulbury']))
    def test_nothing_known_nothing_sent(self):
        self.assertEqual(self.sent(name=None,home=None),([6697,2088],None))

if __name__=='__main__':unittest.main()
