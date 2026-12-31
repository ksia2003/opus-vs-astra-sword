"""Prepare Gen8 Duo without editing any Gen8 Live input. Run only while idle."""
import sys
from onair import ask,outputs
from obs import call

SCENE='Gen8 Duo'
WINDOW={k:'Gen8 Duo '+k.upper() for k in 'ab'}
SOUND='Gen8 Sound'
PAGE='Gen8 Duo Overlay'

def sources():
    # Exact title matching. WGC gave two white surfaces with off-screen Vulkan windows.
    windows={name:('game_capture',dict(capture_mode='window',window=f'Sword lane {k}:SDL_app:SwShRecomp.exe',
             priority=1,capture_cursor=False,capture_audio=False))
             for k,name in WINDOW.items()}
    windows[PAGE]=('browser_source',dict(is_local_file=True,local_file=r'D:\swsh\lane-a\overlay\duo.html',
                      width=1920,height=1080,fps=30,shutdown=False,reroute_audio=False,css=''))
    return windows

def placement(name):
    # Layout is 1280x720 zoomed by 1.5, with a 6 CSS pixel gutter.
    w,h=(1920,1080) if name==PAGE else (955.5,537)
    return dict(positionX=964.5 if name==WINDOW['b'] else 0,positionY=0,alignment=5,
                boundsType='OBS_BOUNDS_STRETCH',boundsWidth=w,boundsHeight=h,
                rotation=0,cropTop=0,cropBottom=0,cropLeft=0,cropRight=0)

def batch(items):
    if not items:return
    for (kind,_),reply in zip(items,call(items),strict=True):
        if reply and 'error' in reply:raise RuntimeError(kind+' failed')

def items():
    return ask('GetSceneItemList',sceneName=SCENE)['sceneItems']

def build():
    if any(outputs()) or ask('GetRecordStatus')['outputActive']:raise SystemExit('OBS busy')
    video=ask('GetVideoSettings')
    if (video['baseWidth'],video['baseHeight'])!=(1920,1080):raise SystemExit('expected 1920x1080 canvas')
    have={i['inputName']:i['inputKind'] for i in ask('GetInputList')['inputs']}
    if SOUND not in have or ask('GetInputMute',inputName=SOUND)['inputMuted']:
        raise SystemExit('Gen8 Sound missing or muted')
    if SCENE not in [x['sceneName'] for x in ask('GetSceneList')['scenes']]:
        ask('CreateScene',sceneName=SCENE)
    existing=items()
    here=[i['sourceName'] for i in existing]
    order=[*WINDOW.values(),SOUND,PAGE]
    if len(set(here))!=len(here) or set(here)-set(order):raise SystemExit('unexpected or duplicate Duo input')
    # Replace only our own obsolete WGC scene items. Do not remove any shared input.
    obsolete=[i for i in existing if i['sourceName'] in WINDOW.values() and have.get(i['sourceName'])=='window_capture']
    if obsolete:
        batch([('RemoveSceneItem',dict(sceneName=SCENE,sceneItemId=i['sceneItemId'])) for i in obsolete])
        for item in obsolete:
            here.remove(item['sourceName'])
            del have[item['sourceName']]
    jobs=[]
    for name in order:
        if name!=SOUND:
            kind,settings=sources()[name]
            data=dict(inputName=name,inputSettings=settings)
            if name not in have:
                jobs.append(('CreateInput',dict(data,sceneName=SCENE,inputKind=kind,sceneItemEnabled=True)))
                continue
            if have[name]!=kind:raise SystemExit('wrong input type for '+name)
            jobs.append(('SetInputSettings',dict(data,overlay=False)))
        if name not in here:jobs.append(('CreateSceneItem',dict(sceneName=SCENE,sourceName=name,sceneItemEnabled=True)))
    batch(jobs)
    ids={i['sourceName']:i['sceneItemId'] for i in items()}
    jobs=[]
    for index,name in enumerate(order):
        data=dict(sceneName=SCENE,sceneItemId=ids[name])
        jobs.extend([('SetSceneItemEnabled',dict(data,sceneItemEnabled=True)),
                     ('SetSceneItemIndex',dict(data,sceneItemIndex=index))])
        if name!=SOUND:jobs.append(('SetSceneItemTransform',dict(data,sceneItemTransform=placement(name))))
    batch(jobs+[('PressInputPropertiesButton',dict(inputName=PAGE,propertyName='refreshnocache'))])

def verify(ready):
    """Read back what OBS actually accepted. A covered lane may have no window yet."""
    shown=items()
    table={row['sourceName']:row for row in shown}
    if len(shown)!=4 or set(table)!={*WINDOW.values(),PAGE,SOUND} or not all(row['sceneItemEnabled'] for row in shown):
        raise RuntimeError('Duo sources')
    expected=sources()
    replies=call([('GetInputSettings',dict(inputName=n)) for n in WINDOW.values()])
    for name,reply in zip(WINDOW.values(),replies,strict=True):
        actual=reply['inputSettings']
        if any(actual.get(key)!=expected[name][1][key] for key in ('window','priority')) or actual.get('capture_audio'):
            raise RuntimeError('wrong capture')
        if table[name]['sceneItemIndex']>=table[PAGE]['sceneItemIndex']:raise RuntimeError('overlay hidden')
    for name in [PAGE,*(WINDOW[k] for k in ready)]:
        t=table[name]['sceneItemTransform']
        if not t['sourceWidth'] or not t['sourceHeight']:raise RuntimeError('no video')
        for key,value in placement(name).items():
            if t[key]!=value and (isinstance(value,str) or abs(t[key]-value)>.51):
                raise RuntimeError('wrong placement')

def picture(k):
    from PIL import Image,ImageStat
    import io,base64
    data=ask('GetSourceScreenshot',sourceName=WINDOW[k],imageFormat='png',imageWidth=160,imageHeight=90).get('imageData','')
    if not data:return False
    with Image.open(io.BytesIO(base64.b64decode(data.split(',')[-1]))) as im:
        return max(ImageStat.Stat(im.convert('RGB')).stddev)>3

def rebind(folder,seen):
    """Retry the changed input only. A failed update never acknowledges the generation."""
    from daily import load
    for k,name in WINDOW.items():
        from finish import retired
        if retired(folder/k):continue
        tag=load(folder/k/'control.json').get('generation')
        if tag and tag!=seen.get(k):
            ask('SetInputSettings',inputName=name,inputSettings=sources()[name][1],overlay=True)
            if picture(k):seen[k]=tag

if __name__=='__main__':
    import obs
    obs.use_duo()
    if sys.argv[1:]!=['build']:raise SystemExit('duo_scene.py build')
    build()
    print('Gen8 Duo ready')
