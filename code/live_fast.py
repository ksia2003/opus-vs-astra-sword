"""Windows-side benchmark. No device access on import. Only 'menu' drives keys.
For other stages the regular players provide every decision and input.
"""
import argparse
import json
import math
import statistics
import struct
import time
from pathlib import Path
import swift
import safety

ROOT=Path(__file__).resolve().parent
POLICY=ROOT/'fast-policy.json'
STAGES={'menu':('direction',), 'dialogue':('dialog',),
        'battle':('fight','moves','commit','target','message','x','bag','party','switch'),
        'walking':('stick',)}
KINDS=sum(STAGES.values(),())
BAD=('missed','doubled','early','undelivered','unknown')
clock=time.perf_counter_ns


def policy():
    try:return json.loads(POLICY.read_text())
    except (ValueError,OSError):return {}


def save(p):
    tmp=POLICY.with_suffix('.tmp')
    tmp.write_text(json.dumps(p,indent=2))
    tmp.replace(POLICY)


def append(path,event):
    with path.open('a',encoding='utf8') as f:
        f.write(json.dumps(event,separators=(',',':'))+'\n')


def read(path):
    if path.exists():
        with path.open(encoding='utf8') as f:
            for line in f:
                if line.endswith('\n'):yield json.loads(line)


def fps(s):
    import pace
    return struct.unpack('<i',s.rd(s.base+pace.FPS,4))[0]


def enabled(cfg,speed=None):
    """Without a rate this is only the conservative intersection for old readers."""
    if speed not in (None,1,4):return []
    rates=(1,4) if speed is None else (speed,)
    return sorted(k for k in KINDS if all(cfg.get('results',{}).get(f'{k}-{x}',{}).get('pass') is True for x in rates))


# Display rate, independent of the requested cap. Two time scales reject
# transitions before the longer window fills with the new cadence.
RATE=struct.Struct('<QQQiiQ')
RATE_FILE=ROOT/'display-rate.bin'


def band(hz):
    if 27<=hz<=33:return 1
    if 108<=hz<=132:return 4
    return 0


class DisplayRate:
    def __init__(self):
        self.history=[]
        self.cap=self.speed=self.epoch=0

    def add(self,t,f,cap):
        h=self.history
        if h and (cap!=self.cap or f<h[-1][1] or t-h[-1][0]>100_000_000):
            h.clear()
            self.speed=0
        self.cap=cap
        if h and f==h[-1][1]:return
        h.append((t,f))
        while len(h)>1 and t-h[1][0]>=230_000_000:h.pop(0)
        speed=0
        if t-h[0][0]>=200_000_000:
            hz=(f-h[0][1])*1e9/(t-h[0][0])
            speed=band(hz)
            if speed:
                first=next((p for p in reversed(h) if t-p[0]>=65_000_000),h[0])
                recent=(f-first[1])*1e9/(t-first[0])
                if abs(recent-30*speed)>6*speed or cap<27*speed:speed=0
        if speed!=self.speed:self.epoch=t
        self.speed=speed
        return RATE.pack(t,f,self.epoch,cap,speed,t)

    def publish(self,t,f,device):
        try:
            data=self.add(t,f,fps(device))
            if data:
                # One fixed-size overwrite, without truncating beneath the reader.
                with RATE_FILE.open('r+b' if RATE_FILE.exists() else 'wb',buffering=0) as out:
                    out.write(data)
        except (OSError,ValueError,struct.error):self.history.clear();self.speed=0


def current_rate(device):
    try:
        t,f,epoch,cap,speed,tail=RATE.unpack(RATE_FILE.read_bytes())
        if t!=tail or speed not in (1,4) or not epoch or fps(device)!=cap:return
        # Do not accept a previous process, stalled observer, or a stale frame.
        gap=device.frame()-f
        if 0<=gap<=2 and 0<=clock()-t<=90_000_000//speed:
            return speed,epoch
    except (OSError,ValueError,struct.error,AttributeError):return


