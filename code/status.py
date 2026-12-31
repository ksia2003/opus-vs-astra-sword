"""status.py [run folder] : how the day run is right now, in a few lines, asked anew where it can be: Twitch from its public page,
YouTube from its own side, the PC for its memory. The first line begins with 'all well' or with what is wrong; that is also the exit code."""
import json,math,re,time,sys,subprocess
from pathlib import Path
from daily import load
import nuzlocke
def issues(c,p,now):
    bad=[]
    if now-c.get('at',0)>15:bad.append('watch stale')
    if c.get('meter_stale'):bad.append('meter stale')
    if c.get('disk_warning'):bad.append('disk low')
    if not c.get('ready'):bad.append(c.get('reason','no game'))
    if c.get('down') and now-c['down']>90:bad.append('cover over 90s')
    if c.get('free',99)<2 or c.get('ram',99)<3:bad.append('low memory')
    if now-p.get('at',0)>80:bad.append('stream check stale')
    if not p.get('primary'):bad.append('main output off')
    if not p.get('output'):bad.append('multi-output off')
    if p.get('twitch')!='live' or p.get('error'):bad.append('Twitch '+p.get('twitch','unknown'))
    elif p.get('old') and p.get('old')==p.get('stream'):bad.append('Twitch session unchanged')
    return bad
BADGE=re.compile(r"(?:very own|You got the|you’ve (?:won|got|earned) the|Good job on the|Let me give you a|Take the|here’s a|take this|Here’s your|victory—the) (Grass|Water|Fire|Fighting|Ghost|Fairy|Rock|Ice|Dark|Dragon) Badge")
# The words of all ten Leaders are from the game's own text (main_event_0790 to 1430.dat).
# Not every Leader names the Badge (Nessa says "this Gym Badge"), but the game announces every win in the same words,
# and staff congratulate on it. Other mentions of a Badge or a Leader do not count.
LEADERS=dict(Milo='Grass',Nessa='Water',Kabu='Fire',Bea='Fighting',Allister='Ghost',Opal='Fairy',Gordie='Rock',Melony='Ice',Piers='Dark',Raihan='Dragon')
DEFEAT=re.compile(r"(?:You defeated|[Cc]ongratulations (?:on defeating|for your victory over)) Gym Leader ("+'|'.join(LEADERS)+r")\b")
def badges_in(text):return BADGE.findall(text)+[LEADERS[n] for n in DEFEAT.findall(text)]
def rows(folder,size=6_000_000,name='calls.jsonl'):
    """The last turns. A long run's record is too large to read whole each time."""
    try:
        with (folder/name).open('rb') as f:
            f.seek(0,2)
            start=max(0,f.tell()-size)
            f.seek(start)
            lines=f.read().split(b'\n')
    except OSError:return []
    out=[]
    for line in lines[1 if start else 0:]:
        try:out.append(json.loads(line))
        except ValueError:pass
    return out
def spent(folder,now,window=3600):
    """Dollars of the last hour at list price: player, engineer."""
    player=sum(r['use'].get('usd',0) for r in rows(folder) if r.get('use') and now-r['t']<window)
    engineer=0
    for path in (folder/'engineering').glob('*/usage.jsonl'):
        if now-path.stat().st_mtime<window:engineer+=sum(r.get('usd',0) for r in map(json.loads,path.read_text().splitlines()) if now-r['at']<window)
    return player,engineer
def badges(folder):
    """Kept in badges.json as they are given, since only the end of a long record is read."""
    path=folder/'badges.json'
    known=load(path) or {}
    new={b:r['n'] for r in rows(folder) for p in r.get('pages') or [] for b in badges_in(' '.join(p[2]).replace('\n',' ')) if b not in known}
    if new:
        known.update(new)
        path.write_text(json.dumps(known))
    return list(known)
