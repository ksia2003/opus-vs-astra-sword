"""Server-owned race ledger. All writers serialize at the run, never on a network call."""
import fcntl,json,re,time
import race_progress as progress
import finish
from pathlib import Path
from contextlib import contextmanager
from care import load
from workshop import put,log

DEFAULT=60
LIMIT=48*3600
MODELS={'a':'Opus 5.6','b':'GPT-6.3 Astra'}

DEFAULT_PLAYERS={'a':'opus','b':'astra'}
def names(d):
    return d.get('names',MODELS)

def start(root,minutes=DEFAULT,players=None,engineer='opus'):
    players=players or DEFAULT_PLAYERS
    labels={'opus':MODELS['a'],'astra':MODELS['b']}
    if set(players)!=set(MODELS) or engineer not in labels or any(x not in labels for x in players.values()):raise ValueError('unknown roster')
    match=players['a']==players['b']
    roster={k:labels[m]+(' '+k.upper() if match else '') for k,m in players.items()}
    if type(minutes)!=int or minutes<0:raise ValueError('penalty must be whole minutes')
    put(root/'race.json',dict(players=players,engineer=engineer,names=roster,minutes=minutes,lanes={k:dict(frames=0,real=0,saved=0,saved_real=0,splits={},saved_splits={},lost=0,badges=[],end='') for k in MODELS},
                              news=[],seen=dict(a=0,b=0)))

def instructions(folder):
    frozen=folder.parent/'RACE.md'
    rules=(frozen if frozen.is_file() else Path(__file__).with_name('RACE.md')).read_text()
    text='\n'.join(line[2:] for line in rules.splitlines() if line.startswith('> '))
    d=load(folder.parent/'race.json')
    minutes=d['minutes']
    if len(set(d.get('players',DEFAULT_PLAYERS).values()))==1:
        text=text.replace('This is a race.', 'This is a race. You are '+names(d)[folder.name]+'.').replace('another AI model','another instance of the same model')
    cost='one hour' if minutes==60 else f'{minutes} minutes'
    return '\n\n'+text.replace('one hour',cost).format(rival=names(d)['b' if folder.name=='a' else 'a'])

@contextmanager
def edit(root):
    with (root/'race.lock').open('a') as gate:
        fcntl.flock(gate,fcntl.LOCK_EX)
        path=root/'race.json'
        state=json.loads(path.read_text())
        before=progress.version(state)
        yield state
        put(path,state)
        if before!=progress.version(state):
            try:put_report(root,state)
            except OSError:pass

def put_report(root,state):
    tmp=root/'RACE-REPORT.tmp'
    tmp.write_text(progress.report(state))
    tmp.replace(root/'RACE-REPORT.md')

def total(s,minutes):
    return s['frames']+int(s['real']*30)+s['lost']*minutes*1800

def duration(frames):
    sec=frames//30
    return f'{sec//3600:02}:{sec//60%60:02}:{sec%60:02}'

def advance(d,played):
    # played accumulates only the active intervals, including model latency.
    for k,s in d['lanes'].items():
        if s['end'] or d.get('timeout'):continue
        raw=played.get(k,0)
        if 'base' in s:
            if not s.get('strategy_pause'):s['real']+=max(0,raw-s['base'])
            s['base']=max(raw,s['base'])

def current(root):
    d=load(root/'race.json')
    if d:advance(d,load(root/'clock.json').get('played',{}))
    return d

def saved(folder):
    if not (folder.parent/'race.json').exists():return
    with edit(folder.parent) as d:
        advance(d,load(folder.parent/'clock.json').get('played',{}))
        s=d['lanes'][folder.name]
        s.update(saved_splits=dict(s.get("splits",{})),saved=s['frames'],saved_real=s['real'],saved_badges=list(s['badges']),checkpoint=True)

def scores(state):
    # Explicit numeric projection only. No book, pages, player strings or event descriptions.
    return {names(state)[k]:dict(badges=len(s['badges']),lost=int(s['lost']),record=duration(total(s,state['minutes'])))
            for k in MODELS for s in [state['lanes'][k]]}

def archive(folder,turn=None):
    state=current(folder.parent)
    pending=state['news'][state['seen'][folder.name]:]
    payload={'record':scores(state)[names(state)[folder.name]]['record']}
    k=folder.name
    if pending:payload['news']=pending
    return payload,len(state['news'])

