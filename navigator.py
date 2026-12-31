"""Private PC navigation. Never send polygons or planned turns through the relay."""
import sys,math,json,zipfile,heapq
from pathlib import Path
from functools import lru_cache
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'.navlib'))
import numpy as np
import shapely as sh
from shapely.ops import nearest_points
from shapely import Point,LineString

@lru_cache(1)
def archive():
    z=zipfile.ZipFile(ROOT/'terrain.zip')
    return z,json.loads(z.read('index')),json.loads(z.read('features'))

@lru_cache(1)
def places():
    z=archive()[0]
    return json.loads(z.read('places')) if 'places' in z.namelist() else {}

def allowed(hint):
    """Terrain sets the displayed area name can stand for. hint: [name shown here, name of the place the door left]."""
    name,home=hint or (None,None)
    if name:name=name.replace("No.2","No. 2").replace("'","’")
    if name and name.startswith('a_') and any(k.split('.')[0]==name for k in archive()[1]):return {name}
    if name in places():return set(places()[name]['areas'])
    rooms=set(places().get(home,{}).get('rooms',()))
    if name=='Pokémon Center':
        every={k.rsplit('.',1)[0] for k in archive()[1] if '_pc' in k}
        return rooms&every or every
    return rooms

@lru_cache(12)
def floor(key):
    f=np.frombuffer(archive()[0].read(key+'.xyz'),'<f4').reshape(-1,3,3).astype(float)
    a=f[:,0]
    b=f[:,1]-a
    c=f[:,2]-a
    return a,b,c,b[:,0]*c[:,2]-c[:,0]*b[:,2]

def heights(key,p):
    a,b,c,det=floor(key)
    x,z=p
    u=((x-a[:,0])*c[:,2]-(z-a[:,2])*c[:,0])/det
    v=((z-a[:,2])*b[:,0]-(x-a[:,0])*b[:,2])/det
    return (a[:,1]+u*b[:,1]+v*c[:,1])[(u>=-1e-6)&(v>=-1e-6)&(u+v<=1.000001)]

@lru_cache(5)
def polygons(key):
    joined=key.split(".")[0]+".joined"
    if joined in archive()[0].NameToInfo:key=joined
    return sh.get_parts(sh.from_wkb(archive()[0].read(key)))

EDGE_LIMIT=38.25

def only(candidates):
    # Prefer a floor matching the rounded height only when competing
    # layers disagree by at least two full height units.
    if len(candidates)==1 or (candidates and candidates[0][0]<=.5 and candidates[1][0]>=2):
        return candidates[0]
    # Every Pokémon Center is the same room. Any copy of the same floor gives the same way.
    if candidates and all(same(c[2],candidates[0][2]) for c in candidates[1:]):return candidates[0]

def same(a,b):
    return a.area and abs(a.area-b.area)<a.area*1e-3 and a.symmetric_difference(b).area<a.area*1e-3

def locate(pos,hint=None):
    if hint and isinstance(hint[0],dict):
        from areas import resolve
        hint=resolve(hint)
    x,h,z=pos
    candidates=[]
    edge=[]
    for key,(lo,hi) in archive()[1].items():
        if not (lo[0]<=x<=hi[0] and lo[2]<=z<=hi[2] and lo[1]-12<=h<=hi[1]+12):continue
        delta=min(abs(heights(key,(x,z))-h),default=999)
        if delta<=12:
            parts=polygons(key)
            dist=sh.distance(parts,Point(x,z))
            i=dist.argmin()
            if dist[i]<=1.2:candidates.append((delta,key,parts[i]))
            elif dist[i]<=EDGE_LIMIT:
                q=snap(parts[i],(x,z))
                # Keep the same floor, including the steepest supported slope.
                if min(abs(heights(key,q)-h),default=999)<=12+1.18*dist[i]:
                    edge.append((delta,key,parts[i]))
    candidates=candidates+edge
    candidates.sort(key=lambda item:item[0])
    # Caves and rooms start their coordinates near zero, so several of them fit the same position.
    # Only then does the area name already shown on screen decide. Still unclear means no plan.
    found=only(candidates)
    if not found and hint:
        names=allowed(hint)
        found=only([c for c in candidates if c[1].rsplit('.',1)[0] in names])
    return found[1:] if found else (None,None)

def snap(poly,p):
    q=Point(p)
    if poly.covers(q):return tuple(p)
    near=nearest_points(poly,q)[0]
    if not poly.covers(near):
        near=nearest_points(poly.buffer(-.005,quad_segs=2),q)[0]
    return near.coords[0]

def clear(poly,a,b):
    if a==b:return True
    return poly.covers(LineString([a,b]))