def verdict(kind,rows):
    rows=list(rows)
    counts={k:sum(bool(r.get(k)) for r in rows) for k in BAD}
    delays=[r['delay'] for r in rows if isinstance(r.get('delay'),(int,float)) and math.isfinite(r['delay'])]
    mid=statistics.median(delays) if delays else None
    errors=[k for k,v in counts.items() if v]
    if len(rows)<100:errors.append('fewer than 100')
    if len(delays)!=len(rows):errors.append('missing timing')
    lo,hi=(2,4) if kind=='direction' else (0,6 if kind=='stick' else 3)
    if mid is None or not lo<=mid<=hi:errors.append('median outside target')
    if any(t<0 for t in delays):errors.append('negative delay')
    return dict(n=len(rows),median=mid,**counts,reason=', '.join(errors),**{'pass':not errors})


def picture(s):
    k=swift.scene(s)
    c=s.get('cursor')
    pt=None
    if k=='x':
        pt=swift.menus.tile(s)[1:]
    elif k=='target':pt=list(swift.cell(s))
    elif k in ('moves','fight','party','switch','bag') and c:pt=c[1:]
    return dict(f=s['frame'],kind=k,point=pt,pos=s['pos'],
                row=swift.row(s) if k else None,
                text=sorted(t for t,_,_ in s['text']),
                question=safety.choices(s) and k not in ('bag','switch'))


def stationary(d):
    try:
        t,f,*pos=struct.unpack('<QQ3d',(ROOT/'still-field').read_bytes())
        if not 0<=clock()-t<=200_000_000:return
        s=d.raw()
        if 0<=s['frame']-f<=5 and swift.toolkit.field(s) and s['pos']==pos and not d.keyboard():
            return pos
    except (OSError,struct.error,ValueError):return


class Monitor:
    """Independent samples, including while the actuator is holding or releasing."""
    def __init__(self):
        self.rate=DisplayRate()
        self.next=0
        self.stream=None
        self.name=None
        self.cfg={}
        self.last=None
        self.stable=None
        self.still=0
        self.frame=-1

    def sample(self,s,device):
        now=clock()
        self.rate.publish(now,s['frame'],device)
        if now>=self.next:
            self.next=now+100_000_000
            self.cfg=policy()
        name=self.cfg.get('trial')
        # Keep the proof on the PC. A worker only gets the current, matching
        # field position after a fresh read. Menu gaps are shorter than this.
        if 'stick' in self.cfg.get('enabled',[]) and not name:
            pos=s['pos'] if swift.toolkit.field(s) else None
            if self.frame+1!=s['frame'] or not pos or pos!=self.stable:self.still=0
            self.stable=pos
            self.frame=s['frame']
            self.still+=1
            if pos and self.still>=25 and self.still%4==1:
                try:(ROOT/'still-field').write_bytes(struct.pack('<QQ3d',now,self.frame,*pos))
                except OSError:pass
        if name!=self.name:
            if self.stream:self.stream.close()
            self.stream=None
            self.name=name
        if not name:return
        if self.last!=s['frame']:
            if self.stream is None:self.stream=(ROOT/(name+'.frames')).open('a',encoding='utf8',buffering=1)
            row=dict(picture(s),t=now,hz=fps(device))
            self.stream.write(json.dumps(row,separators=(',',':'))+'\n')
            self.last=s['frame']


