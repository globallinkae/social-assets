#!/usr/bin/env python3
"""Business-portal flyers overview sheet (item 20bs, 24 Dec 2026): one A4 page EN + one A4 page AR listing every
industry flyer in content.SERIES (P1–P13 since 20bt, P1–P16 in 4 columns since 20de, 17–20 in 5 columns since 20dg) with its tag, headline and 6 modules (read from the checked landing pages),
'every portal includes' lines, the request-demo CTA band, WhatsApp QR and legal line from ../sales-flyers/build.py.
Run after build.py (or alone): python3 overview.py → out/Global-Link-Portal-Flyers-Overview-EN/AR.html + dist/*.pdf"""
import os, sys, shutil, subprocess, json, copy, re
D = os.path.dirname(os.path.abspath(__file__)); SF = os.path.join(D, '..', 'sales-flyers')
sys.path.insert(0, SF)
import content as sfc
sys.path.pop(0); del sys.modules['content']
sys.path.insert(0, D)
from content import F, OVERVIEW

OUT = D + '/out'; DIST = D + '/dist'
os.makedirs(OUT + '/fonts', exist_ok=True); os.makedirs(OUT + '/img', exist_ok=True); os.makedirs(DIST, exist_ok=True)
shutil.copy(SF + '/img/logo.png', OUT + '/img/')
HERO = 'globallink-0026.jpg'   # empty office, no person (also on the services overview)
shutil.copy(f'{SF}/img/{HERO}', OUT + '/img/')
for fl in F: shutil.copy(f"{D}/../website-demos/img/{fl['photo']}", OUT + '/img/')

src = open(SF + '/build.py', encoding='utf-8').read()
part = src[src.index('FONTS = ['):src.index('def overview(')]
ns = dict(D=SF, OUT=OUT, shutil=shutil, COMMON=copy.deepcopy(sfc.COMMON), WA=sfc.WA, WA_SHOW=sfc.WA_SHOW, SITE=sfc.SITE,
          LEGAL=sfc.LEGAL, EMAIL=sfc.EMAIL, WA_AR={})
exec('import qrcode, qrcode.image.svg, urllib.parse\n' + part, ns)

CSS2 = """
.pov .hero{height:66mm}
.pov .hero .tx{bottom:8mm;max-width:140mm}
.pov h1{font-size:27px}
[dir=rtl] .pov h1{font-size:25px}
.pov .body{gap:4.5mm;padding-top:6mm}
.ig{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.ic{display:flex;gap:8px;border:1px solid var(--ln);border-radius:11px;padding:8px;background:#fff;align-items:stretch;min-height:24mm}
.ic .th{width:21mm;flex:none;border-radius:8px;background-size:cover;background-position:center;position:relative}
.ic .th i{position:absolute;top:4px;left:4px;font-style:normal;background:var(--pur);color:#fff;font-weight:800;font-size:9.5px;border-radius:6px;padding:2px 5px}
[dir=rtl] .ic .th i{left:auto;right:4px}
.ic .tt{flex:1;min-width:0;display:flex;flex-direction:column;justify-content:center}
.ic b{font-size:11.6px;color:var(--ink);line-height:1.25}
.ic .hl{font-size:10px;color:var(--navy);font-weight:600;line-height:1.3;margin:2px 0 3px}
.ic .hl em{font-style:normal;color:var(--pur)}
.ic .md{font-size:9.2px;color:var(--mu);line-height:1.4}
[dir=rtl] .ic b{font-size:12px;font-weight:700}[dir=rtl] .ic .hl{font-size:10.4px;line-height:1.45}[dir=rtl] .ic .md{font-size:9.6px;line-height:1.55}
.inc{display:grid;grid-template-columns:repeat(4,1fr);gap:7px}
.inc div{border-top:3px solid var(--pur);background:var(--bg);border-radius:0 0 11px 11px;padding:7px 9px}
.inc b{display:block;font-size:11.4px;color:var(--ink);margin-bottom:2px}
.inc span{font-size:9.6px;color:var(--mu);line-height:1.42;display:block}
[dir=rtl] .inc b{font-weight:700;font-size:11.8px}[dir=rtl] .inc span{font-size:10px;line-height:1.55}

/* 20bt: 13 industries -> 3 compact columns, thumb on top-left, closing card spans the free cells */
.ig.c3{grid-template-columns:1fr 1fr 1fr;gap:6px}
.ig.c3 .ic{min-height:0;padding:6px;gap:6px}
.ig.c3 .ic .th{width:13mm;height:13mm;align-self:flex-start}
.ig.c3 .ic .th i{top:auto;bottom:2px;left:2px;font-size:8.4px;padding:1px 4px}
[dir=rtl] .ig.c3 .ic .th i{left:auto;right:2px}
.ig.c3 .ic b{font-size:10.8px}[dir=rtl] .ig.c3 .ic b{font-size:11.2px}
.ig.c3 .ic .hl{font-size:9.2px}[dir=rtl] .ig.c3 .ic .hl{font-size:9.6px;line-height:1.4}
.ig.c3 .ic .md{font-size:8.6px;line-height:1.35}[dir=rtl] .ig.c3 .ic .md{font-size:9px;line-height:1.45}
.pov:has(.ig.c3) .hero{height:53mm}
.pov:has(.ig.c3) .body{gap:4mm;padding-top:5mm}
/* 20de: 16 industries -> 4 compact columns (4 x 4, no closing card), same card parts, smaller thumb */
.ig.c4{grid-template-columns:repeat(4,1fr);gap:5px}
.ig.c4 .ic{min-height:0;padding:5px;gap:5px;flex-direction:column}
.ig.c4 .ic .th{width:100%;height:7mm;align-self:stretch}
.ig.c4 .ic .th i{top:auto;bottom:2px;left:2px;font-size:8.2px;padding:1px 4px}
[dir=rtl] .ig.c4 .ic .th i{left:auto;right:2px}
.ig.c4 .ic .tt{justify-content:flex-start}
.ig.c4 .ic b{font-size:10.2px}[dir=rtl] .ig.c4 .ic b{font-size:10.6px}
.ig.c4 .ic .hl{font-size:8.8px}[dir=rtl] .ig.c4 .ic .hl{font-size:9.2px;line-height:1.38}
.ig.c4 .ic .md{font-size:8.2px;line-height:1.33}[dir=rtl] .ig.c4 .ic .md{font-size:8.6px;line-height:1.42}
.pov:has(.ig.c4) .hero{height:56mm}
.pov:has(.ig.c4) .body{gap:4mm;padding-top:5mm}
/* 20dg: 17-20 industries -> 5 compact columns (4 rows, closing card in the free cells), same card parts as c4 */
.ig.c5{grid-template-columns:repeat(5,1fr);gap:5px}
.ig.c5 .ic{min-height:0;padding:5px;gap:4px;flex-direction:column}
.ig.c5 .ic .th{width:100%;height:6mm;align-self:stretch}
.ig.c5 .ic .th i{top:auto;bottom:1px;left:2px;font-size:8px;padding:1px 4px}
[dir=rtl] .ig.c5 .ic .th i{left:auto;right:2px}
.ig.c5 .ic .tt{justify-content:flex-start}
.ig.c5 .ic b{font-size:9.8px}[dir=rtl] .ig.c5 .ic b{font-size:10.2px}
.ig.c5 .ic .hl{font-size:8.5px}[dir=rtl] .ig.c5 .ic .hl{font-size:8.9px;line-height:1.36}
.ig.c5 .ic .md{font-size:7.9px;line-height:1.32}[dir=rtl] .ig.c5 .ic .md{font-size:8.3px;line-height:1.4}
.ig.c5 .ic.more{justify-content:center}.ig.c5 .ic.more .tt{flex:none;justify-content:center}
.pov:has(.ig.c5) .hero{height:52mm}
.pov:has(.ig.c5) .body{gap:4mm;padding-top:5mm}
.ic.more{background:var(--bg);border-style:dashed;justify-content:center;align-items:center;text-align:center}
.ic.more b{color:var(--pur)}
"""

