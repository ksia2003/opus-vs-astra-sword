"""build.py : audio/SDL3.dll (cable.c in front of the port's own SDL3.dll) and nocable.dll, the same looking for a device that does not exist."""
import os,struct,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
REAL=HERE.parent/'rel/SwShRecomp/SDL3.dll'
OURS={'SDL_OpenAudioDeviceStream','SDL_OpenAudioDevice','SDL_PutAudioStreamData'}
def exports(path):
    b=Path(path).read_bytes()
    pe=struct.unpack_from('<I',b,0x3c)[0]
    count=struct.unpack_from('<H',b,pe+6)[0]
    size=struct.unpack_from('<H',b,pe+20)[0]
    parts=[struct.unpack_from('<8sIIII',b,pe+24+size+40*i) for i in range(count)]
    def at(rva):
        for _,length,start,raw,offset in parts:
            if start<=rva<start+max(length,raw):return rva-start+offset
        raise ValueError(rva)
    table=struct.unpack_from('<I',b,pe+24+112)[0]
    names,rows=struct.unpack_from('<I',b,at(table)+24)[0],struct.unpack_from('<I',b,at(table)+32)[0]
    out=[]
    for i in range(names):
        p=at(struct.unpack_from('<I',b,at(rows)+4*i)[0])
        out.append(b[p:b.index(b'\0',p)].decode())
    return out
def main():
    names=exports(REAL)
    assert OURS<=set(names)
    (HERE/'SDL3.def').write_text('LIBRARY SDL3.dll\nEXPORTS\n'+''.join(f'  {n}\n' if n in OURS else f'  {n} = SDL3_real.{n}\n' for n in names))
    (HERE/'real.def').write_text('LIBRARY SDL3_real.dll\nEXPORTS\n'+''.join(f'  {n}\n' for n in names))
    zig=str(HERE.parent/'build/zig/zig')
    env=dict(os.environ,ZIG_GLOBAL_CACHE_DIR=str(HERE.parent/'build/zc'),ZIG_LOCAL_CACHE_DIR=str(HERE.parent/'build/zc'))
    run=lambda *a:subprocess.run([zig,*a],cwd=HERE,env=env,check=True)
    run('dlltool','-m','i386:x86-64','-D','SDL3_real.dll','-d','real.def','-l','libreal.a')
    for out,more in (('SDL3.dll',[]),('nocable.dll',['-DCABLE="no such device"'])):
        run('cc','-target','x86_64-windows-gnu','-O2','-s','-Wall','-shared','-o',out,'cable.c','SDL3.def','libreal.a',*more)
        got=set(exports(HERE/out))
        assert got>=set(names),sorted(set(names)-got)[:5]
    print(len(names),'names passed on')
if __name__=='__main__':main()