def compare(kind,key,s,obs):
    """Grade only observable transitions. Ambiguity is a failure, never a pass."""
    new=[p for p in obs if p['kind'] and (p['kind'],p['row'])!=(s['kind'],s['row'])]
    if kind=='stick':
        moved=any(p['kind']=='stick' and math.dist(s['pos'],p['pos'])>=2 for p in obs)
        return dict(missed=not moved,unknown=any(p['kind']!='stick' for p in obs))
    if key in swift.DIR:
        # An empty draw carries no cursor. It cannot count as a changed row.
        new=[p for p in new if p['kind']!='stick']
    if not new:return dict(missed=True)
    first=new[0]
    if key in swift.DIR:
        if s['kind']!=first['kind'] or not s['point'] or not first['point']:return dict(unknown=True)
        axis=int(key in ('UP','DOWN'))
        delta=(first['point'][axis]-s['point'][axis])*(1 if key in ('RIGHT','DOWN') else -1)
        pitch={'x':(352,384),'moves':(0,104),'fight':(0,116),'target':(1,1),
               'switch':(0,144),'party':(0,144)}.get(s['kind'],(0,0))[axis]
        extra=any(x['kind']==first['kind'] and x['row']!=first['row'] for x in new[1:])
        return dict(doubled=extra or bool(pitch and delta>pitch+12),
                    unknown=not pitch or abs(delta-pitch)>(0 if pitch==1 else 12))
    if kind in ('dialog','message'):
        # A different complete arrow page must not itself be consumed.
        pages=[p['row'] for p in new if p['kind'] in ('dialog','message')]
        return dict(doubled=any(p!=pages[0] for p in pages),unknown=not (any(p['kind']!='stick' for p in new) or kind=='dialog' and len(new)>=6 and all(p['kind']=='stick' and p['pos']==s['pos'] for p in new[-6:])))
    if kind=='commit':kind='moves'
    if kind in ('fight','moves','x','party','bag','switch','target'):
        # Opaque fades by themselves never establish that a selection worked.
        visible=[p for p in new if p['kind']!='stick']
        if not visible:return dict(unknown=True)
        k=s['kind']
        expected={'fight':{'Fight':'moves','Pokémon':'switch','Bag':'bag'}.get(s['row'][0]) if k=='fight' else None,
                  'stick':'x','x':{'BAG':'bag','POKÉMON':'party'}.get(s['row']) if k=='x' else None}.get(k)
        if expected:
            return dict(missed=visible[0]['kind']!=expected,
                        doubled=any(p['kind']!=expected for p in visible[1:]))
        if k in ('switch','party','bag'):
            first=visible[0]
            if k=='bag':
                went={'bag':'item','item':'target'}
                if s['row'][0] in went:
                    return dict(missed=first['kind']!='bag' or first['row'][0]!=went[s['row'][0]],
                                doubled=any(x['row']!=first['row'] for x in visible[1:]))
            if k in ('party','switch'):
                return dict(unknown=not any(t in first['text'] for t in ('Check summary','Swap Pokémon','Move')),
                            doubled=any(p['kind']!=first['kind'] for p in visible[1:]))
        if k in ('moves','target'):
            return dict(unknown=visible[0]['kind'] not in ('target','message','fight','switch','question'))
        return dict(unknown=True)
    return dict(unknown=True)


def evaluate(events,frames):
    from bisect import bisect_left
    times=[s['t'] for s in frames]
    result=[]
    for i,e in enumerate(events):
        if e['op']!='input':continue
        s=e['before']
        kind=e['kind']
        start=e['t']
        end=events[i+1]['t'] if i+1<len(events) else None
        if not end:
            result.append(dict(kind=kind,missed=True,unknown=True))
            continue
        j=bisect_left(times,start)
        stop=bisect_left(times,end)
        seen=frames[j:stop]
        cue=j-1
        while cue>0 and frames[cue-1]['t']>=e['since'] and (frames[cue-1]['kind'],frames[cue-1]['row'])==(s['kind'],s['row']):
            cue-=1
        early=(j==0 or frames[j-1]['kind']!=s['kind'] or frames[j-1]['row']!=s['row']
               or s['question'] or not s['kind'])
        if (early and e.get('reconfirmed') and j>=2 and s['kind'] not in ('stick','question','')
                and frames[j-1]['kind']=='stick' and frames[j-1]['f']==s['f']
                and frames[j-2]['kind']==s['kind'] and frames[j-2]['row']==s['row']
                and not s['question'] and s['f']<=e['down']<=s['f']+1):
            # The independent draw was empty. The previous complete draw and
            # the two pre-write reads agree on the exact row in this update.
            early=False
            cue-=1
        delay=e['down']-frames[cue]['f'] if j else None
        if kind=='direction':
            # Start of one press to start of the next. Last one ends at the verified return.
            nxt=events[i+1]
            delay=(nxt['down'] if nxt['op']=='input' else e.get('result',e['down']))-e['down']
        if kind=='stick':
            delay=e['result']-e['up'] if e.get('result') is not None and e.get('up') is not None else None
        sample=frames[max(0,cue):stop]
        unknown=(not seen or e.get('up') is None or (j and e['down']-frames[j-1]['f']>1) or any(x['hz']!=e['hz'] for x in sample) or
                 any(b['f']-a['f']!=1 for a,b in zip(sample,sample[1:])) or
                 e['hz'] not in (30,120) or not e.get('verified') or not e.get('finished'))
        errors=compare(kind,e['key'],s,seen)
        errors['unknown']=unknown or errors.get('unknown',False)
        errors['doubled']=errors.get('doubled',False) or e.get('writes',1)>1
        errors['early']=early
        errors['undelivered']=kind in ('dialog','message') and not e.get('delivered')
        result.append(dict(kind=kind,delay=delay,**errors))
    return result