def message(folder,turn=None):
    d=current(folder.parent)
    k=folder.name
    peer=progress.other(k)
    payload=dict(record=duration(total(d['lanes'][k],d['minutes'])))
    alerts=[]
    for i in range(d['seen'][k],len(d['news'])):
        event=d.get('events',{}).get(str(i),{})
        if event.get('k')==peer and 'loss' in event.get('changes',[]):
            count=event['changes'].count('loss')
            alerts.append(f"{names(d)[peer]} lost {count} Pokémon.")
        if event.get('k')==peer and 'Champion' in event.get('changes',[]):
            final=duration(total(d['lanes'][peer],d['minutes']))
            alerts.append(f"{names(d)[peer]} became Champion with a record of {final}. If both become Champion, the record decides.")
        if event.get('flip'):alerts.append(names(d)[event['gap'][0]]+' took the lead.')
    if alerts:payload['news']=' '.join(alerts)
    return payload,len(d['news'])

def acknowledge(folder,n):
    with edit(folder.parent) as d:d['seen'][folder.name]=max(d['seen'][folder.name],n)

def fault(result):
    return result.get('fault') or result.get('stopped')=='frame counter stalled'

def span(result,photo):
    inputs=result.get('inputs') or []
    first=result.get('first_command')
    if first is None and inputs:first=inputs[0][2]
    if first is None or fault(result):return 0
    # Closing a receipt is performed by turn.py after the player's script returns.
    for name,_,v in result.get('commands',[]):
        if name=='notice':photo=min(photo,v['frame'])
    return max(0,photo-first)

def crowned(text):
    # Only the induction itself or Leon's unique post-final declaration, or the end of the one battle with him: with Skip Movies on
    # (both chose it in race1) neither of the first two is ever shown.
    return bool('You defeated Champion Leon!' in text or re.search(r"\b(?:Welcome to the Hall of Fame!|(?:You|Your team) (?:have|has) been (?:registered in|inducted into) the Hall of Fame!)",text)
                or re.search(r"beat even the unbeatable Champion\W+making you the new Champion of the region!",text))

# The game's own words when the whole party is down. It says them too when healthy ones wait in the Box, so they only bear out 'over'.
WIPED=re.compile(r'You have no more Pokémon that can fight!|You were overwhelmed by your defeat!')

