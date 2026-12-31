"""PC only. Never select a dialogue answer, move, new game or alternate save."""
if __name__=='__main__' and __import__('sys').platform=='win32':
    import ctypes
    ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1),0x4000)  # BELOW_NORMAL_PRIORITY_CLASS
import contextlib,sys,time,json
from pathlib import Path
import capture
import host,safety,travel

def labels(s):return {t for t,x,y in s['text']}

def prompt(s):
    c=s.get('cursor')
    return (not s.get('pending') and not s.get('keyboard') and
            {'Save your progress','Back to your adventure','Last saved'}<=labels(s)
            and c and c[0]=='P_cursor_00' and 970<=c[1]<=1100 and 718<=c[2]<=753
            and any(t=='Save your progress' and 780<=y<=815 for t,x,y in s['text']))

def same(a,b):
    """The same page with the arrow at the same place. The save page's arrow sways 15 across, which a plain comparison took for a change."""
    c,d=a.get('cursor'),b.get('cursor')
    steady=c==d or bool(c and d and c[0]==d[0] and abs(c[1]-d[1])<=24 and abs(c[2]-d[2])<=6)
    return steady and safety.token(dict(a,cursor=None))==safety.token(dict(b,cursor=None)) and a['pos']==b['pos']

def push(g,s,key):
    """Looks once more and presses at once if it is still that page. The exact check in Game.action never passes while the arrow sways."""
    now=g.read()
    if not same(s,now):raise ValueError('changed')
    return g.action('press',key)

def until(g,s,check,limit):
    f=s['frame']
    while not check(s) and s['frame']-f<limit:
        g.frames(4)
        s=g.read()
    return s

MENU={'POKÉMON','BAG','SAVE','TOWN MAP'}
def menu(s):
    names=labels(s)
    # Before the first partner, the X menu has no Pokémon entry.
    return MENU<=names or {'BAG','SAVE','TOWN MAP','OPTIONS','Quit'}<=names

def back(g):
    """Closes only what save() itself had opened, so that a turn after a failed save starts in the field again."""
    for _ in range(4):
        s=g.read()
        if travel.field(s) or not (menu(s) or prompt(s)):return
        try:push(g,s,'B')
        except ValueError:pass
        g.frames(20)

def stamp():
    if '--save-name' not in sys.argv:return None
    name=sys.argv[sys.argv.index('--save-name')+1]
    path=Path(__file__).resolve().parent.parent/('save-'+name)/'save_0'/'main'
    try:return path.stat().st_mtime_ns
    except FileNotFoundError:return 0

def save(g,events):
    s=g.read()
    if prompt(s):return False
    if not prompt(s):
        if not travel.field(s) or s.get('bubbles'):return False
        s=until(g,push(g,s,'X'),menu,100)
        g.opened_here=True
        if not menu(s):return False
        s=until(g,push(g,s,'R'),prompt,90)
        if menu(s):s=until(g,push(g,s,'R'),prompt,100)
        if not prompt(s):return False
    before=stamp()
    start=s['frame']
    s=push(g,s,'A')
    confirmed=False
    for _ in range(40):
        if 'You saved your progress!' in labels(s) or any('You saved your progress!' in lines for a,b,lines in events(start)[0] if a>=start):
            confirmed=True
        if confirmed and (before is None or stamp()>before):
            if '--save-name' in sys.argv:
                permit=Path(__file__).with_name('new.allow')
                if permit.exists() and permit.read_text().strip()==sys.argv[sys.argv.index('--save-name')+1]:
                    permit.unlink(missing_ok=True)
            return True
        g.frames(4)
        s=g.read()
    return False

def checkpoint(g,events):
    # A player who opened the save menu must finish it personally.
    s=g.read()
    if not travel.field(s) or s.get('bubbles'):return False
    done=False
    try:
        done=save(g,events)
        if not done:return False
        return travel.field(until(g,g.read(),travel.field,120))
    finally:
        if not done and getattr(g,'opened_here',False):back(g)

def periodic(g):
    root=Path(__file__).parent
    tag=sys.argv[sys.argv.index('--target')+1]
    first=g.s.frame()
    start=time.monotonic()
    done=False
    try:done=checkpoint(g,host.events)
    except ValueError:pass
    span=dict(tag=tag,first=first,last=g.s.frame(),seconds=time.monotonic()-start,saved=done)
    (root/'checkpoint.json').write_text(json.dumps(span))
    with (root/'checkpoints.jsonl').open('a') as log:print(json.dumps(span),file=log)
    return done

@contextlib.contextmanager
def normal_speed(limit=Path(__file__).with_name('speed.limit'),sleep=time.sleep):
    """At 120 frames a second the save page came up only after the wait for it had run out (12-25)."""
    if limit.parent.name in ('lane-a','lane-b'):
        # Only the watcher writes speed.limit. A save may span a change of policy.
        marker=limit.with_name('save.limit')
        marker.touch()
        try:
            sleep(.8)
            yield
        finally:marker.unlink(missing_ok=True)
        return
    try:old=limit.read_text()
    except FileNotFoundError:old=None
    try:
        limit.write_text('1')
        sleep(.8)
        yield
    finally:
        if old is None:limit.unlink(missing_ok=True)
        else:limit.write_text(old)

def title(image,reference):
    from PIL import ImageChops,ImageStat
    if image.size!=reference.size:return False
    region=ImageChops.difference(image,reference).crop((154,98,320,200))
    return max(ImageStat.Stat(region).mean)<24

def resume(g):
    from PIL import Image
    # Only on a fresh process, after opening logos, once.
    f=g.s.frame()
    if f<900 or f>1800:return False
    s=g.read()
    if any(s['pos']) or s['text'] or s.get('cursor') or s.get('pending') or s.get('keyboard'):return False
    rec=capture.read()
    if not rec or not 0<=g.s.frame()-rec[0]<=60:return False
    with Image.open(Path(__file__).with_name('title.jpg')) as ref:
        if not title(Image.frombytes('RGB',(480,270),rec[1]),ref):return False
    push(g,s,'A')
    return True

if __name__=='__main__':
    from sw import Sword
    g=host.Game(Sword())
    if sys.argv[1]=='checkpoint':
        with normal_speed():print('saved' if periodic(g) else 'defer')
    elif sys.argv[1]=='save':
        done=False
        with normal_speed():
            try:done=save(g,host.events)
            except ValueError as e:print(e,file=sys.stderr)
            finally:
                if not done and getattr(g,'opened_here',False):back(g)
        print('saved' if done else 'defer')
    elif sys.argv[1]=='resume':print('continued' if resume(g) else 'inspect')
