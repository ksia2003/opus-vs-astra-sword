import io,json,struct,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import bridge,host,live_fast as lf,replay,safety,swift,turn
from test_link import Fake

class Gate(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.dict(sys.modules,sw=replay.sw))
        folder=self.enterContext(tempfile.TemporaryDirectory())
        self.path=Path(folder)/'rate'
        self.enterContext(patch.object(lf,'RATE_FILE',self.path))
        self.hz=120
        self.now=1_000_000_000
        self.enterContext(patch.object(lf,'fps',lambda s:self.hz))
        self.enterContext(patch.object(lf,'clock',lambda:self.now))
        self.s=Fake()
        self.rate=lf.DisplayRate()
        self.cfg=lf.policy()

    def sample(self,rate,n=40):
        for _ in range(n):
            self.now+=round(1e9/rate)
            self.s.f+=1
            self.rate.publish(self.now,self.s.f,self.s)

    def test_reached_rate_not_ceiling(self):
        self.sample(30)
        self.assertEqual(lf.Probe(self.cfg,self.s).allowed(),
                         sorted(['stick','dialog','direction','fight','moves','x','party']))
        self.sample(65)
        self.assertEqual(lf.Probe(self.cfg,self.s).allowed(),[])
        self.sample(116)
        self.assertEqual(lf.Probe(self.cfg,self.s).allowed(),['dialog','direction','stick'])

    def test_rate_margin(self):
        for f in (27,29,30,32,33):self.assertEqual(lf.band(f),1)
        for f in (108,116,120,132):self.assertEqual(lf.band(f),4)
        for f in (0,26,34,44,60,90,107,133):self.assertEqual(lf.band(f),0)

    def test_no_evidence_or_old(self):
        p=lf.Probe(self.cfg,self.s)
        self.assertFalse(p.allowed())
        self.sample(120,3)
        self.assertFalse(p.allowed())
        self.sample(120)
        self.assertTrue(p.allowed())
        self.now+=100_000_000
        self.assertFalse(p.valid())
        self.path.write_bytes(b'partial')
        self.assertFalse(p.allowed())

    def test_transition_back_does_not_rearm(self):
        self.sample(30)
        p=lf.Probe(self.cfg,self.s)
        self.assertIn('fight',p.allowed())
        self.sample(120)
        self.sample(30)
        self.assertFalse(p.valid())
        self.assertIn('fight',lf.Probe(self.cfg,self.s).allowed())

    def endpoint(self):
        self.sample(30)
        e=bridge.Endpoint(self.s)
        self.assertIn('fight',e.call('profile',[]))
        e.last=dict(frame=self.s.f,pos=[0,0,0],cursor=['Fight',1730,663],
                    text=[[k,1730,663+116*i] for i,k in enumerate(swift.COMMANDS)])
        e.view=lambda:None
        return e

    def test_cap_change_before_press(self):
        e=self.endpoint()
        self.hz=30
        e.call('send',['press',['A'],1])
        self.assertEqual(e.d.inputs[0][1],3)
        self.assertEqual(len(e.d.inputs),1)
        self.assertTrue(e.downgraded)
        self.assertFalse(e.d.continuous)

    def test_change_during_press_never_sends_twice(self):
        e=self.endpoint()
        original=e.d.send
        def changing(*args):
            original(*args)
            self.sample(60,6)
        e.d.send=changing
        e.call('send',['press',['A'],1])
        self.assertEqual([r[1] for r in e.d.inputs],[2])
        self.assertTrue(e.downgraded)
        self.assertFalse(e.fast)
        self.assertEqual(self.s.writes[-1],bytes(8))

    def test_worker_drops_fast_path(self):
        profile=swift.Frames(['fight','moves'])
        with patch.object(turn,'_profile',profile),patch.object(sys,'stdin',io.StringIO('{"value":42,"_slow":true}\n')),patch.object(sys,'__stdout__',io.StringIO()):
            self.assertEqual(turn.call('frame'),42)
        self.assertFalse(profile)

    def test_fallback_after_release(self):
        e=self.endpoint()
        g=host.Game(self.s)
        g.quick=swift.Frames(['fight','moves'])
        g.read=lambda:'settled'
        def raw():
            g.quick.disable()
            return e.last
        g.raw=raw
        start=self.s.f
        self.assertEqual(g.quick.after(g,e.last,'A'),'settled')
        self.assertEqual(self.s.f-start,12)

    def test_unmeasured_choices_not_shortened(self):
        e=self.endpoint()
        self.assertNotIn('commit',e.fast)
        self.assertNotIn('target',e.fast)
        self.assertNotIn('bag',e.fast)
        self.assertNotIn('switch',e.fast)
        self.assertNotIn('message',e.fast)
        self.assertEqual(swift.key_for(e.last,'A'),'fight')
        self.assertEqual(swift.key_for(dict(e.last,cursor=['Run',1730,1011]),'A'),'')
