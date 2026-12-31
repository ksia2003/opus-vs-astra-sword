"""The recording of a public duo broadcast: YouTube may keep no replay over 12 hours, so this is the only full copy.
  record.py rec <run>    OBS records while the broadcast is live, an hour a file, started again whenever it is off
  record.py move <run>   finished files go from the PC to the owner's Drive one at a time; a file is deleted here only once it is whole there
Both are services of their own with their own line to OBS: nothing here stops, restarts or waits on a stream or a game.
<run>/rec.json is the recorder's state, runs/rec-move.json stands as long as something is left to do, runs/rec-move-state.json is the mover's."""
import json,shutil,subprocess,sys,time
from pathlib import Path
import daily, duo_air, obs
from daily import load
from workshop import put, log

HERE=Path(__file__).resolve().parent
PROFILE='BB2 YouTube'
def rehearsal(folder):
    """A private broadcast that is to be recorded and moved like a public one: runs/<run>/rehearsal, made by hand."""
    return (folder/'rehearsal').is_file()
# A folder of its own: whatever is in it is ours to move.
DIR_WIN,DIR=r'D:\swsh\air\public-rec','/mnt/d/swsh/air/public-rec'
DEST='drive:Recordings'
SPLIT=30  # minutes a file
# The same Drive folder as this server has it (the person's own connection, with a key of its own).
MOUNT=Path.home()/'my-drive/personal'
# GB free on D:. A lane will not restart its game below 25 (daily.START), so the recording gives way first, 5 GB and about
# two and a half hours of recording earlier; it comes back only with room for more than two further files.
LOW,RESUME=30,35
# MB/s. The recording grows by about 0.5; 2 is four times that and what the last broadcast ran with. Nothing on air: 16.
LIVE_RATE,IDLE_RATE='2M','16M'
LIVE_PACE,IDLE_PACE=4,16  # from the PC to this server
MISSING=300  # s without a growing recording before status complains

def ask(kind,**data):
    r=obs.call([(kind,data)])[0] or {}
    if 'error' in r:raise RuntimeError(kind+' '+str(r.get('comment')))
    return r

def parameter(ask,name,value=None):
    where=dict(parameterCategory='AdvOut',parameterName=name)
    if value is None:return ask('GetProfileParameter',**where).get('parameterValue')
    ask('SetProfileParameter',**where,parameterValue=value)

def tick(s,now,air,ask,free,wanted,profile=PROFILE):
    """One look. s is the state kept between looks, free the GB on D: or None when not looked at this time."""
    if free is not None:
        s['free']=free
        if free<LOW:s['low']=True
        elif free>=RESUME:s['low']=False
    got=ask('GetRecordStatus')
    on=got['outputActive']
    real=ask('GetProfileList')['currentProfileName']==profile
    here=parameter(ask,'RecFilePath') if real else None
    ours=here==DIR_WIN
    s['recording']=bool(on and ours)
    if air.get('ended'):
        if on and ours:
            ask('StopRecord')  # done only when a later look finds it off
            return
        if ours and s.get('previous'):parameter(ask,'RecFilePath',s['previous'])
        s.update(done=True,recording=False)
        s.pop('why',None)
        return
    if on and not ours:
        s['why']='recording goes elsewhere'
        return
    if on:
        if s.get('low'):
            ask('StopRecord')
            s.update(recording=False,why='PC disk low')
        elif got.get('outputPaused') and wanted:ask('ResumeRecord')
        elif got.get('outputBytes')!=s.get('bytes'):
            s.update(bytes=got.get('outputBytes'),good=now,tries=0)
            s.pop('why',None)
        else:s['why']='recording stands still'
        return
    if s.get('low'):
        s['why']='PC disk low'
        return
    if not wanted or not real or s.get('free') is None:return
    if ask('GetCurrentProgramScene')['currentProgramSceneName']!=air.get('scene'):
        s['why']='OBS shows another scene'
        return
    # A start that fails can put a message on his screen: three tries a minute apart, then one each half hour.
    tries=s.get('tries',0)
    if now-s.get('attempt',0)<(1800 if tries>=3 else 60):
        s['why']='OBS did not start the recording'
        return
    if not ours:
        s['previous']=here
        parameter(ask,'RecFilePath',DIR_WIN)
    for name,value in (('RecSplitFile','true'),('RecSplitFileType','Time'),('RecSplitFileTime',str(SPLIT))):
        if parameter(ask,name)!=value:parameter(ask,name,value)
    s.update(attempt=now,tries=tries+1,bytes=None)
    ask('StartRecord')

