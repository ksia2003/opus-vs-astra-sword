def visible(pane):
    return pane['kind']=='text' and bool(pane['alpha'])

def move_rows(labels, pp):
    catalog={}
    for t,x,y in sorted(labels,key=lambda r:r[2]):
        rows=[r for r in pp if abs(y-r)<=24]
        if len(rows)==1:
            value=pp.pop(rows[0])
            if t not in catalog:catalog[t]=value
    return catalog

def party_row(text,x,middle):
    """Name row of the party entry the list arrow points at. The arrow is centred between its name and level."""
    found=[]
    for label,u,v in text:
        if u>x and 0<=v-middle<72 and label.startswith('Lv. ') and label[4:].isdigit():
            found+=[r for r in text if x<r[1]<u and 40<=v-r[2]<=95]
    return found[0] if len(found)==1 else None

def pointer_row(text,x,y):
    same=[r for r in text if r[1]>x and abs(r[2]-y)<24]
    return min(same,key=lambda r:r[1]) if same else None

def field(s):
    return (not any(s.get(k) for k in ('cursor','keyboard','pending','hp_bar_percent','moves')) and not s['text']
            and None not in s['pos'] and any(s['pos']) and s['pos']!=[20000,0,20000])

def keyboard_view(state,limit):
    if limit:
        state.update(keyboard=limit,text=[],cursor=None)
    return state

def details(state):
    return {}


def walk_path(points,tol=120,skip=False):
    """Walk the caller's [x,z] waypoints in order with go(). Stops at the first change or miss.
    skip=True passes over a blocked waypoint within 2*tol, never the last one."""
    if not isinstance(points,(list,tuple)) or not 1<=len(points)<=30:
        raise ValueError('Give 1 to 30 [x,z] waypoints')
    for p in points:
        if not isinstance(p,(list,tuple)) or len(p)!=2 or not all(isinstance(v,(int,float)) and abs(v)<1000000 for v in p):
            raise ValueError('Each waypoint must be [x,z] numbers')
    if not isinstance(tol,(int,float)) or not 0<tol<=1000:
        raise ValueError('tol must be above 0 and at most 1000')
    if skip not in (True,False):
        raise ValueError('skip must be True or False')
    done=[]
    pages=[]
    health=[]
    outcome='arrived'
    s=screen()
    last=s['pos']
    for x,z in points:
        if done:s=screen()
        if not field(s):
            outcome='screen changed' if done else 'not in field'
            break
        q=s['pos']
        if abs(q[0]-last[0])>300 or abs(q[1]-last[1])>280 or abs(q[2]-last[2])>300:
            outcome='transition'
            break
        drift=((q[0]-last[0])**2+(q[2]-last[2])**2)**0.5
        if abs(q[1]-last[1])>max(32,1.2*drift+12):
            outcome='position changed'
            break
        r=go(x,z)
        s=r['state']
        last=s['pos']
        pages.extend(r.get('pages',[]))
        health.extend(r.get('hp_changes',[]))
        left=None if None in last or not any(last) or last==[20000,0,20000] or r['outcome']=='transition' else round(((last[0]-x)**2+(last[2]-z)**2)**0.5)
        done.append(dict(goal=[x,z],outcome=r['outcome'],pos=last,left=left))
        for key in ('distance','nearest','offset','feature','why'):
            if key in r:done[-1][key]=r[key]
        # A short final step into a wall can be within tolerance. A
        # change of control or a failed leg must not start the next one.
        if r['outcome'] not in ('arrived','blocked','partway'):
            outcome=r['outcome']
            break
        if not field(s):
            outcome='screen changed'
            break
        if r['outcome']=='blocked':
            if skip and left<=2*tol and len(done)<len(points):
                done[-1]['outcome']='skipped'
                continue
            outcome='blocked'
            break
        if left>tol:
            outcome='missed' if r['outcome']=='arrived' else r['outcome']
            break
    result=dict(outcome=outcome,waypoints=done,state=s)
    if pages:result.update(pages=pages)
    if health:result.update(hp_changes=health)
    return result


