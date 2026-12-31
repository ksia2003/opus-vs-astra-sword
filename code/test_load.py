"""A fully loaded PC (12-27): slow is not hung. No game, no model, no PC."""
import json,os,sys,tempfile,time,unittest
from pathlib import Path
from unittest.mock import Mock,patch
import bridge,daily,device,obs,relay,replay,safety
from test_link import Fake
from test_relay import FAKE

HERE=Path(__file__).resolve().parent
NEAR=[sys.executable,'-B',str(HERE/'near.py')]
# The device program as on the PC: one process for turn after turn, a new endpoint each time.
STAY=FAKE.replace("""        return dict(inputs=self.d.inputs,""","""        return dict(device_pid=os.getpid(),inputs=self.d.inputs,""").replace(
    'bridge.serve(Local(',"""make=lambda:Local(""").replace('text=[])))))','text=[]))))\nbridge.serve(make(),make)')
STAY='import os\n'+STAY

def command(script=STAY,*more):
    return [sys.executable,'-c',"import sys;sys.path.insert(0,%r)\n"%str(HERE)+script,*more]

def screen(frame=0,pos=(2425,1,2100),text=()):
    return dict(frame=frame,pos=list(pos),text=[list(r) for r in text],cursor=None)

class Slow(unittest.TestCase):
    def seen_again(self,seconds,frames):
        with patch('safety.time.monotonic',side_effect=[0,0,seconds]):
            p=safety.Progress()
            p.check(screen())
            p.check(screen(frames))
    def test_wall_time_does_not_count_while_the_game_is_behind(self):
        self.seen_again(21,60)          # 21 s, but only two seconds' worth of frames
        with self.assertRaises(safety.Stale):self.seen_again(21,210)
        with self.assertRaises(safety.Stale):self.seen_again(7,0)     # nothing drawn at all
        with self.assertRaises(safety.Stale):self.seen_again(7,210)   # as before on an idle PC
    def test_device_cutoff_too(self):
        with patch('bridge.time.monotonic',side_effect=[0,0,0,30,30]):
            w=bridge.Watch()
            w.check(screen())
            w.check(screen(60))
        with patch('bridge.time.monotonic',side_effect=[0,0,0,30,30]):
            w=bridge.Watch()
            w.check(screen())
            with self.assertRaises(safety.Stale):w.check(screen(300))
    def test_a_long_hitch_is_waited_out(self):
        fake=Fake()
        advance=fake.frames
        waited=[]
        def frames(n,tmax):
            waited.append(tmax)
            if sum(waited)>=15:advance(n,tmax)
        fake.frames=frames
        g=device.Device(fake)
        g.raw=lambda:screen(fake.f)
        g.keyboard=lambda:0
        g.frames(8)
        self.assertEqual(fake.f,8)
    def test_the_frames_of_a_slow_turn_are_the_budget(self):
        self.assertTrue(device.overdue(20,20,0))
        self.assertFalse(device.overdue(200,20,300))

class Dead(unittest.TestCase):
    def test_a_silent_line_is_given_up_long_before_the_turn_limit(self):
        self.addCleanup(relay.cool)
        mute=[sys.executable,'-c',"import sys,time;sys.stdin.readline();print('ready',flush=True);time.sleep(30)"]
        with patch.object(relay,'SILENT',1),patch.object(relay,'far',side_effect=AssertionError('repeated')):
            began=time.monotonic()
            with self.assertRaises(relay.subprocess.TimeoutExpired):relay.run(command(),"press('B')",10,0,None,mute)
            self.assertLess(time.monotonic()-began,10)

class Gone(unittest.TestCase):
    def test_nothing_is_pressed_once_the_server_has_gone(self):
        with tempfile.TemporaryDirectory() as tmp:
            pressed=Path(tmp)/'pressed'
            # The look before the turn is slow; the server leaves during it.
            slow=STAY.replace("make=lambda:Local(","""looks=[]
_c=bridge.Endpoint.call
def call(s,k,a):
    if k=='frame':
        looks.append(1)
        if len(looks)==2:time.sleep(2)
    if k=='send':open(%r,'w').close()
    return _c(s,k,a)
bridge.Endpoint.call=call
make=lambda:Local("""%str(pressed)).replace('import os\n','import os,time\n')
            p=relay.subprocess.Popen(NEAR,stdin=relay.subprocess.PIPE,stdout=relay.subprocess.PIPE,bufsize=0)
            self.addCleanup(p.stdout.close)
            relay.write(p,dict(command=command(slow),files=relay.files(relay.snapshot())))
            self.assertEqual(p.stdout.readline(),b'ready\n')
            relay.write(p,dict(q=dict(code="press('B')",first_id=1,walls=[]),seconds=10,since=0))
            time.sleep(.7)
            p.stdin.close()
            p.wait(20)
            self.assertFalse(pressed.exists())

