"""One command for the whole day run. Everything runs as services of this user, so it outlives any session.
  day.py new NAME [--copy SAVE] [--no-nuzlocke]   prepare run NAME: runs/NAME and D:\\swsh\\save-NAME, made the current one (runs/day). Without --copy a new game
  day.py sync                                  put the files of this folder on the PC (only while Sword is off)
  day.py check                                 what stands in the way of starting; changes nothing
  day.py on [--public TITLE FILE]              check, then start. --public also begins the broadcast; it needs runs/day/broadcast.allow, made by hand
  day.py status                                how it is now (status.py)
  day.py cycle                                 save at the next quiet moment and start the game again
  day.py off [--now]                           save, close, end the broadcast, stop everything. --now does not wait for a save"""
import hashlib,json,os,shutil,subprocess,sys,time
from pathlib import Path
import care,onair,status
from daily import pc,order,load,PS,ROOT
from workshop import put,snapshot,log
HERE=Path(__file__).resolve().parent
DAY=HERE/'runs/day'
UNITS=('watch','screen','engineer','player','live')
LINK='/mnt/d/swsh/link1'
EXE='e8eb26e919f78b0f3671cf26e87e19e9c89062496555e71b129191081939ea9f'
FILES=[n+'.py' for n in ('watch_meter','lane','battle','bridge','capture','device','drive','evidence','extensions','guard','host','maintenance','menus','navigator','near','nextscreen','nuzlocke','observe','pace','rules','safety','stills','sw','toolkit','travel')]+[
    'day.ps1','lane.ps1','watch.ps1','stage.ps1','obs.ps1','check.ps1','areas.py','swift.py','live_fast.py','fast-policy.json','locations.json','terrain.zip','wild.json']
FLAGS=('solo.allow','full.cpu','speed.limit')

def say(*a):print(time.strftime('%T'),*a,flush=True)
def unit(*a):return subprocess.run(['systemctl','--user',*a],capture_output=True,text=True)
def running():return [n for n in UNITS if unit('is-active','--quiet','gen8-'+n).returncode==0]
def files():return FILES+sorted(str(p.relative_to(HERE)) for p in (HERE/'overlay').rglob('*') if p.is_file() and p.relative_to(HERE).parts[1]!='data')

def differing():
    names=files()
    out=subprocess.run(['pc-run','bash','-c',f'cd {LINK} && xargs -d "\\n" sha256sum 2>/dev/null; true'],input='\n'.join(names)+'\n',capture_output=True,text=True,timeout=60).stdout
    there={line[66:]:line[:64] for line in out.splitlines()}
    return [n for n in names if there.get(n)!=hashlib.sha256((HERE/n).read_bytes()).hexdigest()]

def sync():
    names=differing()
    if not names:return say('the PC has the same files')
    if json.loads(order('probe'))['game']:raise SystemExit('Sword is running; its files stay as they are')
    tar=subprocess.Popen(['tar','-C',str(HERE),'-cf','-',*names],stdout=subprocess.PIPE)
    subprocess.run(['pc-run','tar','--no-same-owner','--no-same-permissions','-m','-xf','-','-C',LINK],stdin=tar.stdout,check=True,timeout=120)
    left=differing()
    say('sent',', '.join(names),'| still different: '+', '.join(left) if left else '| all the same now')

def problems(p,differ,obs,server):
    """Every reason not to start, in words. p: check.ps1, obs: profile, scenes, sources, sending; server: what this machine says."""
    bad=[]
    if server['running']:bad.append('already on: '+', '.join(server['running']))
    if server['free']<3:bad.append(f"server disk: {server['free']:.1f} GB left, needs 3")
    bad+=server['missing']
    # His own games never hold ours back (his decision, 12-28): only a Sword left running is in the way.
    swords=[g for g in p['games'] if g.lower()=='swshrecomp']
    if swords:bad.append('running on the PC: '+', '.join(swords))
    if p['left']:bad.append('left over from an earlier run on the PC: '+', '.join(p['left']))
    if p['frames']:bad.append(f"{p['frames']} old picture files in the game's folder")
    for key,least,name in (('free',11.6,'memory that can be promised'),('ram',3,'free memory'),('disk',35,'D: with the old picture file counted in'),('c',10,'C:')):
        if p[key]<least:bad.append(f'{name}: {p[key]:.1f} GB, needs {least}')
    if p['exe']!=EXE:bad.append('another build of the game')
    if p['cable']!='cable':bad.append(f"sound: the cable build is not in place ({p['cable']}); cable.ps1 on")
    if p['sound']!=1:bad.append('sound: no single working VB-Audio Virtual Cable')
    if not p['saved'] and not p['new']:bad.append('no save, and not prepared as a new game')
    if differ:bad.append('files differ from the PC (day.py sync): '+', '.join(differ))
    if not p['obs']:bad.append('OBS is not running')
    elif 'error' in obs:bad.append('OBS gives no answer: '+obs['error'])
    else:
        if obs['profile']!=onair.REAL:bad.append('OBS profile is '+obs['profile'])
        for name in ('Gen8 Game','Gen8 Overlay','Gen8 Sound'):
            if name not in obs['sources']:bad.append(f'OBS scene Gen8 Live lacks {name}')
        if any(obs['sending']):bad.append('OBS is already sending')
    return bad

