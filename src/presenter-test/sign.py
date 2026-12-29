from PIL import Image,ImageFilter,ImageChops,ImageEnhance
import sys
def sign(src,dst,cx,cy,w,logo='/mnt/user-data/outputs/brand/Global-Link-Logo.png'):
    out=Image.open(src).convert('RGB').resize((1080,1920),Image.LANCZOS)
    lg=Image.open(logo).convert('RGBA'); lg=lg.crop(lg.split()[3].getbbox()); lg=lg.resize((w,round(lg.height*w/lg.width)),Image.LANCZOS)
    x,y=cx-w//2,cy-lg.height//2
    al=Image.new('L',out.size,0); al.paste(lg.split()[3],(x,y)); col=Image.new('RGB',out.size); col.paste(lg.convert('RGB'),(x,y))
    for dx,dy,b,o in((13,15,13,.20),(6,8,6,.24)):
        s=ImageChops.offset(al,dx,dy).filter(ImageFilter.GaussianBlur(b)).point(lambda v:int(v*o)); out.paste((60,48,44),mask=s)
    # 3px side depth, darker tone of the same colour
    dk=ImageEnhance.Brightness(col).enhance(.55)
    for d in(1,): out=Image.composite(ImageChops.offset(dk,d,d),out,ImageChops.offset(al,d,d))
    soft=al.filter(ImageFilter.GaussianBlur(.7)); c2=Image.composite(col,out,al).filter(ImageFilter.GaussianBlur(.7))
    out=Image.composite(c2,out,al.filter(ImageFilter.GaussianBlur(.6)))
    out.save(dst)
if __name__=='__main__':
    sign('A.png','A-sign.png',620,235,540); sign('B.png','B-sign.png',590,235,540)
    o=Image.new('RGB',(2180,1920),'white'); o.paste(Image.open('A-sign.png'),(0,0)); o.paste(Image.open('B-sign.png'),(1100,0)); o.save('ab.jpg',quality=90)
