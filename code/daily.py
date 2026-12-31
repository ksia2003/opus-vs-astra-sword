"""Server-side recovery. Only the armed day watcher owns this Sword process."""
import signal,contextlib,fcntl,json,os,subprocess,sys,time
from pathlib import Path
from player import PC_PYTHON
from workshop import put,log
import care,frozen,lane,duo_memory,finish as ending
PS='/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe'
ROOT=lane.root()
AIR=os.getenv('SWORD_AIR')=='1'       # sound, a window for OBS, solo slows when another game is open
START,CYCLE=(25,20) if AIR else (50,45)  # GB free on D: to start, and below which it saves and starts again
LOW=5  # GB of memory that can still be promised on the PC: save and start again. At 2 it is closed as it is.
# How long things may be late on a fully loaded PC before they are taken to be gone (12-27: process starts took 30 s).
CONTROL=90      # s the player goes on while the watcher says nothing new
# A watcher stood still for 170 s on a full PC (12-27) while its game went on; it is replaced after 60 s. A game that is gone or
# another one ends the player at once all the same, and the device itself refuses a picture that stands still.
GRACE=300       # s of late looks or samples that leave a playing game's player alone
SLOW_START=120  # s a start or attach command may take to bring up its watcher before it is asked again
starting=[]     # (start and attach commands still running, when they were sent). A watcher that arrived keeps its line open
# s. The port closes itself about once in twenty player hours (12-29: use after free, both times as a ball was thrown). What was done since
# the last save is played again, and a save takes 2.4 s (median of 42). It was 900.
SAVE_EVERY=480

def pc(*args,timeout=18,linger=False):
    cmd=['pc-run',*args]
    if not linger:return subprocess.run(cmd,stdin=subprocess.DEVNULL,capture_output=True,text=True,errors="replace",check=True,timeout=timeout).stdout.strip()
    # A start is waited for briefly and never cut off: a slow PowerShell must still get to start the watcher.
    starting[:]=[q for q in starting if q[0].poll() is None]
    p=subprocess.Popen(cmd,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=False)
    starting.append((p,time.time()))
    if p.wait(timeout):raise subprocess.CalledProcessError(p.returncode,cmd)
    return ''
def day(action,target=None,reason=None):
    if action=='attach':
        try:return order(action,target=target,timeout=6,linger=True)
        except subprocess.TimeoutExpired:return ''
    if action in ('start','single','together'):
        # The watcher keeps the line open for as long as it lives. The next probe says whether it is there.
        try:return order(action,timeout=7,linger=True)
        except subprocess.TimeoutExpired:return ''
    return order(action,*(['-Reason',reason] if reason else []),target=target)
def on_its_way():
    return any(p.poll() is None and time.time()-at<SLOW_START for p,at in starting)

def order(action,*details,timeout=60,target=None,linger=False):
    extra=['-Budget',os.getenv('SWORD_BUDGET','120')] if lane.selected() else []
    if action in ('single','together'):
        extra+=['-'+action.title()]
        action='start'
    extra+=details
    if target:extra+=['-Target',target]
    if not AIR and os.getenv('SWORD_SAVE'):extra+=['-Save',os.environ['SWORD_SAVE']]
    return pc(PS,'-NoProfile','-ExecutionPolicy','Bypass','-File',ROOT+r'\day.ps1',action,str(int(os.getenv('SWORD_SPEED','1'))),*(['-Air','-Save',os.getenv('SWORD_SAVE','link1')] if AIR else []),*extra,timeout=timeout,**({'linger':True} if linger else {}))
def close_game(command=None,key='solo',expected=None):
    if command is None:
        def command(action,*args):return order(action,target=args[-1] if args else None)
    # During shutdown the watcher can already have closed the recorded game.
    for _ in range(15):
        probe=json.loads(command('probe'))
        if probe['game']:
            tag=f"{key}-{probe['pid']}-{probe['born']}"
            if expected and tag!=expected:raise RuntimeError('game changed before kill')
            command('kill','-Target',tag)
            return
        if not probe['watch']:return
        time.sleep(1)
    raise RuntimeError('watcher still starting')

