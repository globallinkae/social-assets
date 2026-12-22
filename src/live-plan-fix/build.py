#!/usr/bin/env python3
"""Item 20r - clean DRAFT replacements for live-plan batch-3 images that show private data / Rs prices.
Instagram images (i04, i06, i08, i11): keep the original art and text, swap only the device screen
for a SAMPLE screen (perspective warp into the detected screen area).
LinkedIn cards (l04, l08, l11): re-rendered with the original batch-3 card CSS (tools/gen_b3_images.py)
and a clean screen.  Output -> out/<name>.jpg (1080x1350).  Run: python3 shots.py && python3 build.py"""
import os, subprocess, cv2, numpy as np
from PIL import Image
from detect import quad
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..')
OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
V2 = R + '/src/social-v2/img'; B3 = R + '/media/batch3'
FONTS = R + '/src/website-demos/fonts'

IG = {  # name: (screen image, seed point inside the device screen, is_phone)
    'i04-crew-payroll': (V2 + '/clean-payroll.jpg', (600, 600), False),
    'i06-payslip-phone': (D + '/img/payslip-ph.jpg', (540, 600), True),
    'i08-arabic-day': (D + '/img/ar-hr.jpg', (600, 450), False),
    'i11-licence-renewal': (D + '/img/po-licences.jpg', (600, 600), False),
}

