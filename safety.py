"""Confirmation is bound to a visible, unambiguous row and its page."""
import re,time
class Stale(RuntimeError): pass
class ReturnField(RuntimeError): pass

def party_panel(rows):
    """Rows of the display-only party panel at the left: a level, its name above and any gained experience. Empty if anything else is there."""
    side=[r for r in rows if r[1]<600 and r[2]<880]
    levels=[(x,y) for t,x,y in side if re.fullmatch(r'Lv\. \d+',t)]
    for t,x,y in side:
        if (x,y) in levels:continue
        if any(40<=x-a<=70 and 50<=b-y<=75 or re.fullmatch(r'\+\d+',t) and x>a and abs(y-b)<=12 for a,b in levels):continue
        return []
    return side if levels else []

def message(s):
    """The arrow belongs to the page, not to a selectable row."""
    c=s.get('cursor')
    if not c or c[0] not in ('L_cursor_00','P_cursor_00') or any(s.get(k) for k in ('keyboard','pending','moves')):return
    x,y=c[1:3]
    if x==1820 and 980<=y<=1012:box='battle'
    elif 1370<=x<=1550 and 970<=y<=1040:box='speech'
    elif x==1852 and 963<=y<=987:box='bag'
    else:return
    rows=[]
    # Level-ups and learned moves show the party beside the page. Its rows are not selectable while the page arrow is shown.
    panel=party_panel(s['text']) if box=='battle' else []
    # An item's result page lies over the open Bag. The rows behind it are not selectable while its arrow is shown.
    over=box=='bag' and {'YOUR MONEY','Back'}<={t for t,_,_ in s['text']} and not choices(s)
    for row in s['text']:
        if row in panel:continue
        t,u,v=row
        if v>=880 and (900<=u<=1020 if box!='bag' else u==1412):
            rows.append((v,t))
        elif over:continue
        elif box=='speech' and 480<=u<=640 and 790<=v<=850:rows.append((v,t))
        elif box=='battle' and (v<180 or (u<490 and v>=880)):continue
        else:return
    if rows and any(v>=880 for v,t in rows):return box,tuple(t for v,t in sorted(rows))

def side_by_side(s):
    """Where the cursor stands among Yes and No shown on one row, as on the new game's last check: (options,index)."""
    c=s.get('cursor')
    if not c or c[0] not in ('Yes','No'): return
    row=sorted((u,t) for t,u,v in s['text'] if v==c[2] and t in ('Yes','No'))
    if sorted(t for _,t in row)==['No','Yes'] and (c[1],c[0]) in row:
        return tuple(t for _,t in row),row.index((c[1],c[0]))

def give_target(s):
    """The party row under the Bag's question which member gets the item to hold: (member's index, name). None unless the
    whole question is written, the Bag's own labels are visible and the cursor is on exactly one party row."""
    import menus
    c=s.get('cursor')
    if not c or any(s.get(k) for k in ('keyboard','pending','moves')):return
    names={t for t,_,_ in s['text']}
    if not {'YOUR MONEY','Confirm','Back'}<=names or {t.casefold().strip() for t in names}&{'yes','no','cancel'}:return
    if menus.said(s)!='Which Pok\u00e9mon do you want to give this item to?' or not menus.near(c[1],363):return
    at=[i for i,p in enumerate(menus.team(s)) if p['name']==c[0] and p['y']==c[2]]
    if len(at)==1:return at[0],c[0]

def selection(s):
    # A dialogue choice has a right-hand list and a question or speaker below.
    c=s.get('cursor')
    # The Bag's number box has no cursor: the complete box with its number is what A confirms. The device side asks here
    # before it writes an A. Which script may send that A is decided in Game.action.
    if not c:
        amount=use_quantity(s)
        return ('quantity',tuple(sorted(map(tuple,s['text']))),amount) if amount else None
    if not c or s.get('pending') or s.get('moves') or s.get('keyboard'):return
    label,x,y=c
    # A sale quotes its price over the Bag instead of the dialogue box.
    # Bind all the item rows and the amount as well as both answer rows.
    if x==1713 and (label,y) in (('Yes',729),('No',789)):
        rows=tuple(sorted(map(tuple,s['text'])))
        answer=sorted((v,t) for t,u,v in rows if abs(u-x)<30 and v<860)
        prices=[t for t,u,v in rows if (u,v)==(318,478)]
        if (answer==[(729,'Yes'),(789,'No')] and ('PURCHASE PRICE',296,415) in rows
                and len(prices)==1 and ('I can pay you '+prices[0]+'.',1412,908) in rows
                and ('Would that be OK?',1412,968) in rows):
            return ('choice',rows,('Yes','No'),int(label=='No'))
    pair=side_by_side(s)
    if pair:
        prompt=sorted((v,t) for t,u,v in s['text'] if 900<=u<=1020 and v>=880)
        return ('choice',tuple(t for _,t in prompt),*pair) if prompt else None
    # The party stands at the left while the Bag asks who gets an item to hold. The device side asks here before it writes
    # an A. Which script may send that A is decided in Game.action.
    member=give_target(s)
    if member:return ('member',tuple(sorted(map(tuple,s['text']))),member)
    if x<1100 or y>=860:return
    options=sorted((v,t) for t,u,v in s['text'] if abs(u-x)<30 and v<860)
    prompt=sorted((v,t) for t,u,v in s['text'] if 900<=u<=1020 and v>=880 or 480<=u<=640 and 790<=v<=850)
    # Long labels widen the box to the left. Accept that only under a visible
    # question in the dialogue box, so other lists keep the narrower limit.
    if x<1350 and not any(900<=u<=1020 and v>=880 and '?' in t for t,u,v in s['text']):return
    if len(options)>=2 and prompt and (y,label) in options:
        return ('choice',tuple(t for _,t in prompt),tuple(t for _,t in options),options.index((y,label)))