def maintenance(action,target=None):
    # A save that goes wrong is one that was put off: the game goes on, and so does the picture.
    try:return pc(PC_PYTHON,ROOT+r'\maintenance.py',action,*lane.target(target),'--save-name',os.getenv('SWORD_SAVE','link1'),timeout=240)  # cut off here, it would go on pressing after the lock is let go
    except subprocess.SubprocessError:return 'defer'
load=care.load
@contextlib.contextmanager
def lock(folder,wait=True):
    with (folder/'input.lock').open('a') as f:
        fcntl.flock(f,fcntl.LOCK_EX|(0 if wait else fcntl.LOCK_NB))
        yield
def allowed(folder):
    c=load(folder/'control.json')
    return c.get('generation',c.get('pid')) if c.get('ready') and time.time()-c['at']<CONTROL else None

class Turns:
    """New turns of the player, read as they come. True once its inputs have stopped doing anything (frozen.py)."""
    def __init__(self,folder):
        self.path=folder/'calls.jsonl'
        self.again()
    def again(self):
        self.watch=frozen.Watch()
        self.at=self.path.stat().st_size if self.path.exists() else 0
    def stuck(self):
        if not self.path.exists():return False
        with self.path.open('rb') as f:
            f.seek(self.at)
            for line in f:
                if not line.endswith(b'\n'):break
                self.at+=len(line)
                try:hit=self.watch.feed(json.loads(line))
                except (ValueError,KeyError,TypeError):continue
                if hit:return True
        return False