def terrain_triangles(poly):
    """Read large surfaces in adjoining tiles. Steering still checks every
    chord against the original, unclipped floor. GEOS can spend minutes
    flipping edges on a single sheet with thousands of circular vertices."""
    if sh.get_num_coordinates(poly)<1300:
        return sh.get_parts(sh.constrained_delaunay_triangles(poly))
    x,z,u,v=poly.bounds
    # A full Wild Area inset can have >119,000 vertices. Only simplify
    # the search mesh, never the polygon used for clearance or steering.
    if max(u-x,v-z)>50000 or sh.get_num_coordinates(poly)>50000:
        poly=poly.simplify(3)
    step=1800
    xs,zs=np.meshgrid(np.arange(math.floor(x),u,step),np.arange(math.floor(z),v,step))
    cuts=sh.intersection(poly,sh.box(xs.ravel(),zs.ravel(),xs.ravel()+step,zs.ravel()+step))
    return sh.get_parts(sh.constrained_delaunay_triangles(cuts))

@lru_cache(6)
def graph(poly):
    """Reuse the portal graph and point index for the same floor or clipped region."""

    triangles=terrain_triangles(poly)
    if not len(triangles):return
    links=[[] for _ in triangles]
    edges={}
    coords=list(map(tuple,sh.get_coordinates(triangles).tolist()))
    for i in range(len(triangles)):
        a,b,c=coords[4*i:4*i+3]
        for u,v in ((a,b),(b,c),(c,a)):
            edge=(u,v) if u<v else (v,u)
            other=edges.pop(edge,None)
            if other is None:
                edges[edge]=i
                continue
            mid=((u[0]+v[0])/2,(u[1]+v[1])/2)
            links[i].append((other,mid))
            links[other].append((i,mid))
    return sh.STRtree(triangles),links

def corridor(poly,start,end):
    """Find a connected sequence of portals through a constrained triangulation."""
    mesh=graph(poly)
    if not mesh:return
    tree,links=mesh
    src=sorted(tree.query(Point(start),predicate='covered_by'))
    dst=set(tree.query(Point(end),predicate='covered_by'))
    if not src or not dst:return
    costs={i:0 for i in src}
    prev={i:(None,start) for i in src}
    queue=[(0,0,i) for i in src]
    heapq.heapify(queue)
    while queue:
        _,g,i=heapq.heappop(queue)
        if g!=costs[i]:continue
        if i in dst:
            chain=[end]
            while i is not None:
                i,p=prev[i]
                chain.append(p)
            return chain[::-1]
        for j,p in links[i]:
            d=g+math.dist(prev[i][1],p)
            if d<costs.get(j,math.inf):
                costs[j]=d
                prev[j]=(i,p)
                heapq.heappush(queue,(d+math.dist(p,end),d,j))

def path(poly,start,end):
    sh.prepare(poly)
    if clear(poly,start,end):return [start,end]
    for extra in (700,3000,None):
        window=poly
        if extra:
            a,b,c,d=LineString([start,end]).bounds
            window=poly.intersection(sh.box(a-extra,b-extra,c+extra,d+extra))
        chain=corridor(window,start,end)
        if not chain:continue
        # Shortcuts are allowed only when the entire chord fits.
        res=[start]
        j=0
        while j<len(chain)-1:
            for k in range(len(chain)-1,j,-1):
                if clear(poly,chain[j],chain[k]):
                    j=k
                    res.append(chain[k])
                    break
            else:break
        if res[-1]==end:return res

def integer_target(poly,b,goal):
    # State positions are integers. Rounding an edge projection can land outside.
    x,z=map(round,b)
    choices=[(x+i,z+j) for i in range(-2,3) for j in range(-2,3)]
    valid=sh.covers(poly,sh.points(choices))
    return min((p for p,ok in zip(choices,valid) if ok),
               key=lambda p:math.dist(p,goal),default=b)

def nearby_feature(key,pos,goal,segment=None):
    end=Point(goal) if segment is None else segment

    for row in archive()[2].get(key.split('.')[0],[]):
        if row[0]=='door':
            _,x,h,z=row
            if abs(pos[1]-h)<200 and math.dist(pos[::2],(x,z))<750 and end.distance(Point(x,z))<120:
                return 'door'
        else:
            _,h,x,z,u,v=row
            line=LineString([(x,z),(u,v)])
            if abs(h-pos[1])<200 and line.distance(Point(pos[::2]))<650 and line.distance(end)<230:
                return 'one-way ledge'

