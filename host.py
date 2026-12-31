"""Player commands. Loaded from a reviewed snapshot in the isolated turn worker."""
import contextlib, io, json, math, re, time
from pathlib import Path
import toolkit, extensions
import guard, battle, safety, travel, capture, nextscreen, menus

class ItemFound(Exception):
    """Ends the pocket search with the Bag still open on the wanted item."""

def bag_names(s):return [t for t,x,y in s['text'] if menus.near(x,1238,4) and 200<y<840]

def bag_page(s):
    """An open Bag list in the field. Key Items have no counts, so menus.kind() does not name that pocket."""
    k=menus.kind(s)
    if k or any(s.get(n) for n in ('hp_bar_percent','keyboard','pending','moves')):return k=='bag' and bool(menus.pocket(s))
    names={t for t,_,_ in s['text']}
    return bool({'YOUR MONEY','Back','Favorite','Confirm'}<=names and not names&{'Lv.','Use this item','Cancel','Sell','Give to a Pokémon'}
        and menus.pocket(s) and menus.pointed(s) and bag_names(s) and not menus.stock(s) and menus.team(s) and not menus.said(s)
        and toolkit.field(dict(s,text=[],cursor=None)))

def bag_look(game,test,frames=90):
    """The Bag list once two reads in a row agree and test holds. A page between two drawings can lack rows.
    When the time is over: the list as it is if it agrees with the read before, else None."""
    start=game.s.frame()
    old=None
    while True:
        s=game.read()
        now=(menus.pocket(s),menus.pointed(s),bag_names(s),menus.stock(s)) if bag_page(s) else None
        same=bool(now) and now==old
        if same and test(s):return s
        if s['frame']-start>frames:return s if same else None
        old=now
        game.frames(2)

def bag_open(game,s):
    """Open the Bag on whichever pocket was saved. menus.open_page() waits for a pocket with counts."""
    if menus.kind(s)=='field':
        pos=s['pos']
        game.frames(6)
        s=game.read()
        if menus.kind(s)!='field' or s['pos']!=pos:raise menus.Halt('The character is moving or the screen changed. Nothing was pressed')
        s=menus.press(game,s,'X',lambda v:menus.kind(v)=='menu')
    if menus.kind(s)=='menu':
        goal=next((r for r in s['text'] if r[0]=='BAG'),None)
        if not goal:raise menus.Halt('BAG is not in the menu',True)
        def way(v):
            x,y=menus.tile(v)[1:]
            return ('UP' if y>goal[2] else 'DOWN') if abs(y-goal[2])>100 else 'LEFT' if x>goal[1] else 'RIGHT'
        s=menus.travel_to(game,s,'BAG',way)
        # The game can drop an A on a menu only just shown. Again only while that menu is still there.
        for _ in range(2):
            menus.tap(game,s,'A')
            now=bag_look(game,lambda v:True,75)
            if now:return now
            now=menus.until(game,lambda v:True,0)
            if now is None or menus.mark(now)!=menus.mark(s):break
            s=now
        raise menus.Halt('A did not open the Bag')
    s=bag_look(game,lambda v:True)
    if not s:raise menus.Halt('The Bag list is not readable')
    return s

def bag_turn(game,s,key,test):
    """One direction, again only if the same list stayed. None if it stayed after two presses that were sent.
    Short waits: an unchanged screen may only last 210 frames, ignored presses included."""
    sent=0
    for _ in range(5):
        check=game.action('press',key,expected={'token':safety.token(s)})
        if not check.get('withheld'):sent+=1
        now=bag_look(game,test,20) or bag_look(game,lambda v:True)
        if not now:raise menus.Halt('The Bag list is no longer readable')
        if test(now):return now
        if sent==2:return
        s=now
    raise menus.Halt('The Bag list changed before the input',True)

