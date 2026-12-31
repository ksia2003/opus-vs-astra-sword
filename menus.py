"""Carry out a menu choice the player already made: use an item, or change the order of the party.
Every press follows a reading of the screen it belongs to, and the result is read back from the game's own lists.
Only screens seen in the recordings are known here. On any other one it stops and leaves the screen to the player."""
import re,safety,toolkit,device,battle

class Halt(Exception):
    def __init__(self,reason,close=False):
        super().__init__(reason)
        self.close=close

def again(game):
    game.trust=True
    return game.read()

def near(a,b,by=12):return abs(a-b)<=by
def rows(s,x,y=None):return [r for r in s['text'] if near(r[1],x) and (y is None or near(r[2],y))]
def plain(name):return str(name).replace('’',"'").strip().casefold()

def team(s):
    """The party at the left, top to bottom. A picked up entry stands 30 right of and 50 above its place."""
    found=[]
    for t,x,y in s['text']:
        if x>700 or not re.fullmatch(r'Lv\. \d+',t):continue
        name=rows(s,x-185,y-68)
        hp=rows(s,x-272,y-1)
        # The maximum follows the current HP: 24 further left for one digit less (8/53 in hour8 turn 33).
        top=[r for r in s['text'] if x-248<r[1]<x-170 and near(r[2],y-1) and r[0].isdigit()]
        hp=[r for r in hp if r[0].isdigit()]
        if len(name)!=1 or len(hp)!=1 or len(top)!=1:continue
        up=x>563
        found.append(dict(name=name[0][0],level=int(t[4:]),hp=int(hp[0][0]),max_hp=int(top[0][0]),y=name[0][2]+(50 if up else 0),up=up))
    return sorted(found,key=lambda p:p['y'])

def stock(s):
    """Visible rows of the open pocket: name, count, y."""
    out=[]
    for t,x,y in s['text']:
        if near(x,1238,4) and 200<y<840:
            n=[r[0] for r in rows(s,1672,y) if r[0].isdigit()]
            if len(n)==1:out.append((t,int(n[0]),y))
    return sorted(out,key=lambda r:r[2])

def pointed(s):
    """The name above the description is the item the arrow is on."""
    r=rows(s,1036,848)
    return r[0][0] if len(r)==1 else None

def said(s):return ' '.join(t for t,x,y in sorted(s['text'],key=lambda r:r[2]) if near(x,1412,2) and 880<=y<1040)

def tile(s):
    # The raw arrow sits above and left of the label of its tile.
    c=s.get('cursor') or ['',0,0]
    found=[r for r in s['text'] if c[0]=='P_cursor_00' and 20<=r[1]-c[1]<=70 and 190<=r[2]-c[2]<=240]
    return found[0] if len(found)==1 else None

def pocket(s):
    r=rows(s,1390,182)
    return r[0][0] if len(r)==1 else None

def fight_kind(s):
    """The command screen and the Bag over a battle. Its list has no Sort, so it is its own kind: the field commands do not start on it."""
    names={t for t,_,_ in s['text']}
    c=s.get('cursor') or ['',0,0]
    if battle.ready(s) and {'Fight','Bag'}<=names:return 'commands'
    if not {'YOUR MONEY','Back'}<=names or 'Sort' in names or not team(s):return
    if c[0] in ('L_cursor_00','P_cursor_00') and c[1]==1852 and said(s):return 'message'
    if said(s).startswith('Which Pokémon will you use it on'):return 'target' if near(c[1],363) else None
    if said(s):return
    if {'Use this item','Cancel'}<=names:
        if c[0] in ('Use this item','Cancel') and any(t==c[0] and x==c[1] and y==c[2] for t,x,y in s['text']):return 'item'
        return
    if 'Favorite' in names and pocket(s) and pointed(s) and stock(s):return 'pack'
    # A pocket used up in this battle: only the word Empty, no rows, no arrow.
    if rows(s,1390,500) and rows(s,1390,500)[0][0]=='Empty' and pocket(s):return 'pack'

