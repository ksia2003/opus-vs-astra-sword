"""A result freezes scoring. Retirement happens separately, after the ending."""
import time
from care import load

MAX_TURNS=24
MAX_SECONDS=15*60

def view(d,k):
    return {**d.get('lanes',{}).get(k,{}),**d.get('endings',{}).get(k,{})}

def state(folder):
    return view(load(folder.parent/'race.json'),folder.name)

def retired(folder):
    return bool(state(folder).get('final'))

def over(d):
    return all(d.get('lanes',{}).get(k,{}).get('final') for k in 'ab')

def observe(d,k,obs,sample,turn=None):
    lane=d['lanes'][k]
    s=d.setdefault('endings',{}).setdefault(k,dict(end_at=time.time()))
    if lane['end']!='Champion':return
    if turn is not None:
        s.setdefault('first_turn',turn)
        s['ending_turns']=max(s.get('ending_turns',0),turn-s['first_turn'])
    # late1/b 703: the save banner ends at frame 636624, the write at
    # 636621. Both credits and title can have no text and pos [0,0,0].
    state=obs.get('state') or {}
    pages=obs.get('pages') or []
    if (any('Now saving...' in lines for _,_,lines in pages)
            or any(t[0]=='Now saving...' for t in state.get('text',[]))):
        s['saving_seen']=True
    if sample['after'] and sample['after']!=s.setdefault('initial_stamp',sample.get('before',lane.get('stamp',0))):
        s['ending_write']=True
    if s.get('saving_seen') and s.get('ending_write') and state.get('text')==[]:
        s['ending_saved']=True

def due(s,now):
    if s.get('end')=='out':return True
    return s.get('end')=='Champion' and (s.get('ending_saved') or
        s.get('ending_turns',0)>=MAX_TURNS or now-s.get('end_at',now)>=MAX_SECONDS)

def ready(folder):
    d=load(folder.parent/'race.json')
    s=view(d,folder.name)
    return bool(s.get('final') or s.get('closing') or due(s,time.time()) or d.get('timeout'))

def close(folder,n,ask,record,parse):
    """Reserve one call under the race lock. Never replay an ambiguous request."""
    import race,strategy
    if not ready(folder):return False
    k=folder.name
    with race.edit(folder.parent) as d:
        s=d['lanes'][k]
        if s.get('final'):return True
        if not (s.get('closing') or due(view(d,k),time.time()) or d.get('timeout')):return False
        if not s['end'] or s.get('closing'):
            s.pop('closing',None)
            s['final']=s['end'] or 'time'
            return True
        s['closing']=True
        race.advance(d,load(folder.parent/'clock.json').get('played',{}))
        words,revision=strategy.briefing(d,k,dict(badges=[],lost=0),closing=True)
        if view(d,k).get('ending_saved'):words='The ending is over and the game has saved. '+words
    try:
        reply,use=ask(words,[])
        thought,code,_,_=parse(reply)
        _,line=strategy.answer(code)
        sent=strategy.finish(folder,n,revision,'',line)
        record('strategy',closing=True,thought=thought,reply=reply,use=use,letter_sent=sent)
    finally:
        with race.edit(folder.parent) as d:
            s=d['lanes'][k]
            s.pop('closing',None)
            s['final']=s['end']
    return True