def swap(name, shot, seed, is_phone):
    src = cv2.imread(f'{B3}/{name}.jpg'); h, w = src.shape[:2]
    q, area, comp = quad(f'{B3}/{name}.jpg', seed)
    # filled screen mask (holes = dark text in the old screen)
    cs, _ = cv2.findContours(comp, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    mask = np.zeros((h, w), np.uint8); cv2.drawContours(mask, [max(cs, key=cv2.contourArea)], -1, 255, -1)
    mask = cv2.erode(mask, np.ones((3, 3), np.uint8))
    # grow the corner quad a little so rounded corners are covered; the mask clips it
    c = q.mean(0); g = 1.035 if is_phone else 1.012
    dst = ((q - c) * g + c).astype(np.float32)
    img = Image.open(shot).convert('RGB')
    tw = int(np.linalg.norm(dst[1] - dst[0]) * 2)
    img = img.resize((tw, int(img.height * tw / img.width)), Image.LANCZOS)
    s = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR); sh, sw = s.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [sw, 0], [sw, sh], [0, sh]]), dst)
    warp = cv2.warpPerspective(s, M, (w, h), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    pill = None
    if is_phone:  # redraw the camera island (largest dark blob near the top centre of the screen)
        ys, xs = np.where(mask > 0); top = ys.min(); cx = int(xs.mean())
        bez = (np.linalg.norm(src.astype(float) - np.array([35, 18, 11.]), axis=2) < 45).astype(np.uint8)
        band = np.zeros_like(bez); band[top:top + 70, cx - 90:cx + 90] = 1
        n, lab, st, _ = cv2.connectedComponentsWithStats(bez & band & (mask > 0))
        k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        pts = cv2.findNonZero((lab == k).astype(np.uint8))
        pill = (cv2.convexHull(pts), tuple(int(v) for v in np.median(src[lab == k], axis=0)))
    a = cv2.GaussianBlur(mask, (3, 3), 0).astype(float)[..., None] / 255
    out = (warp * a + src * (1 - a)).astype(np.uint8)
    if pill:
        hull, col = pill
        pm = np.zeros((h, w), np.uint8); cv2.fillPoly(pm, [hull], 255)
        pm = cv2.GaussianBlur(cv2.dilate(pm, np.ones((5, 5), np.uint8)), (3, 3), 0).astype(float)[..., None] / 255
        out = (np.array(col, float) * pm + out * (1 - pm)).astype(np.uint8)
    cv2.imwrite(f'{OUT}/{name}.png', out)

# ---------- LinkedIn cards: same CSS as tools/gen_b3_images.py ----------
LCSS = f'''@font-face{{font-family:'Noto Naskh Arabic';src:url(file://{FONTS}/noto-naskh-arabic-arabic-700-normal.woff2);font-weight:700 900}}
@font-face{{font-family:'Noto Naskh Arabic';src:url(file://{FONTS}/noto-naskh-arabic-arabic-400-normal.woff2);font-weight:400}}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;background:#0b1020;font-family:Inter,'Noto Naskh Arabic',sans-serif;color:#eef2ff;position:relative;overflow:hidden}}
.g1{{position:absolute;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(124,92,255,.38),transparent 65%);top:-300px;right:-300px}}
.g2{{position:absolute;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(56,189,248,.2),transparent 65%);bottom:-260px;left:-250px}}
.m{{position:absolute;top:100px;left:90px;right:90px}}
.k{{font-size:26px;letter-spacing:.18em;text-transform:uppercase;color:#a5b4fc;font-weight:700;display:flex;align-items:center;gap:18px}}
.k:before{{content:"";width:46px;height:4px;background:#7c5cff}}
.h{{margin-top:34px;font-size:70px;line-height:1.08;font-weight:800;letter-spacing:-.02em}}
.b{{margin-top:36px;font-size:32px;line-height:1.45;color:#c7d2fe;max-width:820px}}
.st{{position:absolute;left:90px;bottom:180px}}.st b{{display:block;font-size:104px;font-weight:800;color:#fbbf24;letter-spacing:-.03em;line-height:1}}.st small{{display:block;margin-top:10px;font-size:26px;color:#a5b4fc}}
.sh{{position:absolute;right:-30px;bottom:150px;width:560px;border-radius:18px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.55);border:6px solid #1e2440;transform:rotate(-4deg)}}
.sh img{{width:100%;display:block}}
.ft{{position:absolute;left:90px;right:90px;bottom:60px;display:flex;justify-content:space-between;align-items:center;font-size:24px;color:#a5b4fc;border-top:1px solid rgba(165,180,252,.25);padding-top:26px}}
.ft span{{display:flex;align-items:center;gap:14px;color:#eef2ff;font-weight:700}}.ft img{{width:40px;height:40px;border-radius:10px}}
body.ar .m{{direction:rtl;text-align:right;font-family:'Noto Naskh Arabic',sans-serif}}body.ar .h{{font-size:66px;line-height:1.35;letter-spacing:0}}body.ar .k{{letter-spacing:0;font-size:30px}}
body.ar .st{{left:auto;right:90px;text-align:right}}body.ar .sh{{right:auto;left:-30px;transform:rotate(4deg)}}'''
LI = [  # same text as tools/batch3.py; only the screen changes
    ('l04-profit-per-job', 'Service companies', 'Revenue tells you you were busy. Profit per job tells you whether it was worth it.',
     'Bookings, crew cost and invoices tied to each job show which work really pays.', 'Per job', 'profit, every day', V2 + '/clean-profit.jpg', 'demo.global-link.ae'),
    ('l08-arabic-day', 'يوم اللغة العربية', 'نبني أنظمة الأعمال بالعربية من اليوم الأول.',
     'كل شاشة وكل تقرير من اليمين إلى اليسار، مع الإنجليزية — لأن هذه هي طريقة العمل في الإمارات.', '١٨', 'ديسمبر', V2 + '/qms-sample-ar.jpg', 'demo.global-link.ae'),
    ('l11-renewals', 'Private offices', 'The costliest renewal is the one nobody noticed.',
     'Licences, leases and documents for every entity, with reminders before they expire.', '30 days', 'early warning', V2 + '/po-entities.jpg', 'global-link.ae'),
]

def card(n, kick, head, body, sb, ss, shot, site):
    ar = ' class="ar"' if any('؀' <= ch <= 'ۿ' for ch in head) else ''
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{LCSS}</style></head><body{ar}><div class="g1"></div><div class="g2"></div>'
            f'<div class="m"><div class="k">{kick}</div><div class="h">{head}</div><div class="b">{body}</div></div><div class="st"><b>{sb}</b><small>{ss}</small></div>'
            f'<div class="sh"><img src="file://{shot}"></div><div class="ft"><span><img src="file://{V2}/logo.png">Global Link Technology Solutions</span>{site}</div></body></html>')
    p = f'{D}/.{n}.html'; open(p, 'w', encoding='utf-8').write(html)
    subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1350}}}});await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({{path:'{OUT}/{n}.png'}});await b.close();}})();"""], check=True)
    os.remove(p)

if __name__ == '__main__':
    for n, (shot, seed, ph) in IG.items(): swap(n, shot, seed, ph); print('ig', n)
    for row in LI: card(*row); print('li', row[0])
    for f in sorted(os.listdir(OUT)):
        if f.endswith('.png'):
            Image.open(f'{OUT}/{f}').convert('RGB').save(f'{OUT}/{f[:-4]}.jpg', quality=90, optimize=True, progressive=True); os.remove(f'{OUT}/{f}')
    print('done')