def update(state,k,generation,report,result,pages,book):
    from status import badges_in
    s=state['lanes'][k]
    if s['end']:return 0
    if state.get('timeout'):
        # A turn begun before the deadline can be delivered later. No future events.
        if 'at' not in report or 'timeout_at' not in state or s.get('generation')!=generation:return 0
        late=report['at']-state['timeout_at']
        times={int(f):age for f,age in report.get('times',{}).items()}
        earlier=[f for f,age in times.items() if age>=late]
        if not earlier:return 0
        last=max(earlier)
        following=[f for f in times if f>last]
        if following:
            f=min(following)
            last+=int((f-last)*(times[last]-late)/(times[last]-times[f]))
        pages=[p for p in pages if p[0] in earlier]
        if book.get('more',{}).get('loss_frame') not in earlier:book={}
        report=dict(report,photo=min(last,report['photo']),before=s.get('stamp',0),after=s.get('stamp',0),
                    times={str(f):age-late for f,age in times.items()})
    before=report['before']
    if s.pop('checkpoint',False):
        s['stamp']=before
    if before!=s.get('stamp',0):
        # A write outside a command (including a harness checkpoint) costs no frames.
        s.update(saved_splits=dict(s.get("splits",{})) if before else {},stamp=before,saved_badges=list(s['badges']) if before else [],saved=s['frames'] if before else 0,
                 saved_real=max(0,s['real']-report.get('before_age',0)) if before else 0)
    if generation!=s.get('generation'):
        s.pop('place',None)
        s.pop('over',None)  # seen in the game that was left
        s.pop('pending_loss',None)
        s.update(splits=dict(s.get('saved_splits',{})),frames=s['saved'],real=s['saved_real'],badges=list(s.get('saved_badges',[])),generation=generation)
    old=s['frames']
    if result is not None and report.get('first_command') is not None:
        result=dict(result,first_command=report['first_command'])
    result=result or {}
    cost=span(result,report['photo'])
    s['frames']+=cost
    if report['after']!=before and report['after']:
        at=report.get('save_frame',report['photo'])
        s.update(saved_splits=dict(s.get('splits',{})),stamp=report['after'],saved_badges=list(s['badges']),saved=old+min(cost,span(result,at)),
                 saved_real=max(0,s['real']-report.get('after_age',0)))
    # Only aggregate events which actually share a frame. Store no page or team strings.
    events={}
    words=[]
    for frame,_,lines in pages:
        text=' '.join(' '.join(lines).split())
        words.append(text)
        msg=' '.join(words[-2:])
        for badge in badges_in(msg):
            if badge not in s['badges'] and not any(badge in e for e in events.values()):
                events.setdefault(frame,[]).append(badge)
        if crowned(msg) or (s.get('declaration')==generation and 'making you the new Champion of the region!' in text):
            events.setdefault(frame,[]).append('Champion')
            break
    if words:s['declaration']=generation if 'beat even the unbeatable Champion' in words[-1] else None
    lost=len(book.get('fallen',[]))
    loss=book.get('more',{}).get('loss_frame',max(events,default=report['photo']))
    if lost>s['lost']:
        events.setdefault(loss,[]).extend(['loss']*(lost-s['lost']))
        s.pop('pending_loss',None)  # a later loss has its own time
    # 'out' stops this lane's record for good, so one report is not enough: a second one, or the game's own words, must agree.
    if book and book.get('team')!='over':s.pop('over',None)
    champion=any('Champion' in e for e in events.values())
    if book.get('team')=='over' and max(s['lost'],lost) and not champion:
        if s.get('over')==generation or any(WIPED.search(w) for w in words):
            events.setdefault(loss if lost>s['lost'] else report['photo'],[]).append('out')
        else:
            s['over']=generation
            # The time of the end is the time it was first seen.
            s.setdefault('pending_loss',dict(frames=old+min(cost,span(result,loss if lost>s['lost'] else report['photo'])),real=s['real']))
    splits=s.setdefault('splits',{})
    for frame,p in report.get('arrivals',[]):
        if p in progress.POINTS and p not in splits and frame<=report['photo']:
            events.setdefault(frame,[]).append(p)
    for frame,entries in sorted(events.items()):
        points=[]
        changes=[]
        for name in entries:
            if name in progress.POINTS:
                if name in splits or name in points:continue
                points.append(name)
                name='checkpoint'
            elif name in ('Champion','out'):
                s['end']=name
            elif name=='loss':
                s.update(lost=s['lost']+1,flash=time.time())
            else:
                points.append(name+' Badge')
                s['badges'].append(name)
                if report['after']!=before and frame<=report.get('save_frame',report['photo']):
                    s['saved_badges'].append(name)
                name='Badge'
            changes.append(name)
        if not changes:continue
        snapshot=scores(state)
        at=dict(s,frames=old+min(cost,span(result,frame)))
        when=progress.age(report.get('times',{}),frame)
        if when is not None:
            at['real']=max(0,s['real']-when)
            peer='b' if k=='a' else 'a'
            other=state['lanes'][peer]
            if not other['end']:
                past=dict(other,real=max(0,other['real']-when))
                snapshot[names(state)[peer]]['record']=duration(total(past,state['minutes']))
        if s['end']=='out' and s.get('pending_loss'):
            at.update(s.pop('pending_loss'))
        elif 'loss' in changes and (book.get('more',{}).get('box_pending') or s.get('over')):
            s['pending_loss']=dict(frames=at['frames'],real=at['real'])
        snapshot[names(state)[k]]['record']=duration(total(at,state['minutes']))
        for point in points:
            splits[point]=total(at,state['minutes'])
            if report['after']!=before and frame<=report.get('save_frame',report['photo']):
                s['saved_splits'][point]=splits[point]
        progress.publish(state,k,changes,points,snapshot)
        if s['end']:
            s.update(frames=at['frames'],real=at['real'])
            return max(0,s['frames']-old)
    if not book.get('more',{}).get('box_pending') and not s.get('over'):s.pop('pending_loss',None)
    return cost

def active(folder):
    return load(folder.parent/'clock.json').get('played',{}).get(folder.name,0)

def active_record(folder):return current(folder.parent)['lanes'][folder.name]['real']

def failure_credit(seconds):return max(0,seconds-60)

def failed_call(folder,started):
    interrupted(folder,started,60)

def interrupted(folder,started,grace=0):
    with edit(folder.parent) as d:
        s=d['lanes'][folder.name]
        if s['end'] or d.get('timeout'):return
        advance(d,load(folder.parent/'clock.json').get('played',{}))
        started=max(started,s.get('excluded_until',-1))
        s['excluded_until']=max(started,s.get('base',started))
        if not s.get('strategy_pause'):s['real']=max(0,s['real']-max(0,s['excluded_until']-started-grace))

