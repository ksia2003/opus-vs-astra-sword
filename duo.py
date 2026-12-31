"""Two Sword runs with optional shared broadcast. See DUO.md for the PC trial."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import finish, race, daily, day, status, duo_air, duo_scene, onair, record
from workshop import put

HERE=Path(__file__).resolve().parent
CURRENT=HERE/'runs/duo'
LANES='ab'
ROLES=('watch','player')
PC='/mnt/d/swsh'
PREFIX='sword-duo-'

def both(fn):
    with ThreadPoolExecutor(2) as pool:return list(pool.map(fn,LANES))

def folder(k):return CURRENT.resolve()/k
def link(k):return f'{PC}/lane-{k}'
def root(k):return 'D:\\swsh\\lane-'+k
def unit(k,role):return PREFIX+role+('-'+k if k else '')
def active(k,role):return day.unit('is-active','--quiet',unit(k,role)).returncode==0

def idle():
    if day.running() or active('','live') or active('','engineer') or active('','screen') or any(active(k,r) for k in LANES for r in ROLES):
        raise SystemExit('stop the running services first')
    if daily.pc(daily.PS,'-NoProfile','-Command',
                "if(Get-Process SwShRecomp -ErrorAction SilentlyContinue){'busy'}else{'idle'}")!='idle':
        raise SystemExit('Sword already running')

def files():
    return day.files()+['run.ps1','audio/cable.ps1','night_probe.py']

def sync():
    idle()
    # Only code and static assets. Never copy another game's data or login.
    archive=subprocess.check_output(['tar','-C',str(HERE),'-cf','-',*files()])
    for k in LANES:
        path=link(k)
        cmd=f'''set -e
mkdir -p {path}/overlay/data
cd {path}
tar --no-same-owner --no-same-permissions -m -xf -
cp audio/cable.ps1 cable.ps1
cp ../link1/title.jpg title.jpg
# Without the planner's library every walk silently falls back to feeling its way.
mkdir -p .navlib
cp -a ../link1/.navlib/. .navlib/
'''
        subprocess.run(['pc-run','bash','-c',cmd],input=archive,check=True,timeout=150)
        verify(k)

def verify(k):
    names=files()
    expect={n:hashlib.sha256((HERE/n).read_bytes()).hexdigest() for n in names}
    expect['cable.ps1']=expect['audio/cable.ps1']
    cmd=f'cd {link(k)} && test -s title.jpg && test -s .navlib/shapely/__init__.py && xargs -d "\\n" sha256sum'
    r=subprocess.run(['pc-run','bash','-c',cmd],input='\n'.join(expect)+'\n',text=True,capture_output=True,timeout=90)
    if r.returncode or {l[66:]:l[:64] for l in r.stdout.splitlines()}!=expect:
        raise SystemExit('lane '+k+' files differ, run duo.py sync')

def prepare(path,budget,penalty=race.DEFAULT,players=None,engineer='opus'):
    if not 60<=budget<=240:raise ValueError('budget must be 60..240')
    path.mkdir()
    race.start(path,penalty,players,engineer)
    for k in LANES:
        f=path/k
        f.mkdir()
        put(f/'rules.json',dict(nuzlocke=True))
        put(f/'page.json',dict(team={},species={},box=[],map=None))
        (f/'day.env').write_text(f'SWORD_LANE={k}\nSWORD_BUDGET={budget}\nSWORD_SAVE={path.name}-{k}\n'
            'SWORD_AIR=1\nSWORD_SPEED=4\n')

def new(name,budget,penalty=race.DEFAULT,players=None,engineer='opus'):
    if not re.fullmatch('[A-Za-z0-9][A-Za-z0-9-]{0,44}',name) or name in ('day','duo'):
        raise SystemExit('choose a new run name')
    path=HERE/'runs'/name
    if path.exists() or path.is_symlink():raise SystemExit('run already exists')
    idle()
    both(verify)
    daily.pc('bash','-c',f'''set -e
cd {PC}
for k in a b; do test ! -e save-{name}-$k; done
for k in a b; do
 mkdir save-{name}-$k
 if test -f lane-$k/save.name && ! test -f lane-$k/log.name; then cp lane-$k/save.name lane-$k/log.name; fi
 echo {name}-$k >lane-$k/save.name
 echo {name}-$k >lane-$k/new.allow
done''')
    prepare(path,budget,penalty,players,engineer)
    tmp=path.parent/'.duo-next'
    tmp.symlink_to(name)
    tmp.replace(CURRENT)

# His own games never hold ours back (his decision, 12-28): only a Sword left running is in the way.
def clear_for_trial(games,night=False):
    return not any(g.lower()=='swshrecomp' for g in games)

def check(privacy=None):
    if (CURRENT/'resume.json').exists() or any(daily.load(CURRENT/'air.json').get(flag) for flag in ('wanted','sending')):
        raise SystemExit('already armed, use resume or off')
    idle()
    if shutil.disk_usage(HERE).free<3*2**30:raise SystemExit('server disk low')
    roster=daily.load(CURRENT/'race.json')
    need=set(roster.get('players',race.DEFAULT_PLAYERS).values())|{roster.get('engineer','opus')}
    files_needed=[]
    if 'opus' in need:files_needed+=['.config/bb2/claude-oauth-token','.local/bin/claude']
    if 'astra' in need:files_needed+=['.config/bb2/bin/codex','.config/bb2/codex-home/auth.json']
    for name in files_needed:
        if not (Path.home()/name).exists():raise SystemExit('player setup incomplete')
    def one(k):
        verify(k)
        config=day.settings(folder(k))
        if config['SWORD_LANE']!=k or config['SWORD_SAVE']!=folder(k).parent.name+'-'+k:
            raise SystemExit('wrong lane settings')
        p=json.loads(daily.pc(daily.PS,'-NoProfile','-ExecutionPolicy','Bypass','-File',
                              root(k)+'\\check.ps1',config['SWORD_SAVE'],timeout=60))
        overnight=not privacy and CURRENT.resolve().name=='night1'
        if overnight and k=='a':
            put(CURRENT/'preflight.json',dict(at=time.time(),games=p['games']))
        if (not clear_for_trial(p['games'],overnight) or p['left'] or p['frames'] or p['exe']!=day.EXE or not (p['saved'] or p['new'])
            or p.get('room',p['free'])<(3 if overnight else 19) or p['disk']<35 or p['c']<10):
            raise SystemExit('lane '+k+' blocked: '+json.dumps(p))
        if privacy and (not p['obs'] or p['cable']!='cable' or p['sound']!=1):
            raise SystemExit('OBS or cable unavailable')
        return config['SWORD_BUDGET']
    if len(set(both(one)))!=1:raise SystemExit('different frame budgets')
    if privacy:
        duo_air.profile(privacy)
        duo_scene.build()
    print('both ready')

def service(k,role,at=None):
    f=at or folder(k)
    env=day.settings(f) if k else {}
    args={'watch':['daily.py','watch'],'player':['daily.py','player'],
          'engineer':['engineer_service.py'],'screen':['duo_screen.py'],'live':['duo_air.py'],
          'record':['record.py','rec'],'mover':['record.py','move']}[role]
    return ['systemd-run','--user','--collect','--unit='+unit(k,role),'--working-directory='+str(HERE),
        '--property=Restart=on-failure','--property=RestartSec=4','--property=UMask=0077',
        '--setenv=PATH='+os.environ['PATH'],*['--setenv='+n+'='+v for n,v in env.items()],
        sys.executable,'-u',*args,str(f)]+(['--shared'] if role=='engineer' else [])

def launch(k,role,at=None):
    if role=='screen':
        result=day.unit('enable',str(HERE/'systemd/sword-duo-resume.service'))
        if result.returncode:raise SystemExit('cannot enable reboot recovery')
    subprocess.run(service(k,role,at),check=True)

def recording():
    """Starts whatever of the public recording is owed and not running. It matters less than the stream and the games: never raises."""
    try:
        run=CURRENT.resolve()
        m=record.marker(run)
        if not m:return
        if not active('','mover'):launch('','mover')
        # A recorder whose broadcast ended without it still has to stop OBS, even when another run has been prepared since.
        at=Path(m['run'])
        if not daily.load(at/'rec.json').get('done') and not active('','record'):launch('','record',at)
    except Exception as e:print('recording not started:',type(e).__name__)

def resume():
    # The PC may still have both games and OBS. Reattach without creating another event.
    if finish.over(daily.load(CURRENT/'race.json')):return
    recording()  # first: files may wait to be moved long after the broadcast was taken down
    plan=daily.load(CURRENT/'resume.json')
    if not plan:return
    if day.running():raise SystemExit('solo active')
    jobs=[('','screen'),('','engineer')]
    for k in LANES:
        if not finish.retired(folder(k)) and (folder(k)/'day.allow').exists() and not (folder(k)/'stop').exists():
            jobs.extend((k,r) for r in ROLES)
    if plan['air'] and duo_air.wanted(CURRENT):jobs.append(('','live'))
    for k,role in jobs:
        if (CURRENT/'resume.json').exists() and not active(k,role):launch(k,role)
    if (CURRENT/'night.json').exists():
        import night
        if night.armed(CURRENT):night.launch(CURRENT.resolve())


def ready():
    left=[k for k in LANES if not finish.retired(folder(k))]
    if len(left)<2:return bool(left and daily.allowed(folder(left[0])))
    owner=daily.load(CURRENT/'rotation.json').get('owner')
    if owner in ('a','b'):
        return bool(daily.allowed(folder(owner)))
    return all(daily.allowed(folder(k)) for k in LANES)

def on(privacy=None,title='',description=''):
    if privacy and (CURRENT/'night.json').exists():raise SystemExit('overnight run must stay offline')
    if privacy and (CURRENT/'unsafe').exists():raise SystemExit('private safety stop latched')
    if privacy and not duo_air.permitted(CURRENT,privacy):raise SystemExit('runs/duo/broadcast.allow required')
    if finish.over(daily.load(CURRENT/'race.json')):raise SystemExit('race over')
    check(privacy)
    for name in ('live.json','air.json','help.json'):(CURRENT/name).unlink(missing_ok=True)
    (CURRENT/'rotation.json').unlink(missing_ok=True)
    (CURRENT/'restart.json').unlink(missing_ok=True)
    for k in LANES:
        f=folder(k)
        if finish.retired(f):continue
        for n in ('playing','stop','finish','cycle','ended','help.json','player.json','player-error.json','control.json'):
            (f/n).unlink(missing_ok=True)
        (f/'day.allow').touch()
    try:
        daily.pc('bash','-c',f'cd {PC} && touch lane-{{a,b}}/{{solo.allow,full.cpu}}')
        launch('','screen')
        both(lambda k:None if finish.retired(folder(k)) else launch(k,'watch'))
        end=time.monotonic()+240
        while not ready():
            if time.monotonic()>=end:raise SystemExit('startup timed out')
            time.sleep(1)
        launch('','engineer')
        if privacy:
            duo_air.start(CURRENT,privacy,title,description)
            launch('','live')
        both(lambda k:None if finish.retired(folder(k)) else launch(k,'player'))
        put(CURRENT/'resume.json',dict(air=bool(privacy)))
    except BaseException:
        if privacy and daily.load(CURRENT/'air.json').get('sending'):onair.stop(CURRENT)
        raise
    if privacy=='public' or privacy and record.rehearsal(CURRENT.resolve()):
        try:
            day.unit('stop',unit('','record'))
            record.arm(CURRENT.resolve())
        except Exception as e:print('recording not started:',type(e).__name__)
        recording()

def device(k,action,*args):
    save=day.settings(folder(k))['SWORD_SAVE']
    return daily.pc(daily.PS,'-NoProfile','-ExecutionPolicy','Bypass','-File',root(k)+'\\day.ps1',
                    action,'-Air','-Save',save,*args,timeout=35)

def kill(k):
    tag=daily.load(folder(k)/'control.json').get('generation')
    daily.close_game(lambda *a:device(k,*a),k,tag)

def off(now=False):
    if not now:
        pending=[]
        for k in LANES:
            if finish.retired(folder(k)):continue
            if active(k,'watch'):pending.append(folder(k))
            else:
                p=json.loads(device(k,'probe'))
                if p['game'] or p['watch']:raise SystemExit('watcher missing, save unconfirmed: '+k)
        for f in pending:(f/'finish').touch()
        until=time.monotonic()+1500
        while pending:
            pending=[f for f in pending if not finish.retired(f) and not ((f/'stop').exists() and
                     daily.load(f/'control.json').get('finish') in ('saved','empty'))]
            if time.monotonic()>until:
                for f in pending:(f/'finish').unlink(missing_ok=True)
                raise SystemExit('still waiting for save: '+','.join(f.name for f in pending))
            if pending:time.sleep(1)
    (CURRENT/'resume.json').unlink(missing_ok=True)
    failure=None
    air=daily.load(CURRENT/'air.json')
    if air and not air.get('ended'):
        day.unit('stop',unit('','live'))
        try:onair.stop(CURRENT)
        except (Exception,SystemExit) as exc:failure=exc
        else:
            put(CURRENT/'air.json',dict(air,wanted=False,sending=False,ended=True))
            put(CURRENT/'live.json',dict(at=time.time(),primary=False,output=False))
    for k in LANES:
        (folder(k)/'stop').touch()
        (folder(k)/'day.allow').unlink(missing_ok=True)
    day.unit('stop',*[unit(k,r) for k in LANES for r in ROLES],unit('','engineer'),unit('','screen'))
    if now:both(kill)
    else:
        def verify_closed(k):
            # No field save is possible on the title screen or at elimination.
            if finish.retired(folder(k)):kill(k)
            for _ in range(25):
                try:p=json.loads(device(k,'probe'))
                except (subprocess.SubprocessError,ValueError):
                    time.sleep(1)
                    continue
                if not p['game'] and not p['watch']:return
                time.sleep(1)
            raise SystemExit('still running after save: '+k)
        both(verify_closed)
    daily.pc('bash','-c',f'cd {PC} && unlink lane-a/solo.allow; unlink lane-b/solo.allow; true')
    recording()  # the recorder stops OBS once it reads that the broadcast ended; the mover goes on until the PC is empty
    if failure:raise failure

def cycle(keys,now=False):
    import duo_memory
    if now and len(keys)>1:raise SystemExit('immediate cycle requires a single lane')
    for k in keys:
        if finish.state(folder(k)).get('end') or finish.retired(folder(k)):continue
        if not active(k,'watch'):raise SystemExit('watch not running for '+k)
        if now:
            with duo_memory.manual(folder(k)) as granted:
                if not granted:raise SystemExit('restart already in progress')
                duo_memory.claim(folder(k))
                kill(k)
        else:(folder(k)/'cycle').touch()

def together(value):
    flag=CURRENT/'turns'
    if value=='off':flag.touch()
    else:flag.unlink(missing_ok=True)

def report():
    race.show(CURRENT)
    result=daily.load(CURRENT/'race.json')
    for k,s in result.get('lanes',{}).items():
        if s.get('final'):print(k,'finished ('+s['final']+')')
    if finish.over(result):
        print('race over')
        return 0
    plan=daily.load(CURRENT/'resume.json')
    bad=[]
    if (CURRENT/'night.json').exists():
        import night
        bad.extend(night.health(CURRENT,time.time()))
    enabled=any((folder(k)/'day.allow').exists() for k in LANES)
    shared={r:active('',r) for r in ('screen','engineer','live')}
    try:
        line,lost=record.status(CURRENT.resolve(),active('','record'),active('','mover'),time.time())
    except Exception as e:line,lost='',['recording status failed '+type(e).__name__]
    if line:print(line)
    bad+=lost
    if not enabled and not plan and not duo_air.wanted(CURRENT):
        pending=daily.load(CURRENT/'air.json').get('sending',False)
        print('off',shared,'YouTube / Twitch', 'shutdown unconfirmed' if pending else 'off')
        if bad:print('; '.join(bad))
        return int(bool(bad) or pending or any(shared.values()) or any(active(k,r) for k in LANES for r in ROLES))
    if not enabled or not plan:bad.append('incomplete start or stop')
    if not shared['engineer'] or not shared['screen']:bad.append('shared service stopped')
    clock=daily.load(CURRENT/'clock.json')
    now=time.time()
    if not 0<=now-clock.get('at',0)<12:bad.append('stale clock')
    if plan.get('air') or duo_air.wanted(CURRENT):
        if not shared['live']:bad.append('live monitor stopped')
        bad+=duo_air.issues(CURRENT)
    else:
        print('YouTube off | Twitch off')
        if shared['live']:bad.append('unexpected live service')
    print('together', not (CURRENT/'turns').exists())
    print('clocks',clock,'engineer',active('','engineer'),'rotation',daily.load(CURRENT/'rotation.json'))
    night=daily.load(CURRENT/'night.json')
    stopping=night.get('phase')=='stopping' and not night.get('failure')
    alarm=[]
    for k in LANES:
        f=folder(k)
        if finish.retired(f):continue
        c=daily.load(f/'control.json')
        # A lane which is being saved and closed on purpose is not looked into.
        if not (stopping or (f/'finish').exists() or (f/'stop').exists()):alarm+=[k+' '+a for a in status.alarms(f,now)]
        turns=status.rows(f)
        last=next((r for r in reversed(turns) if r['kind']=='result'),{})
        if now-last.get('t',0)>600:bad.append(k+' no recent turn')
        if not (f/'day.allow').exists() or not all(active(k,r) for r in ROLES):bad.append(k+' service stopped')
        if not c.get('ready') or not 0<=time.time()-c.get('at',0)<15:bad.append(k+' down')
        if c.get('meter_stale'):bad.append(k+' meter stale')
        if c.get('disk_warning'):bad.append(k+' disk low')
        if c.get('room',99)<3:bad.append(k+' memory')
        if daily.load(f/'player.json').get('state')=='waiting':bad.append(k+' player waiting')
        if daily.load(f/'help.json') or daily.load(f/'engineering/sync-error.json'):bad.append(k+' needs attention')
        print(k,'tool sync',daily.load(f/'engineering/sync-error.json') or 'ok','services',[r for r in ROLES if active(k,r)],'turn',daily.finished(f),
              'badges',race.current(CURRENT)['lanes'][k]['badges'] if (CURRENT/'race.json').exists() else status.badges(f),'player/engineer USD last hour',status.spent(f,time.time()),
              {n:c.get(n) for n in ('generation','reason','busy','free','room','ram','gpu','growth','at')})

    if alarm:print('alarm: '+'; '.join(alarm))
    bad+=alarm
    print('; '.join(bad) or 'all well')
    return int(bool(bad))

if __name__=='__main__':
    import obs
    obs.use_duo()
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='command',required=True)
    for name in ('resume','check','sync','status'):sub.add_parser(name)
    air=sub.add_parser('on').add_mutually_exclusive_group()
    air.add_argument('--public',nargs=2,metavar=('TITLE','FILE'))
    air.add_argument('--private',metavar='TITLE')
    sub.add_parser('together').add_argument('value',choices=('on','off'))
    n=sub.add_parser('new')
    n.add_argument('name')
    for key,default in race.DEFAULT_PLAYERS.items():
        n.add_argument('--player-'+key,choices=('opus','astra'),default=default)
    n.add_argument('--engineer',choices=('opus','astra'),default='opus')
    n.add_argument('--penalty',type=int,choices=range(0,1441),metavar='MINUTES',default=race.DEFAULT)
    n.add_argument('--budget',type=int,choices=range(60,241),metavar='60..240',default=120)
    sub.add_parser('off').add_argument('--now',action='store_true')
    c=sub.add_parser('cycle')
    c.add_argument('--now',action='store_true')
    c.add_argument('lane',choices=['a','b','both'],default='both',nargs='?')
    args=parser.parse_args()
    if args.command not in ('new','sync') and not CURRENT.is_dir():parser.error('no duo run prepared')
    def begin():
        if args.public:return on('public',args.public[0],Path(args.public[1]).read_text())
        if args.private is not None:return on('private',args.private)
        return on()
    {'together':lambda:together(args.value),'on':begin,'resume':resume,'check':check,'sync':sync,'status':lambda:sys.exit(report()),'new':lambda:new(args.name,args.budget,args.penalty,dict(a=args.player_a,b=args.player_b),args.engineer),
     'off':lambda:off(args.now),'cycle':lambda:cycle('ab' if args.lane=='both' else args.lane,args.now)}[args.command]()
