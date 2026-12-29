from PIL import Image,ImageFilter,ImageChops,ImageEnhance
import numpy as np
im=Image.open('W2.png').convert('RGB'); W,H=im.size; print(W,H)
k=1080/W; im=im.resize((1080,1920),Image.LANCZOS)
t=140; ext=250
top=im.crop((0,0,1080,t)).resize((1080,t+ext),Image.BICUBIC)
out=Image.new('RGB',(1080,1920)); out.paste(top,(0,0)); out.paste(im.crop((0,t,1080,1920-ext)),(0,t+ext))
rng=np.random.default_rng(1); a=np.asarray(out).astype(float); a[:t+ext]+=rng.normal(0,1.6,(t+ext,1080,1)); out=Image.fromarray(a.clip(0,255).astype('uint8'))
lg=Image.open('/mnt/user-data/outputs/brand/Global-Link-Logo-White.png').convert('RGBA'); lg=lg.crop(lg.getbbox()); print(lg.size)
w=640; lg=lg.resize((w,round(lg.height*w/lg.width)),Image.LANCZOS)
x=640-w//2; y=190-lg.height//2
al=Image.new('L',out.size,0); al.paste(lg.split()[3],(x,y))
glow=al.filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*.42))
out.paste((225,215,255),mask=glow)
sh=ImageChops.offset(al,4,5).filter(ImageFilter.GaussianBlur(4)).point(lambda v:int(v*.5)); out.paste((4,8,18),mask=sh)
c=Image.new('RGB',out.size); c.paste(lg.convert('RGB'),(x,y)); c=ImageEnhance.Brightness(c).enhance(.95)
out=Image.composite(c,out,al.filter(ImageFilter.GaussianBlur(.6)))
out.save('W2-start.png')
