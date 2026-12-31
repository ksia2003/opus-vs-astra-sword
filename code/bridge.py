"""Fixed PC endpoint. No code, file names or addresses in this protocol."""
import base64,json,sys,math,time
import capture,device,evidence,rules,safety,battle
from host import describe

class Watch:
    """Absolute device cutoff. The adjustable command limits live in safety.py."""
    cutoff=8
    def __init__(self):
        self.key=None
        self.at=time.monotonic()
    def check(self,s):
        cursor=s.get('cursor')
        if cursor and cursor[0]=='P_cursor_00':
            previous=getattr(self,'anchor',None)
            if previous and unchanged(previous,s):s=previous
            else:self.anchor=s
        key=(safety.token(s),s.get('pos'),s.get('hp_bar_percent'))
        if key!=self.key:self.key,self.at,self.frame=key,time.monotonic(),s['frame']
        # Past the script's own limit on a blank screen or a battle playing, so that the script's stop is the one reported.
        self.cutoff=safety.patience(s)[1]+4 if safety.no_field(s) or safety.watching(s) else 8
        if device.overdue(time.monotonic()-self.at,self.cutoff+1,s['frame']-self.frame):
            raise safety.Stale('Device inactivity cutoff')

def visible(data):
    panes,cursor,pos,frame=data
    def clean(p):return {k:v for k,v in p.items() if k in ('name','of','kind','alpha','w','h','x','y','text')}
    return [[clean(p) for p in panes if p.get('alpha')],clean(cursor) if cursor and cursor.get('alpha') else None,pos,frame]

def unchanged(a,b):
    x,y=a.get('cursor'),b.get('cursor')
    # Over a machine's move panel the chosen pane flips between the Bag arrow and the move's power or accuracy.
    # Before the look at the message: only with the arrow chosen does the page count as one.
    def arrow(c):return c[0] in ('L_cursor_00','P_cursor_00') and c[1]==1852 and 963<=c[2]<=987
    def figure(c):return (c[0].isdigit() or c[0]=='—') and 1860<=c[1]<=1890 and 945<=c[2]<=1005
    if (x and y and (arrow(x) or figure(x)) and (arrow(y) or figure(y))
            and any(px==1412 and py>=890 for _,px,py in a['text'])):return safety.token(a)==safety.token(dict(b,cursor=x))
    if safety.message(a) or safety.message(b):return safety.message(a)==safety.message(b)
    if safety.token(a)==safety.token(b):return True
    if (x and y and all(c[0] in ('L_cursor_00','P_cursor_00') and c[1]==1852 and 963<=c[2]<=987 for c in (x,y))
            and any(px==1412 and py>=890 for _,px,py in a['text'])):
        return safety.token(a)==safety.token(dict(b,cursor=x))
    # An arrow that bobs on the spot: over a Box cell, on a shop's list, on a target, sideways in a menu.
    if safety.bobbing(x,y):return safety.token(a)==safety.token(dict(b,cursor=x))
    return False

