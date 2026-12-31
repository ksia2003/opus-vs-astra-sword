"""Replay a recorded sequence through Game.execute and the device writer."""
import json,sys,struct,tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import host,travel,capture,device
from test_link import Fake

KEYS={1<<i:k for i,k in enumerate("A B X Y LSTICK RSTICK L R ZL ZR PLUS MINUS LEFT UP RIGHT DOWN".split())}
sw=SimpleNamespace(AT={'buttons':8,'stick':16},BTN={v:k for k,v in KEYS.items()})

class Tape(Fake):
    def __init__(self,case):
        super().__init__()
        self.case=case
        self.start=self.f=case['state']['frame']
        self.trace=[]
        self.name=b''
        self.closed=False
    def row(self):
        s=self.case['state']
        for at,n,row in self.case.get('timeline',[]):
            if self.f-self.start>=at and len(self.trace)>=n:s=row
        return dict(s,frame=self.f)
    def rd(self,a,n):
        if a==device.TEXT:return self.name
        if a==device.KBD:return bytes([int(bool(self.rd(device.LIMIT,4)[0]))])
        if a==device.LIMIT:return struct.pack('<I',0 if self.closed else self.row().get('keyboard',self.case.get('keyboard',0)))
        return super().rd(a,n)
    def wr(self,a,d):
        if a==device.TEXT:self.name=d
        elif a==device.KBD:
            self.closed=True
            self.trace.append(['type_name',self.name[:-1].decode()])
        elif d!=bytes(8):
            v=[KEYS[int.from_bytes(d,'little')]] if a==8 else ['stick',*struct.unpack('<ii',d)]
            self.trace.append([*v,self.f-self.start])
        else:self.trace[-1].append(self.f-self.start)
        return super().wr(a,d)

def run(case,code=None):
    tape=Tape(case)
    g=host.Game(tape)
    g.raw=tape.row
    drives=iter(case.get('drives',[]))
    if case.get('drives'):
        def drive(goal,visual=None):
            args,result=next(drives)
            if args!=[goal,visual]:raise ValueError('different recorded destination')
            tape.trace.append(['drive',goal,visual])
            return result
        g.drive=drive
    targets=iter(case.get('targets',[]))
    if case.get('drives'):g.confirm_target=lambda:next(targets,None)
    with tempfile.TemporaryDirectory() as d,patch.dict(sys.modules,sw=sw),patch.object(travel,'WALLS',Path(d)/'walls'),patch.object(capture,'tracker',lambda *a:lambda p:next(targets,None)):
        if case.get('walls'):travel.WALLS.write_text(json.dumps(case['walls']))
        result=g.execute(code or case['code'],True)
    return dict(trace=tape.trace,frames=tape.f-tape.start,result=result)

if __name__=='__main__':
    for c in json.load(open('case.json'))['replays']:
        r=run(c)
        print(json.dumps(dict(trace=r['trace'],frames=r['frames'],error=r['result'].get('error'),stopped=r['result'].get('stopped'))))