def title_arrow(s):
    """The coloured arrow bounces above its title. Return its name and the position of that title, or None if unclear."""
    c=s.get('cursor')
    if not c or not str(c[0]).startswith('P_cursor_color_'):return
    below={(u,v) for t,u,v in s['text'] if abs(u-c[1])<=60 and 30<=v-c[2]<=65}
    if len(below)==1:return (c[0],*below.pop())

def bobbing(p,q):
    """The same arrow at another point of its bounce, not at another cell. The plain one was seen up to 6 px and the coloured one up to 9 px
    from where it was on a standing page; the shortest real step is 50 px (all runs of 12-29 and 12-30)."""
    side=26 if p and p[0]=='P_cursor_00' else 2 if p and str(p[0]).startswith('P_cursor_color_') else -1
    return bool(p and q and p[0]==q[0] and abs(p[1]-q[1])<=side and abs(p[2]-q[2])<=12)

def token(s):
    page=message(s)
    if page:return ('message',page)
    choice=selection(s)
    if choice:return choice
    return (tuple(sorted(map(tuple,s['text']))),title_arrow(s) or tuple(s.get('cursor') or ()),s.get('keyboard'),s.get('pending'),tuple(sorted(s.get('moves',{}).items())))

def asks(t):
    """A text with a question in it. "???" alone is a name or a level the game keeps back (Slumbering Weald, 12-29)."""
    return '?' in t and bool(t.strip('? '))

def icons(s):
    """The drawn icon labels of the X main menu while its arrow points at one of them, otherwise empty. Early menus have no BAG."""
    if any(s.get(k) for k in ('keyboard','pending','moves')) or not {'SAVE','OPTIONS','Quit'}<={t for t,_,_ in s['text']}:return []
    import menus
    return [r for r in s['text'] if r[2]<800] if menus.tile(s) else []

def hint(s):
    """The travel hint under the X main menu's icons. It is no question, even with a question mark. None if unclear."""
    if not any(t=='Check map' for t,_,_ in s['text']) or not icons(s):return
    rows=[r for r in s['text'] if 900<=r[1]<=1020 and 880<=r[2]<1040]
    return rows[0] if len(rows)==1 else None

def quantity(s):
    """The shop's box for the number to buy: its question, an item, a count and a total that agree. A confirms the number and
    the game asks Yes/No afterwards. None on any other page, also while that Yes/No question is still opening."""
    if s.get('cursor') or any(s.get(k) for k in ('keyboard','pending','moves','next_page')):return
    rows=s['text']
    names={t for t,_,_ in rows}
    if not {'YOUR MONEY','Confirm','Quit'}<=names or {t.casefold().strip() for t in names}&{'yes','no'}:return
    asked=[t for t,x,y in rows if 900<=x<=1020 and y>=880]
    if len(asked)!=1 or not re.match(r'^(so )?how many\b',asked[0].casefold()) or not asked[0].strip().endswith('?'):return
    def number(t):
        t=t.lstrip('\ue300').strip().replace(',','')
        return int(t) if len(t)<=10 and t.isascii() and t.isdigit() else None
    titles=[t for t,x,y in rows if 900<=x<=1020 and 800<=y<880]
    signs=[(x,y) for t,x,y in rows if t=='\u00d7' and y<800]
    if len(titles)!=1 or len(signs)!=1:return
    left,level=signs[0]
    box=[number(t) for x,t in sorted((x,t) for t,x,y in rows if y==level and x>left)]
    prices=[number(t) for n,_,v in rows if n==titles[0] and v<800 for t,x,y in rows if y==v and x>1600]
    if len(box)==2 and all(box) and len(prices)==1 and prices[0] and box[0]*prices[0]==box[1]:return titles[0],box[0],box[1]

