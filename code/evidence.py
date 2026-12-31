"""Read the game's own observation log. Only changed panes are transferred."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def recent(name,limit):
    try:
        with (ROOT/name).open('rb') as f:
            offset=max(0,f.seek(0,2)-limit)
            f.seek(offset)
            if offset:f.readline()
            for line in f:
                try:yield json.loads(line)
                except (UnicodeError,ValueError):pass
    except FileNotFoundError:return

def diagnostics(since):
    rows=list(recent('panes.jsonl',384*1024))
    if rows:
        earlier=[x for x in rows if x[0]<=since]
        rows=earlier[-1:]+[x for x in rows if x[0]>since]
    frames=list(recent('stills.jsonl',90000))
    spans=[]
    start=prev=None
    for t,f,*d in frames:
        if prev is None or t-prev>1 or t<prev or d[1]:
            start=t
        prev=t
        if f>=since and t-start>=20:spans.append(t-start)
    return dict(panes=rows,still=round(max(spans,default=0),2))
