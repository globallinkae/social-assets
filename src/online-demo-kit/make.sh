#!/bin/sh
# Full build: copy, markdown, intro screens, contact sheet, kit PDF.
set -e
cd "$(dirname "$0")"
python3 build.py
node render.js intro
python3 - <<'PY'
from PIL import Image
for lang in ('en', 'ar'):
    ims = [Image.open(f'dist/intro-{lang}-{i}.png').convert('RGB').resize((640, 360)) for i in range(1, 6)]
    c = Image.new('RGB', (640 * 3 + 40, 360 * 2 + 20), 'white')
    for k, im in enumerate(ims): c.paste(im, ((k % 3) * 660, (k // 3) * 380))
    c.save(f'out/intro-{lang}-contact.png')
PY
node render.js kit
ls -la dist
