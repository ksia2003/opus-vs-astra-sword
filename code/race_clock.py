"""Both server watch services can keep time. One writer even when OBS is offline."""
import fcntl,time,threading
from care import load
from workshop import put

def run(root,shutdown):
    from duo_screen import Clock,on_air
    from daily import allowed
    import race,finish
    with (root/'clock.lock').open('a') as gate:
        while not shutdown.is_set():
            try:fcntl.flock(gate,fcntl.LOCK_EX|fcntl.LOCK_NB);break
            except BlockingIOError:shutdown.wait(.4)
        clock=Clock(root)
        while not shutdown.is_set():
            now=time.time()
            d=load(root/'race.json')
            lanes={}
            for k in 'ab':
                f=root/k
                s=d.get('lanes',{}).get(k,{})
                if s.get('end') or s.get('final') or d.get('timeout'):
                    lanes[k]=dict(playing=False,waiting=True)
                    continue
                c=load(f/'control.json')
                try:heartbeat=now-(f/'playing').stat().st_mtime<3
                except OSError:heartbeat=False
                waiting=c.get('reason')=='waiting its turn'
                lanes[k]=dict(playing=heartbeat and bool(allowed(f)) and c.get('reason')!='saving',rest=False,waiting=waiting)
            ended=finish.over(d) or bool(d.get('timeout'))
            t=clock.tick(now,lanes,not ended and on_air(root,now))
            if t['clock']>=race.LIMIT:
                t.update(clock=race.LIMIT,running=False)
            put(root/'clock.json',t)
            if t['clock']>=race.LIMIT:race.expire(root)
            if ended:
                shutdown.set()
                return
            shutdown.wait(.25)

def start(root):
    shutdown=threading.Event()
    def keep():
        while not shutdown.is_set():
            try:run(root,shutdown)
            except OSError:shutdown.wait(1)
    # A watch service may leave immediately after the last letter. Flush
    # the stopped clock before its daemon thread exits.
    thread=threading.Thread(target=keep,daemon=True)
    thread.start()
    shutdown.worker=thread
    return shutdown

def stop(root):
    with (root/'clock.lock').open('a') as gate:
        fcntl.flock(gate,fcntl.LOCK_EX)
        t=load(root/'clock.json')
        if t and t.get('running'):put(root/'clock.json',dict(t,running=False,at=time.time()))
