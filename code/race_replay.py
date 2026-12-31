"""Read only. Older runs lack the JPEG frame and save write timestamp."""
import json
from pathlib import Path
import race

POINTS={'Champion Leon’s exhibition':'개막전 소개','Mum! Is he here':'호브 집','a present!':'선물 요청',
        'Which will you choose?':'파트너 선택창','You chose Scorbunny!':'염버니 선택',
        'You are challenged by Pokémon Trainer Hop!':'호브전 시작','You defeated Pokémon Trainer Hop!':'호브전 승리'}

def rows(f):
    if f.exists():
        for line in f.read_text().splitlines():yield json.loads(line)

def playtime(root,k):
    changes=list(rows(root/'intervals.jsonl'))
    repair=next(rows(root/'clock-repair.json'),{})
    intervals=[(a['at'],b['at']) for a,b in zip(changes,changes[1:]) if k in a['playing']]
    if repair.get('lane')==k:intervals.append((repair['first'],repair['last']))
    return lambda t:sum(max(0,min(t,b)-a) for a,b in intervals)

def replay(root,k):
    raw=playtime(root,k)
    folder=root/k
    stream=[]
    for path,key,when in [('calls','turn','t'),('incidents','incident','at'),('checkpoints','check','at'),('restarts','boot','at')]:
        stream.extend((r[when],key,r) for r in rows(folder/(path+'.jsonl')))
    s=dict(frames=0,saved=0,real=0,saved_real=0,base=0,end='',lost=0,badges=[])
    d=dict(lanes={k:s},minutes=race.DEFAULT,news=[])
    assert not json.loads((folder/'ledger.json').read_text())['fallen']
    stamp=gen=0
    points=[]
    counted=empty=typed=0
    for t,kind,r in sorted(stream,key=lambda v:v[0]):
        race.advance(d,{k:raw(t)})
        if kind=='boot':
            gen+=1
            race.update(d,k,gen,dict(before=stamp,after=stamp,photo=0),{},[],{})
            continue
        if kind=='check' and r.get('result')=='saved' or kind=='incident' and r['what'].startswith('saved and closed'):
            stamp+=1
            s.update(saved=s['frames'],saved_real=s['real'],stamp=stamp)
        if kind!='turn' or r['kind']!='result':continue
        result=r['result']
        end=r['state']['frame']
        pages=r['pages']
        text=' '.join(' '.join(lines) for _,_,lines in pages)
        report=dict(before=stamp,after=stamp,photo=end)
        if 'Now saving...' in text or 'You saved your progress!' in text:
            stamp+=1
            report['after']=stamp
        if not result['inputs'] and result['commands'] and result['commands'][0][0]=='type_name':
            # No input timestamp in older versions. Subtract the mandatory 16-frame wait from the first post-typing read.
            first=result['commands'][0][2]['frame']-16
            result=dict(result,inputs=[['type_name',0,first,first]])
            typed+=1
        race.update(d,k,gen,report,result,pages,{})
        counted+=1
        if not result['inputs']:
            empty+=1
        for word,label in POINTS.items():
            if word in text and (not points or points[-1][0]!=label):
                points.append((label,r['n'],s['frames']/30,s['real'],s['lost']*60*d['minutes'],race.total(s,d['minutes'])/30))
    return points,(counted,empty,typed)

def report():
    for name in ('duo1','duoair1'):
        for k in 'ab':
            data,stats=replay(Path(__file__).parent/'runs'/name,k)
            print(name,race.MODELS[k],stats)
            for label,turn,*parts in data:print(label,turn,*[race.duration(round(t*30))[3:] for t in parts])

if __name__=='__main__':report()