def look():
    try:p=json.loads(pc(PS,'-NoProfile','-ExecutionPolicy','Bypass','-File',ROOT+r'\check.ps1',save(),timeout=60))
    except subprocess.CalledProcessError as e:raise SystemExit('the PC check failed (day.py sync first?): '+(e.stderr or '')[-200:].strip())
    except subprocess.TimeoutExpired:raise SystemExit('the PC gives no answer')
    try:
        items=onair.ask('GetSceneItemList',sceneName='Gen8 Live')['sceneItems']
        obs=dict(profile=onair.ask('GetProfileList')['currentProfileName'],sources=[i['sourceName'] for i in items if i['sceneItemEnabled']],sending=onair.outputs())
    except Exception as e:obs=dict(error=str(e)[-120:])
    disk=os.statvfs(HERE)
    missing=[f'missing: {f}' for f in (DAY/'day.env',Path.home()/'.config/bb2/claude-oauth-token',Path.home()/'.local/bin/claude') if not f.exists()]
    return problems(p,differing(),obs,dict(running=running(),free=disk.f_bavail*disk.f_frsize/2**30,missing=missing))

def settings(folder=None):
    path=(folder or DAY)/'day.env'
    return dict(line.split('=',1) for line in path.read_text().splitlines() if '=' in line) if path.exists() else {}
def save():return settings().get('SWORD_SAVE','link1')

def prepare(name,old,copied,rules=True):
    """The run's folder on this machine. Empty: the player's conversation, note, time and cost, turns, Boxes, team, map, walls, fallen, the engineer's requests.
    Kept, because it is in the main code and not in a run: the engineer's fixes once merged, the terrain, the names of places."""
    folder=HERE/'runs'/name
    folder.mkdir()
    put(folder/'page.json',dict(team={},species={},box=[],map=None))  # or the screen would show the team of the run before
    put(folder/'rules.json',dict(nuzlocke=rules))
    # A copy of a save is the same journey: who fell there has fallen here too.
    if copied and (HERE/'runs'/copied/'ledger.json').exists():shutil.copyfile(HERE/'runs'/copied/'ledger.json',folder/'ledger.json')
    (folder/'day.env').write_text(f'SWORD_AIR=1\nSWORD_SPEED=4\nSWORD_SAVE={name}\nSWORD_SYNC_START=1\n')
    loose=[]
    if old:
        desk=load(old/'engineering/desk.json')
        now=snapshot()
        from engineering import included
        loose=[c['job'] for c in desk.get('changes',[]) if not included(now,c['patch'])]
    return folder,loose

def new(name,copied=None,rules=True):
    if not name.replace('-','').isalnum() or name=='day':raise SystemExit('a name of letters, digits and -')
    if running():raise SystemExit('a run is on')
    if (HERE/'runs'/name).exists():raise SystemExit(f'runs/{name} is already there')
    if json.loads(order('probe'))['game']:raise SystemExit('Sword is running')
    there=pc('bash','-c',f'test -e /mnt/d/swsh/save-{name} && echo yes || echo no')
    if there!='no':raise SystemExit(f'save-{name} is already there')
    if copied:pc('bash','-c',f'set -e; test -s /mnt/d/swsh/save-{copied}/save_0/main; cp -r /mnt/d/swsh/save-{copied} /mnt/d/swsh/save-{name}; rm -f {LINK}/new.allow',timeout=60)
    else:pc('bash','-c',f'mkdir /mnt/d/swsh/save-{name} && echo {name} > {LINK}/new.allow')
    pc('bash','-c',f'rm -f {LINK}/nuzlocke/{name}.json')  # of a run whose folder here is gone
    old=DAY.resolve() if DAY.is_symlink() else None
    folder,loose=prepare(name,old,copied,rules)
    if DAY.is_symlink():DAY.unlink()
    DAY.symlink_to(name)
    say(f'runs/{name} and save-{name} are ready:',f'a copy of save-{copied}' if copied else 'a new game','| nuzlocke','on' if rules else 'off')
    if loose:say('fixes of the last run that are not in the main code (merge_run.py):',', '.join(loose))

