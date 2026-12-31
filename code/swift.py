"""Frame-driven observations shared by the sandbox and trusted endpoint."""
import math
import battle, menus, safety, toolkit

DIR = ('UP', 'DOWN', 'LEFT', 'RIGHT')
COMMANDS = ('Fight', 'Pokémon', 'Bag', 'Run')


def targets(s):
    # Double battles have a bottom row of allies and a top row of enemies.
    # Only recognise the four visible cells. A name alone may not be unique.
    if s.get('moves') or sum(1 for _,x,y in s['text'] if 750<=x<=1300 and y in (500,710))!=4:
        return {}
    rows = [(t,x,y) for t,x,y in s['text'] if 700<=x<=1300 and 385<=y<=660 and not 460<=y<=540]
    cells = {(int(x>1000), int(y>550)): (t,x,y) for t,x,y in rows}
    return cells if len(cells)==len(rows)==4 else {}


def cell(s):
    c=s.get('cursor')
    if not c or c[0]!='P_cursor_00':
        return
    matches=[k for k,(_,x,y) in targets(s).items() if 165<=x-c[1]<=235 and 25<=y-c[2]<=92]
    if len(matches)==1:
        return matches[0]


def scene(s):
    if s.get('pending') or s.get('keyboard'):
        return ''
    c=battle.selected(s)
    lines=set(battle.labels(s))
    if safety.message(s):
        if safety.choices(s):
            return 'question'
        return {'speech':'dialog','battle':'message'}.get(safety.message(s)[0],'')
    if not c:
        return 'stick' if toolkit.field(s) else ''
    if (s.get('moves') and c in s['moves'] and set(s['moves'])<=lines
        and set(s['moves'].values())<=lines and
        sum(t==c and y==s['cursor'][2] for t,x,y in s['text'])==1):
        return 'moves'
    if set(COMMANDS)<=lines and c in COMMANDS:
        return 'fight'
    if cell(s) is not None:
        return 'target'
    if 'Check summary' in lines and c in lines and 'Swap Pokémon' in lines:return 'popup'
    if 'Can Battle' in lines or 'Swap Pokémon' in lines and 'Swap Held Items' not in lines and not any(s['pos']):
        return 'switch' if c in lines else ''
    if menus.kind(s) in ('item','target'):return 'bag'
    if safety.choices(s):
        return 'question'
    return {'menu':'x','party':'party','bag':'bag','lifted':'party'}.get(menus.kind(s),'')


def swap_popup(s):
    # The party screen underneath has another text column near this one.
    # Match the highlighted popup itself, including both following rows.
    if scene(s)!='popup' or any(s['pos']) or s.get('moves'):return False
    label,x,y=s['cursor']
    if label!='Swap Pokémon' or 'Can Battle' not in battle.labels(s):return False
    rows=sorted((v-y,t) for t,u,v in s['text'] if u==x)
    top=[(0,'Swap Pokémon'),(60,'Check summary')]
    return rows in (top+[(120,'Cancel')],top+[(120,'Restore'),(180,'Cancel')])


def swap_destination(s):
    """The lifted member and the destination share one slot. No menu may overlay it."""
    if s.get('cursor') or menus.kind(s)!='lifted':return False
    party=menus.team(s)
    y=menus.spot(s)
    if sum(p['y']==y for p in party)!=2:return False
    labels={(t,x,v) for t,x,v in s['text'] if x>700}
    required={('Which Pokémon do you want to swap with?',1412,908),
              ('Swap Pokémon',1712,1057),('Back',1989,1057)}
    if ('Swap Held Items',1412,1057) in labels:
        required.update({('Swap Held Items',1412,1057),('Confirm',1225,1057)})
    else:required.add(('Confirm',1525,1057))
    return (labels-{('To Boxes',1765,997)}==required
            and len(s['text'])==5*len(party)+len(labels))


def row(s):
    # The battle Bag's arrow bobs below its first row, so the row is named by what is pointed at.
    if menus.kind(s)=='pack':return ('pack',menus.pocket(s),menus.pointed(s))
    k=scene(s)
    # Single Use prompt on the battle ball shortcut. unchanged() already
    # requires identical text, same height and at most 26 px of horizontal bob.
    c=s.get('cursor')
    if (not k and c and c[0]=='P_cursor_00' and c[2]==876 and 1350<=c[1]<=1400
            and s.get('hp_bar_percent') and ['Use',1520,938] in s['text']
            and not safety.choices(s)):
        return ('Use',1520,938)
    if k=='target':return cell(s)
    if k=='bag':return (menus.kind(s),menus.spot(s))
    if k in ('x','party'):return menus.spot(s)
    if k in ('dialog','message'):return safety.message(s)
    return tuple(s.get('cursor') or ())