def find_pocket(game,item,s,out):
    """Look through every pocket, the open one first. Raises ItemFound with the item in the visible list."""
    s=bag_open(game,s)
    seen=out['items']={}
    def look(v):
        rows=menus.stock(v)
        seen.setdefault(menus.pocket(v),{}).update({n:c for n,c,_ in rows} if rows else {n:None for n in bag_names(v)})
        if any(menus.plain(r[0])==menus.plain(item) for r in rows):raise ItemFound()
    while menus.pocket(s) not in seen:
        here=menus.pocket(s)
        look(s)
        # Seven rows fit. Key Items have no counts and are never used through use_item: that long list is not walked through.
        if menus.stock(s) and len(bag_names(s))>=7 and menus.pointed(s) in bag_names(s):
            for key in ('DOWN','UP'):  # UP only if the list ended without going round
                passed={menus.pointed(s)}
                while True:
                    at=menus.pointed(s)
                    now=bag_turn(game,s,key,lambda v:menus.pocket(v)==here and menus.pointed(v)!=at)
                    if not now:break
                    s=now
                    look(s)
                    if menus.pointed(s) in passed:break
                    passed.add(menus.pointed(s))
                if now:break
        now=bag_turn(game,s,'RIGHT',lambda v:menus.pocket(v)!=here)
        if not now:break
        s=now
    # The Bag is closed from a pocket which menus.close() knows.
    for _ in range(2):
        if menus.kind(s)=='bag':break
        here=menus.pocket(s)
        s=bag_turn(game,s,'RIGHT',lambda v:menus.pocket(v)!=here) or s
    raise menus.Halt(f'{item} was not found in any Bag pocket with usable items',True)

def den_choice(text):
    """The two rows after a Max Raid: Catch and Don't Catch."""
    rows=[r for r in text if r[1]==1720 and (r[0]=='Catch' or r[0].startswith('Don') and r[0].endswith('t Catch'))]
    return rows if len(rows)==2 else None

