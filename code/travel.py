"""Map candidates, actual field coordinates, local collision memory and visual targets."""
from pathlib import Path
import json,math,re,safety
ROOT=Path(__file__).parent
POINTS=json.loads((ROOT/'locations.json').read_text())
WALLS=ROOT/'walls.json'

import toolkit
# Isolated turns only have the text modules. Geometry stays with drive.
if (ROOT/'terrain.zip').is_file():
    import areas
else:
    areas=None

def field(s):
    return toolkit.field(s)

def close(p,q,r):
    return abs(p[1]-q[1])<140 and math.dist(p[::2],q[::2])<r

def nearby(p):
    x,h,z=p
    return sorted([[i,t,u,y,v] for i,(t,u,y,v,a) in enumerate(POINTS) if (t,u,y,v) not in [tuple(r[:4]) for r in POINTS[:i]]
                   if abs(y-h)<450 and math.hypot(x-u,z-v)<1550],
                  key=lambda a:math.dist(a[2:],p))[:16]

# Only recognizes area names in text the game has already shown. Never a source of names.
AREA=re.compile(r"Route (?:[1-9]|10|9 Tunnel)|Postwick|Slumbering Weald|Wedgehurst( Station)?|Wild Area( Station)?|Motostoke( Outskirts| Riverbank| Stadium| Station)?|Turffield( Stadium)?|Hulbury( Stadium| Station)?|"
    r"Galar Mine( No\. ?2)?|Hammerlocke( Hills| Station| Stadium)?|Stow-on-Side( Stadium)?|Glimwood Tangle|Ballonlea( Stadium)?|Circhester( Bay| Stadium)?|Steamdrift Way|(Outer )?Spikemuth|"
    r"White Hill Station|Wyndon( Stadium| Station)?|Meetup Spot|Tower Summit|Locker Room|Pokémon League HQ|Rose Tower|Battle Tower|Energy Plant|Rolling Fields|Dappled Grove|Watchtower Ruins|(East|West) Lake Axewell|"
    r"Axew[’']s Eye|(South|North) Lake Miloch|Giant[’']s (Seat|Mirror|Cap)|Bridge Field|Stony Wilderness|Dusty Bowl|Lake of Outrage")
WAYS=('right','up-right','up','up-left','left','down-left','down','down-right')

def memory():
    """The walls record [frame,pos,blocked] and what has been read about the place."""
    try: row=json.loads(WALLS.read_text())
    except (ValueError,OSError): row=[]
    if not isinstance(row,list) or len(row)<3: row=[0,[0,0,0],[]]
    return row[:3],row[3] if len(row)>3 else None

def remember(row,m):
    # Optional memory. Without a writable file the place just stays unknown.
    try: WALLS.write_text(json.dumps([*row,m] if m else row))
    except OSError: pass

def shown(m,until):
    """Last area name displayed since the last jump, else the name known at that point."""
    import host
    pages=[]
    for start,end,lines in host.events(max(-1,m['since']-1500))[0]:
        start=min(start,end)
        if pages and start<pages[-1][0]: pages=[]
        pages.append((start,lines))
    name=m['name']
    for start,lines in pages:
        if m['jump']<=start<=until and (len(lines)==1 or 'Current location' in lines):
            found=[t for t in (' '.join(l.split()) for l in lines) if (areas.banner(t) if areas else AREA.fullmatch(t))]
            if len(found)==1:
                name=found[0]
                if name.endswith(' Stadium'):m['room']=name
    # Only dialogue identifying this visit, never an objective or a future destination.
    for start,lines in pages:
        if not m['jump']-1500<=start<=until:continue
        text=' '.join(' '.join(lines).split())
        if m.get('inside') and 'Motostoke Stadium...' in text and abs(start-m['jump'])<=1500:
            m['room']='Motostoke Stadium'
        if start>=m['jump'] and 'This is the Wild Area Station' in text:
            m['room']='Wild Area Station'
        if start>=m['jump'] and ('welcome to the Pokémon Center' in text or 'first time in a Pokémon Center?' in text):
            m['room']='Pokémon Center'
            m['greeting']=start
        if m.get('entry') is not None and abs(start-m['jump'])<=600 and 'to find the Pokémon Research Lab!' in text:
            m['room']='Pokémon Research Lab'
    if m.get('room'):
        if m.get('entry') is not None:m.setdefault('doors',{})[str(m['entry'])]=m['room']
        return m['room']
    return name