def kind(s):
    if any(s.get(k) for k in ('keyboard','pending','moves')):return
    if s.get('hp_bar_percent'):return fight_kind(s)
    if toolkit.field(s):return 'field'
    names={t for t,_,_ in s['text']}
    c=s.get('cursor') or ['',0,0]
    if {'BAG','SAVE','Quit'}<=names:return 'menu' if tile(s) else None
    if 'Back' not in names or not team(s):return
    if 'YOUR MONEY' in names:
        if c[0] in ('L_cursor_00','P_cursor_00') and c[1]==1852 and said(s):return 'message'
        if said(s).startswith('Which Pokémon will you use it on'):return 'target' if near(c[1],363) else None
        if said(s):return
        if {'Use this item','Cancel'}<=names:
            if c[0] in ('Use this item','Cancel') and any(t==c[0] and x==c[1] and y==c[2] for t,x,y in s['text']):return 'item'
            return
        # A non-usable held item may have only Give and Cancel in its popup.
        if names & {'Cancel','Sell','Give to a Pokémon'}:return
        if {'Sort','Favorite'}<=names and pointed(s) and stock(s):return 'bag'
        # A single entry has no Sort. Require the pocket itself to be selected.
        # Battle lists can retain the opponent's level even without the HP bars.
        if not pocket(s) or 'Lv.' in names or not toolkit.field(dict(s,text=[],cursor=None)):return
        if {'Favorite','Confirm'}<=names and c[0]==pocket(s):
            items=stock(s)
            if len(items)==1 and pointed(s)==items[0][0]:return 'bag'
        if (not s.get('cursor') and [t for t,_,_ in rows(s,1390,500)]==['Empty']
                and not stock(s) and not pointed(s)):return 'bag'
        return
    if 'Swap Pokémon' in names and ('Swap Held Items' in names or any(s.get('pos',[])) and 'Confirm' in names and 'Can Battle' not in names):
        if len(team(s))!=sum(t.startswith('Lv. ') for t,_,_ in s['text']):return
        up=[p for p in team(s) if p['up']]
        if up:return 'lifted' if len(up)==1 else None
        return 'party' if near(c[1],363) else None

def spot(s):
    """What a direction key changes on this screen."""
    k=kind(s)
    if k=='menu':return tile(s)[0]
    if k in ('bag','pack'):return pointed(s)
    if k=='commands':return s['cursor'][0]
    if k in ('target','party','item'):return s['cursor'][2]
    if k=='lifted':return next(p['y'] for p in team(s) if p['up'])

def mark(s):return kind(s),spot(s),sorted((p['name'],p['hp'],p['y']) for p in team(s)),said(s)

BLANK=24  # frames without any text before it is the field and not a menu caught between two drawings

def until(game,test,frames=90):
    """Read until `test` holds. Menus are unreadable for a few frames at a time, so an odd reading is only looked at again."""
    start=game.s.frame()
    empty=None
    while True:
        s=game.read()
        k=kind(s)
        if k!='field':empty=None
        elif empty is None:empty=s['frame']
        if k and (k!='field' or s['frame']-empty>=BLANK) and test(s):return s
        if s['frame']-start>frames:return
        game.frames(2)

def tap(game,s,key):
    """One press on the row in s. A look between two drawings withholds it: look again and go on while it is the same row."""
    for _ in range(4):
        check=game.action('press',key,expected={'token':safety.token(s)})  # never onto a screen not looked at
        if not check.get('withheld'):return check
        now=until(game,lambda v:True)
        if now is None or mark(now)!=mark(s):break
        s=now
    raise Halt('Row changed before input')

def press(game,s,key,test):
    old=mark(s)
    for _ in range(2):
        now=until(game,lambda v:True)
        if now is None:break
        if test(now):return now
        if mark(now)!=old:break
        if vars(game).get('quick'):
            check=tap(game,now,key)
            if key=='A' and not test(check):
                late=until(game,test)
                if late:return late
                raise Halt('No confirmed result. A was not repeated.')
        else:game.action('press',key)
        now=until(game,test)
        if now:return now
        # Repeat only while the very same screen is still there: the game takes no input during a menu animation.
    raise Halt(f'{key} did not lead to the expected screen')

def travel_to(game,s,goal,keys,steps=12):
    """Move the pointer to `goal` on the same screen. keys(s) names the direction from where it is now."""
    here=kind(s)
    for _ in range(steps):
        at=spot(s)
        if at==goal or isinstance(goal,int) and near(at,goal,30):return s
        s=press(game,s,keys(s),lambda v:kind(v)==here and spot(v)!=at)
    raise Halt('The pointer did not reach the wanted entry',True)

def vertical(goal):return lambda s:'DOWN' if goal>spot(s) else 'UP'