def describe(panes, cursor, pos, frame):
    text=[]
    bubbles=[]
    popup=[]
    for p in panes:
        if not toolkit.visible(p): continue
        raw=re.sub(r"\x10\x02..","",p["text"],flags=re.S)
        line=re.sub(r"[\x00-\x09\x0b-\x1fĔ＀]", "", raw).strip()
        if line:
            row=[line,p["x"],p["y"]]
            if (p.get('of'),p.get('name')) in (('N_window_x1','T_00'),('N_window_x2','T_01')): bubbles.append(row)
            else:
                text.append(row)
                if p.get('of')=='N_textParent':popup.append(row)
    buttons={"L_button_battle":"Fight","L_button_pokemon":"Pokémon","L_button_bag":"Bag","L_button_escape":"Run"}
    commands=[[buttons[v["name"]],v["x"],v["y"]] for v in panes if v.get('of')=="command" and v.get("name") in buttons and v["alpha"]]
    text.extend(commands)
    bars={}
    for v in sorted(panes,key=lambda p:p.get("x",0)):
        if v.get("name")!="L_gauge_HP" or not v["w"]: continue
        fill=next((x for x in panes if x.get("name")=="P_body_00" and abs(x["y"]-v["y"])<3 and abs(x["x"]-v["x"])<=v["w"]/2+1 and x['h']==v['h']),None)
        if fill:
            side="opponent" if v["y"]<540 else "own"
            if side in bars: side+=f"@{v['x']},{v['y']}"
            bars[side]=round(100*fill["w"]/v["w"],1)
    # The draw order varies between reads. Skip arrows parked below the screen and prefer the arrow of an open submenu.
    arrows=[p for p in panes if p.get('name','').startswith('P_cursor') and p['alpha'] and p['w']>4 and p['y']<1080]
    pointer=next((p for p in arrows if p.get('of')=='N_curosr_pos_00'),arrows[0] if arrows else None)
    if cursor and cursor['name'].startswith('P_cursor') and cursor['y']>=1080:cursor=None
    moves=[[re.sub(r"[\x00-\x1f]", "", v["text"]),v["x"],v["y"]] for v in panes if v.get('of')=="N_keyselect_00" and v.get("name")=="T_name_00" and v["alpha"]]
    pp={y:t for t,x,y in text if x>1600 and re.fullmatch(r"\d+/\d+",t)}
    catalog=toolkit.move_rows(moves,pp.copy())
    if (commands or moves) and pointer and pointer.get("of")=="N_keep_00":
        middle=pointer["y"]+pointer["h"]/2
        # The side button has its own column. It is not the nearest move by height.
        if moves and 1040<=pointer['x']<=1120 and abs(middle-940)<=12:
            label,x,y='Dynamax',1040,940
        else:
            label,x,y=min(moves or commands,key=lambda row:abs(row[2]-middle))
        if sum(t==label for t,_,_ in moves)>1:
            # Several base moves can share a Max name but have different PP.
            catalog.update(toolkit.move_rows([[label,x,y]],pp))
        cursor=dict(name=label,x=x,y=y)
    elif pointer and (not cursor or cursor['name']!='L_cursor_00'):
        # The move replacement pointer is on the left, level with the
        # move name. Generic row matching picks the stat on the right.
        skills=[p for p in panes if p.get('name')=='T_skill_name_00' and
                p.get('of')=='N_unset_00' and toolkit.visible(p)]
        if (not popup and len(arrows)==1 and pointer.get('of')=='N_keep_00'
                and 80<=pointer['x']<=150 and pointer['h']==124
                and sorted((p['x'],p['y']) for p in skills)==
                    [(288,139),(288,245),(288,351),(288,457),(328,563)]
                and not safety.choices(dict(text=text,cursor=None))):
            matches=[r for r in text if r[1] in (288,328) and r[2]==pointer['y']+62]
            same=matches[0] if len(matches)==1 else None
        elif den_choice(text):
            # Here too the arrow stands 62 px above its row (877 and 962 for 939 and 1024). By height alone the lower place was read
            # as the row above it: "Don't Catch" passed for "Catch", and the rules kept refusing it (clean7 b, 201 to 206).
            matches=[r for r in den_choice(text) if abs(r[2]-pointer['y']-62)<=12]
            same=matches[0] if len(matches)==1 else None
        elif popup and pointer.get('of')=='N_curosr_pos_00':
            same=toolkit.pointer_row(popup,pointer['x'],pointer['y'])
        else:
            same=toolkit.party_row(text,pointer["x"],pointer["y"]+pointer.get("h",0)/2) or toolkit.pointer_row(text,pointer["x"],pointer["y"])
        if same:
            label,x,y=same
            cursor=dict(name=label,x=x,y=y)
        else: cursor=pointer
    elif cursor and cursor["name"].startswith("L_loading"): cursor=None
    # A button of the Yes/No pair goes by the word written on it.
    if cursor and cursor['name'].startswith('L_yesno'):
        same=[r for r in text if abs(r[1]-cursor['x'])<=12 and abs(r[2]-cursor['y'])<=12]
        if len(same)==1:cursor=dict(name=same[0][0],x=same[0][1],y=same[0][2])
    receipt={p.get('name') for p in panes if p.get('kind')=='text' and p.get('alpha') and p.get('text')}=={'T_item_name_00','T_item_description_00'} and all(y>=880 for _,x,y in text)
    # Prefer the actual page arrow to its animated child.
    anchor=next((p for p in panes if p.get('name')=='L_cursor_00' and p['alpha'] and (
        p.get('of') in ('N_inout_01','N_inout_alpha_00') or
        # On a machine page the moving child overlaps Accuracy and PP.
        (p.get('of')=='pos' and (p['x'],p['y'])==(1852,975) and not popup
         and {'TMs','YOUR MONEY','Back'}<={t for t,_,_ in text}))),None)
    if anchor and safety.message(dict(text=text,cursor=[anchor['name'],anchor['x'],anchor['y']])):cursor=anchor
    return dict(frame=frame,**(dict(item_receipt=True) if receipt else {}),**(dict(bubbles=bubbles) if bubbles else {}),**(dict(moves=catalog) if catalog else {}),**(dict(hp_bar_percent=bars) if bars else {}),pos=[round(x) if math.isfinite(x) else None for x in pos],
                text=text,cursor=[cursor[k] for k in ("name","x","y")] if cursor else None)

def crash(exc):
    """Name the tool function an exception escaped from. None for the player's own script and refused arguments."""
    if isinstance(exc,(ValueError,guard.NotAllowed,SyntaxError)):return
    # A library error belongs to whichever of the two called the library.
    last=None
    tb=exc.__traceback__
    while tb:
        code=tb.tb_frame.f_code
        if code.co_filename in ('<code>','<toolkit>') or Path(code.co_filename).resolve().parent==Path(__file__).resolve().parent:last=code
        tb=tb.tb_next
    if last and last.co_filename!='<code>':return f'{type(exc).__name__} at {Path(last.co_filename).name} {last.co_name}'

def signature(state):
    return state["pos"],state["text"],state["cursor"]

from device import Device,pad_steps,events as device_events,ROOT,TEXT,KBD,LIMIT
def events(since):return device_events(since,ROOT)

# Bars are read on every frame they are shown.
BASELINE=3600

def hp_changes(since):
    """Only the HP readings after a frame that differ from the previous reading of the same side."""
    last={}
    changes=[]
    # Earlier readings are the baseline, so a change right at the start of a command is kept.
    # Not from the first frame: the record of a day no longer fits through the device stream.
    for f,sides in events(max(-1,since-BASELINE))[1]:
        new={k:v for k,v in sides.items() if k in last and last[k]!=v}
        last.update(sides)
        if new and f>since:changes.append([f,new])
    return changes