class Line(unittest.TestCase):
    """One device program for all turns of a game."""
    def setUp(self):self.addCleanup(relay.cool)
    def turn(self,code,cmd=None,near=NEAR,seconds=10):return relay.run(cmd or command(),code,seconds,0,None,near)
    def test_no_process_is_started_for_the_next_turn(self):
        first=self.turn("press('B')")
        line=relay.waiting.p.pid
        with patch.object(relay.subprocess,'Popen',side_effect=AssertionError('a process was started for a turn')):
            second=self.turn("press('B')")
        self.assertEqual((first['device_pid'],line),(second['device_pid'],relay.waiting.p.pid))
        self.assertEqual(second['result']['buttons'],[['press','B',3]])
        self.assertEqual(len(second['result']['inputs']),1)
    def test_nothing_of_a_turn_reaches_the_next(self):
        stopped=self.turn("press('B');wait(250)")
        self.assertIn('stopped',stopped['result'])
        after=self.turn("x=1;press('X')")
        self.assertNotIn('stopped',after['result'])
        self.assertEqual(after['result']['buttons'],[['press','X',3]])
        self.assertIn('not defined',self.turn('print(x)')['result']['error'])
        self.assertEqual(stopped['device_pid'],after['device_pid'])
    def test_another_game_gets_a_new_device_program(self):
        first=self.turn('wait(5)',command(STAY,'--target','a-1-1'))
        self.assertNotEqual(first['device_pid'],self.turn('wait(5)',command(STAY,'--target','a-2-2'))['device_pid'])
    def test_a_dead_device_program_is_replaced_before_anything_is_pressed(self):
        first=self.turn('wait(5)')
        os.kill(first['device_pid'],9)
        time.sleep(.2)
        second=self.turn("press('B')")
        self.assertNotEqual(first['device_pid'],second['device_pid'])
        self.assertEqual(second['result']['buttons'],[['press','B',3]])
    def test_changed_files_are_loaded_again(self):
        first=self.turn('wait(5)')
        path=HERE/'locations.json'
        was=path.stat()
        self.addCleanup(os.utime,path,ns=(was.st_atime_ns,was.st_mtime_ns))
        os.utime(path,ns=(was.st_atime_ns,was.st_mtime_ns+1))
        self.assertNotEqual(first['device_pid'],self.turn('wait(5)')['device_pid'])
    def test_a_long_turn_is_not_a_dead_line(self):
        slow=STAY.replace("make=lambda:Local(","_c=bridge.Endpoint.call\ndef slow_call(s,k,a):\n    if k=='send':time.sleep(3)\n    return _c(s,k,a)\nbridge.Endpoint.call=slow_call\nmake=lambda:Local(").replace('import os\n','import os,time\n')
        beat=[sys.executable,'-c','import runpy,sys;sys.path.insert(0,%r);import near;near.BEAT=.3;near.main()'%str(HERE)]
        with patch.object(relay,'SILENT',2):
            self.assertEqual(self.turn("press('B')",command(slow),beat)['result']['buttons'],[['press','B',3]])
    def test_a_slow_start_is_waited_for(self):
        late=[sys.executable,'-c','import runpy,sys,time;time.sleep(16);sys.path.insert(0,%r);runpy.run_path(%r,run_name="__main__")'%(str(HERE),str(HERE/'near.py'))]
        sample=STAY.replace("return dict(device_pid=os.getpid(),","return dict(race_sample={},device_pid=os.getpid(),")
        with patch.object(relay,'far',side_effect=AssertionError('given up')):
            r=self.turn("press('B')",command(sample),late)
        self.assertEqual(r['result']['buttons'],[['press','B',3]])
        # The player is not charged for it.
        self.assertGreater(r['race_sample']['automatic'],14)

