import unittest,tempfile,sys,json
from pathlib import Path
from unittest.mock import patch
import workshop,relay,engineering,bridge,replay

FAKE="""import sys,bridge,replay
sys.modules['sw']=replay.sw
class Local(bridge.Endpoint):
    def finish(self,since):
        return dict(inputs=self.d.inputs,buttons=self.d.buttons,image=None,pages=[],hp_changes=[],panes=[],still=0)
bridge.serve(Local(replay.Tape(dict(state=dict(frame=100,pos=[5,0,5],text=[])))))
"""

class Check(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d=engineering.Desk(Path(tmp.name),workshop.snapshot())
    def turn(self,code):
        return relay.run([sys.executable,'-c',FAKE],code,10,0,self.d)
    def test_changes(self):
        old=self.d.source
        self.d.db['base']=workshop.edits(old,[['host.py','else:hold=3','else:hold=5'],['toolkit.py','','import collections\ndef count_frames():\n    return collections.Counter([screen()["frame"]]).total()']])
        obs=self.turn("print(count_frames());press('B');stick(-1,0,5);engineer('test')")
        self.assertEqual(obs['result']['printed'],'1\n')
        self.assertEqual(obs['result']['buttons'],[['press','B',5],['stick',-32767,0,5]])
        self.assertEqual(obs['result']['requests'][0]['id'],1)
        self.assertEqual(obs['result']['inputs'][0][3]-obs['result']['inputs'][0][2],5)
        self.assertTrue(obs['replay']['timeline'])
    def test_visibility(self):
        pane=dict(text='shown',alpha=255,p=55,up=66)
        data=bridge.visible(([pane,dict(pane,text='hidden',alpha=0)],pane,[0]*3,1))
        self.assertEqual(data[:2],[[dict(text='shown',alpha=255)],dict(text='shown',alpha=255)])
    def test_protected_guard(self):
        r=self.turn("press('A');print(screen.__globals__)")['result']
        self.assertIn('error',r)
        self.assertFalse(r['buttons'])
    def test_device(self):
        g=bridge.Endpoint(replay.Tape(dict(state=dict(frame=1))))
        g.call('sense',[])
        for name,args in [('wr',[]),('send',['press',['A'],100]),('frames',[-1]),('type',['x']),('send',['press',['BAD'],3])]:
            with patch.dict(sys.modules,sw=replay.sw),self.assertRaises((ValueError,KeyError)):g.call(name,args)
        self.assertFalse(g.d.buttons)
    def test_copy(self):
        for name in ('guard.py','player.py','bridge.py','device.py','../host.py','pace.py','manual.md','/tmp/x'):
            with self.assertRaises(ValueError):workshop.edits(self.d.source,[[name,'','a']])
        self.d.db['base']=workshop.edits(self.d.source,[['toolkit.py','','''def paths():
    import os
    return any(os.path.exists(x) for x in ("/home","/mnt","/run","/proc","/case/bridge.py")) or bool(os.environ.get("CLAUDE_CODE_OAUTH_TOKEN"))
''']])
        self.assertEqual(self.turn('print(paths())')['result']['printed'],'False\n')
    def test_stale(self):
        obs=self.turn('wait(250)')
        self.assertIn('stopped',obs['result'])
    def test_replay_suite(self):
        case=dict(state=dict(frame=1,pos=[1,2,3],text=[],cursor=None),code='press("B")')
        f=self.d.root/'copy'
        workshop.prepare(f,self.d.source,dict(replays=[case]))
        self.assertEqual(workshop.trace(f)[0]['trace'],[['B',4,7]])

class Arrow(unittest.TestCase):
    def test_bob(self):
        s=dict(text=[['A',2,1],['B',4,1]],cursor=['P_cursor_00',200,182])
        self.assertTrue(bridge.unchanged(s,dict(s,text=s['text'][::-1],cursor=['P_cursor_00',221,182])))
        for v in (dict(text=[]),dict(cursor=['P_cursor_00',221,250]),dict(cursor=['P_cursor_00',300,182]),dict(cursor=None)):
            self.assertFalse(bridge.unchanged(s,dict(s,**v)))
    def test_map_and_blank_moves(self):
        from unittest.mock import Mock
        state=dict(text=[['Re-center',1082,1057],['Toggle Weather On/Off',1596,1057],['Back',1989,1057]],cursor=['P_cursor_00',998,554])
        self.assertTrue(bridge.unchanged(state,dict(state,cursor=['P_cursor_00',995,553])))
        self.assertFalse(bridge.unchanged(state,dict(state,cursor=['P_cursor_00',995,504])))
        e=bridge.Endpoint(None)
        e.d=Mock(inputs=[1])
        e.last=dict(text=[['Ember',1544,891]],moves={'Ember':'19/25'},pos=[0,0,0],cursor=['Ember',1544,891])
        samples=iter([dict(text=[],cursor=None,pos=[0,0,0]),e.last])
        e.view=lambda:setattr(e,'last',next(samples))
        e.call('send',['press',['A'],3])
        e.d.send.assert_called_once()
    def test_bag_arrow(self):
        a=dict(text=[['HP restored!',1412,908]],cursor=['L_cursor_00',1852,975])
        b=dict(a,cursor=['P_cursor_00',1852,981])
        self.assertTrue(bridge.unchanged(a,b))
        self.assertFalse(bridge.unchanged(a,dict(b,text=[['Another',1412,908]])))
        self.assertFalse(bridge.unchanged(a,dict(b,cursor=['P_cursor_00',1852,880])))
        e=bridge.Endpoint(None)
        e.stopped=True
        with patch('device.events',return_value=([],[])):
            self.assertEqual(e.call('events',[1]),([],[]))
        with self.assertRaises(bridge.safety.Stale):e.call('send',['press',['A'],3])
