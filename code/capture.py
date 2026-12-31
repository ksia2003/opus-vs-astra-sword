from pathlib import Path
import struct
from bisect import bisect_left
ROOT=Path(__file__).parent
RAW=ROOT/'field.rgb'
SIZE=4+480*270*3

def read(index=-1):
    n=RAW.stat().st_size//SIZE
    if index<0:index+=n
    if not 0<=index<n:return None
    with RAW.open('rb') as f:
        f.seek(index*SIZE)
        data=f.read(SIZE)
    if len(data)==SIZE:return struct.unpack_from('<I',data)[0],data[4:]

def film(start,end,frames=0):
    """Up to nine stored pictures between two game frames as one 3x3 JPEG: (bytes, their frames, whether the start is not stored).
    frames counts back from end instead of from start. Only reads what the port has already written."""
    import io
    from PIL import Image,ImageDraw,ImageFont
    lo=end-frames if frames else start
    with RAW.open('rb') as f:
        n=f.seek(0,2)//SIZE
        def at(i):
            f.seek(i*SIZE)
            return struct.unpack('<I',f.read(4))[0]
        # The trimmed front reads as frame 0, so the numbers never decrease along the file.
        def first(frame):return bisect_left(range(n),frame,key=at)
        kept,stop=first(1),first(end+1)
        if kept>=stop:raise ValueError('no stored pictures')
        oldest=at(kept)
        # With nothing inside the span, the newest picture before its end is the one there is.
        low=min(max(first(lo),kept),stop-1)
        a,b=at(low),at(stop-1)
        cells=[]
        for k in range(9):
            want=a+(b-a)*k/8
            i=min(first(want),stop-1)
            if i>low and want-at(i-1)<at(i)-want:i-=1
            f.seek(i*SIZE)
            data=f.read(SIZE)
            frame=struct.unpack_from('<I',data)[0]
            if frame and (not cells or frame-cells[-1][0]>=8):cells.append((frame,data[4:]))
    if not cells:raise ValueError('no stored pictures')
    sheet=Image.new('RGB',(3*320+8,3*180+8))
    draw,font=ImageDraw.Draw(sheet),ImageFont.load_default(14)
    for k,(frame,data) in enumerate(cells):
        x,y=k%3*324,k//3*184
        sheet.paste(Image.frombytes('RGB',(480,270),data).resize((320,180),Image.Resampling.BILINEAR),(x,y))
        label=f'{k+1}  +{frame-cells[0][0]}'
        draw.rectangle((x,y,x+draw.textlength(label,font)+10,y+17),fill=(0,0,0))
        draw.text((x+4,y+1),label,font=font,fill=(255,255,255))
    out=io.BytesIO()
    sheet.save(out,'JPEG',quality=85)
    return out.getvalue(),[frame for frame,_ in cells],oldest>max(1,lo+8)

def tracker(hero,dest):
    import cv2,numpy as np
    cv2.setNumThreads(1)
    old=np.frombuffer((ROOT/'last.rgb').read_bytes(),np.uint8).reshape(270,480,3)
    def patch(p):
        x,y=map(round,p)
        if not (10<=x<=470 and 20<=y<=270): raise ValueError('feet outside picture')
        im=old[y-20:y,x-10:x+10]
        if im.std()<5:raise ValueError('no distinct target')
        return im
    ref=[patch(hero),patch(dest)]
    last=[hero,dest]
    def track(pos):
        rec=read()
        if not rec:return
        cur=np.frombuffer(rec[1],np.uint8).reshape(270,480,3)
        for i,(x,y) in enumerate(last):
            x,y=round(x),round(y)
            l,t=max(0,x-115),max(0,y-100)
            match=cv2.matchTemplate(cur[t:y+90,l:x+115],ref[i],cv2.TM_CCOEFF_NORMED)
            _,score,_,(u,v)=cv2.minMaxLoc(match)
            if score<.60:return
            last[i]=(u+l+10,v+t+20)
        (hx,hy),(x,y)=last
        return round(pos[0]+(x-hx)*2.6),round(pos[2]+(y-hy)*5.4)
    return track

