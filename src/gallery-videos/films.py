from eng import *
import soundfile as sf, mus
D=json.load(open('vo/d.json')); A=(178,150,255)
def seg(b,items):
    t=0;o=[]
    for i,n,mv in items: o.append((i,t*b,(t+n)*b,mv)); t+=n
    return o
def at(S,t):
    for s in S:
        if t<s[2]: return s
    return S[-1]
def shot(S,t,blur=0,matte=None,top=.35,bot=.72,punch=.05):
    i,a,b,mv=at(S,t); p=(t-a)/(b-a); f,m=cam(i,p,mv,blur,matte); f=grad(f,top,bot)
    e=(t-a)/.13
    if a>0 and e<1 and at(S,a-.01)[0]!=i: f=cv2.convertScaleAbs(f,alpha=1+.55*(1-e)**2,beta=10*(1-e))
    return f,m,i,a,b,p
def phone(im,w):
    r=w/im.width; h=int(w*2.06); return h
_c={}
TOPD=np.clip(.52+.48*np.clip((np.arange(H)-500)/520,0,1),0,1)[:,None,None]
def phone_sprite(full,off,w=560,h=1150):
    """phone frame with a page scrolled to off px"""
    k='fr%d'%w
    if k not in _c:
        o,p=rbox(w+36,h+36,78,(12,14,24,255),46,(90,96,120,255)); _c[k]=(o,p); m=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,2*w,2*h),120,fill=255); _c[k+'m']=m.resize((w,h),Image.LANCZOS)
    o,p=_c[k]; o=o.copy(); sc=full.crop((0,int(off),full.width,int(off)+int(full.width*h/w))).resize((w,h),Image.BILINEAR); o.paste(sc,(p+18,p+18),_c[k+'m']); d=ImageDraw.Draw(o); return img(o),p