def open_page(game,s,label,page):
    if kind(s)=='field':
        pos=s['pos']
        game.frames(6)
        s=game.read()
        if kind(s)!='field' or s['pos']!=pos:raise Halt('The character is moving or the screen changed. Nothing was pressed')
        s=press(game,s,'X',lambda v:kind(v)=='menu')
    if kind(s)=='menu':
        goal=next((r for r in s['text'] if r[0]==label),None)
        if not goal:raise Halt(label+' is not in the menu',True)
        def way(v):
            x,y=tile(v)[1:]
            return ('UP' if y>goal[2] else 'DOWN') if abs(y-goal[2])>100 else 'LEFT' if x>goal[1] else 'RIGHT'
        s=travel_to(game,s,label,way)
        s=press(game,s,'A',lambda v:kind(v)==page)
    return s

def close(game,s):
    after=dict(lifted=('party',),target=('bag','pack','item'),item=('bag','pack'),bag=('menu',),pack=('commands',),party=('menu',),menu=('field',))
    for _ in range(6):
        k=kind(s)
        if k not in after:break
        s=press(game,s,'B',lambda v:kind(v) in after[k])
    return s

def member(s,who):
    party=team(s)
    if type(who)==int:
        if not 1<=who<=len(party):raise Halt(f'There is no party place {who}',True)
        return party[who-1]
    found=[p for p in party if plain(p['name'])==plain(who)]
    if len(found)!=1:raise Halt(f'{who} is in the party {len(found)} times. Use the place number 1 to {len(party)}' if found else f'{who} is not in the party',True)
    return found[0]

def carry_out(game,starts,job,s=None):
    s=s or again(game)
    if kind(s) not in starts:
        return dict(outcome='unavailable',reason='This works from the field, the X menu or its own open list, not in dialogue. In battle only use_item works, from the command screen. Nothing was pressed.',state=s)
    out=dict(outcome='stopped')
    # The quiet time before this call is not part of it. Otherwise the menu opens into what was left of the limit.
    game.progress.key=None
    try:
        try:
            s=job(s,out)
            out['outcome']='done'
        except device.Forbidden as rule:
            out.update(outcome='refused',reason=str(rule))
            s=game.read()
        except Halt as stop:
            out['reason']=str(stop)+'.'
            s=game.read()
            if not stop.close:
                out['reason']+=' The screen was left as it is.'
                return dict(out,state=s)
        try:s=close(game,s)
        except Halt as stop:
            out['reason']=(out.get('reason','')+' Closing: '+str(stop)+'.').strip()
            s=game.read()
    except safety.Stale as stop:
        # What was already done is known. The device takes no more input this turn.
        out['reason']=(out.get('reason','')+' '+str(stop)).strip()
        s=game.raw()
    return dict(out,state=s)

def listed(s):return [{k:p[k] for k in ('name','level','hp','max_hp')} for p in team(s)]

ROWS=6  # the most rows ever seen in one pocket. A list this long may go on below.

def find(game,s,item,seen):
    """Look through every pocket of the battle Bag, whichever one and whichever row it opened on. seen collects what was read."""
    looked=set()
    while pocket(s) not in looked:
        here=pocket(s)
        looked.add(here)
        passed={pointed(s)}
        while True:
            for n,count,_ in stock(s):seen.setdefault(here,{})[n]=count
            row=next((r for r in stock(s) if plain(r[0])==plain(item)),None)
            if row:return s,row
            if len(stock(s))<ROWS:break
            at=pointed(s)
            s=press(game,s,'DOWN',lambda v:kind(v)=='pack' and pointed(v)!=at)
            if pointed(s) in passed:break
            passed.add(pointed(s))
        s=next_pocket(game,s)
        if not s:break  # the only pocket there is
    raise Halt(f'{item} is not in the battle Bag',True)

def next_pocket(game,s):
    """RIGHT once, again if it was ignored. None only if the pocket stayed after presses that were sent.
    Short waits: an unchanged screen may only last 210 frames."""
    here=pocket(s)
    for _ in range(2):
        tap(game,s,'RIGHT')
        now=until(game,lambda v:kind(v)=='pack' and pocket(v)!=here,30)
        if now:return now

