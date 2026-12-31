"""Runs on the PC (record.py sends it, with CFG put in front). Prints one line of JSON.
list: our recordings, and which of them nothing is writing.
print: size and MD5 of one of those, and whether the Drive has it whole. give: its bytes on stdout, no faster than cfg['rate'] MB/s.
drop: deletes it here, only when the Drive's copy has the same size and MD5.
move: the old way in one go, straight from here. Only for when the server's own Drive folder is not there: the login here shares its
key with everybody who uses rclone, and Google refused the last step of an upload again and again (12-30: 1.8 GB sent five times, 82 min)."""
import hashlib,json,os,subprocess,sys,time

PS='/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe'
# A file OBS still writes cannot be opened without sharing. Its size and time on NTFS do not tell.
PROBE="$input | ForEach-Object { try { [IO.File]::Open($_,'Open','Read','None').Close(); $_ } catch {} }"

def windows(path):
    drive,rest=path[len('/mnt/'):].split('/',1)
    return drive.upper()+':\\'+rest.replace('/','\\')

def unwritten(paths):
    if not paths:return []
    r=subprocess.run([PS,'-NoProfile','-Command',PROBE],input=''.join(windows(p)+'\n' for p in paths),
                     capture_output=True,text=True,errors='replace',timeout=60,check=True)
    free={line.rstrip('\r') for line in r.stdout.split('\n')}
    return [p for p in paths if windows(p) in free]

def names(folder):
    if not os.path.isdir(folder):return []
    return sorted(n for n in os.listdir(folder) if n.endswith('.mkv'))

def md5(path):
    h=hashlib.md5()
    with open(path,'rb') as f:
        for block in iter(lambda:f.read(1<<22),b''):h.update(block)
    return h.hexdigest()

def rclone(*args,timeout=600):
    conf=os.path.expanduser('~/.config/rclone/ksia2003.conf')
    return subprocess.run(['rclone','--config',conf,*args],capture_output=True,text=True,errors='replace',timeout=timeout)

def whole(dest,name,size,digest):
    r=rclone('lsjson','--hash','--files-only','--low-level-retries','30',dest)
    if r.returncode==3:return False  # no such folder yet
    if r.returncode:raise RuntimeError('Drive not listed: '+r.stderr.strip()[-150:])
    for x in json.loads(r.stdout):
        hashes={k.lower():v for k,v in x.get('Hashes',{}).items()}
        if x['Name']==name and x['Size']==size and hashes.get('md5')==digest:return True
    return False

def move(cfg,probe=unwritten):
    name=cfg['name']
    path=os.path.join(cfg['dir'],name)
    if name not in names(cfg['dir']) or not probe([path]):return dict(ok=False,why='still being written')
    size,digest=os.path.getsize(path),md5(path)
    took=None
    if not whole(cfg['dest'],name,size,digest):  # it may be there already, when only Google's last answer was lost
        start=time.time()
        # Drive often goes on refusing the upload it once refused (403, the shared key's limit) and takes a new one at once (12-29:
        # one session refused 23 times running, each time with the data sent again). So a session is given up early.
        r=rclone('copyto',path,cfg['dest']+'/'+name,'--bwlimit',cfg['rate'],'--transfers','1','--low-level-retries','12',
                 '--retries','5','--drive-chunk-size','64M','--log-level','DEBUG','--log-file','/tmp/gen8-rec-move.log',timeout=5400)
        took=round(time.time()-start,1)
        if r.returncode:return dict(ok=False,why='upload failed, rclone '+str(r.returncode),seconds=took)
        if not whole(cfg['dest'],name,size,digest):return dict(ok=False,why='copy on the Drive differs',seconds=took)
    if os.path.getsize(path)!=size:return dict(ok=False,why='file changed')
    os.remove(path)
    return dict(ok=True,bytes=size,seconds=took)

def give(path,rate,out,clock=time.monotonic,sleep=time.sleep):
    start,sent=clock(),0
    with open(path,'rb') as f:
        for block in iter(lambda:f.read(1<<20),b''):
            out.write(block)
            sent+=len(block)
            sleep(max(0,sent/(rate*1e6)-(clock()-start)))
    out.flush()

def main(cfg,probe=unwritten):
    if cfg['cmd']=='move':return move(cfg)
    if cfg['cmd'] in ('print','drop'):
        path=os.path.join(cfg['dir'],cfg['name'])
        if cfg['name'] not in names(cfg['dir']) or not probe([path]):return dict(ok=False,why='still being written')
        size,digest=os.path.getsize(path),cfg.get('md5') or md5(path)
        there=whole(cfg['dest'],cfg['name'],size,digest)
        if cfg['cmd']=='drop' and there and size==cfg['size']:os.remove(path)
        return dict(ok=True,size=size,md5=digest,there=there)
    all_=names(cfg['dir'])
    free=unwritten([os.path.join(cfg['dir'],n) for n in all_])
    return dict(all=all_,closed=[os.path.basename(p) for p in free])

if 'CFG' in globals() and CFG['cmd']=='give':give(os.path.join(CFG['dir'],CFG['name']),CFG['rate'],sys.stdout.buffer)
elif 'CFG' in globals():
    try:print(json.dumps(main(CFG)))
    except Exception as e:print(json.dumps(dict(ok=False,why=type(e).__name__+': '+str(e)[:200])))
