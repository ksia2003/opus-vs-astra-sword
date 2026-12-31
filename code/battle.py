"""Use only the command, move names, PP and pointers visible in the live menu."""
import re,safety,toolkit

def labels(s):
    return [t for t,x,y in s['text']]

def selected(s):
    return (s.get('cursor') or [None])[0]

def ready(s):
    return 'Fight' in labels(s) and selected(s) in ('Fight','Pokémon','Bag','Run')

def stats(s):
    return {'HP','Attack','Defense','Speed','Sp. Atk','Sp. Def'} <= set(labels(s)) and any('grew to Lv.' in x for x in labels(s))

def options(s):
    return s.get('moves',{})

def dialog(s):
    if safety.message(s):return True
    return selected(s)=='L_cursor_00' and any(900<=x<=1020 and y>=880 for t,x,y in s['text']) and not any(x>1500 and y>550 for t,x,y in s['text'])

def grouped_awards(s):
    """Four-digit awards use thousands separators. Require complete name/level/award triples."""
    if any(s.get(k) for k in ('cursor','moves','keyboard','pending','hp_bar_percent')):return False
    rows=s['text']
    levels=[y for t,x,y in rows if x==232 and re.fullmatch(r'Lv\. \d+',t)]
    if not levels or len(rows)!=3*len(levels) or len(set(levels))!=len(levels):return False
    return all(sum(x==287 and v==y-62 for t,x,v in rows)==1 and
               sum(x==481 and v==y-2 and bool(re.fullmatch(r'\+\d{1,3},\d{3}',t))
                   for t,x,v in rows)==1 for y in levels)

def experience(s):
    if grouped_awards(s):return True
    rows=s['text']
    return (not s.get('cursor') and any(re.fullmatch(r'Lv\. \d+',t) for t,x,y in rows)
            and any(re.fullmatch(r'\+\d+',t) for t,x,y in rows)
            and all(x<600 for t,x,y in rows))

def unnamed_question(s):
    """A question in the plain dialogue box with only its arrow, no speaker row and no options."""
    if any(s.get(k) for k in ('keyboard','pending','moves','hp_bar_percent')) or not s.get('next_page'):return False
    if not s['text'] or not safety.choices(s) or selected(s)!='L_cursor_00':return False
    return all(940<=x<=960 and y>=890 and 'about to send' not in t.lower() for t,x,y in s['text'])

def arrow_only(s):
    """A dialogue page where A can only turn the page: its arrow, and no row to choose."""
    s=dict(s,next_page=True)
    return bool(safety.message(s) and not safety.selection(s) and (page(s) or unnamed_question(s)))

def page(s):
    if s.get('keyboard') or s.get('pending'): return None
    msg=safety.message(s)
    if msg and msg[0]=='battle' and not any('?' in t for t in msg[1]):
        return msg
    if safety.choices(s):
        # A named speaker can ask a question with only a dialogue arrow.
        # Never press into a question with options or a battle prompt.
        if not s.get('next_page') or not any(480<=x<=640 and 790<=y<=850 for _,x,y in s['text']):return None
        if any(not (480<=x<=640 and 790<=y<=850 or 900<=x<=1000 and y>=890) for _,x,y in s['text']):return None
        if any('about to send' in t.lower() for t,x,y in s['text']):return None
    if stats(s) or dialog(s) or experience(s):
        return tuple(sorted(map(tuple,s['text'])))

def goto(game,s,names,want):
    for _ in range(len(names)+1):
        cur=selected(s)
        if cur==want or cur not in names: break
        old=s
        down=names.index(cur)<names.index(want)
        if options(s):
            targets=[y for t,x,y in s['text'] if t==want and x==s['cursor'][1]]
            if targets:down=min(targets)>s['cursor'][2]
        s=game.action('press','DOWN' if down else 'UP')
        if s.get('cursor')==old.get('cursor') or set(options(s))!=set(options(old)): break
    return s

def confirm_row(game,s):
    # Bind the entire page, including the cursor coordinates and PP. In
    # particular the two Max rows can have the same name but different PP.
    token=safety.token(s)
    if hasattr(game,'send'):
        expected={'token':token,'pos':s['pos']}
        after=game.action('press','A',expected=expected)
        # Preserve the brief blank-page retry. A visible different page
        # always ends the command, even if the old list comes back.
        if after.get('withheld') and not any(after.get(k) for k in ('text','cursor','keyboard','pending','moves')):
            game.frames(3)
            after=game.action('press','A',expected=expected)
        return after
    # In-process simulations without a device send boundary use a synchronous
    # action and only support the name form of the expected move.
    now=game.read()
    if safety.token(now)!=token or now['pos']!=s['pos']:return dict(now,withheld=True)
    return game.action('press','A',expected=selected(now) if options(now) else None)