def open_list(game,s,page):
    """An A which only opens a list or a menu (the Bag, an item's two rows), again while the screen stays as it was:
    on one only just shown the game drops the press."""
    for _ in range(2):  # a long wait first: a menu which is only slow must not be pressed twice
        try:tap(game,s,'A')
        except Halt:  # withheld because the page has opened meanwhile, after all
            now=until(game,lambda v:kind(v)==page,30)
            if now:return now
            raise
        now=until(game,lambda v:kind(v)==page,75)
        if now:return now
        now=until(game,lambda v:True,0)
        if now and kind(now)==page:return now
        if now is None or mark(now)!=mark(s):break
        s=now
    raise Halt(f'A did not open the {page}',True)

def gone(s):
    """The Bag has closed and the battle goes on."""
    names={t for t,_,_ in s['text']}
    return not s.get('pending') and not names&{'YOUR MONEY','Back','Use this item'}

def confirm(game,s):
    """A on the row that uses the item. Read until the game asks for a Pokemon, says something or leaves the Bag."""
    old=mark(s)
    for _ in range(2):
        tap(game,s,'A')
        start=game.s.frame()
        left=None
        while True:
            now=game.read()
            if not gone(now):left=None
            elif left is None:left=now['frame']
            # A menu is also unreadable between two drawings: only a lasting absence means it is closed.
            if left is not None and now['frame']-left>=BLANK:return 'closed',now
            if kind(now) in ('target','message') and mark(now)!=old:return kind(now),now
            if left is None and now['frame']-start>90:break
            game.frames(2)
        if mark(now)!=old:break
    raise Halt('No confirmed result after A')

def in_battle(game,s,item,pokemon):
    """Use one item from the battle's Bag, then follow the turn as move() does."""
    out=dict(outcome='stopped',item=item)
    game.progress.key=None
    used=False  # once the game has taken the item, nothing more is backed out of
    try:
        try:
            if kind(s)=='commands':
                order=['Fight','Pokémon','Bag','Run']
                s=travel_to(game,s,'Bag',lambda v:'DOWN' if order.index(spot(v))<2 else 'UP')
                s=open_list(game,s,'pack')
            seen={}
            try:s,row=find(game,s,item,seen)
            except Halt:
                out['items']=seen
                raise
            out.update(item=row[0],had=row[1])
            if pokemon is not None:member(s,pokemon)
            order=[r[0] for r in stock(s)]
            s=travel_to(game,s,row[0],lambda v:'DOWN' if pointed(v) not in order or order.index(pointed(v))<order.index(row[0]) else 'UP')
            s=open_list(game,s,'item')
            if s['cursor'][0]!='Use this item' or pointed(s)!=row[0]:raise Halt(f'{row[0]} cannot be used from here',True)
            asked=False
            what,s=confirm(game,s)
            if what=='target':
                if pokemon is None:raise Halt(f'{row[0]} asks which Pokémon it is for. Give a name',True)
                p=member(s,pokemon)
                s=travel_to(game,s,p['y'],vertical(p['y']))
                asked=True
                out['pokemon']=p['name']
                what,s=confirm(game,s)
            if what!='closed':
                words=said(s)
                if what!='message':raise Halt('The game shows something unexpected')
                s=press(game,s,'A',lambda v:kind(v) in ('target','item','pack'))
                raise Halt('The game did not take it: '+words.rstrip('.'),True)
            used=True
            if pokemon is not None and not asked:out['note']='The game did not ask for a Pokémon.'
            turn=battle.wait_turn(game,True)
            for _ in range(3):  # a long blank or a still animation inside the turn is not its end
                if turn['outcome']!='quiet' and not (turn['outcome']=='inspect' and safety.watching(turn['state'])):break
                turn=battle.wait_turn(game,True)
            return dict(out,**turn)
        except device.Forbidden as rule:
            out.update(outcome='refused',reason=str(rule))
            s=game.read()
        except Halt as stop:
            out['reason']=str(stop)+'.'
            s=game.read()
            if used or not stop.close:
                out['reason']+=' The screen was left as it is.'
                return dict(out,state=s)
        try:s=close(game,s)
        except Halt as stop:
            out['reason']=(out.get('reason','')+' Closing: '+str(stop)+'.').strip()
            s=game.read()
    except safety.Stale as stop:
        out['reason']=(out.get('reason','')+' '+str(stop)).strip()
        if used:out['outcome']='used'
        s=game.raw()
    return dict(out,state=s)