# Outdoor threshold, indoor arrival, and room name observed in retest4.
# Check both sides because unrelated rooms share local coordinates.
VISITS=(
    ([29884,500,17434],[1011,2,1323],'Pokémon Center'),
    ([31297,2100,7020],[2413,2,3219],'Motostoke Stadium'),
    ([26650,2100,7157],[1211,2,2950],'Budew Drop Inn'),
)
# Every Pokémon Center is one room: all 14 floors in terrain.zip span x 222..1864, z 346..1563 at height 2.
def in_center(p):return abs(p[1]-2)<=1 and 162<=p[0]<=1924 and 286<=p[2]<=1623

def track(s):
    """Follow the position on every read, so a name never outlives a map change."""
    row,m=memory()
    f=s['frame']
    if not m or f<m['seen']:
        # The frame counter restarts with the game. No banner names the area of a loaded save,
        # so keep the last visit until the first field position shows whether this is the same spot.
        old=m and (m if m['last'] else m.get('resume'))
        m=dict(seen=f,since=f,jump=f,last=None,name=None,home=None)
        if old:m['resume']=old
    if field(s):
        p=s['pos']
        old=m.pop('resume',None)
        # Unrelated maps share coordinates. Only the exact saved position is accepted.
        if old and p==old['last'][1]:m=dict(old,seen=f,since=f,jump=f,last=None)
        # The same initial spawn in all four duo recordings. Keep the floor
        # hint private: a coordinate does not supply a displayed place name.
        if not m['last'] and p==[607,2,695] and not m.get('name'):
            m['floor_hint']='a_t0101_i0101'
        # A loaded save can begin on the lobby mat with no visit or banner.
        # Protect that line privately until we leave. It is not a known exit.
        if not m['last'] and p==[2428,1,3263] and not m.get('inside'):
            m['mat']=p
        if m['last']:
            at,q=m['last']
            # In a town near the origin the way out of its Center is no further than a walk (Spikemuth, 12-29).
            left=False
            if in_center(q) and not in_center(p):
                shown(m,f)  # the greeting may have come after the last look
                left=m.get('room')=='Pokémon Center'
            if left or math.dist(p[::2],q[::2])>min(35*(f-at),6300)+250:
                m.pop('mat',None)
                # Exclude the greeting itself, but keep any banner before the first outdoor read.
                greeting=m.get('greeting',-1)
                old=shown(m,at)
                m.pop('greeting',None)
                previous=m.pop('floor_hint',None)
                walked_pair=m.pop('walked_pair',None)
                if m.get('walk') is not None and 0<=at-m['walk']<REST and f-at<=REST:
                    # A deferred floor match must never become an exit or a name.
                    source=previous or old
                    if source or walked_pair:
                        m['walked_pair']=[source,[]] if source else walked_pair
                        m['walked_pair'][1].append([q,p])
                # The stadium name is shown only in the lobby. Preserve
                # it as a floor hint through the recorded internal transitions.
                venue=old or m.get('venue')
                m.pop('venue',None)
                if venue and venue.endswith(' Stadium') and (
                        (abs(p[0]-4250)<=90 and 8100<=p[2]<=9150 and 200<=p[1]<=600) or close(p,[20000,-10,26500],300)):
                    m['venue']=venue
                home=m.get('home')
                returning=home and close(home[0],p,1100)
                doors=[r for r in nearby(q) if r[1]=='door' and close(q,r[2:],850)]
                # A door on the departure side alone is not evidence of
                # an indoor exit on a second outdoor map.
                room_size=0<p[0]<5500 and 0<p[2]<5500
                entry=doors[0][0] if doors and not returning and room_size else None
                # Doors are not listed on every map. Record the indoor arrival point.
                inside=not returning and not left and (entry is not None or
                    (max(abs(q[0]),abs(q[2]))>6500 and room_size and abs(p[1])<=90))
                if inside:m['home']=[q,old]
                else:m['home']=None
                room=m.get('doors',{}).get(str(entry))
                if inside:
                    room=next((label for front,back,label in VISITS
                            if close(front,q,520) and close(back,p,780)),room)
                    # Paired thresholds distinguish the two overlapping interiors.
                    if close(q,[24932,904,52638],250) and close(p,[1164,2,1150],60):
                        m['floor_hint']='a_t0101_i0201'
                    elif close(q,[18943,1725,53702],380) and close(p,[1153,2,1135],60):
                        m['floor_hint']='a_t0101_i0101'
                rested=m.get('walk') is not None and at-m['walk']>=REST
                m.update(scene=bool(inside and entry is None and rested),entry=entry,inside=p if inside else None,room=room,name=home[1] if returning else room,jump=max(at,greeting+1) if left else at,since=at)
        m['last']=[f,p]
    m['seen']=f
    remember(row,m)
    return row,m