def use_quantity(s):
    """The Bag's box for the number to use: (item, count, owned). The game uses the items right after A, so only an explicit
    A may confirm it and choices() stays true. None unless the question, the item's row and one number box are all visible."""
    if s.get('cursor') or any(s.get(k) for k in ('keyboard','pending','moves','next_page')):return
    rows=s['text']
    names={t for t,_,_ in rows}
    if not {'YOUR MONEY','Confirm','Back'}<=names or {t.casefold().strip() for t in names}&{'yes','no'}:return
    # The question takes one or two lines with the same left edge.
    starts=[x for t,x,y in rows if 880<=y<1040 and t.casefold().startswith('how many ')]
    if len(starts)!=1:return
    asked=' '.join(t.strip() for y,t in sorted((y,t) for t,x,y in rows if x==starts[0] and 880<=y<1040))
    if not re.fullmatch(r'how many [^?]+ do you want to use\?',asked.casefold()):return
    titles=[t for t,x,y in rows if 900<=x<=1100 and 800<=y<880]
    if len(titles)!=1:return
    signs=[(x,y) for t,x,y in rows if t=='\u00d7' and y<800]
    def number(x,y):
        found=[t for t,u,v in rows if v==y and u>x]
        return int(found[0]) if len(found)==1 and re.fullmatch('[0-9]{1,3}',found[0]) else None
    listed=[(x,y) for t,u,v in rows if t==titles[0] and v<800 for x,y in signs if y==v and x>u]
    if len(listed)!=1:return
    box=[(x,y) for x,y in signs if x!=listed[0][0]]
    if len(box)!=1:return
    count,owned=number(*box[0]),number(*listed[0])
    if count and owned and count<=owned:return titles[0],count,owned

def choices(s) -> bool:
    # A name or level can be ???. Question marks in the dialogue box itself still count.
    asked=[r for r in s['text'] if r[0].casefold().strip() in ('yes','no','cancel','buy','sell','switch','send to a box')
           or asks(r[0]) or (900<=r[1]<=1020 and r[2]>=880 and '?' in r[0]) or 'about to send' in r[0].lower()]
    return bool(asked) and asked!=[hint(s)] and not quantity(s)

def same_page(game,s,seen,left=None):
    """Look again, without input, until the page in seen is readable in full and its cursor is off the row left.

    Blank and half drawn reads of that page are waited out. Any row that was not on it ends the wait at once.
    Returns the last state and whether the page is back."""
    begin=s['frame']
    page=set(map(tuple,seen['text']))
    # Every look takes at least 3 frames, so 40 looks bound the wait even if the frame counter stands still.
    for _ in range(40):
        shown=set(map(tuple,s['text']))
        if s.get('keyboard') or s.get('pending') or not shown<=page: return s,False
        c=s.get('cursor')
        if shown==page and c and c[0]!=left and any(t==c[0] and v==c[2] for t,u,v in shown): return s,True
        # Count real frames, reads included, and stay below the 210 frame limit of Progress.check.
        steady=getattr(getattr(game,'progress',None),'frame',None)
        if s['frame']-begin>=60 or steady is not None and s['frame']-steady>=150: return s,False
        game.frames(3)
        s=game.read()
    return s,False

def pick_icon(game,label,s):
    """Move the X main menu's arrow to the named icon, one checked step at a time, and confirm it once."""
    import menus
    blank=lambda q:not q['text'] and not any(q.get(k) for k in ('cursor','pending','keyboard'))
    for _ in range(12):
        grid=icons(s)
        goal=[r for r in grid if r[0]==label]
        if len(goal)!=1 or choices(s):break
        here=menus.tile(s)
        _,u,v=goal[0]
        if here[0]==label:key='A'
        elif abs(v-here[2])>100:key='DOWN' if v>here[2] else 'UP'
        else:key='RIGHT' if u>here[1] else 'LEFT'
        s=game.action('press',key,expected={'token':token(s)})
        sent=not s.get('withheld')
        # The menu can blink, and it can react late. Look again without input, never press the same step twice.
        same=lambda q:bool(icons(q)) and menus.tile(q)==here
        begin=s['frame']
        for _ in range(15):
            if not (blank(s) or sent and same(s)) or s['frame']-begin>=45:break
            game.frames(3)
            s=game.read()
        if blank(s) or sent and same(s):break
        if sent and key=='A':return dict(outcome='changed',state=s)
    return dict(outcome='inspect',state=s)

