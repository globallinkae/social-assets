"""Original synthesised music + cut sounds. No samples."""
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; rng=np.random.default_rng(7)
hz=lambda n:440*2**((n-69)/12)
def lp(x,f,o=2): return sosfilt(butter(o,min(f,SR*.45),fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def env(n,a,d,s=0,r=0): t=np.arange(n)/SR; return np.minimum(1,t/max(a,1e-4))*(s+(1-s)*np.exp(-np.maximum(0,t-a)/d))*np.minimum(1,(n/SR-t)/max(r,1e-3) if r else 1)
def saw(f,n,det=0): 
    t=np.arange(n)/SR; out=0
    for h in range(1,int(min(40,9000/f))+1): out=out+np.sin(2*np.pi*f*(1+det)*h*t+h*1.3)/h
    return out*.55
def add(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i>=b.shape[1] or i<0: return
    n=min(len(x),b.shape[1]-i); b[0,i:i+n]+=x[:n]*g*np.sqrt((1-pan)/2)*1.414; b[1,i:i+n]+=x[:n]*g*np.sqrt((1+pan)/2)*1.414
def kick(): n=int(.42*SR);t=np.arange(n)/SR; return np.sin(2*np.pi*(46*t+(1-np.exp(-t*34))*3.1))*np.exp(-t*8.5)+hp(rng.standard_normal(n),3000)*np.exp(-t*300)*.12
def clap(): n=int(.3*SR);t=np.arange(n)/SR;x=lp(hp(rng.standard_normal(n),900),6500); e=sum(np.where(t>o,np.exp(-(t-o)*70),0) for o in(0,.011,.023))+np.exp(-t*17)*.5; return x*e*.42
def hat(d=.045): n=int(d*5*SR); return hp(rng.standard_normal(n),7500)*np.exp(-np.arange(n)/SR/d)*.3
def rim(): n=int(.12*SR);t=np.arange(n)/SR; return (np.sin(2*np.pi*820*t)+.5*np.sin(2*np.pi*1730*t))*np.exp(-t*60)*.4
def impact(): n=int(1.6*SR);t=np.arange(n)/SR; return np.sin(2*np.pi*(38*t+(1-np.exp(-t*12))*4))*np.exp(-t*3)*.9+lp(rng.standard_normal(n),700)*np.exp(-t*6)*.8
def whoosh(d=.45): 
    n=int(d*SR);t=np.linspace(0,1,n);x=rng.standard_normal(n); a=lp(hp(x,500),2500);b=hp(x,3000); return (a*(1-t)+b*t*.5)*np.sin(np.pi*t**1.6)**2*.5
def riser(d): n=int(d*SR);t=np.linspace(0,1,n); return hp(rng.standard_normal(n),2500)*t**3*.35+np.sin(2*np.pi*np.cumsum(200+700*t**2)/SR)*t**3*.12
def click(): n=int(.05*SR);t=np.arange(n)/SR; return (np.sin(2*np.pi*2300*t)+hp(rng.standard_normal(n),4000)*.4)*np.exp(-t*190)*.6
def shutter(): x=np.zeros(int(.2*SR)); a=hp(rng.standard_normal(int(.03*SR)),1800)*np.exp(-np.arange(int(.03*SR))/SR*130); x[:len(a)]+=a; x[int(.075*SR):int(.075*SR)+len(a)]+=a*.8; return x*.8
def pluck(f,d=.5,br=2600): n=int(d*SR); x=saw(f,n)+.5*saw(f,n,.004); e=np.exp(-np.arange(n)/SR/.13); return lp(x*e,br)*.5
def bell(f,d=1.6): n=int(d*SR);t=np.arange(n)/SR; return (np.sin(2*np.pi*f*t+1.6*np.sin(2*np.pi*f*2.0*t)*np.exp(-t*5))*np.exp(-t*2.6))*.4
def piano(f,d=2.4): n=int(d*SR);t=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*t)*np.exp(-t*(1.5+.75*h))/h**1.25 for h in range(1,9))*np.minimum(1,t/.004)*.42
def verb(b,d=2.0,g=.25):
    n=int(d*SR); ir=np.stack([lp(rng.standard_normal(n),5200)*np.exp(-np.arange(n)/SR*4.2/d*1.4) for _ in 'lr']); ir/=np.sqrt((ir**2).sum(1,keepdims=True)); w=np.stack([fftconvolve(hp(b[c],180),ir[c])[:b.shape[1]] for c in(0,1)]); return b+w*g
def song(style,dur,bpm,full,brk=(),end=None):
    """full: time the beat drops. brk: (a,b) quiet spans. end: last-chord time"""
    N=int((dur+.1)*SR); mel=np.zeros((2,N));dr=np.zeros((2,N));bass=np.zeros((2,N)); b=60/bpm; bar=4*b
    P={'web':[(45,[57,60,64,71]),(41,[57,60,65,67]),(48,[55,60,64,74]),(43,[55,59,62,69])],'pay':[(38,[53,57,60,64]),(34,[53,58,62,65]),(41,[57,60,65,69]),(36,[55,60,64,67])],'work':[(40,[55,59,64,66]),(36,[55,60,64,67]),(43,[55,59,62,69]),(38,[54,57,62,69])]}[style]
    on=lambda t:t>=full-1e-3 and not any(a<=t<c for a,c in brk) and (end is None or t<end)
    nb=int(dur/bar)+1; duck=np.ones(N)
    for k in range(nb):
        t0=k*bar; r,ch=P[k%4]
        for j,n in enumerate(ch):
            m=int(bar*1.06*SR); x=lp(saw(hz(n),m,-.003)+saw(hz(n),m,.0035),900 if t0<full else 1500)*env(m,.25 if style!='work' else .6,9,1,.3); add(mel,x,t0,.085,(-.6,.6,-.25,.3)[j])
        if style=='work':
            for i,(st,n) in enumerate(((0,ch[0]),(1,ch[2]),(1.5,ch[3]),(2.5,ch[1]),(3,ch[2]+12))): add(mel,piano(hz(n)),t0+st*b,.34,(-.3,.3)[i%2])
        for i in range(16):
            t=t0+i*b/4
            if not on(t): 
                if style!='work' and i%4==0: add(mel,bell(hz(ch[(i//4)%4]+12),1.2),t,.13,(-.5,.5)[i//4%2])
                continue
            if style=='web' and i in(0,3,6,8,11,14): add(mel,pluck(hz(ch[(i*3)%4]+12)),t,.3,(-.45,.45)[i%2])
            if style=='pay' and i%2==0: add(mel,pluck(hz(ch[[0,2,1,3,2,1,3,2][i//2]]+12),.4,3400),t,.24,(-.5,.5)[(i//2)%2])
            if style=='web':
                if i%4==0: add(dr,kick(),t,.8)
                if i in(4,12): add(dr,clap(),t,.55)
                if i%4==2: add(dr,hat(.06),t,.5,.2)
                elif i%2: add(dr,hat(.025),t,.22,-.2)
                if i in(0,3,6,10): add(bass,lp(saw(hz(r),int(.24*SR)),420)*env(int(.24*SR),.004,.3,.4,.03),t,.55)
            if style=='pay':
                if i in(0,7,10): add(dr,kick(),t,.8)
                if i in(4,12): add(dr,clap(),t,.6)
                add(dr,hat(.022),t,.3 if i%2==0 else .16,.25)
                if i in(0,3,7,10): add(bass,lp(saw(hz(r),int(.3*SR)),380)*env(int(.3*SR),.004,.4,.4,.03),t,.55)
            if style=='work':
                if i in(0,10): add(dr,kick(),t,.72)
                if i==8: add(dr,clap(),t,.42)
                if i%2==0: add(dr,hat(.03),t,.2,.3)
                if i in(6,14): add(dr,rim(),t,.18,-.4)
                if i in(0,10): add(bass,np.sin(2*np.pi*hz(r)*np.arange(int(b*2*SR))/SR)*env(int(b*2*SR),.01,1.2,.3,.05)+0,t,.5)
            if (style=='web' and i%4==0) or (style=='pay' and i in(0,7,10)) or (style=='work' and i in(0,10)):
                a=int(t*SR); m=min(int(.26*SR),N-a)
                if m>0: duck[a:a+m]=np.minimum(duck[a:a+m],.45+.55*np.linspace(0,1,m)**1.4)
    if end is not None:
        r,ch=P[0]
        for j,n in enumerate(ch): add(mel,piano(hz(n),3.4)+bell(hz(n+12),3.4)*.4,end,.42,(-.5,.5,-.2,.2)[j])
        add(bass,impact(),end,.5)
    m=verb(mel,2.4,.3)*duck+bass*duck+verb(dr,.8,.12); fo=np.ones(N); q=int(.9*SR); fo[-q:]=np.linspace(1,0,q)**1.5; return np.tanh(m*1.15*fo)*.8