class Endpoint:
    def __init__(self,s):
        self.d=device.Device(s)
        self.d.progress=Watch()
        self.tracker=None
        self.last=None
        self.stopped=False
        self.checks=[]
        self.probe=None
        self.delivered=[]
        self.fast=[]
        self.downgraded=False
        self.first_command=None
        self.began=None
        self.rules=rules.Keeper(s)

    def close(self):
        """The turn is over: let go of the game. The next turn opens it anew and checks it is the same one."""
        close=getattr(self.d.s,'close',None)
        if close:close()

    def keep(self,what,*args):
        """The run's rules. A fault in them must never stop the game."""
        try:return getattr(self.rules,what)(*args)
        except Exception as exc:self.rules.fault(f'{what}: {type(exc).__name__} {exc}'[:200])

    def check_rate(self):
        # Once the measured band or pacing changes, stay conservative through
        # the rest of this request. Never repeat a press already written.
        if self.fast and self.probe and not self.probe.valid():
            self.fast=[]
            self.d.continuous=False
            self.downgraded=True

    def view(self):
        data=visible(self.d.sense())
        self.last=describe(*data)
        if self.began is None:self.began=self.last['frame']
        self.check_rate()
        if self.probe:self.probe.observe(self.last)
        self.keep('look',self.last)
        self.d.progress.check(self.last)
        return [data,self.d.keyboard()]

    def recheck(self,old):
        # One fresh decision. A missing menu sample does not identify a new row.
        # Wait for the first readable frame, with no input during sampling.
        for _ in range(6):
            self.d.frames(2)
            self.view()
            now=self.last
            if not old or now.get('pos')!=old.get('pos') or unchanged(old,now):return
            if now.get('keyboard') or now.get('pending'):return
            shown,had=(set(map(tuple,s['text'])) for s in (now,old))
            # New words are another screen. Fewer of the same words are a page caught while it was drawn (hour7 turn 103).
            if not shown<=had:return
            # The whole page with the pointer in another row is a real move. In the same row its label can waver.
            if shown==had and now.get('cursor') and not (old.get('cursor') and abs(now['cursor'][2]-old['cursor'][2])<=12):return
            if not old.get('cursor') and not (old['text'] and shown!=had):return

    def call(self,key,args):
        d=self.d
        if key=='clock':return time.perf_counter_ns()
        if key=='stationary' and 'stick' in self.fast:
            import live_fast
            return live_fast.stationary(d)
        if key=='profile':
            import live_fast
            self.probe=d.probe=live_fast.Probe(live_fast.policy(),d.s)
            self.fast=self.probe.allowed()
            d.continuous='stick' in self.fast
            return self.fast
        if key=='events':
            start,=args
            if type(start)!=int or start< -1:raise ValueError('frame')
            return device.events(start)
        if key=='rules':
            self.keep('start',*args)
            if device.ROOT.name in ('lane-a','lane-b'):
                name=(device.ROOT/'save.name').read_text().strip()
                if name!=args[0]['run']:raise ValueError('save changed')
                d.watch_save(device.ROOT.parent/('save-'+name)/'save_0'/'main')
            return
        if self.first_command is None and getattr(d,'save_path',None) is not None:
            self.first_command=d.s.frame()
        if self.stopped:
            if key=='sense':return [visible(d.sense()),d.keyboard()]
            raise safety.Stale('Turn stopped')
        if key=='sense':return self.view()
        if key=='frames':
            n,=args
            if type(n)!=int or not 1<=n<=300:raise ValueError('frame range')
            d.frames(n)
            return self.view()
        if key=='frame':return d.s.frame()
        if key=='send':
            # A fourth value: the script side holds this A for the player's own answer to the question on this page.
            deliberate=len(args)==4 and args[0]=='press' and args[3] is True
            args=args[:3]
            old=self.last
            self.view()
            if old is None or not unchanged(old,self.last):
                check=dict(before=old,observed=self.last,action=args)
                self.checks.append(check)
                # No input was sent. Read once more before yielding the turn.
                self.recheck(old)
                accepted=bool(old and unchanged(old,self.last))
                check.update(final=self.last,accepted=accepted,rechecked=True)
                if not accepted:
                    if old and safety.message(old) and old['text']==self.last['text']:
                        check['fault']='Repeated refusal on same message'
                    raise safety.Stale(check.get('fault','Screen changed before input'))
            pressed=([args[1][0].upper()] if args[0]=='press' else
                     [b for _,names,_ in device.pad_steps(args[1][0]) for b in names] if args[0]=='pad' else [])
            why=self.keep('refuse',self.last) if device.CONFIRM&set(pressed) else None
            if why:raise device.Forbidden(why)
            keyname=args[1][0].upper() if args[0]=='press' else 'stick'
            self.check_rate()
            if self.fast or self.downgraded:
                import swift
                if d.keyboard():raise safety.Stale('Keyboard opened')
                current=swift.scene(self.last)
                if keyname=='A':
                    if (not deliberate and safety.choices(self.last) and not safety.selection(self.last)
                            and current not in ('bag','switch') and not swift.swap_popup(self.last)
                            and not battle.arrow_only(self.last)):
                        # swap() already selected both members. Require the same
                        # complete pair after the late-choice window too.
                        if not swift.swap_destination(self.last):
                            raise safety.Stale('Question still waiting for choices')
                        d.frames(24)
                        # A look can fall on a page half drawn (late1 a 709, clean5 a 240). Look again; whatever came up stays.
                        for look in range(8):
                            if look:d.frames(3)
                            self.view()
                            if (not d.keyboard() and swift.swap_destination(self.last)
                                    and unchanged(old,self.last) and old['pos']==self.last['pos']):break
                        else:raise safety.Stale('Swap destination changed')
                    if safety.message(self.last):
                        f=self.last['frame']
                        self.delivered.append([f,f,[t for t,x,y in self.last['text']]])
                    elif self.last.get('cursor') and (not old or swift.row(old)!=swift.row(self.last)
                                                         and not safety.bobbing(old.get('cursor'),self.last['cursor'])):
                        raise safety.Stale('Selection moved')
                if self.downgraded and args[0]=='press' and args[2]<3:
                    args=[*args[:2],3]
                if args[0]=='press' and args[2]<3 and swift.key_for(self.last,keyname) not in self.fast:
                    raise safety.Stale('Unverified short press')
            # At low speeds the move list misses single-frame directions.
            # Extend the one checked write, keeping the host's neutral frame and row check.
            if self.fast and args[0]=='press' and args[2]<3 and current=='moves' and keyname in ('UP','DOWN'):
                args=[*args[:2],3]
            if self.probe:self.probe.prepare(self.last,keyname,old)
            if self.probe and self.fast and args[0]=='press' and args[2]==1:
                speed=self.probe.cfg['speed'] if self.probe.cfg.get('trial') else self.probe.rate[0]
                if keyname=='A' and current in ('x','party','bag','fight'):
                    args=[*args[:2],3 if speed==4 else 2]
                elif current=='x' and keyname in ('LEFT','RIGHT'):args=[*args[:2],2]
                elif speed==4:args=[*args[:2],3 if current=='moves' else 2]
            d.send(*args)
            # During a long stick hold the device sees the new position
            # before the script can. Count idle time there from release.
            if (args[0]=='stick' and isinstance(getattr(d,'progress',None),Watch) and d.progress.key
                    and d.progress.key[1]!=self.last.get('pos')
                    and d.progress.frame>=d.inputs[-1][2]):
                d.progress.at=time.monotonic()
                d.progress.frame=d.inputs[-1][3]
            self.check_rate()
            return d.inputs[-1]
        if key=='type':
            why=self.keep('name',*args)
            if why:raise device.Forbidden(why)
            d.type_text(*args)
            return
        if key in ('drive','route'):
            import drive
            if key=='route' and 'stick' not in self.fast and not self.downgraded:raise ValueError('route inactive')
            self.check_rate()
            if self.probe:self.probe.prepare(self.last,'stick')
            return (drive.route if key=='route' else drive.run)(self,*args)
        if key=='tracker':
            if len(args)!=2 or not all(len(p)==2 and all(type(x) in (int,float) and math.isfinite(x) for x in p) for p in args):raise ValueError('points')
            self.tracker=capture.tracker(*args)
            return
        if key=='track':return self.tracker(self.last['pos'])
        raise ValueError('unsupported operation')

    def finish(self,since,film=None):
        d=self.d
        d.progress=safety.Progress()
        if self.fast and self.last:
            d.needed=self.last['frame']
            # Diagnostics read closed records only. Never read the device from a second thread.
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(1) as pool:
                prefetch=pool.submit(evidence.diagnostics,since)
                try:image=d.photo()
                except safety.Stale:image=None
                diagnostics=prefetch.result()
        else:
            try:image=d.photo()
            except safety.Stale:image=d.photo(latest=True)
            diagnostics=evidence.diagnostics(since)
        info={'input_checks':self.checks} if self.checks else {}
        if getattr(d,'save_path',None) is not None:
            info['race_sample']=d.sample()
            info['race_sample']['first_command']=self.first_command
        pages,hp=device.events(since)
        for a,b,lines in self.delivered:
            if not any(x<=a<=y+12 and sorted(t)==sorted(lines) for x,y,t in pages):
                pages.append([a,b,lines])
        if self.delivered:pages.sort(key=lambda r:r[0])
        if self.probe:
            self.probe.finish(pages,self.last)
            info['_edges']=[self.probe.first,self.probe.last]
        if self.last and (self.last.get('cursor') or [''])[0]=='P_cursor_00':
            info['device']='Input check v2: a horizontal wobble of the same raw arrow within 26 px on an otherwise identical menu no longer blocks a button.'
        rules=self.keep('report')
        if 'race_sample' in info:
            frames={row[0] for row in pages}
            loss=((rules or {}).get('book') or {}).get('more',{}).get('loss_frame')
            if isinstance(loss,int) and loss>since:frames.add(loss)
            sample=info['race_sample']
            if self.first_command is not None:frames.update((self.first_command,sample['photo']))
            sample['times']=device.event_ages(frames)
            sample['at']=device.time.time()
        if film is not None:
            # An extra look. Whatever goes wrong with it, the turn goes on.
            try:
                end=max(self.last['frame'],d.photo_frame or 0)
                sheet,frames,cut=capture.film(self.began,end,film)
                info['film']=base64.b64encode(sheet).decode()
                info['film_note']=(f'{len(frames)} picture{"s"[:len(frames)!=1]} attached, game frames '+' '.join(map(str,frames))
                                   +('. Nothing earlier is stored.' if cut else ''))
            except Exception:info['film_note']='unavailable'
        return dict(**info,rules=rules,image=image,pages=pages,hp_changes=hp,buttons=d.buttons,inputs=d.inputs,**diagnostics)

