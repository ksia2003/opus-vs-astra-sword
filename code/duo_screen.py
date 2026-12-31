"""One state stream for the two windows and a monotone broadcast clock."""
import json, signal, threading, copy, queue, re, subprocess
import sys
import time
from pathlib import Path
import screen, status, race, sound
from workshop import put, log
from daily import load

class Feed(screen.Feed):
    def __init__(self,folder):
        self.levels={}
        self.plans,self.number=0,None
        self.ear=sound.Lane()
        super().__init__(folder)
        self.badges=set(load(folder/'badges.json'))
        self.s.update(model=race.names(load(folder.parent/'race.json'))[folder.name],effort='high')
        self.cost={}
        self.turn=0
    def numbered(self,lane):
        """The number of a strategy time, as of its start: its record is written before the page goes."""
        board=lane.get('strategy')
        if board is None:self.number=None
        else:
            self.number=self.number or self.plans+1
            board['number']=self.number
    def show(self):
        super().show()
        self.levels.update({m['name']:m['level'] for m in self.s['party'] if m.get('level')})
        for m in self.s['boxed']+self.s['fallen']:
            if m['name'] in self.levels:m['level']=self.levels[m['name']]
    def row(self,r):
        super().row(r)
        try:self.ear.row(r)
        except Exception:pass   # sound is never worth the picture
        if r['kind']=='play':self.turn=r['n']
        if r['kind']=='strategy':self.plans+=1
        for _,_,lines in r.get('pages',[]):
            self.badges.update(status.BADGE.findall(' '.join(lines).replace('\n',' ')))
    def read(self):
        s=self.poll()
        self.show()  # a loss can be confirmed between player turns
        for path in (self.folder/'engineering').glob('*/usage.jsonl'):
            stamp=path.stat().st_mtime_ns
            if self.cost.get(path,(None,))[0]!=stamp:
                try:self.cost[path]=(stamp,sum(r['usd'] for r in map(json.loads,path.read_text().splitlines())))
                except (KeyError,ValueError):pass
        data={k:s.get(k) for k in ('model','effort','rest','now','recent','thought','party','boxed','fallen')}
        c=load(self.folder/'control.json')
        waiting=c.get('reason')=='waiting its turn'
        if waiting:
            data.update(waiting=True,picture=screen.image(self.folder/f'view-{self.turn}.jpg'))
        try:heartbeat=time.time()-(self.folder/'playing').stat().st_mtime<4
        except FileNotFoundError:heartbeat=False
        if not heartbeat and not waiting:data['rest']=True
        data['playing']=heartbeat and not s['rest'] and c.get('reason')!='saving'
        return dict(data,badges=sorted(self.badges),usd=s['usd']+sum(x[1] for x in self.cost.values()))

class Clock:
    def __init__(self,folder):
        self.folder=folder
        old=load(folder/'clock.json')
        self.clock=old.get('clock',0)
        self.down=old.get('down',dict(a=0,b=0))
        self.last=None
        self.running=set()
        self.played=old.get('played',dict(a=0,b=0))
        self.air=False
        self.waiting=set()
    def tick(self,now,lanes,air=False):
        elapsed=0 if self.last is None else max(0,now-self.last)
        if self.air:self.clock+=elapsed
        self.air=air
        for k in self.running:self.played[k]+=elapsed
        for k in set(lanes)-self.running-self.waiting:self.down[k]+=elapsed
        self.waiting={k for k,v in lanes.items() if v.get('waiting')}
        active={k for k,v in lanes.items() if v.get('playing') and not v['rest'] and k not in self.waiting}
        for k in lanes:lanes[k]['seconds']=int(self.played[k])
        if active!=self.running:
            log(self.folder/'intervals.jsonl',dict(at=now,playing=sorted(active),clock=self.clock))
        self.running,self.last=active,now
        return dict(clock=self.clock,played=self.played,down=self.down,running=air,at=now)

# The server's word for the games' sound (audio/cable.c) is also left in one small file: a or b demands that side, - is free.
# Written with every page, so that the games can tell a free hand from a server that has stopped.
LOOP="""cd /mnt/d/swsh/lane-a/overlay/data || exit 1
while IFS= read -r line; do
  printf %s "$line" > duo.tmp
  for i in 1 2 3 4 5 6 7 8; do mv -f duo.tmp duo.json 2>/dev/null && break; sleep .03; done
  case $line in *'"heard": "a"'*) h=a;; *'"heard": "b"'*) h=b;; *'"heard": "-"'*) h=-;; *) h=;; esac
  if [ -n "$h" ]; then printf %s "$h" 2>/dev/null >/mnt/d/swsh/heard; fi
done"""