def short_leg(key,pos,goal,info,route):
    """None when walking this route is only an earlier stop on the way to the goal, else the reason to stay.
    The player picks destinations, so a stop elsewhere, a long way round, a door or a ledge is never chosen here."""
    a,b=tuple(pos[::2]),route[-1]
    ahead,step=math.dist(a,goal),math.dist(a,b)
    if step<max(150,ahead/5):return 'the closest reachable point is only a few steps from here'
    turn=((b[0]-a[0])*(goal[0]-a[0])+(b[1]-a[1])*(goal[1]-a[1]))/(step*ahead)
    if turn<math.cos(math.radians(40)) or ahead-math.dist(b,goal)<step/2:return 'the closest reachable point is in another direction'
    if info['distance']>1.5*step:return 'the way there is a long detour'
    line,end=LineString(route),Point(b)
    for row in archive()[2].get(key.split('.')[0],[]):
        # Map gateways are listed as doors. Height is ignored: a stop near one on another floor costs little.
        if row[0]=='door':
            if line.distance(Point(row[1],row[3]))<250:return 'the way there passes a door or a way out'
        elif LineString([row[2:4],row[4:6]]).distance(end)<230:return 'the closest reachable point is at a one-way ledge'

def tighten(poly,route):
    """A long portal can put its midpoint behind the walker. Slide each
    such bend toward the chord only while both adjoining legs stay clear."""
    out=list(route)
    for i in range(1,len(out)-1):
        a,b,c=out[i-1:i+2]
        if math.dist(a,b)+math.dist(b,c)<=1.08*math.dist(a,c):continue
        mid=((a[0]+c[0])/2,(a[1]+c[1])/2)
        for w in (.75,.5,.25,.125):
            q=tuple(u+(v-u)*w for u,v in zip(b,mid))
            if clear(poly,a,q) and clear(poly,q,c):
                out[i]=q
                break
    return out

class Plan:
    def __init__(self,pos,goal,hint=None):
        self.info={}
        self.points=[]
        self.stay=None
        self.key,self.poly=locate(pos,hint)
        if not self.key:return
        p=self.poly
        a=snap(p,pos[::2])
        b=snap(p,goal)
        if math.dist(b,goal)>1e-5:
            b=integer_target(p,b,goal)
            gap=math.dist(b,goal)
            self.info.update(outcome='no path',offset=round(gap,2))
            # Do not reveal distant geography by probing arbitrary coordinates.
            if math.dist(a,b)<=3200:
                self.info['nearest']=list(b)
        # Plan with steering room first. Never enlarge the original polygon.
        if clear(p,a,b):
            route=[a,b]
        else:
            route=None
            inner=p.buffer(-65,quad_segs=2)
            for core in sh.get_parts(inner):
                if core.is_empty or core.distance(Point(a))>100 or core.distance(Point(b))>100:continue
                u,v=snap(core,a),snap(core,b)
                if not clear(p,a,u) or not clear(p,v,b):continue
                middle=path(core,u,v)
                if middle:
                    route=[a,*middle,b]
                    break
            # In a narrow passage the inset may send us around a whole
            # building. Compare against the connected original floor.
            length=lambda pts:sum(math.dist(i,j) for i,j in zip(pts,pts[1:]))
            if not route or length(route)>1.25*math.dist(a,b):
                direct=path(p,a,b)
                if direct and length(direct)>1.25*math.dist(a,b):
                    direct=tighten(p,direct)
                if direct and (not route or length(direct)*1.1<length(route)):
                    route=direct
        if not route:
            self.info.update(outcome='no path')
            return
        feature=nearby_feature(self.key,pos,goal,LineString(route))
        if feature:self.info['feature']=feature
        self.points=route
        sh.prepare(p)
        # Build recovery points on verified segments before the first input.
        # The steering loop only selects a visible point, never runs a path search.
        self.anchors={}
        for start,end in zip(route,route[1:]):
            count=max(1,math.ceil(math.dist(start,end)/40))
            self.anchors[end]=[tuple(a+(b-a)*j/count for a,b in zip(start,end))
                               for j in range(count)]
        self.info['distance']=round(sum(math.dist(i,j) for i,j in zip(route,route[1:])),1)
        self.stay=short_leg(self.key,pos,goal,self.info,route) if 'outcome' in self.info else None

    def steer_to(self,pos):
        # Never cut a corner just because the next bend is within arrival tolerance.
        a=tuple(pos[::2])
        if not self.poly.covers(Point(a)):
            gap=self.poly.distance(Point(a))
            if gap>EDGE_LIMIT:return
            if gap>1.2 and min(abs(heights(self.key,a)-pos[1]),default=999)>12:return
            a=snap(self.poly,a)
        for i in range(len(self.points)-1,0,-1):
            if clear(self.poly,a,self.points[i]):
                self.points=self.points[i-1:]
                return self.points[1]
        if len(self.points)<2:return
        # Drifted around a corner. Search the original segment near the
        # projection first. No visible link means release (route changed).
        end=self.points[1]
        candidates=self.anchors.get(end,())
        if not candidates:return
        j=min(range(len(candidates)),key=lambda k:math.dist(a,candidates[k]))
        for k in dict.fromkeys([min(j+2,len(candidates)-1),j,j//2,0]):
            q=candidates[k]
            if math.dist(a,q)>12 and clear(self.poly,a,q) and clear(self.poly,q,end):
                self.points=[a,q,*self.points[1:]]
                return q