STEADY=600      # seconds of play after which earlier faults no longer count towards the three
class Monitor:
    def __init__(self,folder,now):
        self.folder=folder
        self.path=folder/'control.json'
        self.state=load(self.path)
        self.samples=[]
        self.last_change=now
        self.frame=None
        self.turns=Turns(folder)
        # The last look that found the game and its samples in order. A monitor started again takes over what it was told.
        self.seen=now if self.state.get('ready') else 0
    def broken(self,now,reason,command):
        """Ends a game that no longer goes on. The next look finds none and starts it from its last save."""
        self.pulse(now,reason,pid=0,cause=reason)
        care.note(self.folder,'game',reason,now)
        command('kill')
    def lately(self,now):
        """Whether it was playing so recently that a late look or sample says nothing yet."""
        return bool(self.state.get('ready')) and now-self.seen<=GRACE
    def pulse(self,now,reason,ready=False,**updates):
        s=self.state
        if ready:
            if s.get('down') and s.get('launch'):
                if now-s['down']>8:care.note(self.folder,'game','playing again' if s.get('played') else 'playing',now,seconds=round(now-s['down']))
            if s.get('down'):care.well(self.folder,'game')
            s.update(down=None,played=True)
            s.setdefault('steady',now)
            if now-s['steady']>=STEADY:s['attempts']=[]
        else:
            if not s.get('down'):s['down']=now
            if reason!='waiting its turn' and now-s['down']>STEADY and not s.get('ended'):
                # The word about restarts says more, and the two taking turns would fill the record at every look.
                if not care.load(self.folder/'help.json').get('game',{}).get('reason','').startswith('three restarts'):
                    care.need(self.folder,'game','not playing for ten minutes: '+reason,now)
        if s.get('reason')!=reason and (self.folder.parent/'night.json').exists():
            log(self.folder/'monitor.jsonl',dict(at=now,what=reason))
        s.update(at=now,reason=reason,ready=ready,**updates)
        put(self.path,s)
    def step(self,p,now,command=day,maint=maintenance):
        s=self.state
        duo=bool(lane.selected())
        if duo and ending.ready(self.folder):return
        for key in ('ram','gpu','free','room'):
            if p.get(key) is None and key in p:p[key]=s.get(key,99 if key!='gpu' else 0)
        low=not duo and (p['free']<2 or p.get('ram',99)<3)
        stale=now-p.get('meterAt',now)>30
        s.update(meter_stale=stale,meter_at=p.get('meterAt'),disk_warning=p['disk']<10)
        if 'challenge' in p:s['challenge']=p['challenge']   # read by duo_screen.py for the sound
        busy=duo and p.get('busy',False)
        if duo:
            import rotation
            # The two local watchers arbitrate critical pressure using exact process handles.
            low=False
            mode=rotation.plan(self.folder,p,now)
            if s.get('busy')!=busy:log(self.folder/'busy.jsonl',dict(at=now,busy=busy))
            s.update(busy=busy,watch=p['watch'],mode=mode,pause_requested=mode=='yield')
            if not p['game']:
                s['generation']=None
                if (self.folder/'finish').exists():
                    if p['watch'] or now-s.get('launch',0)<10:
                        return self.pulse(now,'checking startup',pid=0)
                    self.pulse(now,'no game running',pid=0,finish='empty',ended=True)
                    return (self.folder/'stop').touch()
                if mode in ('yield','wait'):
                    return self.pulse(now,'waiting its turn',pid=0)
        free,disk=p['free'],p['disk']
        room=p.get('room',free) if duo else free
        s.update(free=free,room=room,disk=disk,ram=p.get('ram',99),gpu=p.get('gpu',0))
        if not p['game'] and (not p['allowed'] or low or disk<10 or stale or (duo and (room<3))):
            return self.pulse(now,'blocked',why='waiting for room or permit')
        if not p['game']:
            self.pulse(now,'starting',pid=0)
            if p['watch'] or now-s.get('launch',0)<10:return
            # An earlier start that has not arrived yet: asking again would count as another failed one.
            if on_its_way():return
            if s.get('cycling') and now-s.get('retry',0)<6:return
            if (free<11.6 and not duo) or disk+p.get('raw',0)<START:return self.pulse(now,'low headroom')
            attempts=s.get('attempts',[])
            planned=bool(s.get('cycling'))  # saved and closed by us: not a crash
            if len(attempts)>=3 and not planned:
                care.need(self.folder,'game','three restarts in a row did not hold: '+str(s.get('cause','the game was gone')),now)
                if now-attempts[-1]<600:return self.pulse(now,'repeated crashes')
            with lock(self.folder,False):
                self.pulse(now,'starting',launch=now,attempts=attempts if planned else attempts+[now],resume=False,cycling=False)
                s.pop('steady',None)
                why='saved' if planned else s.pop('cause',None) or ('the game was gone' if s.get('played') else 'first')
                s['lost']=bool(s.get('played')) and why!='saved'  # what the player did since the last save is undone
                command(mode if duo and mode in ('single','together') else 'start')
                log(self.folder/'restarts.jsonl',dict(at=now,why=why))
            return
        m=p.get('sample') or {}
        if not p['watch'] or p.get('hung'):
            self.frame=None
            if now-s.get('attach',0)>8 and not on_its_way():
                s['attach']=now
                command('attach')
            return self.pulse(now,'no fresh watcher',bool(p['watch']) and p['pid']==s.get('pid') and self.lately(now))
        age=max(abs(now-m.get('at',0)),abs(now-m.get('sampleAt',now)))
        if m.get('pid')!=p['pid'] or age>8:
            self.frame=None  # a gap says nothing about whether the picture moved
            same=m.get('pid')==p['pid']==s.get('pid')
            if same and age<=GRACE:self.seen=max(self.seen,now-age)  # late, and still news of the game
            return self.pulse(now,'stale helper sample',same and self.lately(now),age=round(age,1))
        if s.get('cycling') and (p['pid']!=s.get('pid') or (duo and s.get('generation')!=p['generation'])):
            s['cycling']=False
        if s.get('cycling'):
            self.pulse(now,'saved')
            command('stop')
            return
        if p['pid']!=s.get('pid') or (duo and s.get('generation')!=p['generation']):
            if duo:s.update(generation=p['generation'],checkpoint=now)
            self.samples=[]
            s.pop('tight',None)
            self.frame=None
            self.turns.again()
            self.pulse(now,'boot',pid=p['pid'],resume=False,fresh=not p.get('saved',True))
        if 'sampleAt' in m:
            if now-s.get('fresh_probe',now)>10:self.frame=None
            s['fresh_probe']=now
        self.seen=now
        if m['frame']!=self.frame:self.frame,self.last_change=m['frame'],now
        # The longest stop on record is 16 s, and that one ended by itself.
        if now-self.last_change>(60 if m['frame']>900 else 90):return self.broken(now,'the picture stood still',command)
        # A hitch: the player stays, the device itself waits for frames (device.py).
        if now-self.last_change>15:return self.pulse(now,'frame stalled',bool(s.get('ready')))
        if not s.get('resume'):
            if s.get('fresh'):return self.pulse(now,'new game',m['frame']>=60,resume=True)  # no save yet: the language menu, for the player
            if m['frame']<900:return self.pulse(now,'title')
            with lock(self.folder,False):
                self.pulse(now,'continuing',resume=True)
                s['title']=maint('resume')
            return
        if m['frame']<1200 and not s.get('fresh'):return self.pulse(now,'loading')
        # Unchanged input results can also mean a wall, a menu or repeated invalid inputs.
        if self.turns.stuck():care.note(self.folder,'game','inputs did nothing',now)
        self.samples=[v for v in self.samples if now-v[0]<=1800]+[(now,m['private'])]
        # Only what Sword itself takes tells how long it can go on. The free memory of the PC moves by 3 GB for other reasons (hour3).
        t,b=self.samples[0]
        slope=max(0,m['private']-b)*3600/(now-t) if now-t>=600 else 0
        s.update(growth=round(slope,3),private=m['private'])
        if duo and ending.state(self.folder).get('end'):
            return self.pulse(now,'ending',True)
        asked=self.folder/'cycle'    # touched by hand: save and start again at the next quiet moment
        finish=self.folder/'finish'  # the same, but end the run once it is saved
        # A duo emergency takes precedence over a preventive save.
        if duo:
            if stale or p.get('emergency') or room<3:
                s.pop('tight',None)
                short=False
            else:short=duo_memory.warning(s,room,now)
        else:short=not stale and 2<=free<=LOW and now-s.get('short',0)>1800
        pause=duo and s.get('pause_requested')
        if (duo and not (short or pause or asked.exists() or finish.exists() or p.get('emergency'))
                and room>=3 and m.get('quiet') and s.get('ready')
                and now-max(s.get('checkpoint',0),p.get('savedAt',0))>=SAVE_EVERY
                and now-s.get('attempt_save',0)>=30):
            # Keep the player process and generation alive. Its next input waits on the same lock.
            with lock(self.folder,False):
                self.pulse(now,'saving',True,attempt_save=now)
                start=time.monotonic()
                with saving(self):result=maint('checkpoint')
                if result=='saved':
                    import race
                    race.saved(self.folder)
                    s['checkpoint']=now
                log(self.folder/'checkpoints.jsonl',dict(at=now,result=result,seconds=time.monotonic()-start))
                return self.pulse(now+time.monotonic()-start,'playing',True)
        if (not duo or m.get('quiet',True)) and (pause or short or asked.exists() or finish.exists()) and now-s.get('retry',0)>(2 if pause else 30):
            planned=duo and short and not (pause or asked.exists() or finish.exists())
            manual=duo and asked.exists() and not finish.exists()
            gate=duo_memory.reserve(self.folder,now,m['private']) if planned else duo_memory.manual(self.folder) if manual else contextlib.nullcontext(True)
            with gate as selected,lock(self.folder,False):
                if not selected:return self.pulse(now,'playing',True)
                self.pulse(now,'saving',bool(s.get('ready')),retry=now)
                with saving(self):result=maint('save')
                if result=='saved':
                    if duo:
                        import race
                        race.saved(self.folder)
                    if manual or planned:duo_memory.claim(self.folder)
                    if planned:duo_memory.saved(self.folder,time.time())
                    asked.unlink(missing_ok=True)
                    if pause:care.note(self.folder,'game','saved for user game',now)
                    self.pulse(time.time(),'saved',cycling=True,**(dict(short=now) if short else {}))
                    care.note(self.folder,'game','saved and closed: '+('end' if finish.exists() else 'by hand' if not short else f'{room:.1f} GB of memory left'),now)
                    command('stop')
                    if finish.exists():
                        self.pulse(time.time(),'saved',finish='saved',ended=True)
                        (self.folder/'stop').touch()
                    return
        self.pulse(now,'playing',True)
        if duo:duo_memory.release(self.folder,p['generation'])

