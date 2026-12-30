import cv2,numpy as np,json,subprocess,sys,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS=1080,1920,30
cv2.setNumThreads(2)
yy,xx=np.mgrid[0:H,0:W].astype('f4'); CX,CY=W/2,H/2
F=lambda n,s:ImageFont.truetype({'h':'Schib.ttf','s':'InstrumentSerif-Italic.ttf','b':'InstrumentSans-Bold.ttf','r':'InstrumentSans-Regular.ttf','m':'JetBrainsMono-Bold.ttf'}[n],s)
clamp=lambda x,a=0.,b=1.:max(a,min(b,x))
def eo(x): x=clamp(x); return 1-(1-x)**4
def eb(x): x=clamp(x); c=1.4; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def eio(x): x=clamp(x); return x*x*(3-2*x)
class Photo:
    cache={}
    def __new__(c,i):
        if i not in c.cache:
            o=super().__new__(c); a=cv2.imread(f'img/{i}.jpg'); a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4); bl=cv2.GaussianBlur(a,(0,0),1.6); a=cv2.addWeighted(a,1.45,bl,-.45,0)
            d=cv2.imread(f'd/{i}.png',-1).astype('f4')/65535; o.raw=d; o.d=cv2.GaussianBlur(cv2.dilate(d,np.ones((7,7))),(0,0),4); o.a=a; c.cache[i]=o
            if len(c.cache)>4: c.cache.pop(next(iter(c.cache)))
        return c.cache[i]
def cam(i,p,mv,blur=0,matte=None):
    """mv: (px0,py0,px1,py1,z0,z1) parallax px and zoom, p 0..1"""
    P=Photo(i); px=mv[0]+(mv[2]-mv[0])*p; py=mv[1]+(mv[3]-mv[1])*p; z=mv[4]+(mv[5]-mv[4])*p
    # nearer things grow faster than the background
    zz=z+(P.d-.4)*(z-1)*.9; k=P.d-.35
    mx=CX+(xx-CX)/zz-px*k; my=CY+(yy-CY)/zz-py*k
    f=cv2.remap(P.a,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if blur: s=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA); f=cv2.resize(cv2.GaussianBlur(s,(0,0),blur/4),(W,H),interpolation=cv2.INTER_LINEAR)
    m=None
    if matte: m=np.clip((cv2.remap(P.raw,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)-matte[0])/(matte[1]-matte[0]),0,1)
    return f,m
def grad(f,top=.35,bot=.72,tint=(24,11,8)):
    g=np.zeros(H,'f4'); g[:420]=np.linspace(top,0,420)**1.0; b=np.clip((np.arange(H)-900)/800,0,1); g=np.maximum(g,b**1.2*bot)[:,None,None]
    return (f*(1-g)+np.array(tint,'f4')*g).astype('uint8')
_t={}
def text(s,font,size,col=(255,255,255),track=0,shadow=True,stroke=0):
    k=(s,font,size,col,track,shadow)
    if k in _t: return _t[k]
    ft=F(font,size); w=int(sum(ft.getlength(c)+track for c in s) if track else ft.getlength(s))+1; asc,des=ft.getmetrics(); pad=36
    im=Image.new('RGBA',(w+2*pad,asc+des+2*pad),(0,0,0,0)); m=Image.new('L',im.size,0); d=ImageDraw.Draw(m)
    if track:
        x=pad
        for c in s: d.text((x,pad),c,font=ft,fill=255); x+=ft.getlength(c)+track
    else: d.text((pad,pad),s,font=ft,fill=255)
    if shadow: sh=m.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.55)); im.paste((6,8,20,255),mask=sh)
    top=Image.new('RGBA',im.size,col+(0,)); top.putalpha(m); im=Image.alpha_composite(im,top)
    a=np.asarray(im).astype('f4'); r=(a[...,2::-1].copy(),a[...,3:]/255,pad,w); _t[k]=r; return r
def put(f,sp,x,y,al=1.,sc=1.,mask=None):
    """x,y = top-left in frame"""
    c,a=sp[0],sp[1]
    if al<=.003: return
    if abs(sc-1)>.002:
        h,w=a.shape[:2]; nw,nh=max(2,int(w*sc)),max(2,int(h*sc)); c=cv2.resize(c,(nw,nh),interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR); a=cv2.resize(a,(nw,nh))[...,None]; x+=(w-nw)/2; y+=(h-nh)/2
    x,y=int(round(x)),int(round(y)); h,w=a.shape[:2]; x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    s=(slice(y0-y,y1-y),slice(x0-x,x1-x)); A=a[s]*al
    if mask is not None: A=A*(1-mask[y0:y1,x0:x1,None])
    r=f[y0:y1,x0:x1]; f[y0:y1,x0:x1]=(r*(1-A)+c[s]*A).astype('uint8')
