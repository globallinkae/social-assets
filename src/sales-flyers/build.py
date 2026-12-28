#!/usr/bin/env python3
"""Build the Global Link sales flyers (A4 PDF: English front + Arabic back, one per service)
and the 2-page services overview (EN and AR) into dist/.
Needs: pip install qrcode; Node + Playwright (render.js). Fonts are taken from ../website-demos/fonts (OFL)."""
import os, io, shutil, subprocess, urllib.parse, json
import qrcode, qrcode.image.svg
from content import F, COMMON, OV, OV_SERV, CLIENTS, WA, WA_SHOW, SITE, LEGAL, WA_AR, EMAIL
# 20cy: Arabic voice guard — a plural "you" in the flyer Arabic (own content.py, shared sales-flyers copy) stops the build before any file is written (src/ar-voice/check_sheets.py)
import sys as _sys; _sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ar-voice')); from check_sheets import guard as _ar_guard; _sys.path.pop(0)
_ar_guard('sales-flyers', extra=(os.path.abspath(__file__),))

D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; DIST = D + '/dist'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/fonts'); os.makedirs(DIST, exist_ok=True)
shutil.copytree(D + '/img', OUT + '/img')
FONTS = ['manrope-latin-400-normal', 'manrope-latin-600-normal', 'manrope-latin-800-normal',
         'ibm-plex-sans-arabic-arabic-400-normal', 'ibm-plex-sans-arabic-arabic-600-normal', 'ibm-plex-sans-arabic-arabic-700-normal',
         'ibm-plex-sans-arabic-latin-400-normal', 'ibm-plex-sans-arabic-latin-600-normal', 'ibm-plex-sans-arabic-latin-700-normal']
for f in FONTS: shutil.copy(f'{D}/../website-demos/fonts/{f}.woff2', OUT + '/fonts/')

def ff(fam, f, w, rng=''):
    return f"@font-face{{font-family:'{fam}';src:url(fonts/{f}.woff2) format('woff2');font-weight:{w};{rng}}}"
AR_RANGE = 'unicode-range:U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200E;'
FACES = ''.join([ff('Man', 'manrope-latin-400-normal', 400), ff('Man', 'manrope-latin-600-normal', 600), ff('Man', 'manrope-latin-800-normal', 800),
                 ff('Plex', 'ibm-plex-sans-arabic-arabic-400-normal', 400, AR_RANGE), ff('Plex', 'ibm-plex-sans-arabic-arabic-600-normal', 600, AR_RANGE),
                 ff('Plex', 'ibm-plex-sans-arabic-arabic-700-normal', 700, AR_RANGE), ff('Plex', 'ibm-plex-sans-arabic-latin-400-normal', 400),
                 ff('Plex', 'ibm-plex-sans-arabic-latin-600-normal', 600), ff('Plex', 'ibm-plex-sans-arabic-latin-700-normal', 700)])