# Normal play costs 5 to 7 dollars an hour. A player at a wall ran at over 100 (night1).
COSTLY=20
STALL_TURNS,STALL_SECONDS,NEAR=40,900,600
ARENA=[20000,0,20000]
def stalled(turns,now):
    """Turns go on, and for long none reached new ground, showed new words or a new menu, or fought."""
    ground,words,since,count,last=[],set(),None,0,0
    for r in turns:
        if r.get('kind')!='result':continue
        s,last=r.get('state') or {},r['t']
        p=s.get('pos')
        new=False
        if p and None not in p and any(p) and p!=ARENA and all(math.dist(p,q)>NEAR for q in ground):
            ground.append(p)
            new=True
        seen={re.sub(r'\d+','#',t) for t in [t for t,*_ in s.get('text') or []]+[t for _,_,page in r.get('pages') or [] for t in page]}
        if s.get('cursor'):seen.add('cursor '+s['cursor'][0])
        if not seen<=words:
            words|=seen
            new=True
        # However long a battle is, it goes on while its pages or health bars move.
        if (s.get('moves') or s.get('hp_bar_percent') or p==ARENA) and (r.get('pages') or r.get('hp_changes')):new=True
        if new or since is None:since,count=last,0
        else:count+=1
    if since is None or now-last>600:return False
    return count>=STALL_TURNS or last-since>=STALL_SECONDS and count>=5
SAME_TURNS,SAME_SECONDS=5,100
def same_screen(turns,now):
    """Turn after turn ends on the very same screen: the player is held up, usually by one of our tools (12-29: five minutes at a
    battle menu nobody could press). In the runs up to then it happened twice in ordinary play, for 102 and 128 seconds."""
    key,since,count,last=None,0,0,0
    for r in turns:
        if r.get('kind')!='result':continue
        s,last=r.get('state') or {},r['t']
        new=(sorted(t for t,*_ in s.get('text') or []),[round(v/50) for v in s.get('pos') or [] if v is not None],s.get('moves'))
        # A long battle comes back to the same menu each turn, but other words were shown or a health bar moved. A screen merely
        # looked at again leaves its own words as a page.
        shown={t for t,*_ in s.get('text') or []}
        other=any(set(page)-shown for *_,page in r.get('pages') or [])
        bars={json.dumps(h,sort_keys=True) for _,h in r.get('hp_changes') or []}
        if new!=key or other or len(bars)>1:key,since,count=new,last,1
        else:count+=1
    return count>=SAME_TURNS and last-since>=SAME_SECONDS and now-last<=600
def alarms(folder,now):
    """What a maintainer has to look at in one lane. Fixed words: whoever watches is woken by any change."""
    from finish import state
    s=state(folder)
    if s.get('final') or s.get('end'):return []
    turns=rows(folder)
    out=[]
    if stalled(turns,now):out.append('no progress')
    elif same_screen(turns,now):out.append('same screen')
    if sum(r['use'].get('usd',0) for r in turns if r.get('use') and now-r['t']<3600)>COSTLY:out.append('player cost high')
    # The job number changes only with a new hand-over, which has to be told again.
    jobs=[r['job'] for r in rows(folder,name='engineering/handover.jsonl') if r.get('status')=='handover']
    if jobs:out.append('engineer blocker, job '+jobs[-1])
    # From the incidents: player.json says "playing" again during every retry.
    limit=max((i['at'] for i in rows(folder,name='incidents.jsonl') if i.get('part')=='player' and i.get('what')=='stopped: limit'),default=0)
    if limit and not any(r.get('kind')=='result' and r['t']>limit for r in turns):out.append('usage limit reached')
    return out
def received(folder,now):
    """What arrives at the two sites, asked there. None where nothing should."""
    import live,onair
    air=load(onair.STATE)
    if not air.get('wanted'):return None
    out={}
    try:out['twitch']='live' if live.receiver() else 'off'
    except Exception as e:out['twitch']='not asked: '+type(e).__name__
    try:
        key=onair.yt.token()
        b,r=onair.item(key,air['id']),onair.receiving(key,air['stream'])
        life=b['status']['lifeCycleStatus'] if b else 'gone'
        out['youtube']='live' if life=='live' and r['streamStatus']=='active' else f"{life}, receives {r['streamStatus']}"
        out['health']=r.get('healthStatus',{}).get('status')
    except (Exception,SystemExit) as e:out['youtube']='not asked: '+type(e).__name__
    return out
