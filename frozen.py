"""Did inputs stop doing anything? Reads the server's calls.jsonl only. A blinking eye or a moving background does not count as life: only the
hero's place, the words, the cursor and HP do. usage: frozen.py <run folder>, waits until the run ends, or reports unresponsive inputs."""
import json,math,sys,time
from pathlib import Path
SECONDS,INPUTS=60,5

def states(v):
    if isinstance(v,dict):
        if 'pos' in v and 'text' in v:yield v
        else:
            for x in v.values():yield from states(x)
    elif isinstance(v,(list,tuple)):
        for x in v:yield from states(x)

def same(a,b):
    if any(p is None or q is None for p,q in zip(a['pos'],b['pos'])) or math.dist(a['pos'],b['pos'])>3:return False
    if sorted(r[0] for r in a['text'])!=sorted(r[0] for r in b['text']):return False
    c,d=a.get('cursor'),b.get('cursor')
    # The hand bobs in place, a larger step is a move.
    return not c and not d or bool(c and d and c[0]==d[0] and max(abs(c[1]-d[1]),abs(c[2]-d[2]))<=40)

class Watch:
    def __init__(self):
        self.base=None
        self.since=None
        self.inputs=0
    def feed(self,r):
        """One calls.jsonl row. True once enough inputs in a row changed nothing for long enough."""
        if r.get('kind')!='result':return False
        res=r['result']
        seen=list(states(res.get('commands',[])))+[r['state']]
        alive=bool(r.get('pages') or r.get('hp_changes')) or any(self.base is None or not same(self.base,s) for s in seen)
        if alive:
            self.base,self.since,self.inputs=r['state'],r['t'],0
            return False
        self.inputs+=len(res.get('inputs',[]))
        return self.inputs>=INPUTS and r['t']-self.since>=SECONDS

def main(d):
    watch=Watch()
    done=0
    while not (d/'ended').exists():
        try:lines=(d/'calls.jsonl').read_text().split('\n')[:-1]
        except FileNotFoundError:lines=[]
        for line in lines[done:]:
            r=json.loads(line)
            if watch.feed(r):
                (d/'idle-warning').write_text(f"inputs without effect since {watch.since}, turn {r['n']}")
                return
        done=len(lines)
        time.sleep(5)
if __name__=='__main__':main(Path(sys.argv[1]))
