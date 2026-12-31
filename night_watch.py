"""One word for the schedule: waiting, ok, over, or what is wrong. Asked twice a minute apart, so that a restart of its own does not wake anyone."""
import json,os,re,subprocess,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
NAME=sys.argv[1] if len(sys.argv)>1 else 'night1'
def look():
    run=HERE/'runs/duo'
    if not run.exists() or run.resolve().name!=NAME:return 'waiting'
    from finish import over
    from care import load
    if over(load(run/'race.json')):return 'over'
    if (run/'night.json').exists():
        if json.loads((run/'night.json').read_text()).get('ended'):return 'over'
    elif (run/'REPORT.md').exists():return 'over'
    try:r=subprocess.run([sys.executable,'duo.py','status'],cwd=HERE,capture_output=True,text=True,timeout=100)
    except subprocess.TimeoutExpired:return 'status does not answer'
    # Only a timed night prints its phase. Any other run is armed for as long as resume.json is there.
    if (f'{NAME} running' not in r.stdout) if (run/'night.json').exists() else not (run/'resume.json').exists():return 'over'
    return word(r.returncode,r.stdout+r.stderr)
def word(code,out):
    if code==0:return 'ok'
    # duo.py status words these without changing numbers, so they pass through whole.
    alarm=next((l for l in out.splitlines() if l.startswith('alarm: ')),None)
    if alarm:
        # A lasting alarm must not hide a later death of a game or a service. Waits and retries come and go, so they are left out.
        last=(out.strip().splitlines() or [''])[-1].split('; ')
        hard=[re.sub(r'\d+','#',b) for b in last if re.search('down|stopped|stale|missing|disk|memory|unavailable|overdue|failed',b)]
        return 'problem '+'; '.join([alarm[7:],*hard])[:400]
    lines=[l for l in out.splitlines() if re.search('wrong|problem|fault|dead|stale|missing|stopp|down|error|이상',l,re.I)]
    return 'problem '+re.sub(r'[\d.:-]+','#',(lines or ['status says 1'])[0])[:160]
OUT=HERE/f'runs/{NAME}.state'
def main():
    if '--loop' in sys.argv:            # the slow asking, on its own; a trouble counts when it is still there a minute later
        while True:
            first=look()
            if first.startswith(('problem','status')):
                time.sleep(75); second=look()
                first=second if second.startswith(('problem','status')) else 'ok'
            OUT.write_text(first)
            if first=='over':break
            time.sleep(60)
    else:                               # what the schedule runs: it may take 30 seconds at most
        text=OUT.read_text() if OUT.exists() else 'the watcher has not started'
        print(text if text=='over' or time.time()-OUT.stat().st_mtime<1200 else 'the watcher stopped')
if __name__=='__main__':main()
