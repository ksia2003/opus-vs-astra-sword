"""Only recognized, completed notifications can be dismissed between scripts."""
import re
import safety

def notice(s):
    if any(s.get(k) for k in ('keyboard','pending','moves','hp_bar_percent')) or safety.choices(s):return
    text=sorted(s['text'],key=lambda t:t[2])
    if s.get('next_page') and (s.get('cursor') or [None])[0]=='L_cursor_00' and (safety.message(s) or (None,))[0]!='battle':
        line=' '.join(t for t,x,y in text)
        if re.fullmatch(r'.+ has been added to your party\.',line):return 'party'
        if re.fullmatch(r'You found (?:an? |\d+ ).+',line):return 'found'
    if not s.get('cursor') and s.get('item_receipt') and len(text)==2:return 'item'

def settle(game,state):
    for _ in range(2):
        kind=notice(state)
        if not kind:break
        game.frames(5)
        check=game.read()
        if notice(check)!=kind or safety.token(check)!=safety.token(state):return check
        key=safety.token(check)
        state=game.action('press','A',expected={'token':key,'notice':kind})
        if state.get('withheld') or key==safety.token(state):break
        if kind!='found':break
    return state

# Tokens and picture bytes. Waiting for an unobstructed field must end: two players at a wall reached 600k and 650k (night1).
SOFT=150000,24000000    # marks of being blocked no longer hold it back
HARD=220000,32000000    # nor does a menu or a page which waits for input

def handoff(state,context,pictures,pages=()):
    # A battle fade is often immediately followed by trainer dialogue.
    if not any(state.get('pos') or ()) and any('for winning!' in line or 'You defeated ' in line
            for _,_,lines in pages for line in lines):return False
    # A handoff presses nothing, but a battle is never cut: it waits for the field, however large the session is by then.
    if any(state.get(k) for k in ('keyboard','pending','moves','hp_bar_percent')):return False
    p=state.get('pos')
    if not p or None in p:return False
    if any(state.get(k) for k in ('cursor','text','item_receipt')):
        if context<HARD[0] and pictures<HARD[1]:return False
        return any(p) and p!=[20000,0,20000] and (safety.message(state) or (None,))[0]!='battle'
    # Use an animation or fade first. Otherwise wait for an unobstructed field.
    # 90000 keeps about as many turns in one session as 120000 did before the turn text shrank (COST.md).
    if not any(p):return context>=72000 or pictures>=13000000
    if context>=SOFT[0] or pictures>=SOFT[1]:return True
    return (context>=90000 or pictures>=16000000) and not state.get('blocked')