def arrow(state):
    if (safety.message(state) or (None,))[0] in ('speech','battle'):return True
    c=state['cursor']
    return bool(c and c[0]=='L_cursor_00' and 1370<=c[1]<=1550 and c[2]>=970 and not any(x>1550 for _,x,_ in state['text'])
                and any(900<=x<=1000 and y>=890 for _,x,y in state['text']))

def same_view(a,b):
    """Nothing moved between two looks. The arrow may bob inside its own cell."""
    if any(a.get(k)!=b.get(k) for k in ('pos','hp_bar_percent','moves','keyboard')) or sorted(map(tuple,a['text']))!=sorted(map(tuple,b['text'])):return False
    p,q=a.get('cursor'),b.get('cursor')
    if p and q and safety.title_arrow(a) and safety.title_arrow(a)==safety.title_arrow(b) or safety.bobbing(p,q):return True
    return p==q

class Game(Device):
    protect=False
    using_item=False
    swapping=False
    steady=None  # the last settled screen, until an input or a wait
    shown=None  # the screen the player was last sent
    last_press=None  # (a direction in the Bag's number box, inputs so far)
    deliberate=False  # the next A answers a question the player has seen
    def __init__(self,s):
        super().__init__(s)
        self.log=[]
        self.dialogue=False
        self.cut=[]
        self.quick=None

    def raw(self):
        args=self.sense()
        self.visible=args[0]
        state=describe(*args)
        # Only scene's internal screen reads need this marker. The visible list
        # already excludes panes with a hidden ancestor. Ignore fades and slides.
        if self.in_scene and toolkit.field(state) and any(
                p.get('name')=='P_icon_00' and p.get('of')=='N_app_00'
                and (p['x'],p['y'],p['alpha'])==(46,1034,255) for p in self.visible):
            state['field_hud']=True
        return state

    in_scene=False

    def frames(self,n):
        self.steady=None
        super().frames(n)

    def send(self,*args):
        self.steady=None
        super().send(*args)

    trust=False  # the next read may take a screen that is still the settled one
    def read(self):
        again,self.trust=self.trust,False
        state=self.raw()
        self.progress.check(state)
        old,self.steady=self.steady,None
        if again and old and same_view(old,state):
            # Already watched until it settled, and nothing was done since. One fresh look is enough.
            state.update({k:old[k] for k in ('stats_panel','next_page') if k in old})
            self.steady=state
            return state
        if self.quick and self.quick.immediate(state) and not self.keyboard():
            import swift
            return swift.finish(self,state)
        start=since=state['frame']
        prior=None
        spot=None
        blank=None
        while not self.keyboard():
            if self.quick and self.quick.immediate(state):
                import swift
                return swift.finish(self,state)
            if not state['text']:
                if blank is None: blank=state['frame']
                # A menu can be unreadable for a few frames. Do not bind a navigation input to that gap.
                grace=16 if getattr(self,'checking_button',False) or getattr(self,'last_menu',False) else 4
                if state['frame']-blank>=grace: break
                self.frames(1)
                state=self.raw()
                continue
            blank=None
            lines=sorted(x[0] for x in state['text'])
            # The X menu and the Pokemon list show no running text. Their arrow only bobs in place, a larger step is a move.
            cur=state['cursor']
            menu=bool(cur and cur[0]=='P_cursor_00') and ({'BAG','SAVE','Quit'}<=set(lines) or {'Back','/'}<=set(lines) and any(x.startswith('Lv. ') for x in lines))
            if lines!=prior or menu and (not spot or max(abs(cur[1]-spot[1]),abs(cur[2]-spot[2]))>40):
                since=state['frame']
                prior=lines
                spot=cur if menu else None
                # A message can come and go within one read. Unrecorded, the blanks around it looked like one still screen.
                self.progress.check(state)
            dialog=any(900<=x<=1000 and y>=890 for _,x,y in state['text'])
            if state['frame']-since >= (3 if menu or arrow(state) or battle.dialog(state) else 18 if dialog else 9):
                if battle.stats(state): state['stats_panel']=True
                if arrow(state): state['next_page']=True
                break
            if state['frame']-start>=210:
                state['text']=[]
                state['pending']=True
                break
            self.frames(1)
            state=self.raw()

        if self.keyboard():
            state=toolkit.keyboard_view(state,self.keyboard())
        self.progress.check(state)
        self.last_menu=bool(state['text'] and state.get('cursor') and not safety.message(state))
        travel.track(state)
        # Never a dialogue page: options can follow its arrow, and the second look is what catches them (hour5 turn 69).
        shown={t for t,_,_ in state['text']}
        if not state.get('pending') and not state.get('keyboard') and not state.get('next_page') and (not shown or shown&{'Back','Quit'}):
            self.steady=dict(state)
        return state

    def shown_page(self,s):
        """Whether this is still the page of the picture the player answered to. Options that opened since make it another one."""
        old=self.shown
        if not isinstance(old,dict) or not old.get('text') or s.get('pending') or s.get('keyboard'):return False
        if sorted(map(tuple,old['text']))!=sorted(map(tuple,s['text'])):return False
        p,q=old.get('cursor'),s.get('cursor')
        return p is None and q is None or bool(p and q and p[0]==q[0] and abs(p[1]-q[1])<=26 and abs(p[2]-q[2])<=12)

    def helper_row(self,s):
        """Whether use_item() or swap() may confirm the chosen row here. Both pages carry a question the guard would stop at."""
        kind=menus.kind(s)
        if self.swapping:return kind=='lifted'
        return bool(self.using_item and (kind=='target' or kind=='item' and s['cursor'][0]=='Use this item'))

    def helper_screen(self,s):
        """The second look of a helper can catch its page half drawn on a full PC. Look again, without input, while it is unreadable."""
        for _ in range(4):
            if not (self.using_item or self.swapping) or menus.kind(s):break
            self.frames(3)
            s=self.read()
        return s

    def action(self,name,*args,expected=None,steady=False):
        self.deliberate=False
        self.checking_button=name=='press' and (expected is not None or args[0].upper() in ('LEFT','RIGHT','UP','DOWN'))
        # screen() always looks properly: scripts use it to let time pass.
        self.trust=name!='screen'
        try:
            before=self.read()
            if isinstance(expected,str) and not any(before.get(k) for k in ('text','cursor','moves','keyboard','pending')):
                self.frames(3)
                before=self.read()
        finally:self.checking_button=False
        if self.quick or self.protect:
            import swift
            # A repeated A into a newly visible question is never an advance.
            if name=='press' and args[0].upper()=='A' and safety.choices(before):
                # A direct first command on a visible party member is an explicit
                # item target. Never treat it as an automatic dialogue advance.
                selected=before.get('cursor')
                member=bool(selected and sum(p['name']==selected[0] and p['y']==selected[2] for p in menus.team(before))==1)
                # Giving a held item asks over the same party rows as using one. The cursor must be on one of them.
                giving=(member and menus.near(selected[1],363) and not any(before.get(k) for k in ('keyboard','pending','moves'))
                        and {'YOUR MONEY','Confirm','Back'}<={t for t,_,_ in before['text']}
                        and menus.said(before)=='Which Pokémon do you want to give this item to?')
                named=(not self.inputs and not self.log and member and (menus.kind(before)=='target' or giving)
                       and (self.shown is None or self.shown_page(before)))
                # pick() names the row it wants. With the pointer on that one row, A is the player's own answer on any page.
                row=isinstance(expected,dict) and expected.get('row')
                chosen=bool(row and selected and tuple(selected[::2])==tuple(row[::2])
                            and sum(tuple(r)==tuple(row) for r in before['text'])==1)
                checked=isinstance(expected,dict) and (giving or safety.selection(before) or swift.scene(before) in ('bag','switch') or swift.swap_popup(before))
                # use_item names its item and target. Its plain presses may confirm only those two rows.
                before=self.helper_screen(before)
                listed=self.helper_row(before)
                # advance() has watched this page: its arrow stayed and no rows followed. The page is compared again below.
                arrow=steady and expected is not None and before.get('next_page') and (battle.page(before) or battle.unnamed_question(before))
                # A plain press must also have a field position to compare.
                # In unpositioned cutscenes only advance() can confirm a page.
                if (expected is None and before.get('next_page') and battle.page(before)
                        and (safety.message(before) or (None,))[0]=='speech'
                        and toolkit.field(dict(before,text=[],cursor=None))):
                    before,arrow=self.question_check(before)
                # The number box of the Bag has no cursor and A uses the items at once. In the same script it needs a direction
                # pressed in this very box just before: an A right after the A that opened it is no answer.
                amount=False
                if expected is None and not self.using_item and safety.use_quantity(before):
                    amount=bool(self.inputs and self.last_press==(True,len(self.inputs)))
                    if self.inputs and not amount:
                        raise safety.Stale('Quantity box is open: set the number with a direction, or press A in a new script')
                # The first button of a script on the very page the player was last shown answers that page. So no page, however
                # new to these checks, can refuse the same player twice (clean1: the Bag's number box, 11 turns).
                known=expected is None and not self.inputs and self.shown_page(before)
                if not (checked or chosen or named or listed or arrow or amount or known):raise safety.Stale('Question requires a visible choice')
                self.deliberate=bool(checked or chosen or named or amount or known)
        if isinstance(expected,dict):
            if 'notice' in expected and nextscreen.notice(before)!=expected['notice']:return dict(before,withheld=True)
            if before["pos"]!=expected.get("pos",before["pos"]):return dict(before,withheld=True)
            if safety.token(before)!=expected["token"]:
                # The plain menu arrow slides horizontally, in the X menu and on the rows of a list. Require identical
                # labels, coordinates and tile on both reads, and the same height of the arrow.
                token=expected["token"]
                if not (len(token)==5 and token[1] and token[1][0]=='P_cursor_00' and before['cursor']
                        and before['cursor'][0]=='P_cursor_00'
                        and safety.bobbing(token[1],before['cursor'])
                        and safety.token(dict(before,cursor=token[1]))==token
                        and menus.tile(dict(before,cursor=token[1]))==menus.tile(before)):
                    return dict(before,withheld=True)
        elif isinstance(expected,tuple):
            if battle.page(before)!=expected: return dict(before,withheld=True)
        elif expected and (battle.selected(before)!=expected or expected not in battle.options(before)):
            raise RuntimeError("move selection changed")
        if before.get('next_page') and (safety.message(before) or (None,))[0]!='battle':self.dialogue=True
        if name=="screen":
            # A second scene() on a quiet field shares the same inactivity clock.
            if self.in_scene and safety.idle(before) and self.progress.age(before)>=180:
                before['quiet_elapsed']=True
            travel.attach(before)
            extra=toolkit.details(json.loads(json.dumps(before)))
            if extra:before["details"]=extra
            self.log.append([name,args,before])
            return before
        after=None
        if name=="type_name":
            limit=before.get('keyboard',0)
            value=args[0]
            if not limit or not isinstance(value,str) or not value.isascii() or not value.isprintable() or not 1<=len(value)<=min(limit,23):
                raise ValueError("Check keyboard and length")
            self.type_text(value)
            self.frames(16)
        elif before.get("keyboard") or before.get("pending"):
            return before
        elif name=="wait":
            n=max(1,min(300,int(args[0])))
            if nextscreen.notice(before):
                self.log.append([name,args,before])
                return before
            if self.dialogue and travel.field(before):
                # The player is polling for the next line. Yield the field promptly.
                if before['frame']-self.progress.frame>=30:
                    raise safety.ReturnField()
                n=min(n,30)
            if self.quick:self.quick.field=None
            self.frames(n)
        elif name!="screen":
            if name=="stick":
                self.dialogue=False
                travel.walked(before['frame'])
                hold=max(1,min(180,int(args[2])))
            elif name=='pad':
                self.dialogue=False
                travel.walked(before['frame'])
                hold=sum(n for n,_,_ in pad_steps(args[0]))
            elif name=='spin':
                sense={'right':1,'left':-1}.get(str(args[0]).lower())
                if sense is None:raise ValueError('spin("right" or "left", frames)')
                self.dialogue=False
                travel.walked(before['frame'])
                hold=max(1,min(180,int(args[1])))
            else:hold=3
            key=name if name in ('stick','spin','pad') else args[0].upper()
            fast=self.quick and swift.key_for(before,key) in self.quick.enabled
            if self.quick:self.quick.field=None
            if fast and name=='press':
                hold=1
                if before['frame']<=self.quick.last_release:
                    self.frames(1)
                    now=self.raw()
                    # A blank sample between two drawn move lists cannot
                    # verify a row. Wait only for directions, never a commit.
                    if key in ('UP','DOWN') and swift.scene(before)=='moves':
                        for _ in range(3):
                            if not safety.idle(now) or self.keyboard() or now.get('pos')!=before.get('pos'):break
                            self.frames(1)
                            now=self.raw()
                    if now.get('pending') or not same_view(before,now) or self.keyboard():
                        raise safety.Stale('Row changed before the neutral frame')
            self.send(name,[sense] if name=='spin' else args,hold)
            self.last_press=(key in ('UP','DOWN','LEFT','RIGHT') and bool(safety.use_quantity(before)),len(self.inputs))
            if self.quick and name=='press' and key=='A' and swift.scene(before)=='stick' and 'dialog' in self.quick.enabled:
                for _ in range(12):
                    self.frames(1)
                    candidate=self.raw()
                    if not self.quick:
                        if _<11:self.frames(11-_)
                        break
                    if swift.scene(candidate)=='dialog' and not self.keyboard():
                        after=swift.finish(self,candidate)
                        break
                    if self.keyboard() or safety.choices(candidate):break
            elif fast and self.quick:
                after=self.quick.after(self,before,key)
            else:
                self.frames(12)
        if after is None:after=self.read()
        if name!='wait':self.progress.restart(after)
        if name in ('stick','spin','pad'):travel.walked(after['frame'])
        if name=='press' and args[0].upper()=='A' and not before.get('next_page') and not before.get('cursor'):
            lines=lambda s:[t for t,x,y in s['text'] if 900<=x<=1000 and y>=880]
            if any(b.startswith(a) and len(b)>len(a) for a in lines(before) for b in lines(after)):
                self.cut.append([before['frame'],after['frame']])
        after["changed"]=signature(before)!=signature(after)
        self.log.append([name,args,after])
        return after

    def question_check(self,state):
        # A Yes/No list can follow a dialogue arrow by 23 frames.
        self.frames(24)
        check=self.read()
        same=(check.get('next_page') and battle.arrow_only(check)
              and check.get('pos')==state.get('pos') and safety.token(check)==safety.token(state))
        return check,same

    def advance(self,limit=20):
        log=[]
        for _ in range(min(max(1,int(limit)),50)):
            state=self.read()
            if not state.get('next_page') and not state.get('stats_panel'): break
            token=battle.page(state)
            unnamed=not token and battle.unnamed_question(state)
            if not token and not unnamed: break
            question=safety.choices(state)
            key=safety.token(state)
            # With the second look below a fast game turns it too. It used to stop here for good (12-29: "What is it today, Leon?").
            if question and self.quick and not self.protect:break
            if question:
                # Yes/No options follow a briefly shown arrow. Only an arrow that stays means more text.
                # Skip the recheck only for a page already steady for 45 frames since the last input. Repeating it can run into the wait limit.
                if self.progress.age(state)<45:
                    check,same=self.question_check(state)
                    if not same:
                        state=check
                        break
            log.append(state['text'])
            state=self.action("press","A",expected={'token':key} if unnamed else token,**(dict(steady=True) if question and self.protect else {}))
            if question or battle.page(state)==token: break
            if not state['text']: break
        return dict(log=log,state=state)

    def execute(self,code,source=None,first_id=1):
        mods=guard.modules(time)
        # The manual names these modules, and scripts use them without an import.
        ns={"__builtins__":guard.builtins_for(mods),**mods,"math":math}
        for name in ("stick","press","wait","screen","type_name"):
            ns[name]=(lambda k:lambda *a:self.action(k,*a))(name)
        ns["stick"]=lambda *a:travel.attach(self.action("stick",*a))
        ns["spin"]=lambda direction,frames=30:travel.attach(self.action("spin",direction,frames))
        ns["pad"]=lambda steps:travel.attach(self.action("pad",steps))
        ns["advance"]=self.advance
        def command(key,fn,*args):
            start=self.s.frame()
            first=len(self.log)
            outcome=fn(self,*args)
            history,health=events(start)
            outcome.update(pages=history)
            changes=hp_changes(start) if health else []
            if changes:outcome.update(hp_changes=changes)
            del self.log[first:]
            self.log.append([key,args,outcome])
            return outcome
        ns["walk"]=lambda direction,distance=3000,center=False:command("walk",travel.walk,direction,distance,center)
        ns["go"]=lambda x,z,talk=False:command("go",travel.go,x,z,talk)
        ns["approach"]=lambda i,talk=False:command("approach",travel.approach,i,talk)
        ns["follow"]=lambda hx,hy,x,y,talk=False:command("follow",travel.follow,hx,hy,x,y,talk)
        ns["pick"]=lambda label,price=None:command("pick",safety.pick,label,price)
        ns['moves']=lambda:command("moves",battle.moves)
        ns['move']=lambda name,target=None:command("move",battle.move,name,*(() if target is None else (target,)))
        def use_item(game,item,pokemon):
            game.using_item=True
            try:
                targets=list(pokemon) if isinstance(pokemon,(list,tuple)) else [pokemon]
                if isinstance(item,str) and 1<=len(targets)<=12 and all(type(w) in (str,int) for w in targets):
                    s=menus.again(game)
                    if not s.get('hp_bar_percent') and (menus.kind(s) in ('field','menu','bag') or bag_page(s)):
                        try:return menus.carry_out(game,(menus.kind(s),),lambda s,out:find_pocket(game,item,s,out),s)
                        except ItemFound:pass
                return menus.use_item(game,item,pokemon)
            finally:game.using_item=False
        ns['use_item']=lambda item,pokemon:command("use_item",use_item,item,pokemon)
        def swap(game,first,second):
            game.swapping=True
            try:return menus.swap(game,first,second)
            finally:game.swapping=False
        ns['swap']=lambda first,second:command("swap",swap,first,second)
        ns['battle_wait']=lambda:command("battle_wait",battle.wait_turn)
        requests=[]
        def engineer(want="",about=None,undo=None,priority=None):
            if priority is not None and (type(priority)!=int or undo is not None):raise ValueError("Use integer priority with a request or about")
            if len(requests)>=16 or not isinstance(want,str) or len(want)>4000:raise ValueError("Bad request size")
            if about is not None and undo is not None:raise ValueError("Use about or undo")
            i=undo if undo is not None else about
            if i is None:i=first_id+sum(r['op']=='new' for r in requests)
            if about is not None and priority is not None and not want.strip() and type(i)==int and i>0:
                requests.append(dict(id=i,op='priority',priority=priority))
                return i
            if type(i)!=int or i<1 or (undo is None and not want.strip()):raise ValueError("Use a request or undo number")
            requests.append(dict(id=i,op='undo' if undo is not None else 'about' if about is not None else 'new',text=want,priority=priority))
            return i
        ns['engineer']=engineer
        class StrategyStop(BaseException):pass
        def strategy_time(about=''):
            result['strategy_time']=str(about)[:400]
            raise StrategyStop()
        def plan_write(text):
            result['plan_write']=str(text)[:4000]
            return dict(outcome='saved' if len(str(text))<=4000 else 'saved_only_in_part')
        def film(frames=0):
            # Only a note for the device, which makes the sheet after the block. The last call counts.
            # Capped: a number of thousands of digits cannot be sent on.
            result['film']=min(frames,10**9) if type(frames)==int and frames>=0 else 'unavailable'
        ns.update(strategy_time=strategy_time,plan_write=plan_write,film=film)
        def public(key,fn):
            return lambda *a,**kw:extra(key,fn,a,kw)
        ns['field']=toolkit.field
        if source is True:
            toolkit.__dict__.update(extensions.public_api(self,ns))
            for k,v in list(vars(toolkit).items()):
                if callable(v) and getattr(v,'__module__',None)=='toolkit' and k not in extensions.CORE and not k.startswith('_'):
                    ns[k]=public(k,v)
        elif source:
            for k,v in extensions.load(source,extensions.public_api(self,ns)).items():
                if k not in extensions.CORE:ns[k]=public(k,v)
        def extra(key,fn,args,kw):
            first=len(self.log)
            self.in_scene=key=='scene'
            try:value=fn(*args,**kw)
            finally:self.in_scene=False
            # The returned value replaces the nested command records. They stay if fn raises.
            del self.log[first:]
            self.log.append([key,args,dict(returned=value)])
            return value
        out=io.StringIO()
        result=dict(commands=self.log,inputs=self.inputs,buttons=self.buttons,requests=requests,cut=self.cut)
        try:
            with contextlib.redirect_stdout(out):
                tree=guard.check(code)
                if self.quick:
                    import swift
                    tree=swift.compile_walks(tree,ns,self)
                exec(compile(tree,"<code>","exec"),ns)
        except StrategyStop:
            result.update(stopped="strategy_time")
        except safety.ReturnField:
            result.update(outcome="field",state=self.raw())
        except safety.Stale as exc:
            result.update(stopped=str(exc),error=str(exc),state=self.raw())
        except Exception as exc:
            result["error"]=str(exc)[:300]
            place=crash(exc)
            if place:result["fault"]=place
        if out.tell(): result["printed"]=out.getvalue()[:3000]
        return result