def observe(folder,generation,obs,command,started,turn=None):
    r=obs.pop('race_sample')
    with edit(folder.parent) as d:
        clock=load(folder.parent/'clock.json')
        played=clock.get('played',{})
        advance(d,played)
        s=d['lanes'][folder.name]
        if not s['end'] and not d.get('timeout'):
            s['base']=played.get(folder.name,0)
            elapsed=max(0,s['base']-started)
            exclude=0 if s.get('strategy_pause') else elapsed if fault(obs['result']) else min(elapsed,r.get('automatic',0))
            if exclude and r['after']!=r['before']:
                r['after_age']=max(0,r.get('after_age',0)-exclude)
            if exclude and 'times' in r:
                r['times']={k:max(0,v-exclude) for k,v in r['times'].items()}
            s['real']=max(0,s['real']-exclude)
        if clock.get('clock',0)>=LIMIT and not d.get('timeout'):
            d.update(timeout=True,timeout_at=time.time())
        if s.get('strategy_pause'):command=False
        place=(obs.get('state') or {}).get('place')
        if not s['end'] and isinstance(place,str) and place not in ('unknown','Indoor (unidentified)'):
            from strategy import labels
            if place in labels():s['place']=place
        first=len(d['news'])
        if not d.get('timeout'):
            r['arrivals']=list(progress.arrivals(obs.get('state'),obs.get('result')))
        n=update(d,folder.name,generation,r,obs['result'] if command else None,obs.get('pages',[]),
                 (obs.get('rules') or {}).get('book') or {})
        s=d['lanes'][folder.name]
        if s['end']:
            finish.observe(d,folder.name,obs,r,turn)
        progress.check_lead(d,first)
        r.setdefault('at',time.time())
        log(folder/'frames.jsonl',dict(generation=generation,charged=n,frames=s['frames'],real=s['real'],saved=s['saved'],**r))
        if command:obs['counted_frames']=n

def leader(d):
    a,b=(d['lanes'][k] for k in 'ab')
    def rank(s):
        champion=s['end']=='Champion'
        return champion,0 if champion else len(s['badges']),-total(s,d['minutes'])
    if not d.get('timeout') and (a['end']=='out')!=(b['end']=='out'):
        return 'b' if a['end']=='out' else 'a'
    return 'tie' if rank(a)==rank(b) else 'a' if rank(a)>rank(b) else 'b'

def show(root):
    d=current(root)
    if not d:return
    for k,s in d['lanes'].items():
        print(names(d)[k],scores(d)[names(d)[k]],'game',duration(s['frames']),
              'real',duration(int(s['real']*30)),'penalty',duration(s['lost']*d['minutes']*1800))
        print('splits', {p:duration(v) for p,v in s.get('splits',{}).items()})
        quote=d.get('quotes',{}).get(k)
        if quote:print('to',k,quote['text'])
    print(progress.standings(d))
    print('lead changes',sum(bool(e['flip']) for e in d.get('events',{}).values()))
    done=d.get('timeout') or all(s['end'] for s in d['lanes'].values())
    print('winner' if done else 'leader',leader(d),{k:s['end'] for k,s in d['lanes'].items()})

def expire(root):
    if not load(root/'race.json').get('timeout'):
        with edit(root) as d:
            advance(d,load(root/'clock.json').get('played',{}))
            d.update(timeout=True,timeout_at=time.time())

def screen(root,lanes,clock,now):
    d=current(root)
    if not d:return
    if clock>=LIMIT and not d.get('timeout'):
        with edit(root) as d:
            advance(d,load(root/'clock.json').get('played',{}))
            d.update(timeout=True,timeout_at=time.time())
    for k,s in d['lanes'].items():
        lanes[k].pop('strategy',None)
        lanes[k].pop('final',None)
        if s.get('final'):
            lanes[k]['final']=dict(result=s['final'],lost=s['lost'])
            if finish.over(d):
                winner=leader(d)
                card=lanes[k]['final']
                if winner=='tie':card['tie']=True
                elif winner==k:card['winner']=True
                elif s['final']=='Champion':
                    # Subtract displayed records. Ranking itself uses all frames.
                    card['gap']=total(s,d['minutes'])//30-total(d['lanes'][winner],d['minutes'])//30
        if s.get('strategy_pause') and 'board' in s:
            import screen as overlay
            board=dict(s['board'])
            roster=board.pop('roster',None)
            if roster:
                board['roster']={group:[dict(name=m['name'],level=m.get('level'),
                    dex=overlay.DEX.get(m.get('species'))) for m in rows] for group,rows in roster.items()}
            lanes[k]['strategy']=board
        lanes[k].update(model=names(d)[k],seconds=total(s,d['minutes'])//30,badges=s['badges'],lost=int(s['lost']),penalty=d['minutes'],
                        added=now-s.get('flash',-10)<6)
