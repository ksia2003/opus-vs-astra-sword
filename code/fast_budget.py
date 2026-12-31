"""Offline only. No imports from the live harness. Times are estimates between progress samples."""
import json
from pathlib import Path
from collections import defaultdict, Counter
from bisect import bisect_left
from statistics import median

ROOT = Path(__file__).parent / 'runs'
RUNS = ('hour8','duo1/a','duo1/b','duoair1/a','duoair1/b')


def rows(path):
    with path.open() as stream:
        yield from map(json.loads, stream)


def clocks(d):
    files = [d/'progress.jsonl'] if d.name=='hour8' else d.parent.glob('*/lane-'+d.name+'/progress.jsonl')
    groups = {}
    for path in sorted(files):
        samples = [(x[2], x[1], x[3]) for x in rows(path) if x[0]=='sample']
        if samples and len(samples)>len(groups.get(samples[0][1], [])):
            groups[samples[0][1]] = samples
    return list(groups.values())


def timestamp(samples, frame):
    i = bisect_left(samples, (frame,))
    if not 0 < i < len(samples):
        return
    a,t,_ = samples[i-1]
    b,u,_ = samples[i]
    if u-t <= 1 and b>a:
        return t+(u-t)*(frame-a)/(b-a)


def labels(state):
    return {r[0] for r in state.get('text',[])}


def move_menu(v, lines):
    moves = v.get('moves', {})
    return moves and set(moves)<=lines and set(moves.values())<=lines


def category(k, key, before, after, pages, v, i, n):
    old, new = labels(before), labels(after)
    cur = (before.get('cursor') or [''])[0]
    if key=='X' and ('Quit' in new or any('Quit' in p for _,p in pages)):
        return 'open'
    if k=='use_item':
        return 'bag'
    if k in ('move','moves'):
        if key!='A':
            return 'navigate'
        if (i==0 and 'Fight' in old and not before.get('moves')) or any(move_menu(v,p) for _,p in pages):
            return 'fight'
        if i==n-1 and v.get('outcome')=='choice' and 'Hop' in new and 'Grunt' in new:
            return 'target'
        return 'commit/animation'
    if k=='battle_wait':
        return 'battle-page'
    if k=='cutscene':
        return 'story'
    if k not in ('pick','press','notice'):
        return 'other'
    if {'Switch Pokémon','Swap Pokémon','Can Battle','Keep current Pokémon'} & old or cur=='Pokémon':
        return 'switch'
    if cur=='Bag' or '×' in old or 'Use this item' in old:
        return 'bag'
    if cur=='Fight' and key=='A' and after.get('moves'):
        return 'fight'
    if before.get('next_page') or cur=='L_cursor_00':
        return 'battle-page' if before.get('hp_bar_percent') else 'dialog'
    if cur or k=='pick':
        return 'navigate' if key in ('LEFT','RIGHT','UP','DOWN') else 'confirm' if key=='A' else 'back/other'
    return 'field' if any(before.get('pos',[])) and not old else 'other'


