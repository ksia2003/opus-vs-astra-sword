"""One broadcast for both lanes. Do not inherit the solo broadcast's ownership."""
import sys,time
from pathlib import Path
import finish, care, daily, live, obs, onair, duo_scene
from daily import load
from workshop import put, log

def permitted(folder,privacy):
    return privacy=='private' or (privacy=='public' and (folder/'broadcast.allow').is_file())

def wanted(folder):
    air=load(folder/'air.json')
    return not (folder/'unsafe').exists() and bool(air.get('wanted') and permitted(folder,air.get('privacy')))

# Check only a boolean on the PC. No stream key crosses this boundary.
BANDWIDTH="""import json,pathlib
p=pathlib.Path('/mnt/c/Users/player/.herta-bb2/broadcast/obs-config/basic/profiles/Gen8_Test/obs-multi-rtmp.json')
targets=json.loads(p.read_text(encoding='utf-8-sig'))['targets']
print('yes' if len(targets)==1 and targets[0]['service-param']['key'].endswith('?bandwidthtest=true') else 'no')
"""
def profile(privacy):
    expected=onair.TEST if privacy=='private' else onair.REAL
    if onair.ask('GetProfileList')['currentProfileName']!=expected:raise RuntimeError('wrong OBS profile')
    if privacy=='private' and daily.pc('python3','-c',BANDWIDTH)!='yes':
        raise RuntimeError('Twitch bandwidth test not confirmed')

def audit(folder,phase):
    air=load(folder/'air.json')
    if air.get('privacy')!='private':raise RuntimeError('not a private trial')
    profile('private')
    video=onair.item(onair.yt.token(),air['id'])
    if not video or video['status']['privacyStatus']!='private':raise RuntimeError('not private')
    log(folder/'privacy.jsonl',dict(at=time.time(),phase=phase,youtube='private',bandwidth=True))

def request(folder,kind):
    if kind.startswith('Start'):
        if not wanted(folder):raise RuntimeError('not armed')
        privacy=load(folder/'air.json')['privacy']
        if privacy=='private':audit(folder,'repair')
        else:profile(privacy)
        if live.scene()!=duo_scene.SCENE:raise RuntimeError('wrong scene')
    return live.obs(kind)

def start(folder,privacy,title,description):
    profile(privacy)
    if any(onair.outputs()):raise SystemExit('OBS already sending')
    onair.ask('SetCurrentProgramScene',sceneName=duo_scene.SCENE)
    time.sleep(5)
    if not onair.start(privacy,title,description,scene=duo_scene.SCENE,folder=folder):
        raise SystemExit('YouTube did not go live')
    now=time.time()
    put(folder/'live.json',dict(at=now,scene=duo_scene.SCENE,privacy=privacy,primary=True,life='live'))

def monitor(folder,state,seen):
    air=load(folder/'air.json')
    state.update(scene=duo_scene.SCENE,privacy=air['privacy'])
    def send(kind):return request(folder,kind)
    def armed():return wanted(folder) and not finish.over(load(folder/'race.json'))
    before={k:state.get(k) for k in ('attempt','again','open_at')}
    # The PC launcher opens the public profile. Never use it to revive a test.
    if air['privacy']=='public':
        if live.revive(state,time.time(),armed):seen.clear()
    try:profile(air['privacy'])
    except obs.Unreachable:raise  # a slow PC is no sign of a wrong profile: the next look asks again
    except RuntimeError:
        if air['privacy']=='private':
            (folder/'unsafe').touch()
            onair.off()
        raise
    try:
        live.tick(state,time.time(),send)
        state.pop('error',None)
    except Exception as e:
        state.update(error=type(e).__name__,twitch='unknown')
        if air['privacy']=='private' and str(e)=='unexpected public Twitch stream':
            (folder/'unsafe').touch()
            onair.off()
            return
    if live.scene()!=duo_scene.SCENE:raise RuntimeError('scene changed')
    try:
        duo_scene.rebind(folder,seen)
        from finish import retired
        ready={k for k in 'ab' if not retired(folder/k) and load(folder/k/'control.json').get('ready')}
        duo_scene.verify(ready)
        for k in ready:
            # The game itself goes black for a second between two scenes (clean2: four false alarms in an hour, nothing seen on air).
            if not duo_scene.picture(k) and not any(time.sleep(2) or duo_scene.picture(k) for _ in range(3)):
                seen.pop(k,None)
                raise RuntimeError('capture has no real picture')
        state.pop('capture_error',None)
    except Exception as e:state['capture_error']=type(e).__name__
    def receive():
        key=onair.yt.token()
        status=onair.receiving(key,air['stream'])
        state['health']=status.get('healthStatus',{}).get('status')
        return status['streamStatus']
    live.primary(state,time.time(),armed,receive,send)
    if time.time()-state.get('life_at',0)>300:
        b=onair.item(onair.yt.token(),air['id'])
        state.update(life=b['status']['lifeCycleStatus'] if b else 'gone',life_at=time.time())
    for key,part in [('attempt','twitch'),('again','youtube'),('open_at','obs')]:
        if state.get(key)!=before[key]:care.note(folder,part,'started again')
    live.lookout(folder,state,time.time())

def main(folder):
    state=load(folder/'live.json')
    seen={}
    while wanted(folder) or (folder/'unsafe').exists():
        if (folder/'unsafe').exists():
            if onair.off():break
            time.sleep(1)
            continue
        if finish.over(load(folder/'race.json')):return
        try:
            monitor(folder,state,seen)
            state.pop('main_error',None)
        except (Exception,SystemExit) as e:state.update(main_error=type(e).__name__)
        put(folder/'live.json',state)
        log(folder/'live.jsonl',state)
        time.sleep(15)

def issues(folder,now=None):
    s=load(folder/'live.json')
    if now is None:now=time.time()
    private=load(folder/'air.json').get('privacy')=='private'
    bad=[]
    if not wanted(folder):bad.append('broadcast not armed')
    if not 0<=now-s.get('at',0)<45:bad.append('stream check stale')
    if not s.get('primary') or s.get('life')!='live' or s.get('youtube')!='active' or s.get('health') in ('bad','noData'):
        bad.append('YouTube')
    if not s.get('output') or s.get('twitch')!=('bandwidth test' if private else 'live'):bad.append('Twitch')
    bad.extend(k for k in ('error','main_error','capture_error') if s.get(k))
    if load(folder/'help.json'):bad.append('broadcast needs attention')
    print('YouTube',s.get('life'),s.get('youtube'),s.get('health'),'OBS',s.get('primary'),
          '| Twitch',s.get('twitch'),'OBS',s.get('output'))
    return bad

if __name__=='__main__':
    import obs
    obs.use_duo()
    obs.stay=True
    main(Path(sys.argv[1]))