def exits(p,rows,known=None):
    out=[]
    for i,kind,x,h,z in rows:
        if kind!='door':continue
        way=WAYS[round(math.atan2(p[2]-z,x-p[0])/(math.pi/4))%8]
        out.append(dict(id=i,kind=kind,direction=way,distance=round(math.hypot(x-p[0],z-p[2])),leads_to=(known or {}).get(str(i),'unknown')))
    return sorted(out,key=lambda e:e['distance'])

def walls(s):
    f,p,w=memory()[0]
    if f>s['frame'] or not close(p,s['pos'],900):return []
    return [q for q in w if close(q,s['pos'],1500)]

# A door is only used by walking. Recorded crossings show the next field position 40 to 102 frames
# after the last one, so a player still seen in place this long after walking did not enter a door.
REST=150

def walked(frame):
    """Note walking input, so that a later position change can be told apart from a scene."""
    row,m=memory()
    if m:
        m['walk']=frame
        remember(row,m)

def staged(m):
    """The indoor arrival point was set by a scene, not a door. Unclear arrivals stay exits."""
    if not m.get('inside') or m.get('entry') is not None or m.get('room'):return False
    if 'scene' in m:return m['scene']
    # Memory written before walking was noted: neither a known door nor a named place was left.
    home=m.get('home')
    return bool(home) and home[1] is None

def indoor_exit(m):
    # Coordinates at the indoor end of the door, never the outdoor map coordinates.
    # The station platform is a train spawn, not the street door. hour3 248.
    if m.get('floor_hint')=='a_t0101_i0201' and m.get('inside'):
        return [1164,2,1150], 'recorded crossing', 'down'
    if m.get('floor_hint')=='a_t0101_i0101' and m.get('inside'):
        return [1153,2,1135], 'recorded crossing', 'down'
    if m.get('room')=='Wild Area Station':
        return [1263,0,995], 'recorded crossing', 'down'
    # Confirmed by the position samples immediately before leaving, retest4 42 and 60.
    if m.get('room')=='Pokémon Center' and m.get('last') and close(m['last'][1],[1105,2,1404],1800):
        return [1105,2,1404], 'recorded crossing', 'down'
    if m.get('room')=='Motostoke Stadium' and m.get('inside'):
        return [2414,2,3201], 'recorded crossing', 'down'
    if m.get('room')=='Budew Drop Inn':
        return [1211,2,2950], 'entry point', None
    if m.get('inside') and not staged(m):
        return m['inside'], 'entry point', None

