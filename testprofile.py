"""testprofile.py make|remove : the OBS profile for private tests. It is a copy of the real one in which Twitch's key ends with
?bandwidthtest=true (Twitch then receives but shows nothing) and recordings go to D:\\swsh\\air\\rec. The real profile's files are only read,
and only while the other profile is the active one, because OBS writes a profile back when it is left. Nothing secret is printed.
The Twitch plugin takes its targets from the profile each time one is chosen (checked 12-25 with receivers on the PC itself)."""
import subprocess,sys
from obs import call
REAL,TEST='BB2 YouTube','Gen8 Test'
COPY=r'''
import json,os,hashlib
b='/mnt/c/Users/player/.herta-bb2/broadcast/obs-config/basic/profiles/'
src=b+'BB2_YouTube/';dst=b+'Gen8_Test/'
def rd(f):return open(src+f,encoding='utf-8-sig').read()
def sums():return {f:hashlib.sha256(open(src+f,'rb').read()).hexdigest() for f in os.listdir(src)}
before=sums()
ini=rd('basic.ini')
assert ini.count('Name=BB2 YouTube')==1 and ini.count('\nRecFilePath=')==1
ini='\n'.join('Name=Gen8 Test' if l=='Name=BB2 YouTube' else r'RecFilePath=D:\\swsh\\air\\rec' if l.startswith('RecFilePath=') else l for l in ini.split('\n'))
m=json.loads(rd('obs-multi-rtmp.json'))
assert [t['service-param']['server'] for t in m['targets']]==['rtmp://live.twitch.tv/app']
p=m['targets'][0]['service-param']
assert '?' not in p['key']
p['key']+='?bandwidthtest=true'
os.makedirs('/mnt/d/swsh/air/rec',exist_ok=True)
open(dst+'basic.ini','w',encoding='utf-8-sig').write(ini)
for f in ('service.json','streamEncoder.json'):open(dst+f,'w').write(rd(f))
json.dump(m,open(dst+'obs-multi-rtmp.json','w'))
assert before==sums()
print('ready')
'''
def ask(kind,**d):
    r=call([(kind,d)])[0] or {}
    if 'error' in r:raise SystemExit(kind+' '+str(r.get('comment')))
    return r
def idle():
    if any(o['outputActive'] for o in ask('GetOutputList')['outputs']):raise SystemExit('OBS is sending or recording')
def make():
    idle()
    if TEST not in ask('GetProfileList')['profiles']:ask('CreateProfile',profileName=TEST)
    if ask('GetProfileList')['currentProfileName']!=REAL:ask('SetCurrentProfile',profileName=REAL)
    if subprocess.run(['pc-run','python3','-'],input=COPY,capture_output=True,text=True,timeout=30).stdout.strip()!='ready':raise SystemExit('not made; the real profile is active')
    ask('SetCurrentProfile',profileName=TEST)
def remove():
    idle()
    p=ask('GetProfileList')
    if p['currentProfileName']!=REAL:ask('SetCurrentProfile',profileName=REAL)
    if TEST in p['profiles']:ask('RemoveProfile',profileName=TEST)
if __name__=='__main__':
    dict(make=make,remove=remove)[sys.argv[1]]()
    print(ask('GetProfileList'))