def changed(a,b):
    return scene(a)!=scene(b) or row(a)!=row(b)


def key_for(before,key):
    k=scene(before)
    if key in DIR and k in ('x','party','bag','moves','fight','switch','target'):
        if k=='x':return 'direction' if key in ('LEFT','RIGHT') else ''
        if k=='moves':return 'moves' if key in ('UP','DOWN') else ''
        return 'target' if k=='target' else ''
    if k=='stick':
        return 'stick' if key=='stick' else ''
    if key!='A':return ''
    if k=='x':return 'x' if row(before) in ('BAG','POKÉMON') else ''
    if k=='fight':return 'fight' if battle.selected(before)=='Fight' else ''
    if k=='bag' and menus.kind(before)!='bag':return ''
    if k=='moves':return 'commit'
    return k if k in ('dialog','message','moves','target','party','bag','switch') else ''


class Frames:
    def __init__(self,enabled):
        self.enabled=frozenset(enabled)
        self.last_release=-1
        self.field=None

    def __bool__(self):
        return bool(self.enabled)

    def disable(self):
        self.enabled=frozenset()
        self.field=None

    def immediate(self,s):
        k=scene(s)
        if k=='stick':
            # A blank during a transition is not an initial stationary field.
            return (k in self.enabled and self.field is not None and self.field==s['pos'])
        return (k in self.enabled or k=='x' and 'direction' in self.enabled) and k!='question'

    def after(self,g,before,key):
        # Sample every presented frame, never write again while waiting.
        self.field=None
        old=scene(before)
        start=g.s.frame()
        self.last_release=start
        if key in ('LEFT','RIGHT') and old=='x':g.frames(1)  # sample the cursor after the neutral frame
        for _ in range(120):
            s=g.raw()
            g.progress.check(s)
            k=scene(s)
            age=s['frame']-start
            if not self:
                if age<12:g.frames(12-age)
                return g.read()
            if g.keyboard() or k=='question':
                break
            if key=='stick':
                return stopped(g,s)
            elif k and k!='stick' and changed(before,s):
                if k=='popup' or k in self.enabled or key in DIR and k==old and 'direction' in self.enabled:
                    return finish(g,s)
                break
            elif old=='dialog' and k=='stick' and age>=6 and before['pos']==s['pos']:
                break
            elif key not in DIR and (not k or k=='stick') and age>=24 and old not in ('dialog','message','fight','x'):
                # The prior page has left. No known successor yet.
                break
            if age>=90:break
            g.frames(1)
        return g.read()


def stopped(g,s=None):
    """Never return a coasting coordinate as a confirmed endpoint."""
    start=g.s.frame()
    if s is None:s=g.raw()
    while g.quick and toolkit.field(s) and not g.keyboard() and s['frame']-start<6:
        before=s
        g.frames(1)
        s=g.raw()
        if (g.quick and toolkit.field(s) and not g.keyboard() and s['frame']>before['frame']
                and s['pos']==before['pos']):
            g.quick.field=list(s['pos'])
            return finish(g,s)
    return g.read()


def finish(g,s):
    import travel
    if battle.stats(s):s['stats_panel']=True
    if safety.message(s):s['next_page']=True
    g.last_menu=bool(s.get('cursor') and not safety.message(s))
    g.progress.check(s)
    if scene(s)=='x':g.steady=dict(s)
    travel.track(s)
    return s


def permits(g,k):
    return bool(getattr(g,'quick',None) and k in g.quick.enabled)


def target(g,s,name):
    cells=targets(s)
    matches=[k for k,r in cells.items() if r[0]==name]
    if len(matches)!=1 or cell(s) is None:
        return None
    goal=matches[0]
    for _ in range(2):
        here=cell(s)
        if here is None or here==goal:break
        key=('RIGHT' if goal[0] else 'LEFT') if goal[0]!=here[0] else ('DOWN' if goal[1] else 'UP')
        s=g.action('press',key,expected={'token':safety.token(s)})
        if s.get('withheld') or targets(s)!=cells or cell(s)==here:return None
    if cell(s)!=goal or targets(s)!=cells:return None
    after=g.action('press','A',expected={'token':safety.token(s)})
    return None if after.get('withheld') else after


