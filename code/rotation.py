"""Both games normally run together. Rotate only on an explicit override."""
import fcntl
from care import load
from workshop import put

def decide(old,busy,played):
    if not busy:return {}
    owner=old.get('owner')
    if not owner:
        owner=min('ab',key=lambda k:played[k])
    elif played[owner]-old['start']<1800:
        return old
    else:owner='b' if owner=='a' else 'a'
    return dict(owner=owner,start=played[owner])

def plan(folder,p,now):
    root=folder.parent
    other=root/('b' if folder.name=='a' else 'a')
    path=root/'rotation.json'
    with (root/'rotation.lock').open('a') as f:
        fcntl.flock(f,fcntl.LOCK_EX)
        from finish import state
        if state(other).get('end') or state(folder).get('end'):
            if load(path):put(path,{})
            return 'both'
        peer=load(other/'control.json')
        # Wait for both probes to see the user's game close before releasing the lockout.
        busy=p.get('busy',False) or (peer.get('busy',False) and now-peer.get('at',0)<15)
        played=load(root/'clock.json').get('played',dict(a=0,b=0))
        old=load(path)
        # The default never reacts to a user's game. Retain manual turn mode.
        slot=decide(old,busy and (root/'turns').exists(),played)
        if old!=slot:put(path,slot)
        if not slot:return 'both'
        if slot['owner']!=folder.name:return 'yield'
        if not p['game'] and (peer.get('pid')!=0 or peer.get('watch') or now-peer.get('at',0)>12):
            return 'wait'
        return 'single'
