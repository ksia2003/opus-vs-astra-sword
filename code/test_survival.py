import contextlib,json,os,time,struct,tempfile,unittest
from pathlib import Path
from unittest.mock import patch,Mock
import daily,day,duo,duo_air,duo_scene,live,onair,watch_meter,observe,stills,maintenance,rules,race,player,shared_tools
from test_daily import sample
from test_duo import Run
from workshop import put

class Survival(Run):
    def setUp(self):
        super().setUp()
        self.enterContext(patch.dict(os.environ,SWORD_LANE='a'))
        self.m=daily.Monitor(self.a,50000)
        self.calls=[]
    def tick(self,t=50000,**kw):
        p=dict(sample(t),generation='a-123-456')
        p['sample'].update(frame=1500,quiet=True)
        p.update(kw)
        self.m.step(p,t,self.calls.append,lambda a:'saved')
    def test_01_private_trip(self):
        put(self.root/'air.json',dict(privacy='private',wanted=True))
        with patch.object(duo_air,'profile'),patch.object(live,'scene',return_value='Gen8 Duo'),patch.object(duo_scene,'rebind'),patch.object(duo_scene,'verify'),patch.object(live,'tick',side_effect=RuntimeError('unexpected public Twitch stream')),patch.object(onair,'off') as off,patch.object(live,'primary') as primary:
            duo_air.monitor(self.root,dict(life_at=time.time()),{})
            off.assert_called_once()
            primary.assert_not_called()
            self.assertFalse(duo_air.wanted(self.root))
    def test_02_secondary_only(self):
        def request(k):
            self.calls.append(k)
            return dict(currentProgramSceneName='Gen8 Duo',outputActive=k!='GetOutputStatus')
        with patch.dict(os.environ,SWORD_SYNC_START='1'),self.assertRaises(RuntimeError):
            live.tick(dict(scene='Gen8 Duo'),999999,request,lambda:dict(id='x',start=0),lambda t:None)
        self.assertNotIn('StopStream',self.calls)
    def test_03_wait_for_room(self):
        self.tick(game=False,watch=False,room=2.9)
        self.assertFalse(self.calls)
        self.tick(game=False,watch=False,room=57.8,gpu=11.6)
        self.assertEqual(self.calls,['start'])
    def test_only_room_triggers_emergency(self):
        floor=Path('lane.ps1').read_text().split('function Test-MemoryFloor',1)[1].split('function Get-DuoCandidate',1)[0]
        self.assertIn('$free8 -ge 3',floor)
        self.assertIn('$seconds8-$script:commitSince -ge 5',floor)
        self.assertNotIn('$gpu8',floor.split('{',1)[1])
    def test_gpu_alone_never_cycles(self):
        for t in range(50000,50100,5):
            p=dict(sample(t),generation='a-123-456',room=57.8,gpu=11.9,busy=True)
            p['sample'].update(frame=1500+t,quiet=True,private=12)
            self.m.step(p,t,self.calls.append,lambda a:'saved')
            self.assertNotIn('tight',self.m.state)
        self.assertEqual(self.m.state['gpu'],11.9)
        self.assertTrue(self.m.state['ready'])
        self.assertFalse(self.calls)
    def test_04_keep_retrying(self):
        for t in [50000,50020,50040,50060,50661]:self.tick(t,game=False,watch=False)
        self.assertEqual(self.calls,['start']*4)
    def test_retries_never_stop_and_say_so_once(self):
        """12-27 load2: "three restarts" is where the quick tries end, not where trying ends. One lasting word for the maintainer."""
        t,at=50000,[]
        for _ in range(500):
            before=len(self.calls)
            self.tick(t,game=False,watch=False)
            if len(self.calls)>before:at.append(t)
            t+=15
        self.assertEqual({b-a for a,b in zip(at[2:],at[3:])},{600})
        self.assertGreater(len(at),12)
        self.assertEqual(set(self.calls),{'start'})
        self.assertIn('three restarts',daily.load(self.a/'help.json')['game']['reason'])
        self.assertLess(len((self.a/'incidents.jsonl').read_text().splitlines()),6)
    def test_a_stalled_watcher_is_replaced_and_the_game_left_alone(self):
        """12-27: a watcher stood for 170 s. Only attach is ever asked for; nothing stops or ends the game."""
        self.tick(50000)
        for t in range(50010,50200,10):self.tick(t,hung=True)
        self.assertEqual(set(self.calls),{'attach'})
        self.tick(50210,watch=False)
        self.assertFalse(self.m.state['ready'])      # no player, so no clock and no button, until there is a watcher
        self.tick(50220)
        self.assertTrue(self.m.state['ready'])
        self.assertEqual(set(self.calls),{'attach'})
    def test_05_rotate(self):
        raw=self.root/'field.rgb'
        raw.write_bytes(b'x'*1024)
        with patch.object(stills,'trim',return_value=False),patch.object(stills.capture,'RAW',raw):
            self.assertTrue(stills.reclaim(3000))
            self.assertEqual(raw.stat().st_size,0)
    def test_06_blank(self):
        with patch.object(duo_scene,'ask',return_value=dict(imageData='')):
            self.assertFalse(duo_scene.picture('a'))
    def test_07_manual(self):
        with patch.object(duo,'active',return_value=True),patch.object(duo,'kill') as kill:
            with self.assertRaises(SystemExit):duo.cycle('ab',True)
            kill.assert_not_called()
    def test_08_priority(self):
        # 12-28 the owner: the race never makes way for his games. 12-29 beside TFT: 20 frames a second at Normal.
        self.assertIn("$rank='AboveNormal'",Path('watch.ps1').read_text())
    def test_09_box(self):
        k=rules.Keeper(Mock())
        k.s.rd.return_value=b'1'
        self.assertIsNone(k.boxed())
    def test_10_badge_rollback(self):
        with race.edit(self.root) as d:
            for tag,pages in [('x',[]),('x',[[1,2,['You got the Grass Badge!']]]),('y',[])]:
                race.update(d,'a',tag,dict(before=1,after=1,photo=1),{},pages,{})
            self.assertEqual(d['lanes']['a']['badges'],[])
    def test_11_fault_subtracted_once(self):
        with race.edit(self.root) as d:d['lanes']['a'].update(real=100,base=100)
        put(self.root/'clock.json',dict(played=dict(a=110)))
        race.interrupted(self.a,100)
        race.interrupted(self.a,100)
        self.assertEqual(race.active_record(self.a),100)
    def test_12_event_frame(self):
        with race.edit(self.root) as d:
            race.update(d,'a','x',dict(before=0,after=0,photo=400),dict(inputs=[['buttons',2,100,102]]),[[160,170,['Welcome to the Hall of Fame!']]],{})
            self.assertEqual(d['lanes']['a']['frames'],60)
    def test_13_independent_clock(self):
        self.assertNotIn("put(folder/'clock.json'",Path('duo_screen.py').read_text())
        self.assertTrue(Path('race_clock.py').exists())
    def test_14_failed_model(self):
        self.assertEqual(race.failure_credit(95),35)
        self.assertEqual(race.failure_credit(40),0)
    def test_15_wait(self):
        self.assertEqual(race.span(dict(inputs=[],first_command=100),160),60)
    def test_16_neutral(self):
        d=shared_tools.SharedDesk(self.a,{'toolkit.py':'old=1'})
        d.changes.append(dict(id=1,job='x',patch=[['toolkit.py','old=1','old=2']]))
        d.items['1']=dict(answer='Route 1, Wooloo')
        d.publish()
        self.assertNotIn('Wooloo',d.shared.read_text())
    def test_17_own_menu(self):
        g=Mock()
        g.read.return_value=dict(frame=3)
        with patch.object(maintenance,'prompt',return_value=True),patch.object(maintenance.travel,'field',return_value=False),patch.object(maintenance,'push',return_value=dict(frame=4)) as push,patch.object(maintenance,'labels',return_value={'You saved your progress!'}):
            self.assertFalse(maintenance.save(g,None))
            push.assert_not_called()
    def test_18_heartbeat(self):
        put(self.a/'control.json',dict(at=time.time()-16,reason='saving',ready=True,generation='a-1-2'))
        self.assertEqual(daily.allowed(self.a),'a-1-2')
    def test_19_resume(self):
        put(self.a/'cursor.json',dict(tag='a-1-2',frame=777))
        self.assertEqual(player.since_frame(self.a,'a-1-2'),777)
        self.assertEqual(player.since_frame(self.a,'a-2-3'),0)
    def test_20_preserve(self):
        for name in ['health','areas','decisions','panes','pages']:self.assertIn(name+'.jsonl',Path('lane.ps1').read_text())
    def test_stale_reader(self):
        for t in [50000,50080,50160]:self.tick(t,sample=dict(pid=123,at=t,frame=0,sampleAt=1,private=5))
        self.assertNotIn('kill',self.calls)
    def test_attach(self):
        for t in (50000,50010,50090):self.tick(t,watch=False)
        self.assertIn('attach',self.calls)
        self.assertNotIn('kill',self.calls)
    def test_hung_watch(self):
        self.tick(hung=True)
        self.assertIn('attach',self.calls)
    def test_disk(self):
        self.tick(disk=1)
        self.assertNotIn('kill',self.calls)
    def test_meter(self):
        p=self.root/'last'
        p.write_text('old')
        for reading in (None,{},dict(gpu=-1,ram=1,free=1,room=2)):
            with self.assertRaises(Exception):watch_meter.publish(lambda:reading,p)
            self.assertEqual(p.read_text(),'old')
    def test_interpolate(self):
        import device
        (self.root/'progress.jsonl').write_text('["sample",100,1000]\n["sample",101,1030]\n')
        with patch.object(time,'time',return_value=107):
            self.assertEqual(device.event_ages([1015],self.root),{'1015':6.5})
    def test_recheck_box(self):
        k=rules.Keeper(Mock())
        k.party=[{'egg':False,'hp':0}]
        k.book=Mock(fallen=['lost'],more={})
        k.book.dead.return_value={'lost'}
        k.book.data.side_effect=lambda:dict(team=k.book.team)
        now=[dict(key='lost',hp=0,egg=False)]  # the end is taken only from a list of the game being played
        with patch.object(k,'note'),patch.object(k,'save'),patch.object(k,'boxed',side_effect=[None,[],[],[]]),patch.object(k,'read_live',return_value=(b'',now)):
            self.assertIsNone(k.report()['book']['team'])
            self.assertEqual(k.report()['book']['team'],'over')
    def test_stale_generation_after_gap(self):
        self.tick()
        for t in [50001,50090]:
            self.tick(t,sample=dict(pid=123,at=t,frame=1500,sampleAt=t,private=5))
        self.assertNotIn('kill',self.calls)
    def test_restart_delta(self):
        import device
        (self.root/'pages.jsonl').write_text(''.join(json.dumps([n,n,[str(n)]])+'\n' for n in range(6000)))
        self.assertEqual(device.events(5998,self.root),([[5999,5999,['5999']]],[]))
    def test_no_early_ack(self):
        put(self.a/'control.json',dict(generation='g'))
        seen={}
        with patch.object(duo_scene,'ask',return_value={}) as ask:
            duo_scene.rebind(self.root,seen)
            self.assertEqual(seen,{})
    def test_failed_output_probe(self):
        with self.assertRaisesRegex(RuntimeError,'unexpected public'):
            live.tick(dict(privacy='private'),0,Mock(side_effect=OSError),lambda:dict(id='x'))
    def test_first_success_after_cap(self):
        with race.edit(self.root) as d:d['lanes']['a'].update(real=30,base=30,generation='x')
        put(self.root/'clock.json',dict(played=dict(a=120)))
        race.failed_call(self.a,30)
        put(self.root/'clock.json',dict(played=dict(a=125)))
        self.assertEqual(race.active_record(self.a),95)
    def test_stamp_unchanged(self):
        g=Mock()
        g.read.return_value=dict(frame=3)
        with patch.object(maintenance.travel,'field',return_value=True),patch.object(maintenance,'menu',side_effect=lambda s:s.get('menu')),patch.object(maintenance,'prompt',side_effect=lambda s:s.get('prompt')),patch.object(maintenance,'stamp',return_value=15),patch.object(maintenance,'labels',return_value={'You saved your progress!'}),patch.object(maintenance,'push',side_effect=[dict(menu=True,frame=4),dict(prompt=True,frame=5),dict(frame=6)]):
            self.assertFalse(maintenance.save(g,None))
    def test_resume_at_speed(self):
        import pace
        g=Mock(base=0)
        g.rd.side_effect=[struct.pack('<i',v) for v in (60,60,30)]
        c=pace.Controller(g,4)
        c.resume()
        self.assertEqual(c.rate,60)
        c.apply(30)
        g.wr.assert_called_once_with(pace.FPS,struct.pack('<i',30))
    def test_unknown_resume_speed_refused(self):
        import pace
        g=Mock(base=0)
        g.rd.return_value=struct.pack('<i',12)
        with self.assertRaises(RuntimeError):pace.Controller(g,4).resume()
        g.wr.assert_not_called()
    def test_stop_second_even_when_first_fails(self):
        def ask(name,**options):
            self.calls.append(name)
            if name=='StopStream':raise OSError
        with patch.object(onair,'ask',side_effect=ask),patch.object(onair,'outputs',side_effect=[(True,True),(False,False)]),patch.object(time,'sleep'):
            self.assertTrue(onair.off())
        self.assertEqual(self.calls,['StopStream','StopOutput'])
    def test_rollback_then_late_badge(self):
        with race.edit(self.root) as d:
            s=d['lanes']['a']
            s.update(generation='g',real=50,base=50)
            d.update(timeout=True,timeout_at=1000)
            race.update(d,'a','g',dict(before=0,after=0,photo=300,at=1003,times={'120':6,'240':1,'300':0,'100':7},first_command=100),{},[[120,121,['You got the Grass Badge!']],[240,241,['You got the Fire Badge!']]],{})
            self.assertEqual(len(s['badges']),1)
            self.assertTrue(20<s['frames']<140)
    def test_double_fault_and_save(self):
        with race.edit(self.root) as d:d['lanes']['a'].update(generation='g',base=50,real=50)
        put(self.root/'clock.json',dict(played=dict(a=60)))
        obs=dict(race_sample=dict(before=0,after=2,photo=300,after_age=8),result=dict(fault='broken'))
        race.observe(self.a,'g',obs,True,50)
        s=race.current(self.root)['lanes']['a']
        self.assertEqual((s['saved_real'],s['real']),(50,50))
    def test_zero_gap_between_faults(self):
        with race.edit(self.root) as d:d['lanes']['a'].update(real=100,base=100)
        for t in (100,110):
            put(self.root/'clock.json',dict(played=dict(a=t+10)))
            race.interrupted(self.a,t)
        self.assertEqual(race.active_record(self.a),100)
    def test_recovery_timeout_for_attach(self):
        import subprocess
        with patch.object(daily,'order',side_effect=subprocess.TimeoutExpired('pc-run',5)) as order:
            daily.day('attach','a-12-34')
            self.assertEqual(order.call_args.kwargs['target'],'a-12-34')
            self.assertLess(order.call_args.kwargs['timeout'],8)
    def test_pane_cap(self):
        path=self.a/'panes.jsonl'
        with observe.history(path,'w',128) as h:
            for n in range(200):h.write(str(n)+'\n')
        self.assertLess(path.stat().st_size,129)
        self.assertEqual(path.read_text().splitlines()[-1],'199')
    def test_cycle_cannot_hit_new_process(self):
        self.tick()
        self.m.state.update(cycling=True,generation='a-123-455')
        self.tick(50001)
        self.assertNotIn('stop',self.calls)
    def test_two_manual_requests(self):
        import duo_memory
        for k in 'ab':
            put(self.root/k/'control.json',dict(at=time.time(),ready=True,generation=k+'-1-2'))
        with patch.object(duo,'active',return_value=True),patch.object(duo,'kill') as kill:
            duo.cycle('a',True)
            with self.assertRaises(SystemExit):duo.cycle('b',True)
            duo_memory.release(self.a,'a-1-2')
            with self.assertRaises(SystemExit):duo.cycle('b',True)
            duo_memory.release(self.a,'a-1-3')
            duo.cycle('b',True)
            self.assertEqual(kill.call_count,2)
    def test_events_crossing_turns(self):
        with race.edit(self.root) as d:
            s=d['lanes']['a']
            s.update(real=50,base=50,generation='x')
            race.update(d,'a','x',dict(before=0,after=0,photo=500,first_command=60,times={'120':9,'210':5}),{},[[120,122,['You got the Grass Badge!']],[210,220,['Welcome to the Hall of Fame!']]],{})
            self.assertEqual(len(d['news']),2)
            self.assertEqual(next(iter(d['news'][0].values()))[race.MODELS['a']]['record'],'00:00:43')
            self.assertEqual(next(iter(d['news'][1].values()))[race.MODELS['a']]['record'],'00:00:50')
    def test_wait_only_device(self):
        import bridge
        e=bridge.Endpoint(Mock())
        e.d.save_path=self.root/'save'
        e.d.s.frame.return_value=100
        e.d.frames=Mock()
        with patch.object(e,'view',return_value=1):
            e.call('frames',[30])
        self.assertEqual(e.first_command,100)
    def test_recurring_stale_sample(self):
        for t in range(50000,50100,3):self.tick(t,sample=dict(pid=123,at=t,frame=0,sampleAt=50000,private=5))
        self.assertNotIn('kill',self.calls)
    def test_raw_short_and_out_of_order(self):
        raw=self.a/'field.rgb'
        raw.write_bytes(bytes(2*stills.capture.SIZE))
        pic=bytes(stills.capture.SIZE-4)
        with patch.object(stills.capture,'RAW',raw),patch.object(stills,'ROOT',self.a),patch.object(stills,'note') as note,patch.object(stills.capture,'read',side_effect=[None,(4,pic),(3,pic),(5,pic)]):
            stills.main(limit=2)
        self.assertEqual([c.args[0] for c in note.call_args_list],['short raw frame','raw frames out of order'])
        self.assertEqual([json.loads(x)[1] for x in (self.a/'stills.jsonl').read_text().splitlines()],[4,5])
    def test_observation_short_read(self):
        import sys
        g=Mock()
        g.s.base=0
        g.raw.side_effect=[struct.error(),StopIteration()]
        with patch.dict(sys.modules,sw=Mock(),msvcrt=Mock()),patch.object(observe,'ROOT',self.a),patch.object(observe,'Game',return_value=g),patch.object(observe,'read_failed') as retry,patch.dict(os.environ,SWORD_LANE=''),self.assertRaises(StopIteration):
            observe.main()
        retry.assert_called_once()
        self.assertEqual(g.raw.call_count,2)