CSS = FACES + """
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
:root{--navy:#0B1330;--ink:#141A33;--tx:#1B2333;--mu:#5B6478;--ln:#E5E8F0;--bg:#F6F7FB;--pur:#5B2EE0;--cy:#22D3EE;--am:#F5B82E}
html,body{background:#fff}
body{font-family:'Man','Plex',sans-serif;color:var(--tx);-webkit-print-color-adjust:exact;print-color-adjust:exact}
[dir=rtl] body,body[dir=rtl]{font-family:'Plex','Man',sans-serif}
.pg{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;display:flex;flex-direction:column}
.pg:last-child{page-break-after:auto}
.top{display:flex;align-items:center;justify-content:space-between;padding:9mm 12mm 0;position:absolute;inset:0 0 auto 0;z-index:3;color:#fff}
.brand{display:flex;align-items:center;gap:8px;font-weight:800;font-size:15px;letter-spacing:.2px}
.brand img{width:30px;height:30px;border-radius:7px;background:#fff;padding:2px}
.top .lbl{font-size:10.5px;font-weight:600;opacity:.85;letter-spacing:.6px;text-transform:uppercase}
[dir=rtl] .top .lbl{text-transform:none;letter-spacing:0}
.hero{position:relative;height:108mm;color:#fff;flex:none}
.hero .ph{position:absolute;inset:0;background-size:cover;background-position:center}
.hero .sh{position:absolute;inset:0;background:linear-gradient(100deg,rgba(11,19,48,.96) 0%,rgba(11,19,48,.86) 42%,rgba(11,19,48,.25) 78%,rgba(11,19,48,.1) 100%)}
[dir=rtl] .hero .sh{background:linear-gradient(260deg,rgba(11,19,48,.96) 0%,rgba(11,19,48,.86) 42%,rgba(11,19,48,.25) 78%,rgba(11,19,48,.1) 100%)}
.hero .tx{position:absolute;left:12mm;right:12mm;bottom:11mm;max-width:118mm}
[dir=rtl] .hero .tx{left:auto}
.tag{display:inline-block;background:var(--am);color:var(--navy);font-weight:800;font-size:10.5px;padding:4px 10px;border-radius:99px;letter-spacing:.4px;text-transform:uppercase;margin-bottom:10px}
[dir=rtl] .tag{text-transform:none;letter-spacing:0;font-size:11.5px}
h1{font-size:30px;line-height:1.12;font-weight:800;letter-spacing:-.4px;margin-bottom:10px}
[dir=rtl] h1{letter-spacing:0;line-height:1.35;font-weight:700;font-size:28px}
h1 em{font-style:normal;color:var(--cy)}
.lead{font-size:12.6px;line-height:1.55;opacity:.93}
[dir=rtl] .lead{font-size:13px;line-height:1.75}
.price{display:inline-flex;align-items:baseline;gap:6px;margin-top:12px;background:#fff;color:var(--navy);border-radius:10px;padding:7px 14px;font-weight:800;font-size:17px}
.body{padding:8mm 12mm 0;flex:1;display:flex;flex-direction:column;gap:6mm}
h2{font-size:15px;font-weight:800;color:var(--navy);margin-bottom:9px;display:flex;align-items:center;gap:8px}
h2:before{content:"";width:16px;height:4px;border-radius:2px;background:var(--pur)}
[dir=rtl] h2{font-weight:700;font-size:16px}
.feats{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px}
.ft{background:var(--bg);border:1px solid var(--ln);border-radius:12px;padding:10px 11px}
.ft b{display:block;font-size:12px;color:var(--ink);margin-bottom:3px;line-height:1.3}
.ft span{font-size:10.6px;color:var(--mu);line-height:1.45;display:block}
[dir=rtl] .ft b{font-size:12.5px;font-weight:700}[dir=rtl] .ft span{font-size:11px;line-height:1.6}
.see{display:flex;gap:12px;align-items:stretch}
.see .shots{flex:1;display:flex;gap:10px;align-items:flex-end;justify-content:center;background:linear-gradient(160deg,#EEF1F7,#E3E8F4);border-radius:14px;padding:12px;height:50mm}
.shot{border-radius:9px;box-shadow:0 6px 18px rgba(11,19,48,.18);background:#fff;overflow:hidden;border:1px solid #d6dbe7}
.shot img{display:block;width:100%;height:100%;object-fit:cover;object-position:top}
.shot.wide{height:100%;flex:1;min-width:0}
.shot.phone{height:100%;aspect-ratio:9/19;flex:none;border:3px solid var(--navy);border-radius:14px}
.n3 .shot.phone{aspect-ratio:9/16;border-width:2px}
.note{font-size:9px;color:var(--mu);margin-top:5px}
.hc .see .shots{height:33mm}
.cost{margin-top:2mm;border:1px solid var(--ln);border-left:4px solid var(--am);border-radius:10px;padding:5px 10px;font-size:9.8px;line-height:1.42;color:var(--tx);background:#FFFBF0}
[dir=rtl] .cost{border-left:1px solid var(--ln);border-right:4px solid var(--am);font-size:10.2px;line-height:1.55}
.cost b{color:var(--navy)}
.proof{width:46mm;display:flex;flex-direction:column;gap:7px;flex:none}
.pf{flex:1;border:1px solid var(--ln);border-radius:12px;padding:8px 11px;display:flex;flex-direction:column;justify-content:center}
.pf b{font-size:17px;font-weight:800;color:var(--pur);line-height:1.15}
.pf span{font-size:10px;color:var(--mu);line-height:1.35;margin-top:2px}
[dir=rtl] .pf b{font-weight:700;font-size:16px}[dir=rtl] .pf span{font-size:10.5px}
.cta{margin-top:auto;background:var(--navy);color:#fff;padding:7mm 12mm 6mm;display:flex;gap:9mm;align-items:center;flex:none}
.cta .c1{flex:1}
.cta h3{font-size:18px;font-weight:800;margin-bottom:5px}
[dir=rtl] .cta h3{font-weight:700}
.cta p{font-size:11px;line-height:1.5;opacity:.85;margin-bottom:9px}
.cta .ct{display:flex;gap:18px;font-size:12.5px;font-weight:700}
.cta .ct small{display:block;font-size:9px;font-weight:600;opacity:.65;text-transform:uppercase;letter-spacing:.5px}
[dir=rtl] .cta .ct small{text-transform:none;letter-spacing:0;font-size:10px}
.ltr{direction:ltr;unicode-bidi:isolate;display:inline-block}
.qr{background:#fff;border-radius:10px;padding:6px;width:29mm;text-align:center;flex:none}
.qr svg{width:100%;height:auto;display:block}
.qr span{display:block;color:var(--navy);font-size:7.6px;font-weight:700;line-height:1.25;margin-top:2px}
.legal{background:#070D22;color:rgba(255,255,255,.55);font-size:8.5px;padding:2.4mm 12mm;display:flex;justify-content:space-between;flex:none}
/* overview */
.ov .hero{height:96mm}
.svc{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.sv{display:flex;gap:10px;align-items:flex-start;border:1px solid var(--ln);border-radius:12px;padding:9px 11px;background:#fff}
.sv i{font-style:normal;flex:none;width:26px;height:26px;border-radius:8px;background:var(--pur);color:#fff;font-weight:800;font-size:11px;display:flex;align-items:center;justify-content:center}
.sv b{display:block;font-size:12.4px;color:var(--ink);margin-bottom:2px}
.sv span{font-size:10.6px;color:var(--mu);line-height:1.45;display:block}
.sv{padding:12px 13px}
.trust{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:8px}
.trust div{border:1px solid var(--ln);border-radius:12px;padding:9px 12px}.trust b{display:block;color:var(--pur);font-size:15px;font-weight:800}.trust span{font-size:10px;color:var(--mu)}
.work{display:grid;grid-template-columns:repeat(3,1fr);gap:9px}.work div{height:36mm;border-radius:10px;overflow:hidden;border:1px solid #d6dbe7;box-shadow:0 4px 12px rgba(11,19,48,.12)}.work img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
.who .p{font-size:11.8px}.who .ph2{height:auto;min-height:40mm}
[dir=rtl] .sv b{font-weight:700;font-size:12.8px}[dir=rtl] .sv span{font-size:11px;line-height:1.6}
.who{display:flex;gap:12px}
.who .p{flex:1;background:var(--bg);border-radius:12px;padding:11px 13px;font-size:11.3px;line-height:1.6}
.who .ph2{width:62mm;border-radius:12px;background-size:cover;background-position:center;flex:none}
.cl{display:flex;flex-wrap:wrap;gap:7px}
.cl span{border:1.5px solid var(--navy);color:var(--navy);border-radius:99px;padding:5px 13px;font-weight:800;font-size:12px}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.st{border-top:3px solid var(--pur);background:var(--bg);border-radius:0 0 12px 12px;padding:9px 10px}
.st i{font-style:normal;font-weight:800;color:var(--pur);font-size:11px}
.st b{display:block;font-size:12px;margin:2px 0 3px;color:var(--ink)}
.st span{font-size:10.3px;color:var(--mu);line-height:1.45;display:block}
.why{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}
.ind{display:flex;flex-wrap:wrap;gap:6px}
.ind span{background:var(--bg);border:1px solid var(--ln);border-radius:8px;padding:5px 9px;font-size:10.8px;font-weight:600;color:var(--ink)}
.band{height:30mm;background-size:cover;background-position:center 40%;position:relative;flex:none}
.band:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(11,19,48,.75),rgba(11,19,48,.15))}
.band div{position:absolute;z-index:2;left:12mm;right:12mm;top:50%;transform:translateY(-50%);color:#fff;font-size:20px;font-weight:800}
[dir=rtl] .band div{font-weight:700}
.small{font-size:9px;color:var(--mu);margin-top:5px}
"""

