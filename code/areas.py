"""Private floor hints from the two positions of a crossing. No player-facing names."""
from functools import lru_cache
import json
import math

@lru_cache(1)
def crossings():
    import navigator as nav
    z=nav.archive()[0]
    return json.loads(z.read('crossings')) if 'crossings' in z.namelist() else {}

def near(p,q):
    return abs(p[1]-q[1])<=80 and math.dist(p[::2],q[::2])<=360

def crossed(before,after,hint):
    """Call only at an observed walking transition. Scenes and trains don't qualify."""
    if not hint or not hint[0]:return
    import navigator as nav
    sources=nav.allowed(hint)
    targets={dest for src in sources for a,dest,b in crossings().get(src,())
             if near(before,a) and near(after,b)}
    if len(targets)!=1:return
    dest=targets.pop()
    # Both endpoint positions must also agree with actual floor heights.
    for pos,areas in ((before,sources),(after,{dest})):
        if not any(min(abs(nav.heights(k,pos[::2])-pos[1]),default=999)<=12
                   for k in nav.archive()[1] if k.split('.')[0] in areas):
            return
    return dest

def banner(text):
    """Only literal English base-game banners. No goal, substring or predicted destination."""
    t=' '.join(text.split())
    import navigator as nav
    row=nav.places().get(t.replace('No.2','No. 2').replace("'",'’'))
    if row and any(not a.startswith(('a_wr02','a_wr03','a_d07','a_d08','a_d09')) for a in row['areas']):
        return t

def compatible(private,label):
    if not banner(label) and label!='Pokémon Center':return True
    import navigator as nav
    return private in nav.allowed([label,None])

def resolve(hint):
    """Resolve only observed pairs, never a proposed destination."""
    evidence,outer=hint
    label=evidence.get('label')
    private=evidence.get('private')
    if not private and evidence.get('walk'):
        private,pairs=evidence['walk']
        for before,after in pairs:
            private=crossed(before,after,[private,None])
            if not private:break
    if private and label and not compatible(private,label):private=None
    return [private or label,outer]