@contextlib.contextmanager
def saving(m):
    import threading
    stop=threading.Event()
    def pulse():
        while not stop.wait(2):
            m.state['at']=time.time()
            put(m.path,m.state)
    thread=threading.Thread(target=pulse,daemon=True)
    thread.start()
    try:yield
    finally:stop.set();thread.join()

def probe():
    key=lane.selected()
    if not key:return json.loads(day('probe'))
    try:
        raw=pc('cat',f'/mnt/d/swsh/lane-{key}/day.json',timeout=5)
    except subprocess.CalledProcessError as e:
        if 'No such file' not in (e.stderr or ''):raise
        return json.loads(day('probe'))
    m=json.loads(raw)
    if time.time()-m['at']>15:return json.loads(day('probe'))
    if m['save']!=os.environ['SWORD_SAVE'] or m['path'].lower()!=lane.EXE.lower():
        raise ValueError('wrong lane sample')
    lane.generation(key,m['pid'],m['born'])
    return dict(m,game=True,watch=True,hung=False,allowed=True,saved=bool(m['savedAt']),sample=m)

def game(folder):
    timer=None
    if lane.selected():
        import race_clock
        timer=race_clock.start(folder.parent)
    m=Monitor(folder,time.time())
    tag=None
    try:
        while (folder/'day.allow').exists() and not (folder/'stop').exists():
            try:
                if lane.selected() and ending.ready(folder):
                    final=ending.state(folder)
                    if not final.get('final'):
                        time.sleep(1)
                        continue
                    # Only a positively confirmed automatic save permits unattended closure.
                    tag=final.get('generation')
                    if tag and final.get('ending_saved') and tag==m.state.get('generation'):
                        with lock(folder):
                            try:day('stop',tag,'Champion saved')
                            except subprocess.SubprocessError:care.note(folder,'game','close unconfirmed')
                    break
                p=probe()
                tag=f"solo-{p['pid']}-{p['born']}" if p['game'] else None
                if p.get('sample') and p['sample'].get('born')!=p['born']:p['sample']=None
                if lane.selected():
                    tag=lane.generation(lane.selected(),p['pid'],p['born']) if p['game'] else None
                    p['generation']=tag
                    m.step(p,time.time(),lambda a:day(a,tag,m.state.get('reason')),lambda a:maintenance(a,tag))
                else:m.step(p,time.time(),lambda a:day(a,tag,m.state.get('reason')))
            except BlockingIOError:m.pulse(time.time(),'waiting for turn',bool(m.state.get('ready')))
            except Exception as exc:m.pulse(time.time(),type(exc).__name__,m.lately(time.time()))
            time.sleep(2)
    finally:
        if timer:
            timer.set()
            timer.worker.join(2)
            if ending.over(load(folder.parent/'race.json')):
                race_clock.stop(folder.parent)
        m.state['ended']=True
        m.pulse(time.time(),'stopped')


