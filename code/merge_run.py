"""Bring the tool repairs of a finished run into the main code: merge_run.py runs/<run> [--apply] [--only 2,5]

A repair made while playing lives in that run's folder alone. This lists each one in use at the end of the run and shows
whether it still fits the main code, whether its own regression fails before and passes after it, and whether every test
passes with all of them. Without --apply nothing outside a temporary copy changes."""
import argparse,json,os,shutil,subprocess,sys,tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from engineering import active_tests,included
from workshop import HERE,edits,install,prepare,put,regression,snapshot

LINKED=('__pycache__',)

def ended(folder):
    return (folder/'ended').exists() or not (folder/'calls.jsonl').exists()

def evidence(job):
    """What the regression reads. The recordings are only taken when it opens them."""
    copy=job/'copy'
    test=(copy/'regression.py').read_text()
    names=['regression.py','case.json']
    if 'turns.jsonl' in test:names.append('turns.jsonl')
    if 'panes' in test:names+=[p.name for p in sorted(copy.glob('panes*.json'))]
    return [copy/n for n in names if (copy/n).is_file()]

def check(job,before,after):
    """(fails without the change, passes with it, last line of a surprising result), in the sandbox the engineer had."""
    out=[]
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)/'copy'
        prepare(folder,before,json.loads((job/'copy/case.json').read_text()))
        for p in evidence(job):shutil.copyfile(p,folder/p.name)
        for source in (before,after):
            install(folder,source)
            out.append(regression(folder))
    why='' if not out[0][0] and out[1][0] else (out[1][1] if not out[1][0] else 'also passes without the change').strip().splitlines()
    return not out[0][0],out[1][0],why if isinstance(why,str) else (why or [''])[-1][:200]

def mirror(folder,source,cases):
    """A throwaway copy of the program: files copied, large folders linked, merged/ rebuilt."""
    for p in HERE.iterdir():
        if p.name in LINKED:continue
        if p.is_file():shutil.copyfile(p,folder/p.name)
        elif p.name=='merged':shutil.copytree(p,folder/p.name)
        else:(folder/p.name).symlink_to(p,target_is_directory=True)
    install(folder,source)
    keep(folder/'merged',cases)

def keep(folder,cases):
    folder.mkdir(exist_ok=True)
    for name,job in cases.items():
        (folder/name).mkdir(exist_ok=True)
        for p in evidence(job):shutil.copyfile(p,folder/name/p.name)

def suite(source,cases):
    """Every test file against a copy, two at a time. Returns (tests run, {file: last lines} of failures)."""
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        mirror(folder,source,cases)
        # The broadcast code is a sibling of this folder, which the copy does not have beside it.
        env=dict(os.environ,PYTHONPATH=str(HERE.parent/'bb2-repo/broadcast/ops'))
        def one(p):
            with (folder/(p.name+'.log')).open('w') as out:
                try:code=subprocess.run([sys.executable,'-m','unittest',p.stem],cwd=folder,env=env,stdout=out,stderr=subprocess.STDOUT,timeout=600).returncode
                except subprocess.TimeoutExpired:code=1
            return p.name,code,(folder/(p.name+'.log')).read_text(errors='replace')
        count,failed=0,{}
        with ThreadPoolExecutor(2) as pool:
            for name,code,log in pool.map(one,sorted(folder.glob('test_*.py'))):
                ran=[l.split()[1] for l in log.splitlines() if l.startswith('Ran ')]
                count+=int(ran[-1]) if ran else 0
                if code or not ran:failed[name]=log[-600:]
    return count,failed

def review(folder,only=None):
    """(rows for the report, resulting source, new cases). A change that no longer fits is left out, later ones go on."""
    db=json.loads((folder/'engineering/desk.json').read_text())
    if not isinstance(db['base'],dict):raise SystemExit('This run is from before repairs covered several files.')
    source,rows,cases,earlier=snapshot(),[],{},db['base']
    latest={c['job'] for c in active_tests(db['changes'],None)}
    for c in db['changes']:
        previous,earlier=earlier,c['source']
        if only and c['id'] not in only:continue
        job=folder/'engineering'/c['job']
        name=f"{folder.name}-{c['job']}"
        row=dict(name=name,turn=c['turn'],request=db['items'][str(c['id'])]['messages'][-1][:110],files=sorted({r[0] for r in c['patch']}))
        rows.append(row)
        if (HERE/'merged'/name/'regression.py').is_file():
            row['state']='already merged with its regression'
            continue
        there=included(source,c['patch'])
        try:after=source if there else edits(source,c['patch'])
        except (ValueError,SyntaxError) as exc:
            row['state']=f'does not fit the main code: {exc}'
            continue
        # A later revision of the same request replaces this regression.
        if c['job'] in latest:
            red,green,why=check(job,previous if there else source,after)
            row.update(fails_before=red,passes_after=green)
            if not (red and green):
                row['state']='regression: '+why
                continue
            cases[name]=job
        row['state']='in the main code already, regression to add' if there else 'ready'
        source=after
    return rows,source,cases

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('folder',type=Path)
    a.add_argument('--apply',action='store_true')
    a.add_argument('--only',type=lambda s:{int(v) for v in s.split(',')})
    a=a.parse_args()
    folder=a.folder.resolve()
    if a.apply and not ended(folder):raise SystemExit('The run is still going. Merge it after it has ended.')
    old=snapshot()
    rows,source,cases=review(folder,a.only)
    for r in rows:
        print(f"{r['name']} (turn {r['turn']}, {', '.join(r['files'])}): {r['state']}")
        print(f"  {r['request']}")
        if 'fails_before' in r:print(f"  regression: fails before {'yes' if r['fails_before'] else 'NO'}, passes after {'yes' if r['passes_after'] else 'NO'}")
    skipped=[r for r in rows if r['state'].startswith(('does not fit','regression'))]
    if not cases and source==old:
        print('Nothing to merge.' if rows else 'No repairs were in use at the end of this run.')
        return 1 if skipped else 0
    count,failed=suite(source,cases)
    print(f'all tests with these changes: {count} run, {len(failed)} files failing')
    for name,log in failed.items():print(f'--- {name}\n{log}')
    if failed:return 1
    if not a.apply:
        print('Nothing was changed. Add --apply to merge.')
        return 1 if skipped else 0
    # The tests took a while and someone else may have edited these files meanwhile.
    if snapshot()!=old:raise SystemExit('The main code changed during the check. Run it again.')
    put(folder/'engineering/before_merge.json',old)
    install(HERE,source)
    keep(HERE/'merged',cases)
    print('Merged:',', '.join(n for n in old if old[n]!=source[n]) or 'regressions only','| previous files in',folder/'engineering/before_merge.json')
    print('Send the changed files to the PC before the next run.')
    return 1 if skipped else 0

if __name__=='__main__':sys.exit(main())