def disk():
    """GB free on D:, making our folder on the way: OBS asks on screen about a folder that is not there."""
    try:return int(daily.pc('bash','-c',f'mkdir -p {DIR} && df --output=avail -BG /mnt/d | tail -1').rstrip('G'))
    except (OSError,ValueError,subprocess.SubprocessError):return None

def rec(folder,sleep=time.sleep):
    path=folder/'rec.json'
    s=load(path)
    looks,said=0,None
    while not s.get('done'):
        air=load(folder/'air.json')
        if air.get('privacy')=='private' and not rehearsal(folder):return
        if air:
            free=disk() if looks%6==0 or s.get('free') is None else None
            try:
                from finish import over
                tick(s,time.time(),air,ask,free,duo_air.wanted(folder) and not over(load(folder/'race.json')),
                     profile='Gen8 Test' if air.get('privacy')=='private' else PROFILE)
                s.pop('error',None)
            except (Exception,SystemExit) as e:
                s.update(error=type(e).__name__,why='OBS does not answer')
        s['at']=time.time()
        put(path,s)
        now=(s.get('recording'),s.get('why'),s.get('done'),s.get('error'))
        if now!=said:log(folder/'rec.jsonl',dict(s))
        said=now
        looks+=1
        if not s.get('done'):sleep(10)

def marker(folder):return load(folder.parent/'rec-move.json')

def arm(folder):
    (folder/'rec.json').unlink(missing_ok=True)
    put(folder.parent/'rec-move.json',dict(run=str(folder),since=time.time()))

def remote(cmd,**more):
    """recmove.py, run on the PC. Only one upload at a time, also after a lost line left one behind (flock)."""
    source='CFG='+ascii(dict(cmd=cmd,dir=DIR,dest=DEST,**more))+'\n'+(HERE/'recmove.py').read_text()
    lock=['flock','-n','/tmp/gen8-rec-move.lock'] if cmd=='move' else []
    r=subprocess.run(['pc-run',*lock,'python3','-'],input=source,capture_output=True,text=True,errors='replace',
                     timeout={'move':6000,'print':900,'drop':300}.get(cmd,120))
    lines=r.stdout.strip().splitlines()
    if r.returncode or not lines:
        raise RuntimeError('an upload is still running' if cmd=='move' and r.returncode==1 and not lines else 'PC gave no answer')
    return json.loads(lines[-1])

def carry(name,runs,remote=remote,mount=MOUNT,sleep=time.sleep):
    """One file from the PC through this server into the Drive folder mounted here. The PC deletes its own only when Google's copy has
    the same size and MD5; until then every step may be done again."""
    into=mount/DEST.split(':',1)[1]
    if not mount.is_mount():return remote('move',name=name,rate=LIVE_RATE if on_air(runs) else IDLE_RATE)
    start=time.time()
    r=remote('print',name=name)
    if not r.get('ok'):return r
    size,digest=r['size'],r['md5']
    if not r['there']:
        if shutil.disk_usage(Path.home()).free<size+5*2**30:return dict(ok=False,why='server disk low')
        into.mkdir(exist_ok=True)
        source='CFG='+ascii(dict(cmd='give',dir=DIR,name=name,rate=LIVE_PACE if on_air(runs) else IDLE_PACE))+'\n'+(HERE/'recmove.py').read_text()
        with open(into/name,'wb') as f:
            code=subprocess.run(['pc-run','python3','-'],input=source.encode(),stdout=f,stderr=subprocess.DEVNULL,timeout=3600).returncode
        if code or (into/name).stat().st_size!=size:return dict(ok=False,why='copy to the server broke off')
    for _ in range(40):
        sleep(30)
        try:r=remote('drop',name=name,size=size,md5=digest)
        except (RuntimeError,ValueError,subprocess.SubprocessError):continue
        if not r.get('ok') and r.get('why')=='still being written':return r
        if r.get('there'):return dict(ok=True,bytes=size,seconds=round(time.time()-start,1))
    return dict(ok=False,why='not whole on the Drive after 20 min')

