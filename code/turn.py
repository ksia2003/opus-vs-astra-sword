"""Runs in the same isolated environment as the engineer's tests."""
import sys,json,time
from pathlib import Path
import host,safety,travel,capture,toolkit,device

class Refused(RuntimeError,ValueError):
    """The device rejected the arguments. Nothing broke."""

_profile=None

def call(key,*args):
    print(json.dumps([key,args]),file=sys.__stdout__,flush=True)
    r=json.loads(sys.stdin.readline())
    if r.get('_slow') and _profile is not None:_profile.disable()
    if 'stale' in r:raise safety.Stale(r['stale'])
    if r.get('rule'):raise device.Forbidden(r['error'])
    if 'error' in r:raise (Refused if r.get('refused') else RuntimeError)(r['error'])
    return r['value']

class Remote(host.Game):
    protect=True
    sample=None
    def __init__(self):
        super().__init__(self)
    def frame(self):return call('frame')
    def sense(self):
        if self.sample is None:self.sample=call('sense')
        return self.sample[0]
    def keyboard(self):
        self.sense()
        return self.sample[1]
    def read(self):
        # A token-bound input already has a candidate from the last frame.
        # Endpoint.send still captures the live cursor and verifies the row.
        if not (self.quick and self.trust and getattr(self,'checking_button',False)
                and self.sample and not self.sample[1] and self.quick.immediate(self.raw())):
            self.sample=None
        return super().read()
    def frames(self,n):
        self.steady=None
        self.sample=call('frames',n)
    def send(self,*args):
        self.steady=None
        # The device compares the screen once more. What a question means was settled here, with the player's own code.
        self.inputs.append(call('send',*args,*((True,) if self.deliberate and args[0]=='press' else ())))
        self.deliberate=False
        self.sample=None
    def confirm_target(self):return call('track')
    def route(self,legs,tol):
        self.sample=self.steady=None
        return call('route',legs,tol,next(iter(travel.whereabouts()),None))
    def drive(self,goal,visual=None):
        self.sample=self.steady=None
        # The device plans the route before the first stick input and watches its own cutoff.
        # Counting that time as inactivity discarded the answer (no path and the nearest point).
        began,start=time.monotonic(),self.frame()
        # The name of the place tells apart floors which share these coordinates.
        value=call('drive',goal,visual,*travel.whereabouts())
        if self.progress.key is not None:
            self.progress.at+=time.monotonic()-began
            self.progress.frame+=self.frame()-start
        return value
    def type_text(self,value):
        call('type',value)
        self.sample=self.steady=None

def track(*args):
    call('tracker',*args)
    return lambda p:call('track')

def main():
    global _profile
    line=sys.stdin.readline()
    if not line:return  # a sandbox that was made ready and never used
    q=json.loads(line)
    host.events=lambda start:call('events',start)
    capture.tracker=track
    travel.WALLS=Path('/tmp/walls.json')
    travel.WALLS.write_text(json.dumps(q['walls']))
    g=Remote()
    if q.get('quick'):
        from swift import Frames
        g.quick=_profile=Frames(q['quick'])
        g.quick.field=q.get('known_field')
    g.shown=q.get('shown')
    result=g.execute(q['code'],True,q['first_id'])
    automatic=None
    try:
        g.trust=True
        if q.get('strategy_read') and not q['code']:
            import menus
            result['inventory']=menus.inventory(g)
        state=g.read()
        if q['code'] and host.nextscreen.notice(state):
            automatic=time.monotonic()
            g.log.append(['notice',[],state])
            state=host.nextscreen.settle(g,state)
    except safety.Stale as exc:
        def last():
            # The device may run into its own limit at this very look. From then on it only shows and checks nothing, so the next
            # look is answered. Left uncaught it ended this program, and the line to the game took a minute to come back (12-30:
            # clean6 b 133, clean7 a 50).
            g.sample=None
            try:return g.raw()
            except safety.Stale:
                g.sample=None
                return g.raw()
        state=last()
        # A menu blinks. An empty look would tell the player that nothing is there, and the page would count as never shown (clean5
        # b 407). No frames may be asked for any more, but looking again is allowed.
        for _ in range(8):
            if state['text'] or state.get('keyboard'):break
            time.sleep(.05)
            state=last()
        result.update(stopped=str(exc))
    if automatic is not None:result['_automatic']=time.monotonic()-automatic
    travel.attach(state)
    extra=toolkit.details(json.loads(json.dumps(state)))
    if extra:state['details']=extra
    print(json.dumps(['done',dict(state=state,result=result,walls=json.loads(travel.WALLS.read_text()))]),flush=True)

if __name__=='__main__':main()
