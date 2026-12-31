"""Approximate controllable field by position, live frames and absence of menu/text.
`spans` is the ruler hour3 to hour7 were judged with and stays as it was. `measure` also says what filled each
span and takes out the part the game played by itself, so both totals are printed for every run.
"""
import bisect,json,math,sys,statistics
from pathlib import Path

START=.75   # s from the answer to the first look at the game: ssh .29, Windows Python .09, imports .08, tasklist .2, one round trip .09 (measured 12-25)
REACT=1.5   # s in which the game answers an input. A change later than that came by itself.
PARTS=('scene','think','between','start','close','stick','wait','tool')

def spans(samples,begin,end):
    start=prev=None
    for t,f,p,cursor,text in samples:
        if t<begin:continue
        if t>end:break
        if not cursor and not text and None not in p and any(p):
            if start and (f<=prev[1] or t-prev[0]>1.1 or math.dist(p,start[2])>12):
                if prev[0]-start[0]>3:yield start,prev
                start=None
            if start is None:start=(t,f,p)
            prev=(t,f,p)
        elif start:
            if prev[0]-start[0]>3:yield start,prev
            start=None
    if start and prev[0]-start[0]>3:yield start,prev

class Clock:
    """Game frame to PC time."""
    def __init__(self,samples):
        self.t=[s[0] for s in samples]
        self.f=[s[1] for s in samples]
    def __call__(self,frame):
        i=min(len(self.f)-1,max(1,bisect.bisect_left(self.f,frame)))
        a,b=self.f[i-1],self.f[i]
        return self.t[i-1]+(self.t[i]-self.t[i-1])*(frame-a)/max(1,b-a)

def layers(calls,at,off):
    """(name,from,to) on the PC clock. The first layer that covers a moment owns it, so the parts add up to the span."""
    out={k:[] for k in PARTS}
    asked=None
    ended=None
    for r in calls:
        when=r['t']-off
        if 'use' in r:
            out['think'].append((when-r['use']['seconds'],when))
            if r['kind']=='play':
                if ended is not None:out['between'].append((ended,when-r['use']['seconds']))
                asked=when
                out['start'].append((when,when+START))
        if r['kind']!='result':continue
        q=r['result']
        final=r['state'].get('frame')
        if final is not None:out['close'].append((at(final),when))
        for key,hold,a,b in q.get('inputs',[]):
            if key=='stick':out['stick'].append((at(a),at(b)))
        for name,args,value in q.get('commands',[]):
            if name=='wait' and value.get('frame'):
                # The settling read after a wait is the tool's own.
                n=max(1,min(300,int(args[0])))
                out['wait'].append((at(value['frame']-4-n),at(value['frame']-4)))
        if asked is not None:out['tool'].append((asked,when))
        ended=when
    return out

def split(a,b,own,out):
    """Seconds of each part between a and b. `own` is where the game's own scene began, if one ended the span."""
    cover=dict(out,scene=[(own,b)] if own is not None else [])
    near={k:[(max(a,x),min(b,y)) for x,y in cover[k] if y>a and x<b] for k in PARTS}
    marks=sorted({a,b,*(t for v in near.values() for p in v for t in p)})
    got=dict.fromkeys(PARTS,0.)
    got['unknown']=0.
    for x,y in zip(marks,marks[1:]):
        got[next((k for k in PARTS if any(u<=x and y<=v for u,v in near[k])),'unknown')]+=y-x
    return got

def measure(d,a,b,show=True):
    off=statistics.median(float(r.split()[3]) for r in (d/'offset.log').read_text().splitlines())
    origin=json.loads((d/'interval.json').read_text())['start']-off
    samples=[r[1:] for r in map(json.loads,(d/'progress.jsonl').read_text().splitlines()) if r[0]=='sample']
    calls=list(map(json.loads,(d/'calls.jsonl').read_text().splitlines()))
    at=Clock(samples)
    out=layers(calls,at,off)
    times=[s[0] for s in samples]
    ends=sorted((at(x[3]),at(x[2])) for r in calls if r['kind']=='result' for x in r['result'].get('inputs',[]))
    records=[]
    for (t,f,p),(u,g,q) in spans(samples,origin+a,origin+b):
        use=0
        turns=[]
        sticks=[]
        for r in calls:
            when=r['t']-off
            if 'use' in r:use+=max(0,min(u,when)-max(t,when-r['use']['seconds']))
            if r['kind']=='result':
                if when>=t and when-r['elapsed']<u:turns.append(r['n'])
                sticks.extend(x[1] for x in r['result'].get('inputs',[]) if x[0]=='stick' and f<=x[2]<=g)
        change=times[min(len(times)-1,bisect.bisect_right(times,u))]
        before=[e for e in ends if e[1]<=change]
        last=max((e[0] for e in before),default=t)
        own=max(t,last) if change-last>REACT else None
        parts=split(t,u,own,out)
        slow=sum((y[0]-x[0])-(y[1]-x[1])/120 for x,y in zip(samples,samples[1:])
                 if x[0]>=t and y[0]<=u and 0<y[1]-x[1]<(y[0]-x[0])*60 and not any(m<=x[0]<n for m,n in out['think']))
        records.append(dict(start=round(t-origin-a,2),end=round(u-origin-a,2),seconds=round(u-t,2),think=round(use,2),turns=turns,sticks=sticks,pos=p,
                            standing=round(u-t-parts['scene'],2),slow=round(max(0,slow),2),parts={k:round(v,2) for k,v in parts.items() if v>=.005}))
    (d/f'field-idle-{a}-{b}.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in records))
    print('field',len(records),*[round(sum(r[k] for r in records),2) for k in ('seconds','think')])
    print('without scenes',round(sum(r['standing'] for r in records),2),{k:round(sum(r['parts'].get(k,0) for r in records),1) for k in (*PARTS,'unknown')},
          'at 30 fps instead of 120 outside thinking',round(sum(r['slow'] for r in records),1))
    if show:
        for r in records:print(*r.values())
    return records
if __name__=='__main__':measure(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),'-q' not in sys.argv)