class Look:
    """Track a player-marked landmark, and stop for independent motion toward the avatar."""
    def __init__(self,visual=None,reference=None):
        import cv2,numpy as np
        cv2.setNumThreads(1)
        self.visual=visual
        self.prev=None
        self.near=None
        self.streak=0
        self.frame=-1
        self.last=None
        self.hero=(240,216)
        if visual:
            self.hero,point=visual
            if not all(0<=x<480 and 0<=y<270 for x,y in visual):raise ValueError('use 480x270 coordinates')
            im=reference if reference is not None else np.frombuffer((ROOT/'last.rgb').read_bytes(),np.uint8).reshape(270,480,3)
            self.gray=cv2.cvtColor(im,cv2.COLOR_RGB2GRAY)
            self.point=tuple(map(round,point))
            self.patch=self.region(self.point)
            if self.patch is None or self.patch.std()<5:raise ValueError('choose a distinct base or edge')

    def region(self,p):
        x,y=p
        if 14<=x<=466 and 23<=y<=267:return self.gray[y-23:y+3,x-14:x+14]

    def target(self,gray):
        import cv2
        x,y=self.point
        l,t=max(0,x-70),max(0,y-74)
        crop=gray[t:y+70,l:x+70]
        score=-1
        for scale in (1,1.16,.87,1.38):
            patch=cv2.resize(self.patch,None,fx=scale,fy=scale)
            _,v,_,(u,w)=cv2.minMaxLoc(cv2.matchTemplate(crop,patch,cv2.TM_CCOEFF_NORMED))
            if v>score:score,point=v,(l+u+round(14*scale),t+w+round(23*scale))
        if score<.57:return
        self.gray=gray
        self.point=point
        ref=self.region(point)
        if ref is not None and score>.72 and ref.std()>=6:self.patch=ref
        dx=point[0]-self.hero[0]
        dz=point[1]-self.hero[1]
        scale=1+max(0,-dz)/85
        return dx*3.4*scale,dz*6*scale

    def incoming(self,gray):
        import cv2,numpy as np
        if self.prev is None:return False
        pts=cv2.goodFeaturesToTrack(self.prev,220,.015,5)
        if pts is None or len(pts)<12:return False
        nxt,status,err=cv2.calcOpticalFlowPyrLK(self.prev,gray,pts,None,winSize=(15,15),maxLevel=2)
        keep=(status.ravel()==1)&(err.ravel()<18)
        old=pts[keep,0];new=nxt[keep,0]
        if len(old)<12:return False
        # Subtract the local ground motion. Ignore the avatar and distant scenery.
        base=np.array(self.hero)
        hit=None
        for x,y in new:
            if not(52<abs(x-base[0])<145 and base[1]-95<y<base[1]+36):continue
            dist=((new-[x,y])**2).sum(axis=1)
            obj=dist<19**2
            area=(dist>25**2)&(dist<75**2)
            if obj.sum()<4 or area.sum()<6:continue
            flow=new-old
            rel=np.median(flow[obj],axis=0)-np.median(flow[area],axis=0)
            toward=base-[x,y]
            if np.dot(rel,toward)>5*np.linalg.norm(toward) and np.linalg.norm(rel)<42:
                hit=(float(x),float(y))
                if self.near and np.linalg.norm(np.array(hit)-self.near)<32:
                    self.near=hit
                    self.streak+=1
                    return self.streak>=3
        self.near=hit
        self.streak=int(hit is not None)
        return False

    def update(self,frame):
        import cv2,numpy as np
        rec=read()
        if not rec or frame-rec[0]>30:return 'picture stale',None
        if rec[0]!=self.frame:
            pixels=np.frombuffer(rec[1],np.uint8).reshape(270,480,3)
            if wild_alert(pixels):return 'wild alert',None
            gray=cv2.cvtColor(pixels,cv2.COLOR_RGB2GRAY)
            if self.incoming(gray):return 'approaching motion',None
            self.prev=gray
            self.frame=rec[0]
            if self.visual:self.last=self.target(gray)
        return None,self.last

def wild_alert(rgb):
    """A red exclamation on a white field balloon in the 480x270 preview."""
    import numpy as np
    r,g,b=rgb.transpose(2,0,1)
    red=(r>172)&(g<134)&(b<184)&(r.astype(np.int16)-g>84)
    # The upper stroke is several pixels tall and may lean slightly.
    streak=red[1:-4]&red[2:-3]&red[3:-2]&red[4:-1]&~red[:-5]
    for j,x in zip(*streak.nonzero()):
        y=j+1
        if x<10 or x>469 or y>244:continue
        strip=red[y:y+20,x-3:x+4]
        gap=np.flatnonzero(~strip.any(axis=1))
        if not len(gap):continue
        h=gap[0]
        if h<5 or strip[h+1:h+max(5,h//2+2)].sum()<2:continue
        margin=max(5,round(.75*h))
        area=rgb[y+h//2:y+h+max(4,h//2),x-margin:x+margin+1]
        white=area.min(2)>188
        if white[:,:margin-1].mean()>.54 and white[:,-margin+1:].mean()>.54 and white.mean()>.53:return True
    return False
