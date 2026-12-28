#!/usr/bin/env python3
"""Build the company-website flyers per industry (A4 PDF: English front + Arabic back) into dist/.
Layout, CSS, CTA band (website version), QR code and legal line come from ../sales-flyers/build.py (exec of its page
functions), as in ../portal-flyers. Screens: img/<demo>-en / -ar (+ -ph) from shots.js (website demo set).
Needs: pip install qrcode; Node + Playwright (../sales-flyers/render.js)."""
import os, sys, shutil, subprocess, json, copy
D = os.path.dirname(os.path.abspath(__file__)); SF = os.path.join(D, '..', 'sales-flyers')
sys.path.insert(0, SF)
import content as sfc            # sales-flyers content (COMMON, WA, LEGAL, EMAIL …)
sys.path.pop(0); del sys.modules['content']
sys.path.insert(0, D)
from content import F, TAGLINE   # website-flyers content
# 20cy: Arabic voice guard — a plural "you" in the flyer Arabic (own content.py, shared sales-flyers copy) stops the build before any file is written (src/ar-voice/check_sheets.py)
sys.path.insert(0, os.path.join(D, '..', 'ar-voice')); from check_sheets import guard as _ar_guard; sys.path.pop(0); _ar_guard('website-flyers', extra=('sales-flyers', os.path.join(SF, 'build.py')))

OUT = D + '/out'; DIST = D + '/dist'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/fonts'); os.makedirs(OUT + '/img'); os.makedirs(DIST, exist_ok=True)
shutil.copy(SF + '/img/logo.png', OUT + '/img/')
for fl in F:
    shutil.copy(f"{D}/../website-demos/img/{fl['photo']}", OUT + '/img/')
    for l in ('en', 'ar'):
        for f, _ in fl['shots_by_lang'][l]: shutil.copy(f"{D}/img/{f}", OUT + '/img/')

src = open(SF + '/build.py', encoding='utf-8').read()
part = src[src.index('FONTS = ['):src.index('def overview(')]
COMMON = copy.deepcopy(sfc.COMMON)
for lang in ('en', 'ar'): COMMON[lang]['flyer'] = TAGLINE[lang]
ns = dict(D=SF, OUT=OUT, shutil=shutil, COMMON=COMMON, WA=sfc.WA, WA_SHOW=sfc.WA_SHOW, SITE=sfc.SITE, LEGAL=sfc.LEGAL,
          EMAIL=sfc.EMAIL, WA_AR={fl['slug']: fl['wa_ar'] for fl in F})
exec('import qrcode, qrcode.image.svg, urllib.parse\n' + part, ns)

def page(fl, lang):
    f2 = dict(fl); f2['shots'] = fl['shots_by_lang'][lang]   # English page: English demo site; Arabic page: Arabic one
    return ns['flyer_page'](f2, lang)

jobs = []
for fl in F:
    name = f"Global-Link-Website-Flyer-{fl['num']}-{fl['slug']}"
    open(f'{OUT}/{name}.html', 'w', encoding='utf-8').write(ns['doc'](name, [page(fl, 'en'), page(fl, 'ar')]))
    jobs.append(name)
json.dump(jobs, open(OUT + '/jobs.json', 'w'))
json.dump({fl['slug']: [ns['wa_url'](fl['wa_text']), ns['wa_url'](fl['wa_ar'])] for fl in F}, open(OUT + '/qr.json', 'w'), ensure_ascii=False)
if os.environ.get('NORENDER') != '1':
    subprocess.run(['node', SF + '/render.js', OUT, DIST], check=True)
print('built', len(jobs))