def party():
    """Open the X menu and the Pokemon list, read it, and close both again."""
    s=screen()
    pos=s['pos']
    if field(s):s=wait(6)
    if not field(s) or s['pos']!=pos:
        return dict(party=[],closed=field(s),reason='The field menu cannot be opened from this screen (battle, dialogue, open menu, loading or movement). Nothing was pressed.')
    target='POK\u00c9MON'
    members=[]
    reason=''
    stage='menu'
    came=None
    seen=None
    moved=0
    again=0
    calm=0
    stop=''
    s=press('X')
    since=s['frame']
    for _ in range(150):
        labels=[r[0] for r in s['text']]
        menu=target in labels and 'BAG' in labels and 'Quit' in labels
        rows=[r for r in s['text'] if r[1]<700 and r[2]<=1040]
        levels=[r for r in rows if r[0].startswith('Lv. ') and r[0][4:].isdigit()]
        listed=levels and 'Back' in labels and not menu
        age=s['frame']-since
        late=age>(45 if labels else 100)
        # The raw arrow sits above and left of the label of its tile.
        cur=s['cursor'] or ['',0,0]
        tile=[r for r in s['text'] if cur[0]=='P_cursor_00' and 20<=r[1]-cur[1]<=70 and 190<=r[2]-cur[2]<=240]
        calm=calm+1 if field(s) else 0
        key=None
        # A press during a menu animation can be ignored. Repeat it only while its own screen still shows.
        if age>=12 and again<2:
            if stage=='list' and menu and len(tile)==1 and tile[0][0]==target:key='A'
            elif stage=='back' and listed or stage=='field' and menu:key='B'
        if key:again+=1
        elif stage=='menu' and not menu and {'BAG','SAVE','TOWN MAP','OPTIONS','Quit'}<=set(labels):
            reason='The Pokemon tile is not on this menu.'
            key='B'
            stage='field'
        elif stage=='menu' and menu:
            goal=[r for r in s['text'] if r[0]==target][0]
            if len(tile)==1 and tile[0][0]==target:
                key='A'
                stage='list'
            elif len(tile)==1 and tile[0]!=came and moved<8:
                came=tile[0]
                moved+=1
                if abs(came[2]-goal[2])>100:key='UP' if came[2]>goal[2] else 'DOWN'
                else:key='LEFT' if came[1]>goal[1] else 'RIGHT'
            elif len(tile)>1 or late:
                reason='The menu cursor could not be placed on the Pokemon tile, so nothing was confirmed.'
                key='B'
                stage='field'
        elif stage=='list' and listed:
            used=[]
            found=[]
            for lv in sorted(levels,key=lambda r:r[2]):
                line=[r for r in rows if abs(r[2]-lv[2])<=8 and r[1]<lv[1]]
                numbers=sorted([r for r in line if r[0].isdigit()],key=lambda r:r[1])
                slash=[r for r in line if r[0]=='/']
                name=[r for r in rows if 40<=lv[2]-r[2]<=95 and r[1]<lv[1]]
                if len(numbers)!=2 or len(slash)!=1 or len(name)!=1:continue
                hp,top=[int(r[0]) for r in numbers]
                if hp>top:continue
                found.append(dict(name=name[0][0],level=int(lv[0][4:]),hp=hp,max_hp=top,status='unknown' if hp else 'fainted'))
                used.extend([lv,name[0],slash[0]]+numbers)
            unread=[r[0] for r in rows if r not in used]
            if seen==[found,sorted(unread)]:
                members=found
                if unread:reason='Some list text could not be matched to a full entry: '+', '.join(unread)
                key='B'
                stage='back'
            elif late and seen is not None:
                reason='The Pokemon list kept changing, so it was not read.'
                key='B'
                stage='back'
            if seen is None:late=False  # allow the second read even after a long opening
            seen=[found,sorted(unread)]
        elif stage=='list' and menu and late:
            reason='The Pokemon list did not open.'
            key='B'
            stage='field'
        elif stage=='back' and menu:
            key='B'
            stage='field'
        elif stage=='field' and calm>=2 and (age>=15 or not reason and not again):
            break
        if late and not key:break
        try:s=press(key) if key else screen()
        except RuntimeError as exc:
            # Keep a list that was already read. Without one the stop is reported as usual.
            if not members:raise
            stop=str(exc)
            break
        if key:since=s['frame']
    closed=field(s) and not stop
    if not members and not reason:
        reason='The X menu did not open.' if stage=='menu' else 'The Pokemon list could not be read.'
    if stop:reason=(reason+' The list was read, but closing stopped: '+stop+'. Further input may be refused until the next turn. Inspect the screen then.').strip()
    elif not closed:reason=(reason+' The field is not showing yet. Inspect the current screen.').strip()
    return dict(party=members,closed=closed,reason=reason)