def attach(s):
    if field(s):
        row,m=track(s)
        m.update(name=shown(m,s['frame']),since=s['frame'])
        remember(row,m)
        door=indoor_exit(m)
        near=nearby(s['pos'])
        scene=not door and staged(m)
        # Still indoors: outdoor doors sharing these coordinates do not apply.
        if scene or m.get('floor_hint') or m.get('mat'):near=[r for r in near if r[1]!='door']
        if door:
            pt,source,way=door
            near=[[-1,'door',*pt]]+[r for r in near if r[1]!='door']
        s.update(candidates=near,blocked=walls(s),place=m['name'] or 'unknown',exits=exits(s['pos'],near,m.get('doors')))
        if scene and s['place']=='unknown':s['place']='Indoor (unidentified)'
        if door:
            e=next(v for v in s['exits'] if v['id']==-1)
            e.update(pos=pt,source=source)
            if way:e['through']=way
            elif m.get('home'):e['leads_to']=m['home'][1] or 'unknown'
            if s['place']=='unknown':s['place']='Indoor (unidentified)'
    return s

# Known indoor exits lie on the lower (+z) side of the arrival point. Turn 66 left the stadium
# from z 3324 and 3325 with the arrival point at z 3263, up to 172 units to its side.
DOOR_SIDE,DOOR_LINE=450,40

def at_exit(goal,door):
    """The requested point is the exit itself, not merely something behind it."""
    return abs(goal[0]-door[0])<=200 and door[2]-70<=goal[1]<=door[2]+300

def own_area(m):
    """A cave or other named area entered on foot, not a building: its own area name is shown.
    The arrival point says nothing about which side leads out there. Unclear places stay buildings."""
    if not m.get('inside') or m.get('room') or m.get('entry') is not None:return False
    name,home=m.get('name'),m.get('home')
    if not name or not home or not home[1] or name==home[1]:return False
    return not name.endswith((' Station',' Tower',' Plant'))

def guarded(s,target=None,goal=None):
    """Indoor exit this walk must not cross. None outdoors or when the exit is the target."""
    if not field(s) or target==-1:return None
    m=memory()[1] or {}
    if own_area(m):return None
    found=indoor_exit(m)
    if not found and m.get('mat'):found=(m['mat'],None,None)
    if not found or abs(s['pos'][1]-found[0][1])>=300:return None
    door=found[0]
    # Already on the mat and walking straight through it (duo1/b 48).
    # A detour from elsewhere still cannot accidentally cross the threshold.
    p=s['pos']
    if goal and door[2]<p[2]<=door[2]+40 and abs(p[0]-door[0])<=90 and goal[0]==p[0] and goal[1]>p[2]:return None
    return None if goal and at_exit(goal,door) else door

def leaves(p,q,door):
    return abs(q[0]-door[0])<DOOR_SIDE and q[1]>door[2]+DOOR_LINE and q[1]>p[2]+1

def limit(p,goal,door):
    """End a line that would cross the exit at the door line. Second value: it was cut."""
    x,z=goal
    if z<=door[2]+DOOR_LINE or z<=p[2]:return [x,z],False
    if p[2]>=door[2]:
        cut=[p[0],p[2]]
    else:
        t=(door[2]-p[2])/(z-p[2])
        cut=[p[0]+t*(x-p[0]),door[2]]
    return (cut,True) if abs(cut[0]-door[0])<DOOR_SIDE else ([x,z],False)

def whereabouts():
    """What the screen has said about this place: its name and, in a room, the place its door left. No name, nothing."""
    m=memory()[1] or {}
    home=m.get('home')
    label=m.get('name') or m.get('room')
    outer=m.get('venue') or (home[1] if home else None)
    private=m.get('floor_hint')
    pair=m.get('walked_pair')
    if pair or (private and label):
        # Same two observed endpoints whether running here or in the
        # isolated turn. The latter defers the match until device planning.
        hint=[dict(walk=pair,private=private,label=label),outer]
        if areas:hint=areas.resolve(hint)
    else:hint=[private or label,outer]
    return [hint] if any(hint) else []