def pick(game,label,price=None):
    s=game.read()
    # The first sample can be a gap in the menu drawing (duoair1/a 77).
    # No input until the row is actually visible and checked again by action().
    if not s['text'] and not any(s.get(k) for k in ('cursor','pending','keyboard')):
        game.frames(3)
        s=game.read()
    if icons(s):
        if price is not None:return dict(outcome='inspect',state=s)
        return pick_icon(game,label,s)
    first=set(map(tuple,s['text']))
    for _ in range(10):
        if s.get('keyboard') or s.get('pending') or not s.get('cursor'): break
        cur,x,y=s['cursor']
        across=label in ('Yes','No') and bool(side_by_side(s))
        rows=[(t,u,v) for t,u,v in s['text'] if (v==y if across else abs(u-x)<=35)]
        matches=[(u,v) for t,u,v in rows if t==label]
        if len(matches)!=1 or not any(t==cur and v==y for t,u,v in rows): break
        if price and not any(t==price and abs(v-y)<24 for t,u,v in s['text']) and cur==label: break
        u,v=matches[0]
        key='A' if cur==label else ('RIGHT' if u>x else 'LEFT') if across else ('DOWN' if v>y else 'UP')
        before=token(s)
        seen=s
        s=game.action('press',key,expected={'token':before,'row':(label,u,v)}
                      if key=='A' and set(map(tuple,s['text']))<=first else {'token':before})
        if s.get('withheld'):
            # Nothing was pressed. Go on only if the very same page is shown again.
            s,back=same_page(game,s,seen)
            if not back: break
            continue
        if key=='A':
            if before==token(s): break
            return dict(outcome='changed',state=s)
        if before==token(s) or not s.get('cursor') or s['cursor'][0]==cur:
            # The cursor can move late or be unreadable. Never press again before it has left the row.
            s,moved=same_page(game,s,seen,cur)
            if not moved: break
    return dict(outcome='inspect',state=s)

def unfinished(s):
    """A speech line without its arrow takes no input yet. The game is still timing it, for example an item jingle."""
    if s.get('cursor') or any(s.get(k) for k in ('keyboard','pending','moves','hp_bar_percent')):return False
    return any(900<=x<=1020 and y>=880 for _,x,y in s['text'])

def idle(s):
    """Nothing on screen takes an input: a fade, a battle animation or a silent scene."""
    return not any(s.get(k) for k in ('text','cursor','moves','keyboard','pending'))

def no_field(s):
    """A blank screen without a field position, as in battles: all zero or near (20000,20000)."""
    p=s.get('pos')
    return idle(s) and bool(p) and None not in p and (not any(p) or all(abs(p[i]-20000)<=1000 for i in (0,2)))

def watching(s):
    """A battle playing itself out: the HP bars are up, nothing takes an input and there is no field."""
    p=s.get('pos')
    return (bool(s.get('hp_bar_percent')) and not any(s.get(k) for k in ('cursor','moves','keyboard','pending'))
            and bool(p) and None not in p and (not any(p) or all(abs(p[i]-20000)<=1000 for i in (0,2))))

def patience(s):
    """(game frames, seconds) one unchanged screen may last."""
    # Recorded silent turns ran to 1150 frames, and a script stopped in one has nothing to respond to.
    # A blank field keeps the short limit: it is also what a walk against a wall looks like.
    if no_field(s):return 1200,48
    # An item's animation held the same words and bars for over 260 frames (lane b, item1).
    if watching(s):return 600,20
    return (240,8) if unfinished(s) else (210,7)

class Progress:
    def __init__(self):
        self.key=None
        self.since=0
        self.at=time.monotonic()
    def restart(self,s):
        """An input was sent. Only time after it counts as steady. The wait limit itself is not reset."""
        self.since=s.get('frame',0)
    def age(self,s):
        """Frames this same screen has been seen unchanged since the last input. 0 if it is not the last checked screen."""
        if self.key!=(token(s),s.get('pos'),s.get('hp_bar_percent')):return 0
        return max(0,s['frame']-max(self.frame,self.since))
    def check(self,s):
        key=(token(s),s.get('pos'),s.get('hp_bar_percent'))
        now=time.monotonic()
        if self.key!=key:
            self.key,self.at,self.frame=key,now,s['frame']
            return
        # Item jingles hold the arrow back for about 235 frames.
        frames,seconds=patience(s)
        drawn=s['frame']-self.frame
        # A busy PC draws fewer frames a second: the wall clock counts only once the game had the frames of that
        # time (30 a second), or when it drew none at all. The same rule as device.overdue; this file may be the engineer's.
        if now-self.at>=seconds and (drawn<=0 or drawn>=seconds*30) or drawn>=frames:
            raise Stale('No new position, menu, HP or message. Inspect the current screen.')
