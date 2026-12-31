"""Short-lived feedback controller on the game PC. It has no destination of its own."""
import math,time
import capture,toolkit
from device import overdue
from pathlib import Path

PUSH=45  # frames a planned walk may push without moving. A start from standing takes 4 or 5.
# Measured 12-27, units and frames. On foot the hero makes at most 19.6 a frame and turns in about 4 frames.
# On the Rotom Bike: 31 at full stick, 22 at .7, 11 at .5, boost (B) 46. A 90 degree turn takes about 35 frames,
# and after release it rolls on for about speed*speed/6.5 (150 at full speed).
FAST=21.8  # over 7 frames or more: a walk cannot reach it even with a frame of jitter
SLOW=650   # the bike needs about this far to come down from full speed

def angle(x):
    return math.atan2(math.sin(x),math.cos(x))

def valid_pair(v):
    return isinstance(v,(list,tuple)) and len(v)==2 and all(type(i) in (int,float) and math.isfinite(i) and abs(i)<=1000000 for i in v)

class Course:
    def __init__(self,goal):
        self.goal=goal
        self.mapped=False
        self.bend=False
        self.redirect=False
        self.bearing=0.
        self.direct=None
        self.last=None
        self.side=1
        self.bypass=0
        self.hits=0
        self.trail=[]
        self.best=1e9
        self.stuck=0
        self.facing=None
        self.turn=0
        self.closest=None
        self.stationary=0
        self.off_course=0
        self.fast=False
        self.start=0.     # camera correction to begin the bike with
        self.riding=False
        self.speed=0.     # units a frame in the last sample
        self.heading=None # world direction of the last sample
        self.command=None # stick direction that sample was made with
        self.since=0      # frame of the last real progress, when riding

    def mounted(self,actual,f):
        """Faster than any walk. What the walking rules made of the slow turn is dropped."""
        self.riding=True
        self.bearing=self.start
        self.heading,self.command=actual,None
        self.off_course=self.hits=self.bypass=self.turn=self.stuck=0
        self.since=f

    def ride_heading(self,actual,moved,elapsed,sight):
        """Camera correction on the bike. While the offset between stick and motion is still changing,
        that is the slow turn and not the camera: compare only once the offset has held."""
        if (self.heading is not None and self.command is not None and sight is None and moved>=elapsed*8
                and abs(angle(actual-self.facing-self.heading+self.command))<.2):
            delta=angle(actual-self.facing-self.bearing)
            if abs(delta)>.2:self.bearing=angle(self.bearing+delta*(1 if abs(delta)>.7 else .6))
        self.command=self.facing
        self.heading=actual

    def steer(self,p,f,sight=None):
        x,h,z=p
        dx,dz=self.goal[0]-x,self.goal[1]-z
        left=math.hypot(dx,dz)
        if sight is not None:
            dx,dz=sight
            left=math.hypot(dx,dz)
        if self.last:
            (a,b,c),then=self.last
            moved=math.hypot(x-a,z-c)
            elapsed=f-then
            if moved>elapsed*(52 if self.riding else 36)+220 or abs(h-b)>max(280,elapsed*22):return 'transition'
            # Horizontal planning cannot follow a lift, climb or drop.
            if abs(h-b)>max(32,1.2*moved+12):return 'position changed'
            if left<=(12 if self.bend else 42 if self.mapped else 65):return 'arrived'
            interval=4 if left<280 else 9
            if self.mapped and left<300:interval=3
            if (self.fast and left<500) or (self.bend and left<300):interval=2
            if self.riding:interval=4 if left<600 else 9
            if not self.redirect and elapsed<interval:return None
            # Ignore a brief launch delay. Don't make repeated detours
            # without any displacement on a floor we cannot identify.
            self.stationary=self.stationary+1 if moved<12 else 0
            if not self.mapped and self.stationary>=4:return 'blocked'
            if elapsed>0 and moved>elapsed*25:self.fast=True
            if len(self.trail)>=4 and moved>25 and any(math.dist(q,p)<45 for q in self.trail[-7:-3]):
                return 'position changed'
            actual=math.atan2(z-c,x-a)
            if elapsed>=4:
                self.speed=moved/elapsed
                if not self.riding and self.speed>FAST and elapsed>=7:
                    self.mounted(actual,f)
                    self.redirect=True
            # A near miss against an impassable edge is not a reason to retreat
            # hundreds of units. Keep the best local approach and report the miss.
            if sight is None and self.best<265 and left>self.best+(400 if self.riding else 140):return 'blocked'
            if self.hits and self.best<800 and left>self.best+340:return 'blocked'
            if self.redirect:
                self.redirect=False
                if self.riding:self.heading,self.command=actual,None
            elif self.riding and moved>=max(15,elapsed*3):
                self.ride_heading(actual,moved,elapsed,sight)
            elif moved<max(15,elapsed*3):
                if left<120 and sight is None:return 'blocked' 
                if self.mapped and len(self.trail)>=2:return 'blocked'
                # Pushing on without moving reached the range limit: 717 frames against a railing (hour7 turn 36).
                if self.mapped:return 'blocked' if elapsed>=PUSH else None
                self.hits+=1
                if self.hits>9:return 'blocked'
                if self.bypass or self.hits>1:self.side*=-1
                self.bypass=3+min(5,self.hits)
                self.turn=self.side*(1.49 if self.hits<4 else 1.94)
                # Reverse around a corner after repeated contact, not into it.
                self.direct=math.atan2(dz,dx)
            # A walk the other way from the push is a turned camera, not a wall: even a short first step counts.
            elif not self.bypass and sight is None and (moved>=elapsed*8 or moved>=40 and abs(angle(actual-self.facing-self.bearing))>2.2):
                # Compare the measured displacement with the last physical stick vector.
                delta=angle(actual-self.facing-self.bearing)
                # A fixed camera can turn abruptly. Recalibrate on a large
                # rotation, then verify that the correction actually holds.
                self.off_course=self.off_course+1 if abs(delta)>1.2 else 0
                if self.off_course>=4:return 'position changed'
                gain=1 if len(self.trail)<3 or abs(delta)>1.2 else .72
                self.bearing=angle(self.bearing+delta*gain)
                self.side=1 if angle(actual-math.atan2(dz,dx))>=0 else -1
            if left<self.best-32:
                self.best=left
                self.closest=list(p)
                self.stuck=0
                self.since=f
            else:self.stuck+=1
            # A wide turn on the bike makes no headway for a while, so there it is counted in frames.
            if self.riding:
                if f-self.since>90:return 'position changed'
            else:
                if not self.hits and self.stuck>=6:return 'position changed'
                if self.stuck>18:return 'blocked'
        elif left<=(12 if self.bend else 42 if self.mapped else 65):return 'arrived'
        self.last=(list(p),f)
        self.trail.append(list(p))
        if self.bypass:
            theta=self.direct+self.turn
            self.bypass-=1
        else:theta=math.atan2(dz,dx)
        self.facing=angle(theta-(0 if sight is not None else self.bearing))
        gain=1 if left>=145 or self.bypass else .70
        if self.bend and left<220:gain=.47 if left<150 else .65
        if self.riding:
            off=abs(angle(math.atan2(dz,dx)-self.heading))
            # Slower is a tighter turn and a shorter roll. Near the goal the roll is then within the
            # arrival circle, so the stop needs no guess about momentum. No boost: in trials on long
            # straights it was no faster and ran past or off the line twice in four.
            gain=1 if left>=SLOW else .70 if left>=250 else .62
            if off>1 and left<600:gain=.55
        return [gain*math.cos(self.facing),-gain*math.sin(self.facing)]