def wa(size=132):
    if 'wa' not in _c:
        s=size*3; im=Image.new('RGBA',(s,s),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse((0,0,s-1,s-1),fill=(37,211,102,255)); d.ellipse((s*.24,s*.22,s*.76,s*.74),outline='white',width=int(s*.055)); d.polygon([(s*.24,s*.79),(s*.30,s*.58),(s*.44,s*.71)],fill='white'); d.ellipse((s*.295,s*.275,s*.705,s*.685),fill=(37,211,102,255))
        d.line([(s*.41,s*.40),(s*.45,s*.50),(s*.52,s*.565),(s*.60,s*.59)],fill='white',width=int(s*.06),joint='curve'); d.ellipse((s*.375,s*.355,s*.45,s*.43),fill='white'); d.ellipse((s*.555,s*.54,s*.635,s*.62),fill='white'); _c['wa']=img(im.resize((size,size),Image.LANCZOS))
    return _c['wa']
def box(key,w,h,r,fill,sh=18,line=None):
    if key not in _c: b,p=rbox(w,h,r,fill,sh,line); _c[key]=(img(b),p)
    return _c[key]
def big(f,m,word,t,a,y,size,font='h',col=(255,255,255),x=None):
    s=text(word,font,size,col); p=(t-a)/.4; e=eo(p); X=(W-s[3])/2-36 if x is None else x-36; put(f,s,X,y-36+(1-e)*70,min(1,p*3)*.97,mask=m)
# ---------------------------------------------------------------- 1 websites
B1=60/112
S1=seg(B1,[('ad-website-0139',2.5,(0,-22,0,28,1.05,1.17)),('ad-website-0379',3,(0,-20,0,34,1.05,1.2)),('ad-website-0404',3,(36,0,-34,8,1.07,1.13)),('ad-website-0385',2.5,(0,-26,0,34,1.05,1.19)),('ad-website-0092',2.5,(-36,0,34,0,1.07,1.12)),('ad-website-0397',3.5,(16,0,-10,0,1.12,1.18)),('ad-website-0015',11.5,(-30,0,30,0,1.12,1.22)),('ad-website-0195',1.5,(24,0,-20,0,1.06,1.13)),('ad-website-0192',1.5,(-24,0,22,0,1.06,1.13)),('ad-website-0163',1.5,(24,0,-22,0,1.06,1.13)),('ad-website-0342',9,(20,0,-14,0,1.1,1.16))])
T1=[s[1] for s in S1]; V1=[.12,T1[2]+.07,T1[3]+.07,T1[4]+.07,T1[5]+.14,T1[6]+.12,21*B1+.05,24.5*B1+.08,T1[7]+.06,T1[10]+.25]; L1=21.6
EN=Image.open('en-full.png').convert('RGB'); AR=Image.open('ar-full.png').convert('RGB')
def film1(t):
    i=at(S1,t)[0]; mt={'ad-website-0404':(.30,.36),'ad-website-0385':(.52,.62),'ad-website-0092':(.30,.38)}.get(i); bl={'ad-website-0397':15,'ad-website-0015':20}.get(i,0)
    f,m,i,a,b,p=shot(S1,t,bl,mt); d=D['web']
    if i in('ad-website-0404','ad-website-0385','ad-website-0092'): f=(f*TOPD).astype('uint8')
    if i in('ad-website-0397',): f=(f*.62).astype('uint8')
    if i=='ad-website-0015': f=(f*.58).astype('uint8')
    if t<T1[2]: caption(f,t,'Right now, | someone is searching | for what you sell.',V1[0],d[0],1150,82,hi=('searching',))
    elif i=='ad-website-0404': big(f,None,'IN THE CAR',t,a,300,158)
    elif i=='ad-website-0385': big(f,m,'ON THE',t,a,340,190); big(f,m,'STREET',t,a+.06,520,226)
    elif i=='ad-website-0092': big(f,m,'ON THE',t,a,300,190); big(f,m,'SOFA',t,a+.06,470,320)
    elif i=='ad-website-0397':
        q=t-a; e=eb(q/.45); b_,pd=box('srch',900,150,75,(255,255,255,255),30); put(f,b_,90-pd,700-pd+(1-e)*60,clamp(q*5),.9+.1*e)
        s='restaurant near me'; n=int(clamp((q-.25)/.95)*len(s)); 
        ti=F('b',56); tx=text(s[:n] or ' ','b',56,(24,28,48),shadow=False); put(f,tx,205-36,741-36)
        if int(t*2.6)%2==0 or n<len(s): cv2.rectangle(f,(int(208+ti.getlength(s[:n])),738),(int(213+ti.getlength(s[:n])),806),(226,70,91),-1)
        cv2.circle(f,(152,768),20,(120,96,86),7,cv2.LINE_AA); cv2.line(f,(166,783),(180,798),(120,96,86),8,cv2.LINE_AA)
        caption(f,t,'So, what do | they find?',V1[4],d[4],1010,104,hi=('find',))
    elif i=='ad-website-0015':
        q=t-a; q2=t-21*B1; q3=t-24.5*B1; e=eb(q/.5); sl=eio(q2/.5)
        w1,w2=560,560; off=EN.width*0+eio((q-.55)/1.35)*1500
        x=(W-596)/2-10-sl*215; y=300; s=1-.24*sl
        pe,pd=phone_sprite(EN,off); put(f,pe,x-pd,y-pd+(1-e)*420,clamp(q*4),s)
        if q2>0:
            e2=eb(q2/.55); pa,pd=phone_sprite(AR,eio((q2-.5)/1.2)*1450); put(f,pa,(W-596)/2-10+215-pd+(1-e2)*420,y-pd,clamp(q2*4),.76)
        if q3<0: caption(f,t,'Opens fast.' if q2<0 else 'English and Arabic.',V1[5]+.9 if q2<0 else V1[6],.75 if q2<0 else d[6],1520 if q2<0 else 1420,84,hi=('fast','Arabic'),x=300 if q2<0 else 130,out=21*B1-.18 if q2<0 else 24.5*B1-.18)
        else:
            c,pc=box('chat',640,150,40,(220,248,198,255),22); e3=eb((q3-.75)/.4); pu=1+.10*math.sin(max(0,q3)*9)*math.exp(-q3*1.2)
            put(f,wa(),800-60,1150,clamp(q3*6),eb(q3/.4)*pu+.001)
            if q3>.75: put(f,c,96-pc,1330-pc+(1-e3)*30,clamp((q3-.75)*6)); s=text('A table for four tonight?','b',46,(20,40,30),shadow=False); put(f,s,136-36,1376-36+(1-e3)*30,clamp((q3-.75)*6))
            caption(f,t,'WhatsApp, one tap away.',V1[7]+.25,d[7]-.25,1530,68,hi=('WhatsApp',),x=130)
        sm=text('Sample website','r',30,(214,218,232)); put(f,sm,76-36,236-36,.85*clamp(q*3))
    elif t<T1[10]: caption(f,t,'That’s how a search | becomes a customer.',V1[8],d[8],1330,84,hi=('customer',),maxw=930,x=76)
    else:
        f=cv2.convertScaleAbs(cv2.GaussianBlur(f[::4,::4],(0,0),6),alpha=.36,beta=0); f=cv2.resize(f,(W,H)); f=cv2.addWeighted(f,1,np.full_like(f,(46,14,16)),.55,0); endcard(f,t,a+.1,'Websites, built for','your business.',[('WhatsApp  +971 50 524 2292',(37,211,102,255)),('global-link.ae',None),('@globallink.ae',None)])
    if t<T1[10]: bug(f)
    return f
def sfx1(x):
    for k in(1,2,3,4,7,8,9): mus.add(x,mus.whoosh(.32),T1[k]-.2,.5,(-.4,.4)[k%2])
    mus.add(x,mus.riser(1.5),T1[6]-1.5,.8); mus.add(x,mus.impact(),T1[6],.75)
    for n in range(18): mus.add(x,mus.click(),T1[5]+.27+n*.0528,.32,(-.2,.2)[n%2])
    mus.add(x,mus.whoosh(.4),21*B1-.1,.45,.4); mus.add(x,mus.bell(1175,.9),24.5*B1+.78,.5); mus.add(x,mus.bell(1568,.9),24.5*B1+.88,.45)
# ---------------------------------------------------------------- 2 payroll
B2=60/124
S2=seg(B2,[('ad-payroll-0066',3,(0,-24,0,30,1.05,1.17)),('ad-payroll-0876',2,(26,0,-22,0,1.07,1.13)),('ad-payroll-0674',2,(-26,0,24,0,1.07,1.13)),('ad-payroll-1113',2,(0,24,0,-26,1.06,1.15)),('ad-payroll-0527',2,(24,0,-24,0,1.07,1.13)),('ad-payroll-0998',2.5,(-24,0,24,0,1.07,1.14)),('ad-payroll-0126',3.5,(-22,0,18,0,1.05,1.11)),('ad-payroll-0634',4,(0,-24,0,28,1.05,1.17)),('ad-payroll-0491',6,(24,0,-22,0,1.08,1.17)),('ad-payroll-0450',6,(-26,0,22,0,1.1,1.18)),('ad-payroll-0086',3,(20,0,0,0,1.05,1.07)),('ad-payroll-0086',3,(0,0,-20,0,1.07,1.09)),('ad-payroll-0056',9,(16,0,-14,0,1.05,1.11))])
T2=[s[1] for s in S2]; V2=[.15,T2[1]+.05,T2[3]+.06,T2[6]+.24,T2[7]+.08,T2[8]+.1,T2[9]+.1,T2[10]+.12,T2[12]+.22]; L2=23.2; SH=T2[7]+1.2
PS=Image.open('../social-assets/src/social-v2/img/mp-payslip-ph.jpg').convert('RGB')
def rows(f,q):
    c,pd=box('card',860,560,44,(255,255,255,252),34); e=eb(q/.45); y0=930; put(f,c,110-60-pd+30,y0-pd+(1-e)*80,clamp(q*5)); 
    al=clamp(q*5); h=text('November · read from photo','b',38,(98,104,130),shadow=False); put(f,h,124-36,y0+40-36+(1-e)*80,al)
    R=[('W-1042','232 h','18 OT',1),('W-1043','208 h','0 OT',1),('W-1044','224 h','12 OT',1),('W-1045','21? h','Please check',0)]
    for n,(w,hh,o,ok) in enumerate(R):
        r=(q-.4-n*.26)/.3
        if r<=0: continue
        y=y0+122+n*102; ee=(1-eo(r))*40; a=min(1,r*2)
        if not ok: b,p2=box('amb',812,92,22,(255,240,214,255),0); put(f,b,104-p2,y-14-p2+ee,a)
        for s,x,fn in((w,128,'b'),(hh,390,'b'),(o,590,'r')): sp=text(s,fn,44,(20,24,46) if fn=='b' else (112,116,140),shadow=False); put(f,sp,x-36,y-36+ee,a)
        if r>.6 and ok:
            k=eb((r-.6)/.8); X,Y=868,int(y+30); cv2.circle(f,(X,Y),int(26*max(.1,k)),(120,190,34),-1,cv2.LINE_AA)
            if k>.7: cv2.polylines(f,[np.array([[X-11,Y+1],[X-3,Y+9],[X+12,Y-9]])],False,(255,255,255),5,cv2.LINE_AA)
def film2(t):
    f,m,i,a,b,p=shot(S2,t,18 if at(S2,t)[0]=='ad-payroll-0450' else 0,(.33,.4) if at(S2,t)[0]=='ad-payroll-0066' else None,top=.35,bot=.72); d=D['pay']
    if t<T2[6]: f=cv2.addWeighted(f,.72,cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.24,0) # tired, less colour
    if i=='ad-payroll-0066':
        n=['28','29','30'][min(2,int((t+.02)/(B2)))]; k=(t%B2)/.16; s=text(n,'h',640,(255,255,255),shadow=False); put(f,s,(W-s[3])/2-36,190-36+(1-eo(k))*60,.9,mask=m); caption(f,t,'End of the month.',V2[0],d[0],1270,94,hi=('month',))
    elif t<T2[3]: caption(f,t,'Same desk. | Same pile.',V2[1],d[1],1120,120)
    elif t<T2[6]:
        ws=(('Hours on paper.',0),('Typed again.',1),('Checked again.',2)); k={'ad-payroll-1113':0,'ad-payroll-0527':1,'ad-payroll-0998':2}[i]
        for n in range(k+1):
            s=text(ws[n][0],'h',100,(255,255,255) if n==k else (190,192,205)); e=eo((t-T2[3+n]-.05)/.25); put(f,s,76-36+(1-e)*-50,1000+n*118-36,e*(1 if n==k else .7))
    elif i=='ad-payroll-0126':
        f=(f*TOPD**.6).astype('uint8'); w=1-eio((t-a)/.5); f=cv2.addWeighted(f,1-w,np.full_like(f,255),w,0); caption(f,t,'There is a | calmer way.',V2[3],d[3],330,140,'s',col=(255,255,255),x=76)
    elif i=='ad-payroll-0634':
        caption(f,t,'Take a photo of | the timesheet.',V2[4],d[4],1190,96,hi=('photo',)); z=(t-SH)/.4
        if 0<=z<1: f=cv2.addWeighted(f,1-.85*(1-z)**2,np.full_like(f,255),.85*(1-z)**2,0)
        e=eio((t-a-.25)/.5)*(1-eio((t-SH-.1)/.2)); 
        if e>0:
            g=int(30*(1-e)); x0,y0,x1,y1=130-g,740-g,900+g,1130+g
            for (X,Y,sx,sy) in((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)): cv2.line(f,(X,Y),(X+70*sx,Y),(255,255,255),7,cv2.LINE_AA); cv2.line(f,(X,Y),(X,Y+70*sy),(255,255,255),7,cv2.LINE_AA)
    elif i=='ad-payroll-0491':
        f=(f*TOPD).astype('uint8'); q=t-a; y=int(560+((q*.62)%1)*330) 
        if q<1.5: g=f.astype('f4'); yy0=max(0,y-120); g[yy0:y,:]+=np.linspace(0,1,y-yy0)[:,None,None]*np.array((255,110,150))*.42; f=np.clip(g,0,255).astype('uint8'); cv2.line(f,(0,y),(W,y),(255,190,214),5,cv2.LINE_AA)
        caption(f,t,'It reads the hours. | You check them.',V2[5],d[5],300,92,hi=('reads','check')); rows(f,q-.35) if q>.35 else 0
        put(f,text('Sample data','r',30,(220,224,236)),76-36,540-36,.85*clamp((q-.4)*3))
    elif i=='ad-payroll-0450':
        q=t-a; f=(f*.68).astype('uint8'); e=eb(q/.5); ph,pd=phone_sprite(PS,0,500,1040); put(f,ph,470-pd,360-pd+(1-e)*400,clamp(q*4))
        for n,(s,ts) in enumerate((('Payroll',.0),('Payslips',.75),('WPS file',1.5))):
            r=(q-.15-ts)/.35
            if r>0: c,p2=box('ch%d'%n,370,112,56,(124,82,255,255),20); ee=(1-eb(r))*-90; put(f,c,76-p2+ee,640+n*150-p2,clamp(r*3)); s_=text(s,'b',52,shadow=False); put(f,s_,76+(370-s_[3])/2-36+ee,640+n*150+22-36,clamp(r*3))
        put(f,text('Sample data','r',30,(220,224,236)),76-36,236-36,.85*clamp(q*3))
    elif t<T2[12]: caption(f,t,'Same team. | A much quieter | month end.',V2[7],d[7],1040,100,hi=('quieter',))
    else:
        f=cv2.convertScaleAbs(f,alpha=.42,beta=0); f=cv2.addWeighted(f,1,np.full_like(f,(46,14,16)),.4,0); endcard(f,t,a+.1,'HR and payroll','systems.',[('WhatsApp  +971 50 524 2292',(37,211,102,255)),('global-link.ae',None),('@globallink.ae',None)])
    if t<T2[12]: bug(f)
    return f
def sfx2(x):
    for k in range(3): mus.add(x,mus.click(),k*B2,.9)
    for k in(1,2,3,4,5,8,10): mus.add(x,mus.whoosh(.28),T2[k]-.18,.45,(-.4,.4)[k%2])
    mus.add(x,mus.impact(),T2[7],.6); mus.add(x,mus.riser(1.2),T2[7]-1.2,.6); mus.add(x,mus.shutter(),SH,1.0)
    for n in range(4): mus.add(x,mus.bell((880,988,1175,740)[n],.5),T2[8]+.35+.4+n*.26+.18,.34)
    for n in range(3): mus.add(x,mus.click(),T2[9]+.15+n*.75,.8)
# ---------------------------------------------------------------- 3 people at work
B3=60/90
S3=seg(B3,[('ad-payroll-1184',3,(0,-26,0,30,1.05,1.17)),('ad-payroll-0601',3,(26,0,-24,0,1.05,1.11)),('construction-0159',2,(24,0,-24,0,1.06,1.13)),('restaurant-0130',2,(0,-24,0,28,1.05,1.17)),('logistics-0083',2,(0,26,0,-26,1.05,1.15)),('cleaning-0155',2,(-28,0,26,0,1.06,1.13)),('mep-0149',2,(26,0,-24,0,1.06,1.13)),('logistics-0113',1.5,(-20,0,20,0,1.06,1.12)),('ad-payroll-0768',1.5,(20,0,-20,0,1.06,1.12)),('clinic-0071',1.5,(-20,0,20,0,1.06,1.12)),('ad-payroll-0494',5,(-26,0,24,0,1.05,1.14)),('marine-0087',1.5,(0,-22,0,24,1.05,1.13)),('construction-0131',1.5,(22,0,-20,0,1.06,1.12)),('hotel-0002',1.5,(-20,0,20,0,1.06,1.12)),('logistics-0053',1.5,(20,0,-20,0,1.06,1.12)),('logistics-0001',2.5,(0,14,0,-10,1.04,1.10)),('logistics-0001',9,(0,-10,0,-26,1.10,1.18))])
T3=[s[1] for s in S3]; V3=[.3]+[T3[k]+.1 for k in range(2,7)]+[T3[7]+.12,T3[10]+.2,T3[11]+.12,T3[16]+.25]; L3=27.0
CL={0:'05:10',1:'05:45',2:'06:30',3:'08:15',4:'11:20',5:'16:40',6:'17:30',7:'20:15',8:'22:40',9:'01:30',10:'02:00'}
def film3(t):
    k=max(n for n in range(len(S3)) if t>=S3[n][1]); mt={2:(.42,.52),3:(.34,.44),6:(.42,.5)}.get(k); f,m,i,a,b,p=shot(S3,t,0,mt,top=.4,bot=.74); d=D['work']
    if 11<=k<=14: f=(f*.70).astype('uint8')
    elif k<10: f=(f*TOPD**.5).astype('uint8')
    if k in CL:
        c,pc=box('clk',236,88,44,(14,16,34,215),0); put(f,c,76-pc,262-pc); s=text(CL[k],'m',52,(255,214,150),shadow=False); put(f,s,76+(236-s[3])/2-36,262+9-36)
    if k<2: caption(f,t,'Before the city | wakes up, your people | are already at work.',V3[0],d[0],1010,112,'s',hi=('people',),acc=(255,206,140),maxw=900)
    elif k<7:
        w=('build','cook','move','clean','fix')[k-2]; s1=text('They','s',120,(255,255,255)); put(f,s1,76-36,1010-36,clamp((t-a)*7)); big(f,None,w+' it.',t,a+.04,1090,250,'s',(255,206,140),x=70)
    elif k<10: caption(f,t,'All day. | And long after dark.',V3[6],d[6],1130,124,'s',hi=('dark',),acc=(255,206,140),maxw=900)
    elif k==10: caption(f,t,'Keeping track of it all | shouldn’t be | the hard part.',V3[7],d[7],1040,112,'s',hi=('hard','part'),acc=(255,206,140),maxw=930)
    elif k<16:
        its=('Attendance','Jobs','Payroll','Clients'); ts=(0,1.0,1.72,2.48)
        q=t-V3[8]; fd=1-eio((t-T3[15])/.25)
        for n in range(4):
            r=(q-ts[n])/.32
            if r>0: s=text(its[n],'s',128,(255,255,255)); e=eo(r); put(f,s,76-36,850+n*138-36+(1-e)*40,min(1,r*2)*fd)
        if k==15: caption(f,t,'One system, | for the whole | business.',V3[8]+3.25,d[8]-3.25,1010,136,'s',hi=('One','system'),acc=(255,206,140),maxw=930)
    else:
        q=eio((t-a)/.5); g=cv2.convertScaleAbs(f,alpha=1-.52*q,beta=0); f=g; endcard(f,t,a+.1,'One system for','your business.',[('WhatsApp  +971 50 524 2292',(37,211,102,255)),('global-link.ae  ·  Abu Dhabi',None),('@globallink.ae',None)],(255,206,140))
    if k<16: bug(f)
    return f
def sfx3(x):
    for k in range(1,15): mus.add(x,mus.whoosh(.36),T3[k]-.24,.32,(-.4,.4)[k%2])
    for k in range(2,7): mus.add(x,mus.impact(),T3[k],.26)
    mus.add(x,mus.riser(2),T3[11]-2,.45); mus.add(x,mus.impact(),T3[11],.5); mus.add(x,mus.impact(),T3[15],.45)
M={'web':(film1,L1,V1,sfx1,dict(style='web',bpm=112,full=4*B1,brk=[(13.5*B1,17*B1)],end=T1[10])),'pay':(film2,L2,V2,sfx2,dict(style='pay',bpm=124,full=T2[1],brk=[(T2[6],T2[7])],end=T2[12])),'work':(film3,L3,V3,sfx3,dict(style='work',bpm=90,full=T3[2],brk=[(T3[10],T3[11])],end=T3[16]))}
def sound(n):
    fn,L,V,sx,kw=M[n]; N=int((L+.1)*mus.SR); bed=mus.song(dur=L,**kw); fx=np.zeros((2,N)); sx(fx); vo=np.zeros(N)
    from scipy.signal import resample_poly
    for i,t in enumerate(V):
        a,sr=sf.read(f'vo/{n}{i}.wav'); a=resample_poly(a,2,1); a=mus.hp(a,85); a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.13; j=int(t*mus.SR); a=a[:N-j]; assert i==len(V)-1 or t+len(a)/mus.SR<V[i+1]+.02,(n,i,t+len(a)/mus.SR,V[i+1]); vo[j:j+len(a)]+=a
    g=np.convolve(np.abs(vo)>.012,np.ones(9600)/9600,'same')>.02; g=np.convolve(g.astype(float),np.ones(7200)/7200,'same'); bed=bed[:,:N]*(1-.62*g)*.62; fx*=(1-.45*g)*.42
    sf.write(n+'-raw.wav',(bed[:,:N]+fx+vo*1.55).T/1.6,mus.SR)
    fo=L-.7; flt=f'afade=t=out:st={fo}:d=0.7,'
    r=subprocess.run(['ffmpeg','-hide_banner','-i',n+'-raw.wav','-af',flt+'loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    subprocess.run(['ffmpeg','-v','error','-y','-i',n+'-raw.wav','-af',flt+f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000','-t',str(L),n+'.wav'],check=True)
if __name__=='__main__':
    n=sys.argv[2]
    if sys.argv[1]=='snap':
        S={'web':S1,'pay':S2,'work':S3}[n]; ts=[s[1]+(s[2]-s[1])*.8 for s in S]; ts+={'web':[8.7,10.2,12.6,14.9,20.6],'pay':[.6,8.0,9.45,11.2,12.6,15.5,22.5],'work':[3.7,16.6,19.9,22.4,26]}[n]; write(n,M[n][1],M[n][0],sorted(ts))
    if sys.argv[1]=='sound': sound(n)
    if sys.argv[1]=='full': sound(n) if not os.path.exists(n+'.wav') else 0; write(n,M[n][1],M[n][0]); subprocess.run(['ffmpeg','-v','error','-y','-i',n+'-v.mp4','-i',n+'.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(M[n][1]),n+'.mp4'],check=True)
