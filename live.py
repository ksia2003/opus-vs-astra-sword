"""Monitor the named secondary output and its independent public receiver."""
import datetime,json,os,sys,time,urllib.request
from pathlib import Path
from daily import load,pc,PS
from workshop import put,log
import care

NAME='multi-output'
ROTATE=47*3600
def receiver():
    data=json.dumps(dict(query='{user(login:"ksia2003"){stream{id createdAt type}}}')).encode()
    req=urllib.request.Request('https://gql.twitch.tv/gql',data,{'Client-Id':'kimne78kx3ncx6brgo4mv6wki5h1ko'})
    with urllib.request.urlopen(req,timeout=8) as response:r=json.load(response)
    if r.get('errors'):raise ValueError('receiver unavailable')
    stream=r['data']['user']['stream']
    if stream is None:return None
    return dict(id=stream['id'],start=datetime.datetime.fromisoformat(stream['createdAt'].replace('Z','+00:00')).timestamp())

def obs(method):
    from obs import call
    key={} if method in ('GetStreamStatus','GetCurrentProgramScene','StopStream','StartStream') else {'outputName':NAME}
    r=call([(method,key)])[0] or {}
    if 'error' in r:raise RuntimeError(method)
    return r

def tick(state,now,request=obs,channel=receiver,sleep=time.sleep):
    private=state.get('privacy')=='private'
    if private and channel():raise RuntimeError('unexpected public Twitch stream')
    scene=request('GetCurrentProgramScene')['currentProgramSceneName']
    if scene!=state.get('scene','Gen8 Live'):raise RuntimeError('wrong scene')
    primary=request('GetStreamStatus')['outputActive']
    state.update(at=now,primary=primary,output=False,twitch='unknown')
    named=request('GetOutputStatus')
    active=named['outputActive']
    state['output']=active
    if not primary and state.get('privacy')!='private':return
    r=None if private else channel()
    state.update(twitch='live' if r else 'offline',miss=0 if r else state.get('miss',0)+1)
    if state.get('privacy')=='private':
        if r:raise RuntimeError('unexpected public Twitch stream')
        state.update(twitch='bandwidth test',miss=0)
        if not primary:return
        if active:state['tries']=0
    if r:
        state.update(stream=r['id'],started=r['start'])
        if r['id']!=state.get('old'):
            state.pop('old',None)
            state['tries']=0
    due=(r and now-r['start']>=ROTATE) or named.get('outputDuration',0)>=ROTATE*1000
    if not (due or state['miss']>=3 or not active):return
    # Three in a row that Twitch did not answer to: from then on one try each half hour, and somebody has to look.
    if 'attempt' in state and now-state['attempt']<(1800 if state.get('tries',0)>=3 else 180):return
    state.update(attempt=now,tries=state.get('tries',0)+1,old=state.get('stream'),twitch='reconnecting')
    if active:
        request('StopOutput')
        for _ in range(10):
            sleep(1)
            if not request('GetOutputStatus')['outputActive']:break
        else:raise RuntimeError('output still on')
        sleep(5)
    if request('GetCurrentProgramScene')['currentProgramSceneName']!=state.get('scene','Gen8 Live'):raise RuntimeError('scene changed')
    if not request('GetStreamStatus')['outputActive']:raise RuntimeError('main output stopped')
    try:
        request('StartOutput')
    except RuntimeError:
        pass
    sleep(2)
    state['output']=request('GetOutputStatus')['outputActive']
    if not state['output']:
        raise RuntimeError('named output unavailable')
    state['miss']=0

def primary(state,now,wanted,youtube,request=obs,sleep=time.sleep):
    """The main output, YouTube's: started again when it is off, or when YouTube has received nothing for three looks although OBS sends
    (BB2 12-11). Only while the broadcast is wanted, and at most every five minutes."""
    if not wanted():return state.update(quiet=0)
    on=request('GetStreamStatus')['outputActive']
    if on and now-state.get('asked',0)<60:return      # YouTube counts the questions
    if on:state['asked']=now
    heard=youtube() if on else 'off'
    state.update(youtube=heard,quiet=0 if heard=='active' else state.get('quiet',0)+1)
    if heard=='active':state['pulls']=0
    if state['quiet']<3 or now-state.get('again',0)<(1800 if state.get('pulls',0)>=3 else 300):return
    if request('GetCurrentProgramScene')['currentProgramSceneName']!=state.get('scene','Gen8 Live'):raise RuntimeError('wrong scene')
    state.update(again=now,quiet=0,pulls=state.get('pulls',0)+1)
    if on:
        request('StopStream')
        for _ in range(12):
            sleep(1)
            if not request('GetStreamStatus')['outputActive']:break
        else:raise RuntimeError('main output still on')
    request('StartStream')

