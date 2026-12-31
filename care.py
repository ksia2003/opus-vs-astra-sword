"""What went wrong and who has to look. incidents.jsonl keeps every fault and every recovery; help.json holds what the machines gave up on
or cannot mend, one entry for each part, until it is well again or day.py on starts over."""
import json,re,time
from workshop import put,log

def load(path):
    try:return json.loads(path.read_text())
    except (OSError,ValueError):return {}

def note(folder,part,what,now=None,**more):
    log(folder/'incidents.jsonl',dict(at=now or time.time(),part=part,what=what,**more))

def need(folder,part,reason,now=None):
    now=now or time.time()
    path=folder/'help.json'
    asked=load(path)
    if asked.get(part,{}).get('reason')==reason:return
    asked[part]=dict(at=now,reason=reason)
    put(path,asked)
    note(folder,part,'needs a person: '+reason,now)

def well(folder,part):
    path=folder/'help.json'
    asked=load(path)
    if asked.pop(part,None) is None:return
    put(path,asked)

def kind(text):
    """Why a call to the model failed, from the words of its program."""
    t=text.lower()
    if t in ('blocked event','blocked tool','stream error','incomplete','empty answer','malformed stream','model mismatch'):return 'answer discarded'
    if re.search(r'usage limit|hit your|limit reached|out of .*usage|rate.?limit|\b429\b',t):return 'limit'
    if re.search(r'\b401\b|\b403\b|authenticat|oauth|/login|invalid api key',t):return 'sign-in'
    if re.search(r'overloaded|\b5\d\d\b|connect|network|timed? ?out|no answer in time|socket|dns|resolve|reset by',t):return 'network'
    return 'other'

def pause(fails,why):
    """Seconds until the next try. A limit is not hammered; after three failures in a row one try every five minutes is left."""
    if why=='answer discarded':return min(20,5*fails)
    if why in ('limit','sign-in') or fails>=3:return 300
    return (5,20)[fails-1]
