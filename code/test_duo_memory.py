import os
from unittest.mock import patch,Mock
from test_duo import Run
from test_daily import sample
import duo,daily,rotation
from workshop import put

class Fixed(Run):
    def test_busy_does_not_change_policy(self):
        for busy in (False,True,False):
            self.assertEqual(rotation.plan(self.a,dict(busy=busy,game=True),100),'both')
        with patch.dict(os.environ,SWORD_MEASURE90='1'):
            self.assertIn('--setenv=SWORD_BUDGET=120',self.default_service())
    def default_service(self):
        with patch.object(duo.day,'settings',return_value={'SWORD_BUDGET':'120'}):return duo.service('a','watch')
    def test_low_ram_never_closes(self):
        m=daily.Monitor(self.a,50000)
        command=Mock()
        for t in (50000,50012,50022,50035):
            p=dict(sample(t),generation='a-123-45',busy=t<50030,ram=.5)
            p['sample']['frame']=t
            with patch.dict(os.environ,SWORD_LANE='a'):m.step(p,t,command,Mock(return_value='inspect'))
        self.assertFalse(any(c.args[0] in ('kill','stop') for c in command.call_args_list))
    def test_restart_without_old_headroom(self):
        p=dict(sample(),game=False,watch=False,ram=.9,free=8,gpu=10,busy=True)
        cmd=Mock()
        put(self.b/'control.json',dict(pid=9,ready=True,at=50000))
        with patch.dict(os.environ,SWORD_LANE='a'):daily.Monitor(self.a,50000).step(p,50001,cmd)
        cmd.assert_called_once_with('start')
    def test_expansion_resets_warning(self):
        import duo_memory
        s=dict(private=10,growth=3)
        self.assertFalse(duo_memory.warning(s,5.39,1))
        self.assertFalse(duo_memory.warning(s,4,2))
        self.assertFalse(duo_memory.warning(s,3,59))
        self.assertFalse(duo_memory.warning(s,10,60))
        self.assertFalse(duo_memory.warning(s,3,61))
        for t in range(65,121,5):self.assertFalse(duo_memory.warning(s,3,t))
        self.assertTrue(duo_memory.warning(s,3,121))
        self.assertFalse(duo_memory.warning(dict(s,growth=0),3,122))
        self.assertFalse(duo_memory.warning(dict(s,private=6),3,122))
    def test_no_double_restart(self):
        import duo_memory
        for k in 'ab':
            put(self.root/k/'control.json',dict(ready=True,at=100,private=10 if k=='a' else 11,generation=k+'-1-2'))
        with duo_memory.reserve(self.a,100,10) as selected:self.assertFalse(selected)
        with duo_memory.reserve(self.b,100,11) as selected:
            self.assertTrue(selected)
            with duo_memory.reserve(self.a,100,12) as both:self.assertFalse(both)
            duo_memory.saved(self.b,110)
        for t in (709,710):
            put(self.b/'control.json',dict(ready=True,at=t,private=7,generation='b-3-4'))
            with duo_memory.reserve(self.a,t,10) as selected:self.assertEqual(bool(selected),t==710)
        put(self.b/'control.json',dict(ready=False,at=800,private=7))
        with duo_memory.reserve(self.a,800,10) as selected:self.assertFalse(selected)
    def test_save_before_preventive_restart(self):
        m=daily.Monitor(self.a,50000)
        events=[]
        def tick(now,quiet,answer):
            put(self.b/'control.json',dict(ready=True,at=now,private=8))
            p=dict(sample(now),generation='a-123-45',free=3.9,busy=True)
            p['sample'].update(frame=now,quiet=quiet,private=9+0.001*(now-50000))
            with patch.dict(os.environ,SWORD_LANE='a'),patch.object(daily.time,'time',return_value=now):
                m.step(p,now,events.append,lambda action:events.append(action) or answer)
        tick(50000,False,'inspect')
        for t in range(50005,50616,10):tick(t,False,'saved')
        self.assertEqual(events,['resume'])
        tick(50620,True,'defer')
        self.assertEqual(events,['resume','save'])
        self.assertFalse((self.root/'memory.json').exists())
        for t in (50630,50640,50650):tick(t,True,'defer')
        tick(50655,True,'saved')
        self.assertEqual(events,['resume','save','save','stop'])
        self.assertEqual(daily.load(self.root/'memory.json'),dict(lane='a',at=50655))
    def test_no_prevention_during_emergency(self):
        m=daily.Monitor(self.a,50000)
        command,maint=Mock(),Mock(return_value='saved')
        with patch.dict(os.environ,SWORD_LANE='a'):
            for t in range(50000,50700,10):
                p=dict(sample(t),generation='a-123-45',free=3.5,emergency=True)
                p['sample'].update(frame=t,private=9+.001*(t-50000),quiet=True)
                put(self.b/'control.json',dict(ready=True,at=t,private=7))
                m.step(p,t,command,maint)
        command.assert_not_called()
        maint.assert_called_once_with('resume')
    def test_eight_gib_planning(self):
        import duo_memory
        s=dict(private=10,growth=3)
        for t in range(0,100,5):self.assertFalse(duo_memory.warning(s,8,t))
        for t in range(100,160,5):self.assertFalse(duo_memory.warning(s,7.99,t))
        self.assertTrue(duo_memory.warning(s,7.99,160))
    def test_pagefile_room_reaches_monitor(self):
        m=daily.Monitor(self.a,50000)
        p=dict(sample(50000),generation='a-123-45',free=1.1,room=69.1)
        with patch.dict(os.environ,SWORD_LANE='a'):m.step(p,50000,Mock(),Mock())
        self.assertEqual(m.state['room'],69.1)