def qr_svg(url):
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1)
    s = img.to_string(encoding='unicode')
    return s[s.index('<svg'):]

def wa_url(text): return f'https://wa.me/{WA}?text=' + urllib.parse.quote(text)

def doc(title, lang_pages):
    pages = ''.join(lang_pages)
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>{pages}</body></html>'

def topbar(lang, lbl):
    name = 'Global Link' if lang == 'en' else 'جلوبال لينك'
    return f'<div class="top"><div class="brand"><img src="img/logo.png" alt=""><span>{name}</span></div><div class="lbl">{lbl}</div></div>'

def cta(lang, h, p, url):
    c = COMMON[lang]
    return f'''<div class="cta"><div class="c1"><h3>{h}</h3><p>{p}</p>
<div class="ct"><div><small>{c['wa']}</small><span class="ltr">{WA_SHOW}</span></div><div><small>{c['web']}</small><span class="ltr">{SITE}</span></div><div><small>{c['email']}</small><span class="ltr">{EMAIL}</span></div></div></div>
<div class="qr">{qr_svg(url)}<span>{c['scan']}</span></div></div>
<div class="legal"><span>{LEGAL[lang]}</span><span class="ltr">{SITE}</span></div>'''

def flyer_page(fl, lang):
    t = fl[lang]; c = COMMON[lang]; d = ' dir="rtl" lang="ar"' if lang == 'ar' else ' lang="en"'
    feats = ''.join(f'<div class="ft"><b>{a}</b><span>{b}</span></div>' for a, b in t['feats'])
    n = len(fl['shots'])
    shots = ''.join(f'<div class="shot {k}"><img src="img/{f}" alt=""></div>' for f, k in fl['shots'])
    proof = ''.join(f'<div class="pf"><b>{a}</b><span>{b}</span></div>' for a, b in t['proof'])
    price = f'<div class="price">{t["price"]}</div>' if t.get('price') else ''
    cost = f'<div class="cost"><b>{t["cost"][0]}:</b> {t["cost"][1]}</div>' if t.get('cost') else ''
    h, p = (c['cta_web_h'], c['cta_web_p']) if fl.get('web') else (c['cta_h'], c['cta_p'])
    hc = ' hc' if t.get('cost') else ''
    return f'''<section class="pg{hc}"{d}>{topbar(lang, c['flyer'] + ' · ' + fl['num'])}
<div class="hero"><div class="ph" style="background-image:url(img/{fl['photo']})"></div><div class="sh"></div>
<div class="tx"><span class="tag">{t['tag']}</span><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p>{price}</div></div>
<div class="body"><div><h2>{c['feats_h']}</h2><div class="feats">{feats}</div></div>
<div><h2>{c['see_web_h'] if fl.get('web') else c['see_h']}</h2><div class="see"><div style="flex:1;min-width:0"><div class="shots n{n}">{shots}</div><div class="note">{t['note']}</div>{cost}</div><div class="proof">{proof}</div></div></div></div>
{cta(lang, h, p, wa_url(fl['wa_text'] if lang == 'en' else WA_AR[fl['slug']]))}</section>'''

