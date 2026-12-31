"""One monotonic timeline per lane. Signals never enter the player's reply."""
import json,os,time
from pathlib import Path

pending=None
answer_at=None


def sent():
    global pending
    if pending is None:return
    row=pending
    pending=None
    row['request_ns']=time.perf_counter_ns()
    row['close_ms']=(row['request_ns']-row['last_ns'])/1e6
    with Path(os.environ['SWORD_EDGE_LOG']).open('a') as f:f.write(json.dumps(row)+'\n')


def answered():
    global answer_at
    answer_at=time.perf_counter_ns()


def device(stamps):
    global pending,answer_at
    if not stamps or not os.getenv('SWORD_EDGE_LOG'):return
    first,last,delta,error=stamps
    pending=dict(last_ns=last+delta,clock_error_ms=error/1e6,answer_ns=answer_at)
    if answer_at and first:
        pending.update(first_ns=first+delta,open_ms=(first+delta-answer_at)/1e6)
    answer_at=None


if __name__=='__main__':
    import statistics,sys
    rows=[json.loads(line) for line in Path(sys.argv[1]).read_text().splitlines()]
    for k,limit in [('open_ms',100),('close_ms',250)]:
        pairs=[(r[k],r['clock_error_ms']) for r in rows if k in r]
        if not pairs:print(k,'no measurements');continue
        mid=statistics.median(v for v,e in pairs)
        high=statistics.median(v+e for v,e in pairs)
        print(k,len(pairs),'median',round(mid,2),'upper',round(high,2),'pass',len(pairs)>=100 and high<=limit)