def main():
    stats = defaultdict(list)
    commands = defaultdict(list)
    detail = defaultdict(list)
    turns = Counter()
    hours = 0
    checks = Counter()
    for run in RUNS:
        d = ROOT/run
        pools = clocks(d)
        panes = list(rows(d/'panes.jsonl')) if run=='hour8' else []
        offsets=d/'offset.log'
        offset=median(float(r.split()[3]) for r in offsets.read_text().splitlines()) if offsets.exists() else None
        play = {}
        for x in rows(d/'calls.jsonl'):
            if x['kind']=='play':
                play[x['n']]=x
            if x['kind']!='result' or x['n'] not in play:
                continue
            p = play[x['n']]
            start, end = p['t'], x['t']
            hours += x['elapsed']/3600
            turns['answer'] += x['elapsed']-(end-start)
            turns['tool'] += end-start
            r=x['result']
            checks.update(str(c.get('accepted')) for c in x.get('input_checks',[]))
            samples=next((a for a in pools if a[0][1]<=start and end<=a[-1][1]+.6),[])
            def time(f):
                return timestamp(samples,f)
            events=r['inputs']
            keys=[b for b in r['buttons'] if b[0]!='type_name']
            if len(keys)!=len(events):
                checks['unmatched']+=1
                continue
            if offset and events and time(events[0][2]) and time(x['state']['frame']):
                if r['commands'] and r['commands'][0][0] in ('stick','press'):
                    detail['direct opening'].append(time(events[0][2])+offset-start)
                detail['closing'].append(end-offset-time(x['state']['frame']))
            before=p['state']
            last=None
            j=0
            for index,(k,args,result) in enumerate(r['commands']):
                if k=='party' and index==0 and events:
                    last_button=next((e[3] for i,e in enumerate(events) if i and keys[i][1]==keys[i-1][1]=='B'),None)
                    if last_button and time(last_button) and time(events[0][2]):
                        detail['party frames'].append(last_button-events[0][2])
                        detail['party seconds'].append(time(last_button)-time(events[0][2]))
                v=result.get('returned',result)
                if not isinstance(v,dict):
                    break
                s=v.get('state',v)
                if not isinstance(s,dict) or 'frame' not in s:
                    break
                finish=s['frame']
                first=j
                while j<len(events) and events[j][2]<finish:
                    j+=1
                f0=events[first][2] if j>first else None
                tf=time(finish)
                final=time(x['state']['frame'])
                if index==0 and f0 is not None and time(f0) and final and 0<=end-start-(final-time(f0))<4:
                    stats['answer-first'].append((0,end-start-(final-time(f0)),None,0))
                t0=time(last) if last is not None else None
                if last is None and tf and final and 0<=end-start-(final-tf):
                    t0=final-(end-start)
                if t0 and tf and 0<=tf-t0<=end-start+.4:
                    commands[k].append((None if last is None else finish-last,tf-t0))
                if k=='press' and j-first==1 and before.get('cursor') and s.get('cursor') and args[0] in ('DOWN','UP','RIGHT','LEFT') and before['cursor']!=s['cursor']:
                    detail['cursor change'].append(finish-f0)
                if k=='type_name' and before.get('keyboard'):
                    detail['typing keyboard'].append(finish-before['frame'])
                if k=='type_name' and last is not None:
                    stats['typing'].append((finish-last,0,None,0))
                if index==0 and k in ('press','stick') and f0 and time(f0) and final:
                    detail['edges'].append(end-start-(final-time(f0)))
                if k=='stick' and f0:
                    detail['diagonal' if args[0] and args[1] else 'straight'].append(finish-events[first][3])
                if k=='wait' and last is not None and time(last) and tf and finish-last>args[0]:
                    mid=time(last+args[0])
                    if mid:
                        detail['wait surplus'].append(tf-mid)
                if k=='wait' and last is not None:
                    detail['wait delta'].append(finish-last-args[0])
                if last is not None and k in ('go','stick','approach','walk') and f0 and events[first][0]=='stick':
                    detail['start'].append(f0-last)
                if k=='move' and first<j:
                    akeys=[h for h in range(first,j) if keys[h][1]=='A']
                    commit=next((h for h in akeys if before.get('moves') or any(events[first][2]<a<=events[h][2] and move_menu(v,set(lines)) for a,b,lines in x.get('pages',[]))),None)
                for h in range(first,j):
                    typ,hold,f,up=events[h]
                    stop=events[h+1][2] if h+1<j else finish
                    if not (0<f<=up<=stop and time(f) and time(stop) and 0<=time(stop)-time(f)<=end-start+.4):
                        continue
                    if typ=='stick':
                        if h==first:
                            lo=bisect_left(samples,(f,))
                            if lo and lo<len(samples) and samples[lo][0]<=up and any(samples[lo-1][2]) and any(samples[lo][2]) and samples[lo-1][2]!=samples[lo][2]:
                                detail['motion sample'].append(samples[lo][0]-f)
                        if h!=j-1:continue
                        key='stick' if k=='stick' else 'drive'
                        if v.get('outcome')=='screen changed':key='scene'
                        if before.get('place') and s.get('place') and before['place']!=s['place'] and abs(before['pos'][2]-s['pos'][2])>5000:
                            key='door'
                            detail['door full'].append(stop-events[first][2])
                            lo=bisect_left(samples,(events[first][2],))
                            seen=next((frame for frame,_,pos in samples[lo:] if frame<=stop and any(pos) and abs(pos[2]-s['pos'][2])<500),None)
                            if seen:
                                detail['door seen'].append(seen-events[first][2])
                        if key=='stick' and time(up):
                            detail['stick fixed'].append(min(time(stop)-time(up), .18+(time(min(stop,up+12)) or time(up))-time(up)))
                        if time(up):
                            stats[key].append((stop-up,time(stop)-time(up),None,0))
                        continue
                    pages=[(a,set(lines)) for a,b,lines in x.get('pages',[]) if f<a<=stop]
                    group=category(k,keys[h][1],before,s,pages,v,h-first,j-first)
                    if k=='move' and commit is not None and h>commit:
                        group='battle-page'
                    def matches(lines):
                        if group=='fight':return move_menu(v,lines)
                        if group=='target':return {'Hop','Grunt'}<=lines
                        if group=='open':return {'Quit','BAG','SAVE'}<=lines
                        return h==j-1 and lines==labels(s) and lines!=labels(before)
                    seen=next((a for a,lines in pages if matches(lines)),None)
                    if panes:
                        for frame,parts in panes[bisect_left(panes,[f+1]):]:
                            if frame>stop: break
                            cursor=any(r[0]=='P_cursor_00' and r[4]>4 for r in parts)
                            if group=='fight' and cursor and any(r[1]=='N_keyselect_00' for r in parts):
                                detail['fight pointer'].append(frame-f)
                                break
                            if group=='target' and cursor and any(r[0]=='T_player_00' for r in parts):
                                detail['target pointer'].append(frame-f)
                                break
                            if group=='dialog' and seen and frame>=seen and any(r[0]=='L_cursor_00' for r in parts):
                                detail['dialog pointer'].append(frame-f)
                                break
                    if seen and time(seen):
                        detail[group+' gap'].append(time(stop)-time(seen))
                    if group=='fight' and seen and h+1<j:
                        detail['fight next'].append(stop-f)
                    dt=time(stop)-time(f)
                    fixed=time(min(stop,up+12))
                    stats[group].append((stop-f,dt,seen-f if seen else None,
                                         min(dt,.18+fixed-time(up)) if fixed and time(up) else 0))
                    checks['hold '+str(up-f)]+=1
                last,before=finish,s
            if last and time(last) and final and 0<=final-time(last)<4:
                stats['tail'].append((0,final-time(last),None,0))
    for k,a in detail.items():
        seconds = k.endswith(' gap') or k in ('edges','direct opening','closing','party seconds','stick fixed','wait surplus')
        print(k,len(a),round(min(a),3),round(median(a),3),'s/h' if seconds else 'frames',round(sum(a)/hours,2) if seconds else '')
    print(hours,turns,checks)
    print('group n frames sec sec/h matched visible matched-end fixed/h')
    for k,a in sorted(stats.items(),key=lambda z:-sum(i[3] for i in z[1])):
        f,t,m,w=zip(*a)
        pairs=[(g,h) for g,h in zip(m,f) if g]
        print(k,len(a),median(f),round(median(t),3),round(sum(t)/hours,1),len(pairs),
              *([median(c) for c in zip(*pairs)] if pairs else ['-','-']),round(sum(w)/hours,1))
    print('command n frames-n frames sec sec/h')
    for k,a in sorted(commands.items(),key=lambda z:-sum(i[1] for i in z[1])):
        fs=[f for f,t in a if f is not None]
        ts=[t for f,t in a]
        print(k,len(a),len(fs),median(fs) if fs else '-',round(median(ts),3),round(sum(ts)/hours,1))


if __name__=='__main__':
    main()
