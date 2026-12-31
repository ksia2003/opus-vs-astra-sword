"""deploy.py FILE... : puts program files into the running race without closing a game (12-29).
The files are already changed and tested here. Both lanes' inputs are held between two turns, both PC folders get the files, and the two
players start again with the new code (their conversation goes on). Files that only this server uses need no PC part: they are skipped there.
For what is not used by a player or on the PC (screen, live, record, watch) restart that one service instead."""
import contextlib,subprocess,sys,time
from pathlib import Path
import daily,duo,finish
HERE=Path(__file__).resolve().parent
def main(names):
    for n in names:
        if not (HERE/n).is_file():raise SystemExit('no file '+n)
    device=[n for n in names if n in duo.files()]
    run=duo.CURRENT.resolve()
    up=[k for k in 'ab' if duo.active(k,'player')]
    with contextlib.ExitStack() as held:
        for k in 'ab':
            print(time.strftime('%T'),'waiting for the turn of',k,flush=True)
            held.enter_context(daily.lock(run/k))
        if device:
            out=subprocess.run([str(HERE/'patch.sh'),'ab',*device],text=True,capture_output=True,timeout=170)
            print(out.stdout,out.stderr[-500:],flush=True)
            if out.returncode or 'DIFFERENT' in out.stdout or out.stdout.count(' ok')!=2*len(device):raise SystemExit('PC copy failed, players left as they are')
        up=[k for k in up if not finish.ready(run/k)]
        for k in up:subprocess.run(['systemctl','--user','restart',duo.unit(k,'player')],check=True)
    print(time.strftime('%T'),'done: PC',device or 'nothing','players restarted',up)
if __name__=='__main__':main(sys.argv[1:])