def planned(game,s):
    """Zero-length drive: does the device have a floor plan here? Only planned routes report a distance.
    Without one it detours by touch and cannot be told about exits."""
    if (memory()[1] or {}).get('mat'):return False
    return 'distance' in game.drive([s['pos'][0],s['pos'][2]],None)

def aim(p,goal,blocked,door=None):
    x,h,z=p
    a=math.atan2(goal[1]-z,goal[0]-x)
    for offset in (0,.78,-.78,1.45,-1.45):
        dx,dz=math.cos(a+offset),math.sin(a+offset)
        if door:
            reach=260 if offset else min(400,math.dist((x,z),goal))
            if any(leaves(p,(x+dx*reach*k/4,z+dz*reach*k/4),door) for k in (1,2,3,4)):continue
        if not any(close([x+dx*d,h,z+dz*d],b,r) for b,r in blocked for d in (100,220,360)):
            return dx,dz,offset

def again(game):
    game.trust=True
    return game.read()

def crossing(before,after):
    # A fade, a prompt, and a small displacement up to the collision
    # boundary do not establish a crossing. Never push again on uncertainty.
    p,q=before['pos'],after['pos']
    if None not in q and any(q) and q!=[20000,0,20000]:
        if not close(q,p,650):return 'transition'
        unknown=(None,'unknown','Indoor (unidentified)')
        if before.get('place') not in unknown and after.get('place') not in unknown and before['place']!=after['place']:
            return 'transition'
    return 'inspect' if field(after) else 'screen changed'

def approach(game,i,talk=False):
    s=again(game)
    if i==-1 and field(s):
        door=next((e for e in attach(s)['exits'] if e['id']==i),None)
        if not door:return dict(state=s,outcome='not nearby')
        x,h,z=door['pos']
        result=go(game,x,z,False,i)
        if result['outcome']=='arrived':
            check=game.read()
            if door.get('through')=='down' and field(check) and close(check['pos'],door['pos'],90) and indoor_exit(memory()[1] or {}):
                check=game.action('stick',0,-1,18)
            check=attach(check)
            result.update(state=check,outcome=crossing(dict(s,pos=door['pos']),check))
        return result
    if not field(s) or i not in [r[0] for r in nearby(s['pos'])]:return dict(state=attach(s),outcome='not nearby')
    kind,x,h,z,yaw=POINTS[i]
    if kind=='door':
        r=math.radians(yaw)
        a=go(game,x+200*math.sin(r),z+200*math.cos(r),False,i)
        # The threshold itself can be outside the mesh (duo1/a 48).
        # After alignment a short straight push crosses it without replanning
        # around the door. An interrupted approach must never be resumed.
        if a['outcome'] not in ('arrived','blocked'):return a
        if field(a['state']) and close(a['state']['pos'],[x,h,z],310):
            p=a['state']['pos']
            dx,dz=x-p[0],z-p[2]
            d=math.hypot(dx,dz)
            if d<1:return dict(a,outcome='inspect')
            s=game.action('stick',dx/d,-dz/d,min(18,round(d/17)+3))
            a['trail'].append(s['pos'])
            s=attach(s)
            outcome=crossing(a['state'],s)
            # Reaching the placement is distinct from seeing the next scene.
            # The collision wall on the near side is not an arrival.
            if outcome=='inspect' and close(s['pos'],[x,h,z],90):
                def side(q):return (q[0]-x)*math.sin(r)+(q[2]-z)*math.cos(r)
                if side(p)>0 and side(s['pos'])<0:outcome='arrived'
            return dict(a,state=s,outcome=outcome)
        if a['outcome']=='arrived':return dict(a,outcome='inspect')
        return a
    return go(game,x,z,talk,i)