def scene(max_frames=3000):
    """Follow a story scene: confirm finished speech pages and wait through silent gaps."""
    limit=max(1,min(6000,int(max_frames)))
    s=screen()
    start=s['frame']
    log=[]
    sent=None  # the page just confirmed
    pressed=0
    seen=None
    since=gap=start
    hud=None
    why='limit'
    for _ in range(20000):
        now=s['frame']
        lines=[t for t,x,y in sorted(s['text'],key=lambda r:(r[2],r[1]))]
        c=s.get('cursor')
        speech=bool(c and c[0] in ('L_cursor_00','P_cursor_00') and 1370<=c[1]<=1550 and c[2]>=970)
        battle=c and c[0] in ('L_cursor_00','P_cursor_00') and c[1]==1820 and 980<=c[2]<=1012
        question=any('?' in t and t.strip('? ') for t in lines)
        # Two pages in a row can have the same words, with a blank of only 3 frames between them.
        # A finished page still shown 48 frames after the input is confirmed again, a question never is.
        if lines!=sent or not question and now-pressed>=48:sent=None
        if lines:gap=now
        key=(lines,list(s['pos']))
        if key!=seen:seen,since,hud=key,now,None
        # Match battle_wait's 18 frames, with a fully drawn Y-Comm icon
        # throughout. The early game and hidden HUD retain the old timeout.
        if not s.pop('field_hud',False) or not field(s) or s.get('next_page') or s.get('item_receipt'):
            hud=None
        elif hud is None:hud=now
        quiet=s.pop('quiet_elapsed',False)
        if s.get('keyboard'):why='keyboard'
        elif s.get('moves') or s.get('hp_bar_percent') or battle or {'Fight','Run'}<=set(lines):why='battle'
        elif s.get('item_receipt'):why='item'
        elif 'Back' in lines or {'BAG','SAVE'}<=set(lines):why='menu'
        elif c and not speech:why='menu' if c[0]=='P_cursor_00' else 'choice'
        elif s.get('pending'):why='unreadable'
        elif now-start>=limit:why='limit'
        # Return before the inactivity limit of 210 unchanged frames stops the whole script.
        elif quiet or hud is not None and now-hud>=18:why='quiet'
        elif now-since>=170 or now-gap>=300:why='text' if lines else 'quiet'
        else:
            if s.get('next_page') and sent is None:
                r=advance(1)
                after=r['state']
                same=[t for t,x,y in sorted(after['text'],key=lambda r:(r[2],r[1]))]==lines
                if after.get('withheld'):s=screen()
                elif r['log']:
                    log.append(lines)
                    sent,s,pressed=lines,after,after['frame']
                elif not same or not after.get('next_page'):s=after
                elif question:
                    s,why=after,'question'
                    break
                else:
                    s=press('A')
                    log.append(lines)
                    sent,pressed=lines,s['frame']
            else:s=screen()
            continue
        break
    return dict(outcome=why,log=log,frames=s['frame']-start,state=s)




def move_slots(state):
    """The rows of the open move list from top to bottom, with slot 1 to 4, name, PP and height. Two rows may share a name."""
    names=state.get('moves') or {}
    counts=[r for r in state['text'] if r[1]>1600 and '/' in r[0] and r[0].replace('/','',1).isdigit()]
    rows=[]
    for label,x,y in sorted(state['text'],key=lambda r:r[2]):
        if label not in names or not 1400<x<1700:continue
        pp=[r[0] for r in counts if abs(r[2]-y)<=24]
        if len(pp)==1:rows.append(dict(slot=len(rows)+1,name=label,pp=pp[0],y=y))
    return rows