def page(lang):
    o = OVERVIEW[lang]; c = ns['COMMON'][lang]; d = ' dir="rtl" lang="ar"' if lang == 'ar' else ' lang="en"'
    sep = ' · ' if lang == 'en' else ' · '
    cards = ''.join(
        f'<div class="ic"><div class="th" style="background-image:url(img/{fl["photo"]})"><i class="ltr">{fl["num"]}</i></div>'
        f'<div class="tt"><b>{fl[lang]["tag"]}</b><div class="hl">{fl[lang]["h1"]}</div>'
        f'<div class="md">{sep.join(m[0] for m in fl[lang]["feats"])}</div></div></div>' for fl in F)
    cols = 5 if len(F) > 16 else 4 if len(F) > 15 else 3 if len(F) > 10 else 2   # 20de: 16 industries -> 4 x 4; 20dg: 17-20 -> 5 columns
    spare = (-len(F)) % cols
    if spare:   # closing card in the empty cells of the last row (wording from OVERVIEW 'more')
        mh, mp = o['more']
        cards += f'<div class="ic more" style="grid-column:span {spare}"><div class="tt"><b>{mh}</b><div class="md">{mp}</div></div></div>'
    rng = f'{F[0]["num"]}–{F[-1]["num"]}'
    inc = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in o['inc'])
    return f'''<section class="pg pov"{d}>{ns['topbar'](lang, o['lbl'])}
<div class="hero"><div class="ph" style="background-image:url(img/{HERO})"></div><div class="sh"></div>
<div class="tx"><h1>{o['h1']}</h1><p class="lead">{o['lead'].replace('{RANGE}', rng)}</p></div></div>
<div class="body"><div><h2>{o['grid_h']}</h2><div class="ig{' c%d' % cols if cols > 2 else ''}">{cards}</div></div>
<div><h2>{o['inc_h']}</h2><div class="inc">{inc}</div></div></div>
{ns['cta'](lang, c['cta_h'], c['cta_p'], ns['wa_url'](o['wa']))}</section>'''

jobs = []
for lang in ('en', 'ar'):
    name = f'Global-Link-Portal-Flyers-Overview-{lang.upper()}'
    html = ns['doc'](name, [page(lang)]).replace('</style>', CSS2 + '</style>', 1)
    open(f'{OUT}/{name}.html', 'w', encoding='utf-8').write(html)
    jobs.append(name)
json.dump(jobs, open(OUT + '/jobs.json', 'w'))
qp = OUT + '/qr.json'
q = json.load(open(qp)) if os.path.exists(qp) else {}
q['overview'] = [ns['wa_url'](OVERVIEW['en']['wa']), ns['wa_url'](OVERVIEW['ar']['wa'])]
json.dump(q, open(qp, 'w'), ensure_ascii=False)
if os.environ.get('NORENDER') != '1':
    subprocess.run(['node', SF + '/render.js', OUT, DIST], check=True)
print('built', jobs)