def overview(lang):
    o = OV[lang]; d = ' dir="rtl" lang="ar"' if lang == 'ar' else ' lang="en"'
    svc = ''.join(f'<div class="sv"><i>{fl["num"]}</i><div><b>{OV_SERV[fl["slug"]][0 if lang=="en" else 2]}</b><span>{OV_SERV[fl["slug"]][1 if lang=="en" else 3]}</span></div></div>' for fl in F)
    trust = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in o['trust'])
    p1 = f'''<section class="pg ov"{d}>{topbar(lang, o['kicker'].split(' · ')[1])}
<div class="hero"><div class="ph" style="background-image:url(img/globallink-0010.jpg)"></div><div class="sh"></div>
<div class="tx" style="max-width:130mm"><h1>{o['h1']}</h1><p class="lead">{o['lead']}</p></div></div>
<div class="body"><div><h2>{o['services_h']}</h2><div class="svc">{svc}</div></div>
<div><h2>{o['who_h']}</h2><div class="who"><div class="p">{o['who_p']}</div><div class="ph2" style="background-image:url(img/globallink-0026.jpg)"></div></div><div class="trust">{trust}</div></div></div>
<div class="legal" style="margin-top:6mm"><span>{LEGAL[lang]}</span><span class="ltr">{SITE}</span></div></section>'''
    how = ''.join(f'<div class="st"><i>0{i+1}</i><b>{a}</b><span>{b}</span></div>' for i, (a, b) in enumerate(o['how']))
    why = ''.join(f'<div class="ft"><b>{a}</b><span>{b}</span></div>' for a, b in o['why'])
    ind = ''.join(f'<span>{x}</span>' for x in o['ind'])
    cl = ''.join(f'<span class="ltr">{x}</span>' for x in CLIENTS)
    wa_t = 'Hello Global Link, I would like to request a free online demo.' if lang == 'en' else 'مرحباً جلوبال لينك، أود طلب عرض توضيحي مجاني عبر الإنترنت.'
    p2 = f'''<section class="pg ov"{d}><div class="band" style="background-image:url(img/globallink-0014.jpg)"><div>{o['why_h']}</div></div>
<div class="body" style="padding-top:7mm"><div class="why">{why}</div>
<div><h2>{o['how_h']}</h2><div class="steps">{how}</div></div>
<div><h2>{o['clients_h']}</h2><div class="cl">{cl}</div><div class="small">{o['clients_note']}</div></div>
<div><h2>{o['work_h']}</h2><div class="work"><div><img src="img/nursery-sample.jpg" alt=""></div><div><img src="img/mp-pay-sample.jpg" alt=""></div><div><img src="img/aacc-web.jpg" alt=""></div></div><div class="small">{o['work_note']}</div></div>
<div><h2>{o['ind_h']}</h2><div class="ind">{ind}</div></div></div>
{cta(lang, o['cta_h'], o['cta_p'], wa_url(wa_t))}</section>'''
    return p1 + p2

jobs = []
for fl in F:
    name = f"Global-Link-Flyer-{fl['num']}-{fl['slug']}"
    open(f'{OUT}/{name}.html', 'w', encoding='utf-8').write(doc(name, [flyer_page(fl, 'en'), flyer_page(fl, 'ar')]))
    jobs.append(name)
for lang in ('en', 'ar'):
    name = f'Global-Link-Services-Overview-{lang.upper()}'
    open(f'{OUT}/{name}.html', 'w', encoding='utf-8').write(doc(name, [overview(lang)]))
    jobs.append(name)
json.dump(jobs, open(OUT + '/jobs.json', 'w'))
if os.environ.get('NORENDER') != '1':
    subprocess.run(['node', D + '/render.js', OUT, DIST], check=True)
print('built', len(jobs))
