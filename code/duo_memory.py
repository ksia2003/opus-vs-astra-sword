"""Coordinate preventive saves on the server. Emergency selection belongs to the PC."""
import contextlib,fcntl
from care import load
from workshop import put

def available(root,peer):
    from finish import retired
    owner=load(root/'restart.json').get('owner')
    return not owner or (owner==peer and retired(root/peer))

def warning(state,free,now):
    # Includes growth available on C: after reserving 15 GiB.
    if free>=8 or now-state.get('measured',now)>12:state.pop('tight',None)
    state['measured']=now
    if free>=8:return False
    state.setdefault('tight',now)
    return (now-state['tight']>=60 and state.get('private',0)>=9
            and state.get('growth',0)>=1.5)

@contextlib.contextmanager
def reserve(folder,now,private):
    """Hold just this gate through save acknowledgement. Never wait on another lane."""
    root=folder.parent
    with (root/'memory.lock').open('a') as gate:
        try:fcntl.flock(gate,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            yield False
            return
        peer='b' if folder.name=='a' else 'a'
        from finish import retired
        if retired(root/peer):
            yield available(root,peer) and now-load(root/'memory.json').get('at',-600)>=600
            return
        other=load(root/peer/'control.json')
        previous=load(root/'memory.json')
        yield (not load(root/'restart.json') and now-previous.get('at',-600)>=600 and other.get('ready',False)
               and 0<=now-other.get('at',0)<12 and not other.get('cycling')
               and other.get('reason')!='saving'
               and (private,folder.name)>=(other.get('private',0),peer))

def saved(folder,now):
    put(folder.parent/'memory.json',dict(lane=folder.name,at=now))

@contextlib.contextmanager
def manual(folder):
    root=folder.parent
    with (root/'memory.lock').open('a') as gate:
        fcntl.flock(gate,fcntl.LOCK_EX)
        from finish import retired
        k='b' if folder.name=='a' else 'a'
        if retired(root/k):
            yield available(root,k)
            return
        peer=load(root/k/'control.json')
        yield not load(root/'restart.json') and not peer.get('cycling') and peer.get('ready',True)

def claim(folder):
    put(folder.parent/'restart.json',dict(owner=folder.name,tag=load(folder/'control.json').get('generation')))

def release(folder,generation):
    path=folder.parent/'restart.json'
    mark=load(path)
    if mark.get('owner')==folder.name and mark.get('tag')!=generation:path.unlink(missing_ok=True)