START=r'C:\Users\player\.herta-bb2\broadcast\start-obs.ps1'
def process(action):
    """'here' or 'gone' for OBS on the PC; raises when the PC itself gives no answer, which is no fault of OBS."""
    if action=='look':return pc(PS,'-NoProfile','-Command',"if(Get-Process obs64 -ErrorAction SilentlyContinue){'here'}else{'gone'}")
    if action=='end':return pc(PS,'-NoProfile','-Command',"$obs=@(Get-Process obs64 -ErrorAction Stop); if($obs.Count -ne 1){throw 'ambiguous OBS'}; $null=$obs[0].Handle; $obs[0].Kill()")
    return pc(PS,'-NoProfile','-ExecutionPolicy','Bypass','-File',START,timeout=40)
def scene(name=None):
    from obs import call
    r=call([('SetCurrentProgramScene',dict(sceneName=name)) if name else ('GetCurrentProgramScene',)])[0] or {}
    if 'error' in r:raise RuntimeError('scene')
    return r.get('currentProgramSceneName',name)

def revive(state,now,wanted,process=process,scene=scene,sleep=time.sleep):
    """OBS itself. Gone: started again. There but without an answer for five looks: ended and started, at most every twenty minutes.
    Then our scene, and primary() sends again at once. Only for a wanted broadcast: starting OBS puts it on the real profile."""
    if not wanted():return
    try:shown=scene()
    except Exception:shown=None
    if shown:
        state.update(mute=0,opened=0)
        if shown!=state.get('scene','Gen8 Live'):scene(state.get('scene','Gen8 Live'))
        return
    state['mute']=state.get('mute',0)+1
    if state['mute']<2:return
    if state.get('opened',0)>=3 and now-state.get('open_at',0)<1800:return
    there=process('look')
    if there=='here':
        if state['mute']<5 or now-state.get('killed',0)<1200:return
        state['killed']=now
        process('end')
        sleep(4)
    state.update(opened=state.get('opened',0)+1,open_at=now)
    process('start')
    for _ in range(15):
        sleep(2)
        try:
            scene(state.get('scene','Gen8 Live'))
            state.update(mute=0,opened=0,quiet=2,again=0,output=False)
            return True
        except Exception:continue
    raise RuntimeError('OBS gives no answer')

def lookout(folder,state,now):
    """Says once what this part could not mend, and takes it back when it is well."""
    for part,bad,reason in (('twitch',state.get('tries',0)>=3,'three reconnections in a row did not reach Twitch'),
                            ('youtube',state.get('pulls',0)>=3,'three restarts of the main output in a row did not reach YouTube'),
                            ('youtube page',state.get('life') not in (None,'live'),'the YouTube broadcast itself is '+str(state.get('life'))),
                            ('obs',state.get('opened',0)>=3,'OBS did not come back after three starts')):
        (care.need(folder,part,reason,now) if bad else care.well(folder,part))

def wanted():return load(Path(__file__).with_name('runs')/'onair.json').get('wanted') is True
def youtube():
    import onair
    return onair.receiving(onair.yt.token(),onair.STREAM.read_text().strip())['streamStatus']
def life():
    import onair
    b=onair.item(onair.yt.token(),load(onair.STATE)['id'])
    return b['status']['lifeCycleStatus'] if b else 'gone'

def main(folder):
    pulse=folder/'live.json'
    state=load(pulse)
    while (folder/'broadcast.allow').exists() and not (folder/'stop').exists():
        before={k:state.get(k) for k in ('attempt','again','open_at')}
        try:revive(state,time.time(),wanted)
        except (Exception,SystemExit) as e:state['obs_error']=type(e).__name__
        else:state.pop('obs_error',None)
        try:
            tick(state,time.time())
            state.pop('error',None)
        except Exception as e:state.update(at=time.time(),error=type(e).__name__,twitch='unknown')
        try:primary(state,time.time(),wanted,youtube)
        except (Exception,SystemExit) as e:state.update(main_error=type(e).__name__)
        else:state.pop('main_error',None)
        try:
            if wanted() and time.time()-state.get('life_at',0)>300:state.update(life_at=time.time(),life=life())
            elif not wanted():state.pop('life',None)
        except (Exception,SystemExit):pass
        for k,part in (('attempt','twitch'),('again','youtube'),('open_at','obs')):
            if state.get(k) and state.get(k)!=before[k]:care.note(folder,part,'started again')
        lookout(folder,state,time.time())
        put(pulse,state)
        log(folder/'live.jsonl',state)
        time.sleep(20)
if __name__=='__main__':
    import obs
    obs.stay=True
    main(Path(sys.argv[1]))
