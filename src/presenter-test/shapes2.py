import cv2,json,numpy as np
from PIL import Image
j=json.load(open('shapes.json')); txt=[r for r in j['s'] if not r['kind']]
L=np.asarray(Image.open('/mnt/user-data/outputs/brand/Global-Link-Logo.png').convert('RGBA')); k=L.shape[1]/446.88
lim=int(145*k); a=L[:,:lim,3]; ys,xs=np.where(a>40); lb=[xs.min()/k,ys.min()/k,(xs.max()+1)/k,(ys.max()+1)/k]; print('globe box',lb)
G=np.asarray(Image.open('/mnt/user-data/outputs/brand/Global-Link-Globe.png').convert('RGBA')); print(G.shape,G[...,3].min(),G[5,5])
ga=G[...,3]; ys,xs=np.where(ga>40); G=G[ys.min():ys.max()+1,xs.min():xs.max()+1]; ga=G[...,3]; sc=(lb[2]-lb[0])/G.shape[1]; print(G.shape)
cs,h=cv2.findContours((ga>127).astype('uint8'),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
out=[]
def poly(c):
    c=c[:,0,:].astype(float); n=max(10,min(60,len(c)//10)); w=7
    if len(c)>40: c=np.stack([np.convolve(np.r_[c[-w:,i],c[:,i],c[:w,i]],np.ones(2*w+1)/(2*w+1),'valid') for i in(0,1)],1)
    idx=np.linspace(0,len(c),n,endpoint=False).astype(int); return [(lb[0]+p[0]*sc,lb[1]+p[1]*sc) for p in c[idx]]
for i,c in enumerate(cs):
    if h[0][i][3]>=0 or cv2.contourArea(c)<60: continue
    p=[poly(c)]; q=h[0][i][2]
    while q>=0:
        if cv2.contourArea(cs[q])>60: p.append(poly(cs[q]))
        q=h[0][q][0]
    m=np.zeros(ga.shape,'uint8'); x,y,w,hh=cv2.boundingRect(c); cv2.drawContours(m,cs,i,255,-1)
    col=G[y:y+hh,x:x+w][m[y:y+hh,x:x+w]>0][:,:3].mean(0); out.append(dict(p=p,c=[float(v) for v in col],area=float(cv2.contourArea(c))))
print(len(out),sorted([round(o['area']) for o in out])[-6:])
Image.fromarray(G).save('globe_tex.png')
json.dump(dict(globe=out,gbox=lb,text=[dict(p=t['p'],b=t['b']) for t in txt]),open('sign.json','w'),default=float)
# letters traced from the finished logo, so overlapping outlines are joined
A=cv2.resize(L[...,3],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); A[:,:lim*3]=0; K=k*3
cs,h=cv2.findContours((A>127).astype('uint8'),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); T=[]
def pl(c): 
    c=cv2.approxPolyDP(c,1.1,True)[:,0,:]; return [((p[0]+.5)/K,(p[1]+.5)/K) for p in c]
for i,c in enumerate(cs):
    if h[0][i][3]>=0 or cv2.contourArea(c)<80: continue
    p=[pl(c)];q=h[0][i][2]
    while q>=0:
        if cv2.contourArea(cs[q])>80:p.append(pl(cs[q]))
        q=h[0][q][0]
    x,y,w,hh=cv2.boundingRect(c); T.append(dict(p=p,b=[x/K,y/K,(x+w)/K,(y+hh)/K]))
print(len(T)); json.dump(dict(globe=out,gbox=lb,text=T),open('sign.json','w'),default=float)