def on_air(folder,now):
    # A silent trial never polls OBS. The live service owns the broadcast heartbeat.
    live=load(folder/'live.json')
    return bool(live.get('primary') and 0<=now-live.get('at',0)<45
                and live.get('youtube','active')=='active' and live.get('life','live')=='live')

class Pages:
    """The text of both games as it comes, over one open line. A lost line is opened again; the page then lives on the turns alone."""
    TAIL='cd /mnt/d/swsh || exit 1; tail ---disable-inotify -s 0.4 -n 2 -F lane-a/pages.jsonl lane-b/pages.jsonl 2>/dev/null & cat >/dev/null; kill $!'
    def __init__(self,command=None):
        self.command=command or ['pc-run','bash','-c',self.TAIL]
        self.queue=queue.SimpleQueue()
        self.stop=threading.Event()
        self.process=None
        self.thread=threading.Thread(target=self.run,daemon=True)
        self.thread.start()
    def run(self):
        while not self.stop.is_set():
            try:
                self.process=subprocess.Popen(self.command,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
                self.read(self.process.stdout)
            except OSError:pass
            finally:
                if self.process:
                    self.process.kill()
                    self.process.wait()
            self.stop.wait(3)
    def read(self,stream):
        lane=None
        for raw in stream:
            head=re.fullmatch(rb'==> lane-([ab])/pages\.jsonl <==\s*',raw)
            if head:lane=head[1].decode();continue
            try:start,end,lines=json.loads(raw)
            except (ValueError,TypeError):continue
            if lane:self.queue.put((lane,start,end,lines))
    def give(self,feeds):
        while not self.queue.empty():
            lane,*page=self.queue.get()
            try:feeds[lane].live(*page)
            except (ValueError,TypeError,KeyError,IndexError):pass
    def close(self):
        self.stop.set()
        if self.process:self.process.kill()

class Transfer:
    """Keep only the latest snapshot while a previous frame is in flight."""
    def __init__(self):
        self.pipe=screen.Pipe(LOOP)
        self.condition=threading.Condition()
        self.pending=None
        self.done=False
        self.thread=threading.Thread(target=self.run,daemon=True)
        self.thread.start()

    def send(self,data,prefix):
        with self.condition:
            self.pending=(copy.deepcopy(data),prefix)
            self.condition.notify()

    def run(self):
        try:
            while True:
                with self.condition:
                    self.condition.wait_for(lambda:self.done or self.pending)
                    if not self.pending:return
                    data,prefix=self.pending
                    self.pending=None
                self.pipe.send(data,prefix=prefix)
        finally:self.pipe.close()

    def close(self):
        with self.condition:
            self.done=True
            self.condition.notify()
        self.thread.join(7)

def main(folder):
    feeds={k:Feed(folder/k) for k in 'ab'}
    pipe=Transfer()
    pages=Pages()
    state={k:dict(rest=True) for k in feeds}
    mixer=sound.Mixer(folder)
    def send():
        now=time.time()
        t=load(folder/'clock.json') or dict(clock=0,at=now)
        race.screen(folder,state,t['clock'],now)
        for k,f in feeds.items():f.numbered(state[k])
        try:mixer.step(now,{k:f.ear for k,f in feeds.items()},{k:load(folder/k/'control.json') for k in feeds})
        except Exception:pass   # the last side stays
        # A frozen race clock is not a stale overlay.
        pipe.send(dict(t,at=now if all(v.get('final') for v in state.values()) else t['at'],
                       heard=mixer.heard,lanes=state),prefix='')
    try:
        while True:
            pages.give(feeds)
            for k,f in feeds.items():
                try:state[k]=f.read()
                except (OSError,ValueError,TypeError,KeyError,IndexError):state[k]=dict(rest=True)
            send()
            time.sleep(.5)
    finally:
        for s in state.values():s['rest']=True
        send()
        pipe.close()
        pages.close()

if __name__=='__main__':
    signal.signal(signal.SIGTERM,lambda *a:sys.exit(0))
    main(Path(sys.argv[1]))
