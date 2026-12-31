"""Race checkpoints and player-facing projections. No arbitrary game strings leave a lane."""
import ast,re,time
import race

TOWNS=set('Postwick Wedgehurst Motostoke Turffield Hulbury Hammerlocke Stow-on-Side Ballonlea Circhester Spikemuth Wyndon'.split())
GYMS=set('Motostoke Turffield Hulbury Hammerlocke Stow-on-Side Ballonlea Circhester Wyndon'.split())
POINTS=TOWNS|{p+' Stadium' for p in GYMS}|{p+' Gym' for p in GYMS|{'Spikemuth'}}
BADGES='Grass Water Fire Fighting Fairy Rock Dark Dragon'.split()

def age(times,frame):
    if str(frame) in times:return times[str(frame)]
    samples=sorted((int(f),a) for f,a in times.items())
    for (lo,a),(hi,b) in zip(samples,samples[1:]):
        if lo<=frame<=hi:return a+(b-a)*(frame-lo)/(hi-lo)
    return None

def arrivals(state,result):
    # Only actual observations, never exit destinations, dialogue or printed script output.
    for name,_,value in (result or {}).get('commands',[]):
        if isinstance(value,dict):
            yield from place(value.get('state',value))
    yield from place(state)

def place(s):
    if not isinstance(s,dict):return
    p=s.get('place')
    if isinstance(p,str) and p in POINTS and isinstance(s.get('frame'),int):
        if p.endswith(' Gym') and p[:-4] in GYMS:p=p[:-4]+' Stadium'
        yield s['frame'],p

def other(k):return 'b' if k=='a' else 'a'

def gap(d):
    k=race.leader(d)
    if k=='tie':return k,'tied'
    a,b=[d['lanes'][j] for j in (k,other(k))]
    if a['end']!=b['end'] and 'Champion' in (a['end'],b['end']):return k,'Champion'
    if not d.get('timeout') and b['end']=='out' and a['end']!='out':return k,'rival out'
    diff=len(a['badges'])-len(b['badges'])
    if diff and a['end']!='Champion':return k,f'+{diff} Badge'+('s' if diff!=1 else '')
    return k,'+'+race.duration(abs(race.total(a,d['minutes'])-race.total(b,d['minutes']))).removeprefix('00:')

def standings(d):
    k,delta=gap(d)
    parts=[f"{name} {s['record']} · Badges {s['badges']} · lost {s['lost']}" for name,s in race.scores(d).items()]
    return ' | '.join(parts+[('Tied' if k=='tie' else race.names(d)[k]+' leads '+delta)])

def comparison(d,k,p):
    me,them=[d['lanes'][j].get('splits',{}).get(p) for j in (k,other(k))]
    if me is None:return 'Your rival reached a point you have not seen.'
    if them is None:return p+' — you arrived first.'
    diff=me-them
    return p+' — '+('same record' if not diff else race.duration(abs(diff))+' '+('faster' if diff<0 else 'slower')+' than your rival there.')

def publish(d,k,changes,points,snapshot=None,flip=False):
    index=len(d['news'])
    label=race.names(d)[k]+' '+', '.join(changes)
    d['news'].append({label:snapshot or race.scores(d)})
    meta=d.setdefault('events',{})
    now=time.time()
    meta[str(index)]=dict(k=k,changes=changes,points=points,flip=flip,
                          gap=list(gap(d)),at=now)

def check_lead(d,first):
    if not all(s.get('generation') for s in d['lanes'].values()):return
    k=race.leader(d)
    if k=='tie':return
    old=d.get('leading')
    d['leading']=k
    if old and k!=old:
        if len(d['news'])>first:
            event=d['events'][str(len(d['news'])-1)]
            event.update(flip=True,gap=list(gap(d)))
        else:publish(d,k,['took the lead'],[],flip=True)

def safe(text):
    return isinstance(text,str) and 0<len(text)<=120 and bool(text.strip()) and text.isprintable()

def extract(code):
    """Consume literal standalone say lines before the script goes to the game."""
    if not code or 'say' not in code:return code,[]
    try:tree=ast.parse(code)
    except SyntaxError:return code,[]
    lines=code.splitlines(keepends=True)
    notes=[]
    for node in tree.body:
        if not isinstance(node,ast.Expr):continue
        call=node.value
        if not isinstance(call,ast.Call) or not isinstance(call.func,ast.Name) or call.func.id!='say':continue
        if node.lineno!=node.end_lineno or node.col_offset:continue
        line=lines[node.lineno-1].encode()
        tail=line[node.end_col_offset:].lstrip()
        if tail and not tail.startswith((b'#',b';')):continue
        lines[node.lineno-1]=(line[:node.col_offset]+(tail[1:].lstrip() if tail.startswith(b';') else b'\n')).decode()
        arg=call.args[0] if len(call.args)==1 and not call.keywords else None
        notes.append(arg.value if isinstance(arg,ast.Constant) and safe(arg.value) else None)
    return ''.join(lines),notes

def version(d):
    return len(d.get('lines',[])),len(d['news']),[dict(s.get('splits',{})) for s in d['lanes'].values()]

def report(d):
    a,b=[s.get('splits',{}) for s in (d['lanes']['a'],d['lanes']['b'])]
    rows=['## 첫 도착 기록','',f"|지점|{race.names(d)['a']}|{race.names(d)['b']}|차이|",'|---|---|---|---|']
    def mark(t):return '—' if t is None else race.duration(t)
    for point in dict.fromkeys([*a,*b]):
        x,y=a.get(point),b.get(point)
        delta='—' if None in (x,y) else '동률' if x==y else ('A' if x<y else 'B')+' '+mark(abs(x-y))
        rows.append(f'|{point}|{mark(x)}|{mark(y)}|{delta}|')
    rows+=['','## 주고받은 말','']
    for line in d.get('lines',[]):
        fence='`'*(1+max(map(len,re.findall(r"`+",line['text'])),default=0))
        rows.append(f"- {line['sender'].upper()} · 소식 {line['revision']} · {fence} {line['text']} {fence}")
    if not d.get('lines'):rows.append('아직 주고받은 말이 없어.')
    return '\n'.join(rows)+'\n'