def serve(endpoint,make=None):
    """Answers one turn, ending with 'finish'. With make, turn after turn: every turn gets a new endpoint, so that nothing
    of the one before (rules read, tracker, probe, stopped flag, film, fast profile) is left."""
    for line in sys.stdin:
        key,args=json.loads(line)
        if endpoint is None:endpoint=make()  # a game that is gone ends this program, before anything is pressed
        if key=='finish':
            print(json.dumps(endpoint.finish(*args)),flush=True)
            if not make:return
            endpoint.close()
            endpoint=None
            continue
        try:reply=dict(value=endpoint.call(key,args))
        except safety.Stale as exc:
            endpoint.stopped=True
            reply=dict(stale=str(exc))
        except device.Forbidden as exc:reply=dict(error=str(exc)[:200],refused=True,rule=True)
        except (ValueError,KeyError) as exc:reply=dict(error=str(exc)[:200],refused=True)  # bad arguments, not a crash
        except Exception as exc:reply=dict(error=str(exc)[:200])
        if getattr(endpoint,'downgraded',False):reply['_slow']=True
        print(json.dumps(reply),flush=True)

def load():
    """What a first walk and the closing picture would otherwise load while the character waits."""
    try:import drive,navigator,PIL.Image,PIL.ImageDraw,PIL.ImageFont
    except ImportError:pass

def urgent():
    """It holds and releases the buttons, and uses a few percent of one core. Behind a full PC at a lower rank than the game
    it was late by seconds (12-27). Set after loading, so that the loading itself takes nothing from another game."""
    if sys.platform=='win32':
        import ctypes
        ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1),0x8000)  # ABOVE_NORMAL_PRIORITY_CLASS, as the game

if __name__=='__main__':
    from sw import Sword
    make=lambda:Endpoint(Sword())
    endpoint=make()
    load()
    urgent()
    serve(endpoint,make)