def walk(game,direction,distance=3000,center=False):
    compass={'east':0,'southeast':1,'south':2,'southwest':3,'west':4,'northwest':5,'north':6,'northeast':7}
    key=direction.lower().replace('-','').replace(' ','')
    if key not in compass or not 80<=distance<=13000:raise ValueError('compass direction and 80..13000 units')
    theta=compass[key]*math.pi/4
    s=again(game)
    if not field(s):return dict(state=s,outcome='not in field')
    p=s['pos']
    # The doorway trigger lies just past the walkable mesh. Only a
    # straight outward request from the recorded mat can use this step.
    door=indoor_exit(memory()[1] or {})
    if key=='south' and door and door[2]=='down' and close(p,door[0],90):
        out=game.action('stick',0,-1,min(18,round(distance/17)+3))
        out=attach(out)
        return dict(state=out,outcome=crossing(s,out),trail=[p,out['pos']])
    result=go(game,round(p[0]+distance*math.cos(theta)),round(p[2]+distance*math.sin(theta)))
    if center and result['outcome']=='arrived' and field(result['state']):
        cur=result['state']
        result['state']=game.action('press','L',expected={'token':safety.token(cur),'pos':cur['pos']})
    return result

def follow(game,hx,hy,x,y,talk):
    import capture
    if not hasattr(game,'drive'):
        return go(game,0,0,talk,tracker=capture.tracker((hx,hy),(x,y)))
    s=again(game)
    if not field(s):return dict(state=s,outcome='not in field')
    if guarded(s) and not planned(game,s):
        return go(game,0,0,talk,tracker=capture.tracker((hx,hy),(x,y)))
    result=glide(game,s,[0,0],[[hx,hy],[x,y]])
    if not talk or result['outcome']!='arrived':return result
    # Never interact using the original mark alone. Reacquire it after release.
    check=game.read()
    if not field(check):return dict(result,state=check,outcome='screen changed')
    if not game.confirm_target():return dict(result,state=check,outcome='target lost')
    after=game.action('press','A',expected={'token':safety.token(check),'pos':check['pos']})
    return dict(result,state=attach(after),outcome='no response' if field(after) else 'screen changed')

def glide(game,s,goal,visual=None):
    walked(s['frame'])
    motion=game.drive(goal,visual)
    reach=motion.pop('reach',65)
    if vars(game).get('quick') and 'stick' in game.quick.enabled:
        import swift
        check=swift.stopped(game)
    else:
        game.frames(5)
        check=game.read()
    walked(check['frame'])
    if not field(check) and motion['outcome'] in ('arrived','partway'):motion['outcome']='screen changed'
    # A bike or platform can keep moving after release. Only the
    # settled position can confirm a coordinate goal.
    if visual is None and motion['outcome'] in ('arrived','partway'):
        last=(motion.get('trail') or [s['pos']])[-1]
        p=check['pos']
        if (abs(p[1]-last[1])>max(32,1.2*math.dist(p[::2],last[::2])+12)
                or motion['outcome']=='arrived' and math.dist(p[::2],goal)>reach):
            motion['outcome']='position changed'
    if motion.get('left') is not None and field(check):motion['left']=round(math.dist(check['pos'][::2],goal))
    if motion['outcome']=='blocked' and field(check):
        p=check['pos']
        remember([check['frame'],p,(walls(check)+[p])[-24:]],memory()[1])
    return dict(motion,goal=visual or goal,state=attach(check))