def finished(folder):
    """How many turns have been played out, by the record."""
    path=folder/'calls.jsonl'
    return path.read_bytes().count(b'"kind": "result"') if path.exists() else 0

def player_command(folder):
    cmd=[sys.executable,'-u','player.py',str(folder),'--turns','1000000']
    key=lane.selected()
    if (folder.parent/'night.json').is_file():
        if key!=folder.name or key not in ('a','b'):raise ValueError('night lane missing')
        return cmd+['--astra']
    if key:
        import race
        pick=load(folder.parent/'race.json').get('players',race.DEFAULT_PLAYERS)[key]
        if pick=='astra':cmd+=['--astra']
        elif pick!='opus':raise ValueError('unknown player')
    return cmd

def player(folder,sleep=time.sleep,launch=None):
    """Keeps one player at the running game. A call that fails sent nothing to the game, so the next try only looks again."""
    fails,fresh,told=0,False,load(folder/'cursor.json').get('tag')
    wait=folder/'player.json'
    while (folder/'day.allow').exists() and not (folder/'stop').exists():
        if lane.selected() and ending.retired(folder):return
        closing=bool(lane.selected() and ending.ready(folder))
        pid='closing' if closing else allowed(folder)
        if not pid:
            sleep(1)
            continue
        env=dict(os.environ,SWORD_PID=str(pid),SWORD_ENGINEER='service')
        if load(folder/'control.json').get('lost') and told!=pid:env['SWORD_LOST']='1'
        if fresh:env['SWORD_FRESH']='1'
        told,fresh=pid,False
        turns=finished(folder)
        (folder/'player-error.json').unlink(missing_ok=True)
        if lane.selected() or not fails:put(wait,dict(at=time.time(),state='playing',fails=fails))
        with (folder/'player.log').open('ab') as out:
            p=(launch or subprocess.Popen)(player_command(folder),env=env,start_new_session=True,stdout=out,stderr=out)
        try:
            limit=None
            while p.poll() is None and not (folder/'stop').exists():
                if lane.selected() and ending.ready(folder):
                    # Closing never needs the device. A wedged play call cannot defer it forever.
                    if not ending.state(folder).get('closing') and not ending.retired(folder):
                        if limit is None:limit=time.monotonic()+10
                        if time.monotonic()>limit:
                            with lock(folder):
                                if not ending.state(folder).get('closing'):break
                elif allowed(folder)!=pid:break
                if lane.selected():
                    stamp=folder/'playing'
                    if not stamp.exists() or time.time()-stamp.stat().st_mtime>1:stamp.touch()
                sleep(.4)
                if fails and finished(folder)>turns:
                    care.note(folder,'player','answers again')
                    care.well(folder,'player')
                    fails=0
                    put(wait,dict(at=time.time(),state='playing',fails=0))
        finally:
            if lane.selected():(folder/'playing').unlink(missing_ok=True)
            ended=p.poll() is not None
            if not ended:
                os.killpg(p.pid,signal.SIGTERM)
                try:p.wait(timeout=8)
                except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait()
        if lane.selected() and ending.retired(folder):return
        if ended and not load(folder/'player-error.json').get('call'):
            # Its line to the game broke. When the game itself went, the watcher says so a few seconds later (drill1: counted as the player's fault).
            for _ in range(24):
                if allowed(folder)!=pid:break
                sleep(.5)
        if not ended or allowed(folder)!=pid or (folder/'stop').exists():  # the game went away, not the player
            sleep(1)
            continue
        if finished(folder)>turns:fails=0
        fails+=1
        error=load(folder/'player-error.json')
        why=care.kind(error.get('text','')) if error.get('call') else 'game line'
        until=time.time()+care.pause(fails,why)
        care.note(folder,'player','stopped: '+why,fails=fails,text=error.get('text','')[:160])
        if fails>=3 and why=='answer discarded':care.need(folder,'player','answer discarded; retry in 20 seconds')
        elif fails>=3 or why=='sign-in':care.need(folder,'player',f'{why}; tried again every five minutes')
        # Three times an answer that was neither refused nor cut off: the conversation itself may be spoiled.
        fresh=fails==3 and why=='other'
        put(wait,dict(at=time.time(),state='waiting',since=load(wait).get('since') or time.time(),why=why,fails=fails,until=until))
        while time.time()<until and allowed(folder)==pid and not (folder/'stop').exists():
            if lane.selected() and ending.ready(folder):break
            sleep(1)

if __name__=='__main__':
    folder=Path(sys.argv[2])
    folder.mkdir(exist_ok=True,parents=True)
    signal.signal(signal.SIGTERM,lambda *a:sys.exit(0))
    {'watch':game,'player':player}[sys.argv[1]](folder)