def use_item(game,item,pokemon):
    """Use one of `item` on each named Pokemon, in the given order. In battle: one item, one turn, and None where none is asked for."""
    s=again(game)
    if kind(s) in ('commands','pack') or s.get('hp_bar_percent'):
        if not isinstance(item,str) or not (pokemon is None or type(pokemon) in (str,int)):
            raise ValueError('In battle: use_item("item name","Pokemon name"), or None instead of the name')
        if kind(s) not in ('commands','pack'):
            return dict(outcome='unavailable',reason='In battle this starts from the command screen or the open Bag list. Nothing was pressed.',state=s)
        return in_battle(game,s,item,pokemon)
    if pokemon is None:  # asked for a battle which is not on the screen
        return dict(outcome='unavailable',reason='No name is given only for items in battle, from the command screen. Nothing was pressed.',state=s)
    targets=list(pokemon) if isinstance(pokemon,(list,tuple)) else [pokemon]
    if not isinstance(item,str) or not 1<=len(targets)<=12 or not all(type(w) in (str,int) for w in targets):
        raise ValueError('use_item("item name","Pokemon name"), or a list of names')
    def job(s,out):
        used=out['used']=[]
        s=open_page(game,s,'BAG','bag')
        row=next((r for r in stock(s) if plain(r[0])==plain(item)),None)
        if not row:
            out['items']={t:n for t,n,_ in stock(s)}
            raise Halt(f'{item} is not in the visible list of the open pocket',True)
        order=[r[0] for r in stock(s)]
        s=travel_to(game,s,row[0],lambda v:'DOWN' if pointed(v) not in order or order.index(pointed(v))<order.index(row[0]) else 'UP')
        out['left']=row[1]
        for who in targets:
            member(s,who)
            if kind(s)=='bag':
                if pointed(s)!=row[0]:raise Halt(f'{row[0]} ran out',True)
                s=press(game,s,'A',lambda v:kind(v)=='item')
                if s['cursor'][0]!='Use this item':raise Halt('This item cannot be used from here',True)
                s=press(game,s,'A',lambda v:kind(v)=='target')
            p=member(s,who)
            s=travel_to(game,s,p['y'],vertical(p['y']))
            s=press(game,s,'A',lambda v:kind(v)=='message')
            words=said(s)
            # The bar and the number may still be climbing when the message appears.
            s=press(game,s,'A',lambda v:kind(v) in ('target','bag'))
            now=next(q for q in team(s) if q['y']==p['y'])
            left=next((n for t,n,_ in stock(s) if t==row[0]),0)
            used.append(dict(name=p['name'],hp=[p['hp'],now['hp']],max_hp=now['max_hp'],left=left,message=words))
            spent=left<out['left']
            out['left']=left
            out['party']=listed(s)
            if not spent:raise Halt(f'{row[0]} was not used up on {p["name"]}',True)
        return s
    return carry_out(game,('field','menu','bag'),job,s)

def swap(game,first,second):
    """Exchange the places of two party members."""
    if not all(type(w) in (str,int) for w in (first,second)):raise ValueError('swap("name","name")')
    def job(s,out):
        s=open_page(game,s,'POKÉMON','party')
        a,b=member(s,first),member(s,second)
        if a['y']==b['y']:raise Halt('Both are the same party member',True)
        want=[p['name'] for p in team(s)]
        i,j=[next(n for n,p in enumerate(team(s)) if p['y']==v['y']) for v in (a,b)]
        want[i],want[j]=want[j],want[i]
        s=travel_to(game,s,a['y'],vertical(a['y']))
        s=press(game,s,'Y',lambda v:kind(v)=='lifted')
        s=travel_to(game,s,b['y'],vertical(b['y']))
        s=press(game,s,'A',lambda v:kind(v)=='party')
        out['order']=[p['name'] for p in team(s)]
        out['party']=listed(s)
        if out['order']!=want:raise Halt('The order is not the expected one',True)
        return s
    return carry_out(game,('field','menu','party'),job)

def inventory(game):
    """The Bag also shows the full party. Only leave menus we opened ourselves."""
    def read(s,out):
        pos=s['pos']
        game.frames(12)
        s=game.read()
        if kind(s)!='field' or s['pos']!=pos or s.get('blocked'):raise Halt('Not stationary')
        out['stationary']=True
        s=open_page(game,s,'BAG','bag')
        out['party']=listed(s)
        out['bag']={name:count for name,count,_ in stock(s)}
        return s
    return carry_out(game,('field',),read)
