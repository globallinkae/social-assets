from svgelements import SVG,Path,Shape,Close,Move,Line
import json
from PIL import Image
s=SVG.parse('logo.svg',reify=True)
im=Image.open('/mnt/user-data/outputs/brand/Global-Link-Logo.png').convert('RGBA')
raw=[]
for e in s.elements():
    if not isinstance(e,Shape): continue
    p=abs(Path(e)); 
    if len(p)<2: continue
    b=p.bbox()
    if b is None or b[2]-b[0]>400: continue
    polys=[]
    for sp in p.as_subpaths():
        sp=Path(sp); pts=[]
        for g in sp:
            if isinstance(g,Move): continue
            n=1 if isinstance(g,(Line,Close)) else 7
            for i in range(1,n+1):
                q=g.point(i/n)
                if q is not None: pts.append((q.x,q.y))
        out=[]
        for q in pts:
            if not out or abs(q[0]-out[-1][0])+abs(q[1]-out[-1][1])>1e-4: out.append(q)
        if len(out)>2 and abs(out[0][0]-out[-1][0])+abs(out[0][1]-out[-1][1])<1e-4: out.pop()
        if len(out)>2: polys.append(out)
    if polys: raw.append((b,polys))
print(len(raw)); X0=min(r[0][0] for r in raw);X1=max(r[0][2] for r in raw);Y0=min(r[0][1] for r in raw);Y1=max(r[0][3] for r in raw); print(X0,Y0,X1,Y1,s.viewbox)
k=im.width/446.88
res=[]
for b,polys in raw:
    cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2
    kind='dot' if cx<X0+(Y1-Y0)*1.03 else None
    if kind=='dot': c=im.getpixel((min(im.width-1,int(cx*k)),min(im.height-1,int(cy*k))))
    else: c=None
    res.append(dict(b=b,p=polys,kind=kind,c=c))
json.dump(dict(box=[X0,Y0,X1,Y1],s=res),open('shapes.json','w'))
from collections import Counter
print(Counter(r['kind'] for r in res)); print([ [round(v,1) for v in r['b']] for r in res if not r['kind']][:40]); print([r['c'] for r in res if r['kind']][:200:25])