def on_air(runs):
    return any(load(p).get('wanted') for p in (runs/'duo/air.json',runs/'onair.json'))

def step(runs,s,remote=remote,now=None,send=None):
    """Moves at most one file. Returns the seconds to wait, or None when nothing is left and nothing more will come."""
    m=load(runs/'rec-move.json')
    if not m:return None
    state=load(Path(m['run'])/'rec.json')
    done=state.get('done')  # read before the listing: a last file cannot appear after it
    got=remote('list')
    held=got['all'][-1:] if state.get('recording') and not done else []
    s['waiting']=len(got['all'])-len(held)
    if done and not got['all']:
        if load(runs/'rec-move.json')==m:(runs/'rec-move.json').unlink()
        return None
    names=[n for n in got['closed'] if n not in held]
    if not names:return 60
    fails=s.setdefault('fails',{})
    name=min(names,key=lambda n:(fails.get(n,0),n))  # one bad file does not hold the others
    try:r=send(name,runs) if send else remote('move',name=name,rate=LIVE_RATE if on_air(runs) else IDLE_RATE)
    except (RuntimeError,ValueError,subprocess.SubprocessError) as e:r=dict(ok=False,why=str(e)[:200])
    log(runs/'rec-move.jsonl',dict(at=now or time.time(),name=name,**r))
    if r.get('ok'):
        fails.pop(name,None)
        s.update(last_ok=now or time.time(),waiting=s['waiting']-1)
        s.pop('why',None)
        return 5
    fails[name]=fails.get(name,0)+1
    s['why']=r.get('why')
    return min(900,60*2**min(fails[name]-1,4))  # Google turns the shared key away for a while now and then

def move(runs,sleep=time.sleep):
    path=runs/'rec-move-state.json'
    s=load(path)
    while True:
        try:wait=step(runs,s,send=carry)
        except (RuntimeError,OSError,ValueError,subprocess.SubprocessError) as e:
            s['why'],wait=str(e)[:200],60
        put(path,dict(s,at=time.time()))
        if wait is None:return
        sleep(wait)

def count():
    """Files still on the PC, or None when it does not answer."""
    try:return int(daily.pc('bash','-c',f'ls {DIR} 2>/dev/null | grep -c "\\.mkv$"; true'))
    except (OSError,ValueError,subprocess.SubprocessError):return None

def status(folder,recorder_up,mover_up,now,count_files=None):
    """A line for duo.py status and what is wrong. Nothing for a run that has no public broadcast and nothing left over."""
    air,s,m=load(folder/'air.json'),load(folder/'rec.json'),marker(folder)
    live=(air.get('privacy')=='public' or rehearsal(folder)) and not air.get('ended') and bool(air.get('wanted'))
    if not live and not m:return '',[]
    bad=[]
    n=(count_files or count)()
    on=bool(s.get('recording')) and recorder_up and 0<=now-s.get('at',0)<60
    waiting=None if n is None else max(0,n-int(on))
    line='recording '+('on' if on else 'off')+' | files waiting to move: '+('unknown' if waiting is None else str(waiting))
    if live:
        since=s.get('good') or air.get('sent_at') or air.get('started') or now
        if now-since>MISSING:
            why=s.get('why') if recorder_up else 'recorder service stopped'
            bad.append(f'recording missing for {int((now-since)//60)} min'+(f' ({why})' if why else ''))
    if m and not mover_up and (waiting or not live):bad.append('recording mover stopped')
    return line,bad

if __name__=='__main__':
    folder=Path(sys.argv[2]).resolve()
    if sys.argv[1]=='rec':
        obs.use_duo()
        obs.stay=True
        rec(folder)
    else:move(folder.parent)
