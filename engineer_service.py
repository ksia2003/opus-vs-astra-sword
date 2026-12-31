"""One persistent CLI owner. Only Desk.boundary in the player installs results."""
import threading,json,time,sys,queue
from pathlib import Path
from engineering import Desk,version
from workshop import put

def dispatch(d,prior,slot=0):
    token=d.busy+'-'+version(d.source)
    d.ticket=token
    put(d.root/('ticket2.json' if slot else 'ticket.json'),dict(token=token,job=d.busy,base=d.source,prior=[p.parent.name for p in prior]))

def collect(d,slot=0,token=None):
    path=d.root/('answer2.json' if slot else 'answer.json')
    if path.exists():
        r=json.loads(path.read_text())
        if r['token']==(token or d.ticket):
            d.finished.put(tuple(r['result']))
            return True

def serve(folder,slot=0):
    root=folder/'engineering'
    root.mkdir(exist_ok=True,parents=True)
    worker=Desk.__new__(Desk)
    worker.backends={}
    worker.closed=False
    worker.finished=queue.Queue()
    worker.broker=None
    worker.root=root
    while True:
        time.sleep(.4)
        if not (root/('ticket2.json' if slot else 'ticket.json')).exists():continue
        ticket=json.loads((root/('ticket2.json' if slot else 'ticket.json')).read_text())
        answer=root/('answer2.json' if slot else 'answer.json')
        if answer.exists() and json.loads(answer.read_text())['token']==ticket['token']:continue
        worker.work(ticket['job'],ticket['base'],[root/n/'copy' for n in ticket['prior']],slot)
        put(answer,dict(token=ticket['token'],result=worker.finished.get()))

def shared(folder):
    """One engineer conversation serves the oldest of both lanes' pending tickets."""
    from workshop import Broker
    worker=Desk.__new__(Desk)
    worker.closed=False
    worker.finished=queue.Queue()
    from care import load
    provider=load(folder/'race.json').get('engineer','opus')
    worker.broker=Broker(folder/'engineer',provider)
    worker.backends={0:worker.broker}
    while True:
        from finish import over
        race=load(folder/'race.json')
        if over(race):return
        pending=[]
        for key in 'ab':
            if race.get('lanes',{}).get(key,{}).get('end') or race.get('timeout'):continue
            root=folder/key/'engineering'
            for path in root.glob('ticket*.json'):
                ticket=json.loads(path.read_text())
                answer=path.with_name(path.name.replace('ticket','answer'))
                if answer.exists() and json.loads(answer.read_text())['token']==ticket['token']:continue
                pending.append((path.stat().st_mtime_ns,path,answer,ticket))
        if not pending:
            time.sleep(.4)
            continue
        _,path,answer,ticket=min(pending)
        worker.root=path.parent
        worker.work(ticket['job'],ticket['base'],[worker.root/n/'copy' for n in ticket['prior']])
        put(answer,dict(token=ticket['token'],result=worker.finished.get()))

if __name__=='__main__':
    if '--shared' in sys.argv:sys.exit(shared(Path(sys.argv[1])))
    threading.Thread(target=serve,args=(Path(sys.argv[1]),1),daemon=True).start()
    serve(Path(sys.argv[1]))
