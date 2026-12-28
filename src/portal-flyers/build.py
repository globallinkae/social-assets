#!/usr/bin/env python3
"""Build the business-portal flyers per industry (A4 PDF: English front + Arabic back) into dist/.
Layout, CSS, CTA band, QR code and legal line are taken from ../sales-flyers/build.py (exec of its page functions),
so a change to the sales flyers' CTA / legal line reaches these flyers on the next build.
Needs: pip install qrcode; Node + Playwright (../sales-flyers/render.js)."""
import os, sys, shutil, subprocess, json, copy
D = os.path.dirname(os.path.abspath(__file__)); SF = os.path.join(D, '..', 'sales-flyers')
sys.path.insert(0, SF)
import content as sfc            # sales-flyers content (COMMON, WA, LEGAL, EMAIL …)
sys.path.pop(0); del sys.modules['content']
sys.path.insert(0, D)
from content import F, TAGLINE   # portal-flyers content
# 20cy: Arabic voice guard — a plural "you" in the flyer Arabic (own content.py, shared sales-flyers copy) stops the build before any file is written (src/ar-voice/check_sheets.py)
sys.path.insert(0, os.path.join(D, '..', 'ar-voice')); from check_sheets import guard as _ar_guard; sys.path.pop(0); _ar_guard('portal-flyers', extra=('sales-flyers', os.path.join(SF, 'build.py')))

OUT = D + '/out'; DIST = D + '/dist'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/fonts'); os.makedirs(OUT + '/img'); os.makedirs(DIST, exist_ok=True)
shutil.copy(SF + '/img/logo.png', OUT + '/img/')
for fl in F:
    shutil.copy(f"{D}/../website-demos/img/{fl['photo']}", OUT + '/img/')
    for f, _ in fl['shots']: shutil.copy(f"{D}/../{fl['src']}/img/{f}", OUT + '/img/')

# take the sales-flyer page functions (fonts, CSS, qr, cta, flyer_page) without running their build
src = open(SF + '/build.py', encoding='utf-8').read()
part = src[src.index('FONTS = ['):src.index('def overview(')]
COMMON = copy.deepcopy(sfc.COMMON)
for lang in ('en', 'ar'): COMMON[lang]['flyer'] = TAGLINE[lang]
ns = dict(D=SF, OUT=OUT, shutil=shutil, COMMON=COMMON, WA=sfc.WA, WA_SHOW=sfc.WA_SHOW, SITE=sfc.SITE, LEGAL=sfc.LEGAL,
          EMAIL=sfc.EMAIL, WA_AR={fl['slug']: fl['wa_ar'] for fl in F})
exec('import qrcode, qrcode.image.svg, urllib.parse\n' + part, ns)

jobs = []
for fl in F:
    name = f"Global-Link-Portal-Flyer-{fl['num']}-{fl['slug']}"
    open(f'{OUT}/{name}.html', 'w', encoding='utf-8').write(ns['doc'](name, [ns['flyer_page'](fl, 'en'), ns['flyer_page'](fl, 'ar')]))
    jobs.append(name)
json.dump(jobs, open(OUT + '/jobs.json', 'w'))
# QR links for qa.py
json.dump({fl['slug']: [ns['wa_url'](fl['wa_text']), ns['wa_url'](fl['wa_ar'])] for fl in F}, open(OUT + '/qr.json', 'w'), ensure_ascii=False)
if os.environ.get('NORENDER') != '1':
    subprocess.run(['node', SF + '/render.js', OUT, DIST], check=True)
print('built', len(jobs))
