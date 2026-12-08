#!/usr/bin/env python3
"""Recover clean device screenshots from earlier reels (original screenshots were in a lost scratchpad).
python3 extract_screens.py <video.mp4> <outdir>  -> crops of the largest light 'screen' rectangle per stable segment."""
import sys, os, subprocess, numpy as np
from PIL import Image
from scipy import ndimage
v, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
base = os.path.splitext(os.path.basename(v))[0]
W, H = 1080, 1920; fps = 6
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', f'fps={fps},scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
segs = []
for i, f in enumerate(fr):
    g = f.astype(np.int16); light = (g.min(2) > 200)
    light = ndimage.binary_closing(light, iterations=6)
    lab, n = ndimage.label(light)
    if n == 0: continue
    sizes = ndimage.sum(light, lab, range(1, n + 1)); k = int(np.argmax(sizes)) + 1
    sl = ndimage.find_objects(lab)[k - 1]; y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
    area = (y1 - y0) * (x1 - x0); fill = sizes[k - 1] / max(area, 1)
    if area < 250 * 400 or fill < .6: continue
    box = (x0, y0, x1, y1)
    if segs and all(abs(a - b) < 40 for a, b in zip(segs[-1]['box'], box)) and i - segs[-1]['last'] <= 2:
        s = segs[-1]; s['last'] = i
        if area >= s['area']: s.update(area=area, best=i, bbox=box)
    else:
        segs.append(dict(box=box, bbox=box, area=area, best=i, first=i, last=i))
k = 0
for s in segs:
    if s['last'] - s['first'] < 3: continue
    # take the frame in the middle-late of the segment (after entry animation, before overlays)
    i = s['best']; x0, y0, x1, y1 = s['bbox']
    Image.fromarray(fr[i][y0:y1, x0:x1]).save(f"{out}/{base}-s{k}-{x1-x0}x{y1-y0}.jpg", quality=92); k += 1
print(base, k, 'crops')