def moves(game):
    s=game.read()
    if not any(s.get(k) for k in ('text','cursor','keyboard','pending','moves')):
        game.frames(3)
        s=game.read()
    if ready(s):
        s=goto(game,s,['Fight','Pokémon','Bag','Run'],'Fight')
        if ready(s) and selected(s)=='Fight':
            s=confirm_row(game,s)
            if s.get('withheld'):return dict(state=s,moves={})
            for _ in range(10):
                if options(s) or s.get('keyboard') or s.get('cursor') or safety.choices(s): break
                s=game.read()
    return dict(state=s,moves=options(s))

def wait_turn(game,committed=False):
    stable=None
    begin=game.s.frame()
    departed=not committed
    last=None
    empty=None
    while True:
        s=game.read()
        f=s['frame']
        if f-begin>=2700: return dict(outcome='timeout',state=s)
        guarded=bool(vars(game).get('quick')) or getattr(game,'protect',False) is True
        speech=(safety.message(s) or (None,))[0]=='speech'
        asked=safety.choices(s) and (guarded or speech)
        key=sorted(labels(s)),selected(s),s.get('hp_bar_percent'),s.get('next_page') if asked else None
        if key!=stable: stable,since=key,f
        elif s['text'] and f-since>=204: return dict(outcome='inspect',state=s)
        # A Pokédex entry after a catch waits for the player. The next
        # settled read can pass the idle cutoff before the 204-frame check.
        if (not s.get('cursor') and not s.get('keyboard') and not s.get('pending')
                and {'Height','Weight','Number Battled'}<=set(labels(s))
                and any(x==1080 and y==188 and t.startswith('No. ') for t,x,y in s['text'])):
            return dict(outcome='inspect',state=s)
        if not options(s) and not ready(s): departed=True
        if ready(s) and (departed or f-begin>45):
            return dict(outcome='commands',state=s)
        if options(s):
            if not committed or departed or f-begin>45:
                return dict(outcome='move_menu',state=s,moves=options(s))
        elif s.get('keyboard') or (s.get('cursor') and not dialog(s) and not stats(s) and s['text']):
            return dict(outcome='choice',state=s)
        elif asked and not s.get('cursor'):
            # A line of battle text can end in ?! and disappear on its own.
            # With no arrow or row there is nothing to press.
            empty=None
        elif asked and not (s.get('next_page') and speech and arrow_only(s)):
            return dict(outcome='choice',state=s)
        elif page(s):
            token=page(s)
            if token!=last and (not asked or f-since>=45) and (not (experience(s) or stats(s)) or f-since>=(24 if grouped_awards(s) else 20)):
                after=game.action('press','A',expected=token,**({'steady':True} if asked else {}))
                if not after or not after.get('withheld'):last=token
            empty=None
        elif dialog(s):
            # A question can appear a few frames before its selectable rows.
            # If only its arrow stays, it is an ordinary page and is turned once, by the same 45 frame rule as advance().
            if unnamed_question(s):
                token=safety.token(s)
                if token!=last:
                    if f-since>=45:
                        after=game.action('press','A',expected={'token':token},steady=True)
                        if not after or not after.get('withheld'):last=token
                elif f-since>=120:return dict(outcome='choice',state=s)
            elif f-since>=18:return dict(outcome='choice',state=s)
        elif not s['text']:
            if empty is None: empty=f
            if toolkit.field(s) and f-empty>=18: return dict(outcome='field',state=s)
            if f-empty>=180: return dict(outcome='quiet',state=s)
        else:
            empty=None
            if toolkit.field(dict(s,text=[])) and not s.get('hp_bar_percent'): return dict(outcome='scene',state=s)
        game.frames(1 if vars(game).get('quick') and 'message' in game.quick.enabled else 3)

def move(game,name,target=None):
    menu=moves(game)
    s,choices=menu['state'],menu['moves']
    if name not in choices or (choices[name].startswith('0/') and labels(s).count(name)<2):
        return dict(menu,outcome='unavailable')
    s=goto(game,s,list(choices),name)
    if selected(s)!=name or name not in options(s):
        return dict(outcome='cursor_changed',state=s,moves=choices)
    choices=options(s)
    if choices[name].startswith('0/'):
        return dict(state=s,moves=choices,outcome='unavailable')
    after=confirm_row(game,s)
    if after.get('withheld'):
        return dict(outcome='cursor_changed',state=after,moves=options(after))
    if vars(game).get('quick'):
        import swift
        if swift.scene(after)=='target':
            if target is None or not swift.permits(game,'target') or swift.target(game,after,target) is None:
                return dict(outcome='choice',state=after,moves=choices,used=name)
    return dict(wait_turn(game,True),moves=choices,used=name)