def report(cfg,close=True):
    name=cfg['trial']
    # Bound memory by one action block, including the last unclosed block.
    events=read(ROOT/(name+'.events'))
    frames=iter(read(ROOT/(name+'.frames')))
    head=next(frames,None)
    spare=iter(read(ROOT/(name+'.aux')))
    view2=next(spare,None)
    cursor_stream=iter(read(ROOT/(name+'.cursor')))
    ptr=next(cursor_stream,None)
    rows=[]
    block=[]
    for event in events:
        block.append(event)
        if event['op']!='end':continue
        segment=[]
        while head and head['t']<event['t']:
            if head['t']>=block[0].get('since',event['t']):segment.append(head)
            head=next(frames,None)
        # Fill observer scheduling holes only from actual timestamped
        # endpoint reads. Never synthesize a state from adjacent frames.
        by_frame={s['f']:s for s in segment}
        while view2 and view2['t']<event['t']:
            if view2['t']>=block[0].get('since',event['t']):
                by_frame.setdefault(view2['f'],view2)
            view2=next(spare,None)
        for view in event.get('samples',[]):
            old=by_frame.get(view['f'])
            if (not old or (view['t']<old['t'] and view['kind']==old['kind'] and view['row']==old['row'])
                    or (old['kind'] in ('','stick') and not old['text'] and view['kind'] not in ('','stick'))):
                by_frame[view['f']]=view
        while ptr and ptr['t']<event['t']:
            # A direct observation from uimouse.c can prove a menu cursor
            # was absent. It cannot prove any label, question or field state.
            if (ptr['t']>=block[0].get('since',event['t']) and ptr['xy']==[None,None]
                    and all(e.get('kind','') in ('x','bag','party','') for e in block)):
                by_frame.setdefault(ptr['f'],dict(ptr,kind='',row=None,text=[],question=False))
            ptr=next(cursor_stream,None)
        rows.extend(evaluate(block,sorted(by_frame.values(),key=lambda x:x['t'])))
        block=[]
    rows.extend(dict(kind=e['kind'],unknown=True) for e in block if e['op']=='input')
    for k in cfg['testing']:
        selected=[r for r in rows if r['kind']==k]
        if not selected and cfg.get('subset') and k not in cfg['subset'] and f"{k}-{cfg['speed']}" in cfg.get('results',{}):continue
        cfg.setdefault('results',{})[f"{k}-{cfg['speed']}"]=verdict(k,selected)
    cfg['enabled']=enabled(cfg)
    cfg['by_speed']={str(x):enabled(cfg,x) for x in (1,4)}
    if close:
        cfg.pop('trial')
        cfg.pop('testing')
        cfg.pop('subset',None)
    return cfg


def start(stage,speed):
    cfg=policy()
    if cfg.get('trial'):raise RuntimeError('finish the current trial first')
    for name in STAGES:
        if name==stage:break
        if not all(f'{k}-{x}' in cfg.get('results',{}) for k in STAGES[name] for x in (1,4)):
            raise RuntimeError('measure '+name+' at both speeds first')
    cfg.update(speed=speed,testing=list(STAGES[stage]),trial=f'probe-{stage}-{speed}-{clock()}')
    save(cfg)
    return cfg


def menu(cfg):
    """Private test only. Two neighbouring top-row X tiles, back and forth."""
    from sw import Sword
    from bridge import Endpoint
    import pace
    e=Endpoint(Sword())
    d=e.d
    old=fps(d.s)
    for _ in range(18):
        e.view()
        if swift.scene(e.last)=='x':break
        d.frames(1)
    if swift.scene(e.last)!='x':raise RuntimeError('need the open X menu')
    x=swift.menus.tile(e.last)[1]
    keys=('LEFT','RIGHT') if x>1100 else ('RIGHT','LEFT')
    def set_rate(rate):
        if not d.s.wr(d.s.base+pace.FPS,struct.pack('<i',rate)) or fps(d.s)!=rate:
            raise RuntimeError('test speed unavailable')
    try:
        set_rate(cfg['speed']*30)
        e.call('profile',[])
        time.sleep(.2)
        if not (ROOT/(cfg['trial']+'.frames')).exists():raise RuntimeError('independent frame observer missing')
        for key in keys*51:
            for _ in range(8):
                e.view()
                if swift.scene(e.last)=='x':break
                d.frames(1)
            s=e.last
            if swift.scene(s)!='x' or fps(d.s)!=cfg['speed']*30:break
            oldtile=swift.menus.tile(s)
            e.call('send',['press',[key],2])
            for _ in range(30):
                e.call('frames',[1])
                if swift.scene(e.last)=='x' and swift.row(e.last)!=swift.row(s):break
            else:break
            tile=swift.menus.tile(e.last)
            if tile[2]!=oldtile[2] or tile[1]-oldtile[1]!=(352 if key=='RIGHT' else -352):break
    finally:
        try:
            d.frames(2)
            if e.probe:e.probe.finish([],e.last)
        finally:set_rate(old)


