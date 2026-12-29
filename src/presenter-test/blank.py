from PIL import Image,ImageFilter,ImageChops,ImageEnhance
import numpy as np
im=Image.open('W2.png').convert('RGB'); W,H=im.size; print(W,H)
k=1080/W; im=im.resize((1080,1920),Image.LANCZOS)
t=140; ext=250
top=im.crop((0,0,1080,t)).resize((1080,t+ext),Image.BICUBIC)
out=Image.new('RGB',(1080,1920)); out.paste(top,(0,0)); out.paste(im.crop((0,t,1080,1920-ext)),(0,t+ext))
rng=np.random.default_rng(1); a=np.asarray(out).astype(float); a[:t+ext]+=rng.normal(0,1.6,(t+ext,1080,1)); out=Image.fromarray(a.clip(0,255).astype('uint8'))
out.save('W2-blank.png')