class Server(unittest.TestCase):
    def monitor(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        m=daily.Monitor(Path(tmp.name),1000)
        m.state.update(ready=True,pid=7,resume=True)
        m.seen=1000
        return m
    def look(self,m,now,age):
        p=dict(game=True,watch=True,hung=False,allowed=True,pid=7,free=20,ram=10,disk=100,
               sample=dict(pid=7,at=now-age,sampleAt=now-age,frame=5000,private=5))
        m.step(p,now,self.fail,self.fail)
        return m.state['ready'],m.state['reason']
    def test_a_late_sample_leaves_the_player_alone(self):
        m=self.monitor()
        self.assertEqual(self.look(m,1020,15),(True,'stale helper sample'))
        self.assertEqual(self.look(m,1180,175),(True,'stale helper sample'))     # a watcher stood that long (12-27)
        self.assertEqual(self.look(m,1400,395),(False,'stale helper sample'))
    def test_samples_that_stay_late_still_count_as_news(self):
        m=self.monitor()
        for now in range(1010,1200,10):self.assertTrue(self.look(m,now,20)[0],now)
    def test_the_permission_outlives_a_slow_look(self):
        m=self.monitor()
        with patch('daily.time.time',return_value=1000):
            m.pulse(970,'playing',True)
            self.assertEqual(daily.allowed(m.folder),7)
    def test_a_slow_watcher_is_asked_for_once(self):
        running=Mock()
        running.poll.return_value=None
        m=self.monitor()
        asked=[]
        def look(now):m.step(dict(game=True,watch=False,hung=False,allowed=True,pid=7,free=20,ram=10,disk=100),now,asked.append,self.fail)
        with patch.object(daily,'starting',[]):
            look(2000)
            daily.starting.append((running,time.time()))
            look(2010);look(2020)
        self.assertEqual(asked,['attach'])
    def test_a_slow_start_is_not_cut_off_or_repeated(self):
        real=daily.subprocess.Popen
        def slow(cmd,**kw):return real([sys.executable,'-c','import time;time.sleep(30)'],**kw)
        with patch.object(daily.subprocess,'Popen',side_effect=slow),self.assertRaises(daily.subprocess.TimeoutExpired):
            daily.pc('powershell','day.ps1','start',timeout=.1,linger=True)
        running=daily.starting[-1][0]
        self.addCleanup(daily.starting.clear)
        self.addCleanup(running.wait)
        self.addCleanup(running.kill)
        self.assertIsNone(running.poll())
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        m=daily.Monitor(Path(tmp.name),1000)
        m.state.update(launch=1000,attempts=[1000])
        m.step(dict(game=False,watch=False,allowed=True,pid=0,free=20,ram=10,disk=100),1040,self.fail)
        self.assertEqual(m.state['attempts'],[1000])

class Solo(unittest.TestCase):
    def test_the_game_found_once_is_not_looked_up_again(self):
        import ctypes,importlib
        kernel=Mock()
        def exit_code(h,out):out._obj.value=259;return 1
        kernel.OpenProcess.return_value=5
        kernel.GetExitCodeProcess.side_effect=exit_code
        looked=Mock(return_value=Mock(stdout='"SwShRecomp.exe","111"'))
        with patch.object(ctypes,'WinDLL',create=True,return_value=kernel),patch.dict(sys.modules):
            sys.modules.pop('sw',None)
            sw=importlib.import_module('sw')
            with patch.object(sw,'identify',return_value=(111,1234,'x')),patch.object(sw.subprocess,'run',looked),patch('sys.argv',['bridge.py']):
                sw.Sword();sw.Sword()
                self.assertEqual(looked.call_count,1)
                with patch.object(sw,'identify',return_value=(111,9999,'x')):sw.Sword()     # the number given to another
                self.assertEqual(looked.call_count,2)

# Answers every list of requests like obs.ps1 -Stay, saying which process it is.
OBS="""import json,os,sys
for line in sys.stdin:
    for q in json.loads(line):
        if q['type']=='Die':sys.exit()
        print(json.dumps(dict(type=q['type'],reply=dict(pid=os.getpid()))),flush=True)
    print('{"done":true}',flush=True)
"""
class Obs(unittest.TestCase):
    def test_one_powershell_for_many_questions(self):
        real=obs.subprocess.Popen
        started=[]
        def fake(cmd,**kw):
            self.assertIn('-Stay',cmd)
            started.append(cmd)
            return real([sys.executable,'-c',OBS],**kw)
        self.addCleanup(obs.close)
        with patch.object(obs,'stay',True),patch.object(obs.subprocess,'Popen',side_effect=fake):
            a,b=obs.call([('GetStreamStatus',)])[0],obs.call([('GetStreamStatus',)])[0]
            self.assertEqual((a['pid'],len(started)),(b['pid'],1))
            with self.assertRaises(obs.Unreachable):obs.call([('Die',)])
            self.assertEqual(len(started),1)     # the failed request is not sent again
            self.assertNotEqual(obs.call([('GetStreamStatus',)])[0]['pid'],a['pid'])

if __name__=='__main__':unittest.main()
