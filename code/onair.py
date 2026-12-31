"""The broadcast of the Sword run, from the server. OBS sends to YouTube (its main stream) and to Twitch (the output named multi-output).
  onair.py check                       what is on now, changing nothing
  onair.py start private|public TITLE  a new YouTube broadcast with that privacy, OBS on, live once YouTube receives it
  onair.py stop                        both outputs off, the YouTube broadcast ended
start refuses any OBS scene except the requested Sword scene, any running stream, and a public broadcast from the test profile or a private one
from the real profile: with the real one Twitch goes out in public at the same moment. Never prints a key.
State: runs/onair.json. The test profile is made and removed by tools in AIR.md."""
import datetime,hashlib,json,os,sys,time
from pathlib import Path
import live
from obs import call
from workshop import put
from daily import load
HERE=Path(__file__).resolve().parent
STATE=HERE/'runs/onair.json'
STREAM=HERE.parent/'gen7/runs/stream-id'      # the reusable YouTube stream whose key OBS has
REAL,TEST='BB2 YouTube','Gen8 Test'
sys.path.insert(0,str(HERE.parent/'bb2-repo/broadcast/ops'))
os.environ.setdefault('BB2_YOUTUBE_OAUTH_FILE',str(Path.home()/'dccb/secrets/connections/google-youtube/account@example.com.json'))
import youtube_live as yt

def say(*a):print(time.strftime('%T'),*a,flush=True)
def ask(kind,**data):
    r=call([(kind,data)])[0] or {}
    if 'error' in r:raise RuntimeError(kind+' '+str(r.get('comment')))
    return r
def item(key,i):return (yt.call('GET','liveBroadcasts',dict(part='id,snippet,status,contentDetails',id=i),bearer=key).get('items') or [None])[0]
def receiving(key,stream):return yt.call('GET','liveStreams',dict(part='id,status',id=stream),bearer=key)['items'][0]['status']
def move(key,i,to):return yt.call('POST','liveBroadcasts/transition',dict(part='id,status',id=i,broadcastStatus=to),bearer=key)

def allowed(privacy,profile,scene,active,expected='Gen8 Live'):
    """Why this may not start, or nothing."""
    if privacy not in ('private','public'):return 'say private or public'
    if expected not in ('Gen8 Live','Gen8 Duo') or scene!=expected:return 'OBS shows '+scene
    if active:return 'something is already being sent'
    if privacy=='private' and profile!=TEST:return 'a private test needs the test profile, or Twitch goes public'
    if privacy=='public' and profile!=REAL:return 'a public broadcast needs the real profile'

def outputs():
    names=[o['outputName'] for o in ask('GetOutputList')['outputs']]  # Twitch's is not there until it is first started
    return ask('GetStreamStatus')['outputActive'],live.NAME in names and ask('GetOutputStatus',outputName=live.NAME)['outputActive']
def off():
    """The main stream and Twitch are stopped one by one: Twitch's output does not end with the main one."""
    for _ in range(10):
        try:main,second=outputs()
        except Exception:main=second=True
        if not main and not second:return True
        for enabled,method,args in [(main,'StopStream',{}),(second,'StopOutput',dict(outputName=live.NAME))]:
            if enabled:
                try:ask(method,**args)
                except Exception:pass  # still send the other stop, then check both again
        time.sleep(3)
    return False