def on(public=None):
    if public and not (DAY/'broadcast.allow').exists():raise SystemExit('runs/day/broadcast.allow is not there: the public broadcast has not been permitted')
    bad=look()
    if bad:raise SystemExit('not started:\n- '+'\n- '.join(bad))
    say('nothing in the way')
    for n in ('stop','finish','cycle','ended','help.json','player.json','player-error.json','control.json','live.json'):(DAY/n).unlink(missing_ok=True)
    pc('bash','-c',f'cd {LINK} && rm -f stop speed.limit day.pid && touch solo.allow full.cpu')
    (DAY/'day.allow').touch()
    unit('link','--force',*[str(p) for p in sorted((HERE/'systemd').glob('gen8*'))])
    unit('daemon-reload')
    unit('reset-failed','gen8-*')
    unit('start',*[f'gen8-{n}.service' for n in ('watch','screen','engineer')])
    end=time.time()+240
    while time.time()<end:
        c=load(DAY/'control.json')
        if c.get('ready'):break
        if load(DAY/'help.json') or not running():break
        time.sleep(2)
    if not c.get('ready'):
        raise SystemExit('the game did not come up: '+str(c.get('reason')))
    say('the game is up')
    if public:
        onair.ask('SetCurrentProgramScene',sceneName='Gen8 Live')
        time.sleep(5)
        if not onair.start('public',*public):
            onair.stop()
            raise SystemExit('YouTube did not go live')
    unit('start','gen8.target')
    unit('enable','gen8.target')
    say('on:',', '.join(running()))

def off(now=False,limit=1500):
    """Waits for the save as long as a battle or a scene lasts. The cover is up from the save on, so the broadcast ends on it."""
    if not now:  # it may be loading or covered for a moment
        for _ in range(45):
            if load(DAY/'control.json').get('ready') or 'watch' not in running():break
            time.sleep(2)
    if not now and not load(DAY/'control.json').get('ready'):raise SystemExit('save not confirmed')
    if not now:
        (DAY/'finish').touch()
        say('waiting for a quiet moment to save')
        end=time.time()+limit
        while time.time()<end and not (DAY/'stop').exists() and 'watch' in running():time.sleep(2)
        if not (DAY/'stop').exists():
            (DAY/'finish').unlink(missing_ok=True)
            raise SystemExit('not saved yet, so nothing was stopped. Again later, or off --now')
        say('saved')
    if load(onair.STATE).get('wanted'):
        time.sleep(4)
        onair.stop()
    (DAY/'stop').touch()
    # Ending a service alone never closes Sword.
    unit('stop','gen8-player','gen8-live','gen8-engineer')
    unit('stop','gen8-screen')
    unit('stop','gen8-watch','gen8.target')
    (DAY/'day.allow').unlink(missing_ok=True)
    unit('disable','gen8.target')
    import daily
    daily.close_game()
    pc('bash','-c',f'cd {LINK} && rm -f '+' '.join(FLAGS))
    p=json.loads(pc(PS,'-NoProfile','-ExecutionPolicy','Bypass','-File',ROOT+r'\check.ps1',save(),timeout=60))
    left=running()+[g for g in p['games'] if g=='SwShRecomp']+p['left']
    say('still running: '+', '.join(left) if left else 'all off')
    return not left

if __name__=='__main__':
    a=sys.argv[1:]
    if not a:raise SystemExit(__doc__)
    if a[0] not in ('new','sync') and not DAY.exists():raise SystemExit('no run prepared: day.py new NAME')
    os.environ.update(settings())
    if a[0]=='new':new(a[1],a[a.index('--copy')+1] if '--copy' in a else None,'--no-nuzlocke' not in a)
    elif a[0]=='sync':sync()
    elif a[0]=='check':
        bad=look()
        print('nothing in the way' if not bad else '- '+'\n- '.join(bad))
        sys.exit(bool(bad))
    elif a[0]=='on':on((a[2],Path(a[3]).read_text()) if '--public' in a else None)
    elif a[0]=='off':sys.exit(not off('--now' in a))
    elif a[0]=='status':sys.exit(status.main(DAY))
    elif a[0]=='cycle':(DAY/'cycle').touch()
    else:raise SystemExit(__doc__)