class Probe:
    def __init__(self,cfg,s):
        self.cfg=cfg
        self.s=s
        self.since=clock()
        self.entries=[]
        self.begin=None
        self.first=None
        self.last=self.since
        self.samples={}

    def allowed(self):
        self.rate=current_rate(self.s)
        if self.cfg.get('trial'):
            speed=self.cfg['speed']
            if fps(self.s)!=30*speed:return []
            return sorted(set(enabled(self.cfg,speed)).union(self.cfg['testing']))
        return enabled(self.cfg,self.rate[0]) if self.rate else []

    def valid(self):
        if self.cfg.get('trial'):return fps(self.s)==30*self.cfg['speed']
        return bool(self.rate and self.rate==current_rate(self.s))

    def observe(self,state):
        self.last=clock()
        if self.cfg.get('trial') and state['frame'] not in self.samples:
            self.samples[state['frame']]=dict(picture(state),t=self.last,hz=fps(self.s))
        if self.entries and self.entries[-1].get('up') is not None:
            e=self.entries[-1]
            if 'result' not in e and state['frame']>e['up']:
                e['result']=state['frame']

    def prepare(self,before,key,checked=None):
        if not self.cfg.get('trial'):return
        k=swift.scene(before)
        kind=('direction' if key in swift.DIR and 'direction' in self.cfg['testing'] else
              k if key in ('A',*swift.DIR) and k!='stick' or key=='stick' else '')
        now=clock()
        previous=self.entries[-1] if self.entries else {}
        e=dict(op='input',kind=kind,key=key,before=picture(before),t=now,
               since=previous.get('t',self.since),previous=previous.get('down'),
               hz=30*self.cfg['speed'],verified=fps(self.s)==30*self.cfg['speed'],
               down=self.s.frame(),up=None)
        if key=='stick':e['kind']='stick'
        if key=='A' and k=='moves':e['kind']='commit'
        e['reconfirmed']=bool(checked and swift.scene(checked)==k and swift.row(checked)==swift.row(before)
                              and 0<=before['frame']-checked['frame']<=1)
        if e['reconfirmed']:
            self.samples[before['frame']]=dict(picture(before),t=now,hz=fps(self.s))
        self.entries.append(e)
        self.begin=e

    def pushed(self,f):
        now=clock()
        if self.first is None:self.first=now
        if self.begin:
            self.begin.update(t=now,down=f)
            self.begin['writes']=self.begin.get('writes',0)+1

    def released(self,f):
        if self.begin:self.begin.update(up=f)
        self.begin=None

    def finish(self,pages,state):
        if not self.cfg.get('trial'):return
        path=ROOT/(self.cfg['trial']+'.events')
        end=clock()
        for e in self.entries:
            e['finished']=e['up'] is not None
            e['delivered']=any(a<=e['down']<=b+12 and sorted(lines)==e['before']['text'] for a,b,lines in pages)
            append(path,e)
        append(path,dict(op='end',t=end,samples=list(self.samples.values())))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=(*STAGES,'report','progress','status'))
    parser.add_argument('--speed',type=int,choices=(1,4))
    parser.add_argument('--target')
    args=parser.parse_args()
    if args.action in STAGES:
        if not args.speed:parser.error('specify --speed 1 or 4')
        cfg=start(args.action,args.speed)
        if args.action=='menu':
            try:menu(cfg)
            finally:save(report(cfg))
    elif args.action=='report':
        cfg=report(policy())
        save(cfg)
    if args.action=='progress':print(json.dumps(report(policy(),False),indent=2))
    else:print(json.dumps(policy(),indent=2))
