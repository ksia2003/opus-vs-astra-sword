"""One resident sampler per PC mode. No external command on the sampling path."""
if __name__=='__main__' and __import__('sys').platform=='win32':
    import ctypes
    ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1),0x4000)  # BELOW_NORMAL_PRIORITY_CLASS
import ctypes as c,json,os,sys,time,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DUO=ROOT.name.startswith('lane-')
BASE=ROOT.parent if DUO else ROOT
FILE=BASE/'sword-meter.json'
def reader():
    size=c.c_size_t
    class Perf(c.Structure):
        _fields_=[('cb',c.c_uint32)]+[(k,size) for k in 'total limit peak ram avail cache kernel paged nonpaged page'.split()]+[('counts',c.c_uint32*3)]
    class Info(c.Structure):
        _fields_=[(k,c.c_uint32) for k in 'size reserved pages used peak'.split()]
    ps=c.WinDLL('psapi.dll')
    nv=c.WinDLL('nvml.dll')
    handle=c.c_void_p()
    if nv.nvmlInit_v2() or nv.nvmlDeviceGetHandleByIndex_v2(0,c.byref(handle)):raise OSError('NVML init')
    allocated=[]
    @c.WINFUNCTYPE(c.c_int,c.c_void_p,c.POINTER(Info),c.c_wchar_p)
    def pagefile(ctx,info,name):
        if 'C:' in name.upper():allocated.append(info.contents.pages)
        return 1
    def sample():
        perf=Perf()
        allocated.clear()
        if not ps.GetPerformanceInfo(c.byref(perf),c.sizeof(perf)) or not ps.EnumPageFilesW(pagefile,None) or not allocated:raise OSError('commit')
        gpu=(c.c_ulonglong*3)()
        if nv.nvmlDeviceGetMemoryInfo(handle,gpu) or not 0<gpu[2]<=gpu[0]:raise OSError('NVML memory')
        util=(c.c_uint*2)()
        enc=c.c_uint()
        period=c.c_uint()
        nv.nvmlDeviceGetUtilizationRates(handle,util)
        nv.nvmlDeviceGetEncoderUtilization(handle,c.byref(enc),c.byref(period))
        scale=perf.page/2**30
        free=(perf.limit-perf.total)*scale
        growth=min((3*perf.ram-sum(allocated))*scale,shutil.disk_usage('C:/').free/2**30-15)
        return dict(at=time.time(),pid=os.getpid(),free=free,room=free+max(0,growth),ram=perf.avail*scale,
                    gpu=gpu[2]/2**30,usage=util[0],enc=enc.value)
    return sample

def publish(sample,path=FILE):
    value=sample()
    if not all(0<=value[k]<1e5 for k in ('free','ram','room','gpu')) or not value['gpu']:raise ValueError('invalid meter')
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(value))
    os.replace(tmp,path)

def main():
    import msvcrt
    lock=FILE.with_suffix('.lock').open('a+b')
    try:msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
    except OSError:return
    roots=[BASE/('lane-'+k) for k in 'ab'] if DUO else [ROOT]
    sample=None
    start=time.time()
    while True:
        try:
            if time.time()-start>4 and not any((r/'lease').exists() and time.time()-(r/'lease').stat().st_mtime<20 for r in roots):break
            if not sample:sample=reader()
            publish(sample)
        except Exception as e:
            sample=None
            try:
                with FILE.with_suffix('.err').open('a') as f:print(time.time(),type(e).__name__,str(e)[:80],file=f)
            except OSError:pass
        time.sleep(1)
if __name__=='__main__':main()
