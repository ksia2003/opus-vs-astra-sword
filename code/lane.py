"""Trusted lane identity shared by server and device. A generation never follows a PID reuse."""
import json, os, re, sys
from pathlib import Path

EXE = r'D:\swsh\app\SwShRecomp\SwShRecomp.exe'

def selected():
    key=os.getenv('SWORD_LANE','')
    if key not in ('','a','b'):raise ValueError('invalid Sword lane')
    return key

def directory():
    return 'lane-'+selected() if selected() else 'link1'

def root():
    return 'D:\\swsh\\'+directory()

def generation(key,pid,born):
    tag=f'{key}-{pid}-{born}'
    if not re.fullmatch('[ab]-[1-9][0-9]{0,9}-[1-9][0-9]{0,18}',tag):
        raise RuntimeError('missing lane identity')
    return tag

def target(tag=None):
    if not selected():return []
    tag=tag or os.getenv('SWORD_PID','')
    if not re.fullmatch(selected()+'-[1-9][0-9]{0,9}-[1-9][0-9]{0,18}',tag):
        raise RuntimeError('wrong lane generation')
    return ['--target',tag]

def binding(folder,argv):
    """The lane folder, launch record and server command must agree before opening anything."""
    if not folder.name.startswith('lane-') and '--target' not in argv and not selected():return
    key=folder.name.removeprefix('lane-')
    if key not in ('a','b') or selected() not in ('',key) or '--target' not in argv:
        raise RuntimeError('unbound Sword lane')
    info=json.loads((folder/'game.json').read_text(encoding='utf-8-sig'))
    tag=generation(key,info['pid'],info['born'])
    if (info['lane']!=key or info['path'].lower()!=EXE.lower() or
        argv[argv.index('--target')+1:][:1]!=[tag]):
        raise RuntimeError('wrong Sword generation')
    return int(info['pid']),int(info['born'])

def open_bound(folder,argv,open_handle,identify):
    expected=binding(folder,argv)
    if expected is None:return
    handle=open_handle(expected[0])
    if not handle:raise RuntimeError('cannot open Sword')
    pid,born,path=identify(handle)
    if (pid,born)!=expected or path.lower()!=EXE.lower():
        raise RuntimeError('Sword process mismatch')
    return handle
