import numpy as np,sys
from PIL import Image,ImageFilter
src,dst,blur=sys.argv[1],sys.argv[2],float(sys.argv[3])
L=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); G=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.clip(a,0,None)**(1/2.4)-.055)
o=lambda n:np.asarray(Image.open(n).convert('RGBA')).astype(float)/255
ph=np.asarray(Image.open(src).convert('RGB').resize((1080,1920),Image.LANCZOS)).astype(float)/255
r1,r0,ra=o('r1.png'),o('r0.png'),o('ra.png'); b=r1[...,3:]*(r0[...,3:])
ratio=np.where(b>.5,L(r1[...,:3])/np.clip(L(r0[...,:3]),.02,None),1); al=ra[...,3:]
import cv2
m0=(al[...,0]>.004); m0=cv2.dilate(m0.astype('uint8'),np.ones((3,3),'uint8'))
r=np.clip(ratio,0,2).astype('float32'); w=(1-m0).astype('float32')[...,None]
acc=np.zeros_like(r); wt=np.zeros_like(w); 
for s in(1.5,4,10,25):
    n=cv2.GaussianBlur(r*w,(0,0),s); d=cv2.GaussianBlur(w,(0,0),s)[...,None]; f=np.where(d>.02,n/np.maximum(d,1e-4),0); miss=(wt==0)&(d>.02); acc=np.where(miss,f,acc); wt=np.where(miss,1,wt)
rf=np.where(m0[...,None]>0,np.where(wt>0,acc,1),r)
pre=np.clip(L(r1[...,:3])-(1-al)*rf*L(r0[...,:3]),0,None)*(al>.004)
out=G(L(ph)*np.clip(rf,.1,1.8)*(1-al)+pre)
im=Image.fromarray((np.clip(out,0,1)*255).round().astype('uint8'))
m=Image.fromarray(((b[...,0]>.5)*255).astype('uint8')).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(12))
orig=Image.fromarray((ph*255).astype('uint8')); im=im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
Image.composite(im,orig,m).save(dst)