def run(endpoint,goal,visual,hint=None,legs=None,tol=120):
    if not valid_pair(goal):raise ValueError('world coordinates')
    if visual is not None and (not isinstance(visual,list) or len(visual)!=2 or not all(valid_pair(p) for p in visual)):
        raise ValueError('picture coordinates')
    route=Course(goal)
    d=endpoint.d
    start=endpoint.last
    if not start or not toolkit.field(start):return dict(outcome='not in field',trail=[])
    look=capture.Look(visual)
    clock=time.monotonic()
    first=d.s.frame()
    sight=None
    last_pic=-1
    status=None
    plan=None
    attempted=False
    details={}
    def make_plan(pos,target):
        try:
            from navigator import Plan
            return Plan(pos,target,hint)
        except (ImportError,OSError,ValueError,KeyError):
            return None

    # Geometry is loaded only at rest. Each cached segment must still have
    # a visible link from the actual arrival point (Plan.steer_to).
    prepared=[]
    if legs is not None:
        pos=start['pos']
        for leg in legs:
            target=destination({'pos':pos},leg)
            preview=make_plan(pos,target)
            prepared.append((target,preview))
            pos=[target[0],pos[1],target[1]]

    def prepare(pos,target):
        nonlocal plan,attempted
        attempted=True
        if legs is None:
            plan=make_plan(pos,target)
        else:
            nominal,plan=prepared[len(parts)]
            if plan and plan.key and target!=nominal:
                from navigator import clear
                if len(plan.points)<2 or 'outcome' in plan.info or not clear(plan.poly,plan.points[-2],target):
                    return 'route changed'
                plan.points[-1]=tuple(target)
        if not plan or not plan.key:return
        details.update(plan.info)
        route.mapped=True
        reason=details.pop('outcome',None)
        if reason=='no path' and plan.points and visual is None:
            if plan.stay is None:
                # The path ends short of the target. The report says so below.
                for k in ('nearest','offset'):details.pop(k,None)
                details['left']=None
                return
            details['why']=plan.stay
        return reason
    def step():
        nonlocal sight,last_pic,status
        if overdue(time.monotonic()-clock,8.5,d.s.frame()-first) or (capture.ROOT/'stop').exists():return 'limit'
        endpoint.view()
        s=endpoint.last
        if d.keyboard() or not toolkit.field(s):return 'screen changed'
        if not route.last and math.dist(start['pos'],s['pos'])>120:return 'position changed'
        f=s['frame']
        if f-first>=720:return 'range limit'
        if f-last_pic>=4:
            last_pic=f
            status,sight=look.update(f)
            if status:return status
        if visual and sight is None:return 'target lost'
        p=s['pos']
        if not attempted:
            target=goal if not visual else [p[0]+sight[0],p[2]+sight[1]]
            reason=prepare(p,target)
            if reason:return reason
            if route.mapped and legs is None:return None  # refresh after loading geometry, before moving
        if route.mapped:
            waypoint=plan.steer_to(p)
            if waypoint is None:return 'route changed'
            route.bend=len(plan.points)>2
            if route.goal!=waypoint:
                route.redirect=route.last is not None
                route.goal=waypoint
                route.best=1e9
                route.stuck=0
            if visual and len(plan.points)==2:
                if math.hypot(*sight)<=65:return 'arrived'
                # Keep following a moving patch only over a clear final segment.
                from navigator import clear
                r=math.atan2(sight[1],sight[0])+route.bearing
                goal_now=(p[0]+math.cos(r)*math.hypot(*sight),p[2]+math.sin(r)*math.hypot(*sight))
                if clear(plan.poly,tuple(p[::2]),goal_now):route.goal=goal_now
                elif math.dist(waypoint,p[::2])<60:return 'target lost'
            result=route.steer(p,f)
            if result=='arrived' and len(plan.points)>2:return 'route changed'
            return result
        return route.steer(p,f,sight)
    if legs is not None:
        parts=[]
        def follow():
            nonlocal route,goal,attempted,details,plan,start,first
            while True:
                reason=step()
                if not isinstance(reason,str):return reason
                s=endpoint.last
                if reason=='arrived' and 'left' in details:reason='partway'
                if reason=='arrived' and math.dist(s['pos'][::2],goal)>tol:reason='missed'
                if route.riding:details['reach']=100
                parts.append(dict(**details,goal=goal,outcome=reason,state=dict(s),closest=route.closest,
                                  trail=route.trail,detours=route.hits,rotation=round(math.degrees(route.bearing),1)))
                if reason!='arrived' or len(parts)==len(legs):return reason
                start=s
                first=s['frame']
                goal=destination(s,legs[len(parts)])
                previous,route=route,Course(goal)
                # Still on the bike and still looking through the same camera.
                route.start=previous.bearing if previous.riding else 0.
                for k in ('riding','heading','speed'):setattr(route,k,getattr(previous,k))
                route.bearing,route.since=route.start,s['frame']
                plan,attempted,details=None,False,{}
                # No prepare-time search. Recheck the live position in step().
                if getattr(endpoint,'downgraded',False):return 'release waypoint'
        while d.steer(follow)=='release waypoint':
            d.frames(12)
        if route.riding:d.frames(14)
        return parts
    outcome=d.steer(step)
    # The bike is still rolling. Report where it stops.
    if route.riding:d.frames(14)
    if visual and outcome=='arrived':
        def confirm(pos):
            reason,offset=look.update(d.s.frame())
            if reason or not offset or math.hypot(*offset)>94:return None
            return [pos[0]+offset[0],pos[2]+offset[1]]
        endpoint.tracker=confirm
    # A bike rolls on past the arrival circle. travel.glide judges where it stopped by this.
    if route.riding:details['reach']=100
    if 'left' in details:
        details['left']=round(math.dist(endpoint.last['pos'][::2],goal))
        if outcome=='arrived':outcome='partway'
    return dict(**details,outcome=outcome,closest=route.closest,trail=route.trail,detours=route.hits,rotation=round(math.degrees(route.bearing),1))


def destination(s,leg):
    rel,x,z=leg
    return [round(s['pos'][0]+x),round(s['pos'][2]+z)] if rel else [x,z]


def route(endpoint,legs,tol,hint):
    if (not isinstance(legs,list) or not 1<=len(legs)<=30 or
        not all(isinstance(v,list) and len(v)==3 and type(v[0]) is bool and valid_pair(v[1:]) for v in legs)
        or type(tol) not in (int,float) or not 0<tol<=1000):
        raise ValueError('route')
    endpoint.view()
    if not toolkit.field(endpoint.last):raise ValueError('screen changed')
    return run(endpoint,destination(endpoint.last,legs[0]),None,hint,legs,tol)