def ago(t,now):return 'never' if not t else f'{now-t:.0f}s ago' if now-t<180 else f'{(now-t)/60:.0f}m ago'
def report(folder,now,active,air):
    """(what is wrong, the lines)"""
    c,screen,wait=load(folder/'control.json'),load(folder/'screen.json'),load(folder/'player.json')
    turns=rows(folder)
    last=next((r for r in reversed(turns) if r['kind']=='result'),{})
    bad=[f'{part}: {v["reason"]}' for part,v in load(folder/'help.json').items()]
    bad+=issues(c,load(folder/'live.json'),now) if air is not None else [b for b in issues(c,dict(at=now,primary=True,output=True,twitch='live'),now)]
    if air is not None:
        for site in ('youtube','twitch'):
            if air[site]!='live' and not any(b.startswith(site.title()+' ') for b in bad):bad.append(f'{site} {air[site]}')
        if air.get('health') in ('bad','noData'):bad.append('YouTube calls the picture '+air['health'])
    bad+=[n+' stopped' for n,yes in active.items() if not yes and (n!='live' or air is not None)]
    if now-screen.get('at',0)>12:bad.append('screen stale')
    if now-last.get('t',0)>600:bad.append('no turn for ten minutes')
    if wait.get('state')=='waiting':bad.append(f"player waits ({wait.get('why')}), next try in {max(0,wait.get('until',0)-now):.0f}s")
    recent=[i for i in map(json.loads,(folder/'incidents.jsonl').read_text().splitlines()) if now-i['at']<6*3600] if (folder/'incidents.jsonl').exists() else []
    faults=[i for i in recent if i['part']=='game' and not i['what'].startswith(('play','saved','needs'))]
    if len([i for i in faults if now-i['at']<3*3600])>=4:bad.append('the game breaks again and again')
    session=load(folder/'session.json')
    player,engineer=spent(folder,now)
    book=load(folder/'ledger.json')
    if nuzlocke.on(folder):
        wrong=book.get('more',{}).get('fault')
        if wrong and last.get('n',0)-wrong[0]<100:bad.append(f'rules (turn {wrong[0]}): {wrong[1]}')
        if last.get('n') and not book.get('more',{}).get('saved'):bad.append('the rules are not kept next to the game')
        if book.get('team')=='over':bad.append('nuzlocke: nobody is left')
    lines=[' '.join(['broadcast:']+(['off'] if air is None else [f"YouTube {air['youtube']} ({air.get('health')}), Twitch {air['twitch']}"])+[f"| cover {'on' if screen.get('rest') else 'off'}"]),
           f"player: turn {last.get('n',0)}, {ago(last.get('t'),now)} | {book.get('place') or 'place unknown'} | badges (as said in the game) {', '.join(badges(folder)) or 'none'} | {session.get('clock',0)/3600:.1f} h played",
           f"last hour: player ${player:.2f}, engineer ${engineer:.2f} | whole run, player ${session.get('usd',0):.2f}",
           f"PC: {c.get('free',0):.1f} GB of memory left (saves and restarts at 5), Sword {c.get('private',0):.1f} GB growing {c.get('growth',0):.1f} GB/h, GPU {c.get('gpu',0):.1f} GiB, D: {c.get('disk',0):.0f} GB | {c.get('reason')}, {ago(c.get('at'),now)}",
           f"nuzlocke {'on' if nuzlocke.on(folder) else 'off'}: fallen {len(book.get('fallen',[]))}, places used {len(book.get('places',{}))}",
           'last six hours: '+('; '.join(f"{time.strftime('%H:%M',time.localtime(i['at']))} {i['part']} {i['what']}"+(f" ({i['seconds']}s)" if 'seconds' in i else '') for i in recent[-6:]) or 'nothing')]
    return bad,lines
def main(folder):
    folder=Path(folder).resolve()
    now=time.time()
    active={n:not subprocess.run(['systemctl','--user','is-active','--quiet','gen8-'+n]).returncode for n in ('player','engineer','screen','watch','live')}
    if not (folder/'day.allow').exists():
        on=[n for n,yes in active.items() if yes]
        print('off'+(', but still running: '+', '.join(on) if on else ''))
        return bool(on)
    bad,lines=report(folder,now,active,received(folder,now))
    print('; '.join(bad) or 'all well')
    print('\n'.join(lines))
    return bool(bad)
if __name__=='__main__':sys.exit(main(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('runs')/'day'))