def full_slots(q):
    """move_slots() of a whole list: every label with its PP and no row missing between two others (rows stand 90 to 118
    apart, clean1). Otherwise empty."""
    rows=move_slots(q)
    labels=[r for r in q['text'] if 1400<r[1]<1700 and (r[0] in (q.get('moves') or {}) or r[0].startswith(('Max ','G-Max ')))]
    gaps=[b['y']-a['y'] for a,b in zip(rows,rows[1:])]
    if not rows or len(rows)!=len(labels) or (gaps and max(gaps)>=150):return []
    return rows


def whole_slots(s):
    """full_slots() of a list that reads the same twice, and the last screen."""
    for _ in range(4):
        rows=full_slots(s)
        s=wait(3)
        if rows and rows==full_slots(s):return rows,s
    return [],s


def max_move(name,slot=None):
    """Dynamax and use the Max Move in the slot of the base move name. On later Dynamaxed turns also give slot.
    Nothing is used when Dynamax is unavailable or the Max list cannot be verified. Targets stay open."""
    if not isinstance(name,str) or not name:
        raise ValueError('Give the exact base move name')
    if slot is not None and slot not in (1,2,3,4):
        raise ValueError('slot must be 1 to 4, counted from the top of the move list')
    menu=moves()
    s=menu['state']
    rows,s=whole_slots(s)
    if not rows:
        return dict(menu,outcome='unavailable')
    if not any(r['name'].startswith(('Max ','G-Max ')) for r in rows):
        base=rows
        found=[r for r in base if r['name']==name]
        if len(found)!=1 or found[0]['pp'].startswith('0/'):
            return dict(menu,outcome='unavailable',slots=base)
        if slot is not None and slot!=found[0]['slot']:
            return dict(menu,outcome='slot_mismatch',slots=base)
        slot=found[0]['slot']
        at=(s['cursor'] or [''])[0]
        if at!='Dynamax':
            if at not in s['moves']:
                return dict(outcome='cursor_changed',state=s,slots=base)
            s=press('LEFT')
            for _ in range(5):
                if (s['cursor'] or [''])[0]=='Dynamax' or not s.get('moves'):break
                s=wait(3)
        if (s['cursor'] or [''])[0]!='Dynamax':
            return dict(outcome='dynamax_unavailable',state=s,slots=base)
        s=press('A')
        since=s['frame']
        verified=False
        # Stay below the inactivity limit, which would end the whole script.
        for _ in range(30):
            rows=move_slots(s)
            verified=([r['pp'] for r in rows]==[r['pp'] for r in base]
                      and all(r['name'].startswith(('Max ','G-Max ')) for r in rows))
            if verified or s.get('keyboard') or s['frame']-since>=120:break
            s=wait(4)
        if not verified:
            return dict(outcome='not_verified',state=s,slots=rows,slot=slot)
    elif slot is None:
        # The Max list no longer shows the base names. Do not guess the row.
        return dict(menu,outcome='slot_needed',slots=rows)
    if slot>len(rows) or rows[slot-1]['pp'].startswith('0/') or not rows[slot-1]['name'].startswith(('Max ','G-Max ')):
        return dict(outcome='unavailable',state=s,slots=rows)
    want=rows[slot-1]
    if (s['cursor'] or [''])[0]=='Dynamax':
        s=press('RIGHT')
    for _ in range(len(rows)+1):
        cur=s['cursor'] or ['',0,0]
        if cur[0] not in s.get('moves',{}) or cur[2]==want['y']:break
        s=press('DOWN' if cur[2]<want['y'] else 'UP')
    s=screen()
    cur=s['cursor'] or ['',0,0]
    if move_slots(s)!=rows or cur[0]!=want['name'] or cur[2]!=want['y']:
        return dict(outcome='cursor_changed',state=s,slots=rows,slot=slot)
    s=press('A')
    since=s['frame']
    for _ in range(15):
        if not s.get('moves') or s['frame']-since>=60:break
        s=wait(3)
    if s.get('moves'):
        return dict(outcome='move_menu',state=s,slots=move_slots(s),slot=slot)
    return dict(battle_wait(),used=want['name'],base=name,slot=slot,slots=rows)