def start(privacy,title,description='',*,scene='Gen8 Live',folder=None):
    path=folder/'air.json' if folder else STATE
    if scene=='Gen8 Duo' and (not folder or (privacy=='public' and not (folder/'broadcast.allow').is_file())):raise SystemExit('missing Duo permission')
    why=allowed(privacy,ask('GetProfileList')['currentProfileName'],ask('GetCurrentProgramScene')['currentProgramSceneName'],any(outputs()),scene)
    if why:raise SystemExit(why)
    key=yt.token()
    stream=STREAM.read_text().strip()
    ours=next(s for s in yt.call('GET','liveStreams',dict(part='id,cdn',mine='true',maxResults=50),bearer=key)['items'] if s['id']==stream)['cdn']['ingestionInfo']['streamName']
    if ask('GetStreamServiceSettings')['streamServiceSettings'].get('key')!=ours:raise SystemExit('OBS sends to another YouTube stream')
    at=(datetime.datetime.now(datetime.UTC)+datetime.timedelta(minutes=1)).strftime('%Y-%m-%dT%H:%M:%SZ')
    b=yt.call('POST','liveBroadcasts',dict(part='id,snippet,status,contentDetails'),dict(snippet=dict(title=title,description=description,scheduledStartTime=at),
        status=dict(privacyStatus=privacy,selfDeclaredMadeForKids=False),
        contentDetails=dict(enableAutoStart=False,enableAutoStop=False,monitorStream=dict(enableMonitorStream=False))),bearer=key)
    put(path,dict(id=b['id'],stream=stream,privacy=privacy,scene=scene,started=time.time()))
    yt.call('POST','liveBroadcasts/bind',dict(part='id,contentDetails',id=b['id'],streamId=stream),bearer=key)
    if item(key,b['id'])['status']['privacyStatus']!=privacy:raise SystemExit('YouTube gave it another privacy; nothing was sent')
    if folder:
        if privacy=='public' and not (folder/'broadcast.allow').is_file():raise SystemExit('public permission withdrawn')
        why=allowed(privacy,ask('GetProfileList')['currentProfileName'],ask('GetCurrentProgramScene')['currentProgramSceneName'],any(outputs()),scene)
        if why:raise SystemExit(why)
    if folder and privacy=='private':
        import duo_air
        duo_air.audit(folder,'before')
    if folder:put(path,dict(load(path),sending=True,sent_at=time.time()))
    ask('StartStream')
    say('sending; broadcast',b['id'],privacy)
    for n in range(40):
        time.sleep(4)
        if folder and privacy=='private' and time.time()-load(path)['sent_at']>=60 and not (folder/'minute.ok').exists():
            duo_air.audit(folder,'minute')
            (folder/'minute.ok').touch()
        x=item(key,b['id'])['status']['lifeCycleStatus']
        if x=='live':break
        if receiving(key,stream)['streamStatus']=='active' and x in ('ready','created'):move(key,b['id'],'live')
    say('YouTube is',x)
    if x=='live':put(path,dict(load(path),wanted=bool(folder) or privacy=='public'))  # from here live.py keeps it up
    return x=='live'

def check():
    s=json.loads(STATE.read_text()) if STATE.exists() else {}
    print('obs',ask('GetProfileList')['currentProfileName'],'|',ask('GetCurrentProgramScene')['currentProgramSceneName'],'| sending (YouTube, Twitch)',outputs())
    if s:
        key=yt.token();b=item(key,s['id']);r=receiving(key,s['stream'])
        print('youtube',s['id'],b and b['status']['lifeCycleStatus'],b and b['status']['privacyStatus'],'| receives',r['streamStatus'],r.get('healthStatus',{}).get('status'))
    print('twitch in public',live.receiver())

def stop(folder=None):
    path=folder/'air.json' if folder else STATE
    s=json.loads(path.read_text())
    put(path,dict(s,wanted=False))  # first, or live.py would start it again
    if folder and not (s.get('sending') or s.get('wanted')):return
    done=off()
    key=yt.token();b=item(key,s['id'])
    if b and b['status']['lifeCycleStatus']=='live':move(key,s['id'],'complete')
    if folder and not done:raise RuntimeError('an output is still on')
    say('both outputs off' if done else 'an output is still on',item(key,s['id'])['status']['lifeCycleStatus'])

if __name__=='__main__':
    if sys.argv[1]=='start':sys.exit(not start(sys.argv[2],sys.argv[3],Path(sys.argv[4]).read_text() if len(sys.argv)>4 else ''))
    dict(check=check,stop=stop)[sys.argv[1]]()