def img(im):
    a=np.asarray(im.convert('RGBA')).astype('f4'); return (a[...,2::-1].copy(),a[...,3:]/255,0,im.width)
def rbox(w,h,r,fill,shadow=0,line=None):
    p=shadow*2; im=Image.new('RGBA',((w+2*p)*2,(h+2*p)*2),(0,0,0,0)); 
    if shadow:
        m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((2*p,2*p+shadow,2*(p+w),2*(p+h)+shadow),r*2,fill=130); im.paste((4,6,16,255),mask=m.filter(ImageFilter.GaussianBlur(shadow*1.2)))
    ImageDraw.Draw(im).rounded_rectangle((2*p,2*p,2*(p+w),2*(p+h)),r*2,fill=fill,outline=line,width=3 if line else 0); return im.resize((w+2*p,h+2*p),Image.LANCZOS),p
def caption(f,t,words,t0,dur,y,size=74,font='h',hi=(),x=76,maxw=860,col=(255,255,255),acc=(178,150,255),out=None):
    """words appear in time with the voice"""
    ft=F(font,size); sp=ft.getlength(' '); ws=words.split(' '); L=[[]];cw=0
    for w in ws:
        l=ft.getlength(w)
        if cw+l>maxw or w=='|': L.append([]);cw=0
        if w=='|': continue
        L[-1].append(w);cw+=l+sp
    tot=sum(len(w)+1.5 for l in L for w in l); c=0; fade=1 if out is None else 1-eio((t-out)/.18)
    for li,l in enumerate(L):
        xx_=x
        for w in l:
            ts=t0+dur*.93*c/tot; c+=len(w)+1.5; p=(t-ts+.06)/.28
            if p>0:
                s=text(w,font,size,acc if w.strip('.,?') in hi else col); e=eo(p); put(f,s,xx_-36,y+li*size*1.14-36+(1-e)*34,min(1,p*2)*fade)
            xx_+=ft.getlength(w)+sp
def write(name,dur,fn,snaps=None):
    if snaps:
        fr=[cv2.resize(fn(t),(432,768),interpolation=cv2.INTER_AREA) for t in snaps]; n=6
        while len(fr)%n: fr.append(np.zeros_like(fr[0]))
        cv2.imwrite(name+'-snap.jpg',np.vstack([np.hstack(fr[i:i+n]) for i in range(0,len(fr),n)]),[1,88]); return
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',name+'-tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(int(round(dur*FPS))): p.stdin.write(fn(i/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(name+'-tmp.mp4',name+'-v.mp4')
LOGO=Image.open('/mnt/user-data/outputs/brand/Global-Link-Logo-White.png').convert('RGBA'); LOGO=LOGO.crop(LOGO.getbbox())
def logo(w): return img(LOGO.resize((w,round(LOGO.height*w/LOGO.width)),Image.LANCZOS))
_lg={}
def bug(f):
    if 'b' not in _lg: _lg['b']=logo(230)
    put(f,_lg['b'],76,170,.92)
def endcard(f,t,t0,l1,l2,lines,acc=(178,150,255),font='h'):
    if 'e' not in _lg: _lg['e']=logo(760)
    e=eo((t-t0)/.6); put(f,_lg['e'],(W-760)/2-20,520+(1-e)*50,e)
    for i,(s,sz,fo,c,y) in enumerate(((l1,78,font,(255,255,255),860),(l2,78,font,acc,952))):
        p=(t-t0-.35-i*.14)/.45; sp=text(s,fo,sz,c); put(f,sp,(W-sp[3])/2-36-20,y-36+(1-eo(p))*36,clamp(p*2))
    for i,(s,c) in enumerate(lines):
        p=(t-t0-.85-i*.14)/.45
        if p>0:
            sp=text(s,'b',44,(14,18,40) if c else (225,228,240),shadow=not c); y=1140+i*108
            if c:
                k=('pill',s)
                if k not in _lg: b,pd=rbox(int(sp[3]+92),88,44,c,10); _lg[k]=(img(b),pd)
                b,pd=_lg[k]; put(f,b,(W-sp[3]-92)/2-pd-20,y-pd+(1-eo(p))*30,clamp(p*2))
            put(f,sp,(W-sp[3])/2-36-20,y-36+16+(1-eo(p))*30,clamp(p*2))
