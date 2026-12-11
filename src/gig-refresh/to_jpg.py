# python3 to_jpg.py -> out/png/*.png to dist/images/*.jpg (quality 90)
from PIL import Image; import json, os
os.makedirs('dist/images', exist_ok=True)
for n, w, h in json.load(open('out/jobs.json')): Image.open(f'out/png/{n}.png').convert('RGB').save(f'dist/images/{n}.jpg', quality=90, optimize=True)
