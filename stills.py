"""Index complete raw game frames on the PC clock and compare consecutive images."""
if __name__=='__main__' and __import__('sys').platform=='win32':
    import ctypes
    ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1),0x4000)  # BELOW_NORMAL_PRIORITY_CLASS
import capture,json,sys,time
from capture import ROOT
KEEP=1000  # frames left behind the reader when trimming (about 0.4 GB)
def trim(done):
    """Gives the disk space of the frames already read back to Windows. The file keeps its length and its places, so the port goes on
    writing at its end and every index stays true; what was read before reads as zeros."""
    import ctypes,struct
    from ctypes import wintypes as w
    k=ctypes.WinDLL('kernel32',use_last_error=True)
    k.CreateFileW.restype=w.HANDLE
    k.DeviceIoControl.argtypes=[w.HANDLE,w.DWORD,ctypes.c_void_p,w.DWORD,ctypes.c_void_p,w.DWORD,ctypes.POINTER(w.DWORD),ctypes.c_void_p]
    h=k.CreateFileW(str(capture.RAW),0x40000000,7,None,3,0,None)
    if h==w.HANDLE(-1).value:return False
    n=w.DWORD()
    end=struct.pack('<qq',0,max(0,done-KEEP)*capture.SIZE)
    try:return bool(k.DeviceIoControl(h,0x900C4,None,0,None,0,ctypes.byref(n),None) and  # FSCTL_SET_SPARSE
                    k.DeviceIoControl(h,0x980C8,end,16,None,0,ctypes.byref(n),None))      # FSCTL_SET_ZERO_DATA
    finally:k.CloseHandle(w.HANDLE(h))

def note(reason):
    try:print(time.time(),reason,file=sys.stderr,flush=True)
    except OSError:pass

def reclaim(index):
    for _ in range(3):
        try:
            if trim(index):return False
        except OSError:pass
        note('trim failed')
        time.sleep(.1)
    # Open and truncate the same file object, retaining the port's path and permissions.
    with capture.RAW.open('r+b') as raw:
        raw.truncate(0)
    note('raw picture file reset')
    return True

def main(limit=None,trimming=False):
    if sys.platform=='win32':
        import msvcrt
        lock=(ROOT/'stills.lock').open('a+b')
        msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
    from PIL import Image,ImageChops
    index=0
    old=None
    previous=-1
    resume='--resume' in sys.argv
    retry=0

    with (ROOT/'stills.jsonl').open('a' if resume else 'w') as log:
        while not (ROOT/'stop').exists():
            try:n=capture.RAW.stat().st_size//capture.SIZE
            except FileNotFoundError:n=0
            except OSError as e:
                note(str(e)[:100])
                time.sleep(.1)
                continue
            if resume and n:
                index=max(0,n-1)
                resume=False
            if index>=n:
                time.sleep(.015)
                continue
            now=time.time()
            try:
                record=capture.read(index)
                if not record:raise ValueError('short raw frame')
                frame,data=record
                if frame<=previous:raise ValueError('raw frames out of order')
            except (OSError,ValueError) as exc:
                note(str(exc)[:100])
                retry+=1
                if retry>=5 and index+1<n:index+=1;retry=0
                time.sleep(.05)
                continue
            retry=0
            previous=frame
            image=Image.frombytes('RGB',(480,270),data).convert('L').resize((160,90),Image.Resampling.BOX)
            hist=(ImageChops.difference(image,old) if old is not None else image).histogram()
            print(json.dumps([round(now,3),frame,index,sum(hist[1:]),sum(hist[12:]),sum(i*v for i,v in enumerate(hist))]),file=log,flush=True)
            old=image
            index+=1
            if trimming and index%KEEP==0 and reclaim(index):index=0;old=None;previous=-1
            if index==limit:break
if __name__=='__main__':main(trimming='--trim' in sys.argv)