def go(game,x,z,talk=False,target=None,tracker=None):
    s=again(game)
    want=[x,z]
    door=guarded(s,target,None if tracker or talk else want)
    inside=bool(door) or staged(memory()[1] or {}) or own_area(memory()[1] or {})
    stepwise=False
    if door and tracker is None and hasattr(game,'drive') and not planned(game,s):
        # No floor plan: use the short checked steps below, which keep clear of the exit.
        stepwise=True
        s=game.read()
    if tracker is None and field(s) and hasattr(game,'drive') and not stepwise:
        motion=glide(game,s,[x,z])
        if not talk or motion['outcome']!='arrived':return motion
        s=motion['state']
        if not field(s) or math.dist(s['pos'][::2],[x,z])>94:
            return dict(motion,outcome='out of reach')
        # Use the existing short facing check and guarded interaction below.
    # A remembered mark at the goal itself is tried again: it would rule out every direct line to the goal.
    # Marks made during this call still count, so a real obstacle is found again.
    blocked=[b for b in walls(s) if math.dist(b[::2],(x,z))>=105] if field(s) else []
    start=s['pos']
    trail=[]
    def done(reason):
        if field(s): remember([s['frame'],s['pos'],blocked[-24:]],memory()[1])
        elif WALLS.exists():remember([0,[0,0,0],[]],memory()[1])
        return dict(outcome=reason,goal=[x,z] if tracker and not cut else want,state=attach(s),trail=trail)
    cut=False
    for _ in range(32):
        if not field(s):return done('screen changed')
        p=s['pos']
        if tracker:
            goal=tracker(p)
            if goal is None:return done('target lost')
            x,z=want=goal
            if door and not trail and not talk and at_exit(goal,door):door=None
        else:x,z=want
        cut=False
        if door:(x,z),cut=limit(p,(x,z),door)
        dist=math.hypot(p[0]-x,p[2]-z)
        # The cut point is only where the walk must end. Never interact there.
        if cut and dist<=(94 if talk else 69):return dict(done('blocked'),why='the indoor exit line ended this walk')
        if dist<=(94 if talk else 69):
            if talk:
                if dist>12:
                    s=game.action('stick',(x-p[0])/dist,(p[2]-z)/dist,2)
                if not field(s) or not close(s['pos'],p,100):return done('screen changed')
                if tracker:
                    fresh=tracker(s['pos'])
                    if not fresh or math.dist(fresh,[x,z])>65:return done('target lost')
                if math.dist(s['pos'][::2],[x,z])>100:return done('out of reach')
                s=game.action('press','A',expected={'token':safety.token(s),'pos':s['pos']})
                if field(s) and not s.get('withheld'):
                    game.frames(8)
                    s=game.read()
                return done('no response' if field(s) else 'screen changed')
            return done('arrived')
        barriers=[(b,105) for b in blocked]+[(r[2:],160) for r in nearby(p) if not inside and r[1]=='door' and r[0]!=target and math.dist(r[2::2],[x,z])>100]
        direction=aim(p,(x,z),barriers,door)
        if not direction:return done('blocked')
        dx,dz,offset=direction
        # The first frames of a hold only turn and start the walk: 4-5 frames cover about 10 units
        # on open ground, 6 about 26 and 8 about 100. Shorter holds look like a collision.
        stop=94 if talk else 69
        n=max(6 if dist-stop<=28 else 8,min(13 if offset or tracker else 22,round((dist-55)/18)))
        s=game.action('stick',dx,-dz,n)
        q=s['pos']
        trail.append(q)
        if not field(s):return done('screen changed')
        if math.dist(p,q)>n*35+250 or abs(p[1]-q[1])>280:
            blocked=[]
            return done('transition')
        horizontal=math.dist(p[::2],q[::2])
        # These short checked steps do not learn the camera's turn. Going on would walk away from the goal.
        if horizontal>40 and (q[0]-p[0])*dx+(q[2]-p[2])*dz<-.5*horizontal*math.hypot(dx,dz):
            return dict(done('position changed'),why='the stick moved you the opposite way here; use stick() and check the position')
        if abs(p[1]-q[1])>max(32,1.2*horizontal+12):return done('position changed')
        left=math.hypot(q[0]-x,q[2]-z)
        # Lateral steps deliberately chosen to clear a collision may
        # increase the distance. Only judge direct attempts by progress.
        if not tracker and not offset and len(trail)>=3 and left>stop and all(
                math.dist(r[::2],(x,z))>=math.dist(trail[-3][::2],(x,z))-12 for r in trail[-2:]) and horizontal>50:
            return done('position changed')
        if math.dist(p,q)<(12 if n<=8 else n*3) and left>100:
            blocked.append([round(q[0]+dx*125),q[1],round(q[2]+dz*125)])
        if len(trail)>3 and left>stop and close(trail[-4],q,100):return done('blocked')
    return done('range limit')