def compile_walks(tree,ns,g):
    """Link only literal, unconditional commands. Never inspect the next decision."""
    import ast,travel,host
    if not permits(g,'stick') or not hasattr(g,'route'):
        return tree
    def literal(node):
        if not isinstance(node,ast.Expr) or not isinstance(node.value,ast.Call):return
        call=node.value
        if call.keywords or not isinstance(call.func,ast.Name):return
        try:args=[ast.literal_eval(a) for a in call.args]
        except (ValueError,TypeError):return
        if call.func.id=='walk' and len(args) in (1,2) and isinstance(args[0],str):
            name=args[0].lower().replace('-','').replace(' ','')
            compass='east southeast south southwest west northwest north northeast'.split()
            d=args[1] if len(args)>1 else 3000
            if name in compass and type(d) in (int,float) and 80<=d<=13000:
                theta=compass.index(name)*math.pi/4
                return 'walk',args,[True,math.cos(theta)*d,math.sin(theta)*d]
        if call.func.id=='go' and len(args)==2 and all(type(x) in (int,float) and abs(x)<1e6 for x in args):
            return 'go',args,[False,*args]

    def usable():
        s=g.read()
        return permits(g,'stick') and toolkit.field(s) and not travel.guarded(s) and not travel.indoor_exit(travel.memory()[1] or {})

    def run(legs,tol=120):
        start=g.s.frame()
        travel.walked(start)
        parts=g.route(legs,tol)
        end=stopped(g)
        travel.walked(end['frame'])
        # A bike rolls on past the arrival circle (drive.route says when it was one).
        reach=[part.pop('reach',65) for part in parts][-1] if parts else 65
        if parts:
            parts[-1]['state']=end
            last=parts[-1]
            if not toolkit.field(end):last['outcome']='screen changed'
            elif last['outcome']=='arrived' and math.dist(end['pos'][::2],last['goal'])>min(tol,reach):
                last['outcome']='position changed'
        for part in parts:
            part['pages'],health=host.events(start)
            part['pages']=[p for p in part['pages'] if p[0]<=part['state']['frame']]
            if health:part['hp_changes']=[p for p in host.hp_changes(start) if p[0]<=part['state']['frame']]
            start=part['state']['frame']
        return parts

    original={k:ns[k] for k in ('walk','go')}
    def chain(group):
        if any(ns[k] is not original[k] for k,_,_ in group) or not usable():
            for k,a,_ in group:ns[k](*a)
            return
        for (k,a,_),out in zip(group,run([v for _,_,v in group])):
            travel.attach(out['state'])
            g.log.append([k,tuple(a+[3000]*(2-len(a))+[False]),out])

    body=[]
    for node in tree.body:
        value=literal(node)
        if value:
            if not body or not isinstance(body[-1],list) or len(body[-1])>=30:body.append([])
            body[-1].append((node,value))
        else:body.append(node)
    tree.body=[]
    for node in body:
        if not isinstance(node,list):tree.body.append(node)
        elif len(node)==1:tree.body.append(node[0][0])
        else:
            key='__route'+str(len(tree.body))
            ns[key]=lambda group=[v for _,v in node]:chain(group)
            tree.body.append(ast.copy_location(ast.Expr(ast.Call(ast.Name(key,ast.Load()),[],[])),node[0][0]))
    if 'walk_path' in ns:
        slow=ns['walk_path']
        def path(points,tol=120,skip=False):
            if (skip or not isinstance(points,(list,tuple)) or not 2<=len(points)<=30 or
                type(tol) not in (int,float) or not 0<tol<=1000 or
                not all(isinstance(p,(list,tuple)) and len(p)==2 and all(type(x) in (int,float) and abs(x)<1e6 for x in p) for p in points)
                or not usable()):
                return slow(points,tol,skip)
            parts=run([[False,*p] for p in points],tol)
            out=dict(state=parts[-1]['state'],outcome=parts[-1]['outcome'],waypoints=[])
            for part in parts:
                p=part['state']['pos']
                out['waypoints'].append(dict(goal=part['goal'],pos=p,outcome=part['outcome'],
                                             left=round(math.dist(p[::2],part['goal'])) if None not in p else None))
                for key in ('pages','hp_changes'):
                    if part.get(key):out.setdefault(key,[]).extend(part[key])
            g.log.append(['walk_path',(points,tol,skip),dict(returned=out)])
            return out
        ns['walk_path']=path
    return ast.fix_missing_locations(tree)
