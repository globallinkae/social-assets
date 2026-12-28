#!/usr/bin/env python3
"""Build the Schools & training centres buyer Q&A (A4, 2 pages) EN + AR into dist/ (PDF + md).
Needs: pip install qrcode; Node + Playwright. Fonts from ../website-demos/fonts (OFL), logo from ../sales-flyers/img, sample screens from ../industry-lp-2/img.
Render: python3 build.py && node ../sales-flyers/render.js out dist"""
import os, io, shutil, json, urllib.parse
import qrcode, qrcode.image.svg
from content import T, SPLIT, WA, WA_SHOW, SITE, EMAIL, IMG1, IMG2, NAME
# 20cx: Arabic voice guard — stop the build if the Arabic uses plural "you" (print pieces speak in the singular; src/ar-voice/check_sheets.py)
import sys as _sys; _sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ar-voice')); from check_sheets import guard as _ar_guard; _ar_guard('schools-faq')

D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; DIST = D + '/dist'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/fonts'); os.makedirs(OUT + '/img'); os.makedirs(DIST, exist_ok=True)
shutil.copy(f'{D}/../sales-flyers/img/logo.png', OUT + '/img/')
for f in [IMG1, IMG2]: shutil.copy(f'{D}/../industry-lp-2/img/{f}', OUT + '/img/')
FONTS = ['manrope-latin-400-normal', 'manrope-latin-600-normal', 'manrope-latin-800-normal',
         'ibm-plex-sans-arabic-arabic-400-normal', 'ibm-plex-sans-arabic-arabic-600-normal', 'ibm-plex-sans-arabic-arabic-700-normal',
         'ibm-plex-sans-arabic-latin-400-normal', 'ibm-plex-sans-arabic-latin-600-normal', 'ibm-plex-sans-arabic-latin-700-normal']
for f in FONTS: shutil.copy(f'{D}/../website-demos/fonts/{f}.woff2', OUT + '/fonts/')
def ff(fam, f, w, rng=''):
    return f"@font-face{{font-family:'{fam}';src:url(fonts/{f}.woff2) format('woff2');font-weight:{w};{rng}}}"
AR = 'unicode-range:U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200E;'
FACES = ''.join([ff('Man', 'manrope-latin-400-normal', 400), ff('Man', 'manrope-latin-600-normal', 600), ff('Man', 'manrope-latin-800-normal', 800),
                 ff('Plex', 'ibm-plex-sans-arabic-arabic-400-normal', 400, AR), ff('Plex', 'ibm-plex-sans-arabic-arabic-600-normal', 600, AR),
                 ff('Plex', 'ibm-plex-sans-arabic-arabic-700-normal', 700, AR), ff('Plex', 'ibm-plex-sans-arabic-latin-400-normal', 400),
                 ff('Plex', 'ibm-plex-sans-arabic-latin-600-normal', 600), ff('Plex', 'ibm-plex-sans-arabic-latin-700-normal', 700)])
CSS = FACES + """
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
:root{--navy:#0B1330;--tx:#1B2333;--mu:#5B6478;--ln:#E5E8F0;--bg:#F6F7FB;--pur:#5B2EE0;--cy:#22D3EE;--am:#F5B82E}
body{font-family:'Man','Plex',sans-serif;color:var(--tx);-webkit-print-color-adjust:exact;print-color-adjust:exact}
body[dir=rtl]{font-family:'Plex','Man',sans-serif}
.pg{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;display:flex;flex-direction:column}
.pg:last-child{page-break-after:auto}
.hero{background:linear-gradient(135deg,#0B1330 0%,#1E1460 60%,#5B2EE0 130%);color:#fff;padding:9mm 12mm 8mm}
.hero.sm{padding:7mm 12mm 6mm}
.top{display:flex;align-items:center;justify-content:space-between;margin-bottom:7mm}
.hero.sm .top{margin-bottom:0}
.brand{display:flex;align-items:center;gap:8px;font-weight:800;font-size:15px}
.brand img{width:26px;height:26px;border-radius:6px}
.lbl{font-size:10.5px;font-weight:600;opacity:.85;letter-spacing:.6px;text-transform:uppercase}
[dir=rtl] .lbl{text-transform:none;letter-spacing:0;font-size:11px}
.tag{display:inline-block;background:var(--am);color:var(--navy);font-weight:800;font-size:10.5px;padding:4px 10px;border-radius:99px;letter-spacing:.4px;text-transform:uppercase;margin-bottom:10px}
[dir=rtl] .tag{text-transform:none;letter-spacing:0;font-size:11.5px}
h1{font-size:29px;line-height:1.14;font-weight:800;letter-spacing:-.4px;margin-bottom:8px}
[dir=rtl] h1{letter-spacing:0;line-height:1.4;font-weight:700;font-size:26px}
h1 em{font-style:normal;color:var(--cy)}
.lead{font-size:12.6px;line-height:1.55;opacity:.93;max-width:150mm}
[dir=rtl] .lead{font-size:13px;line-height:1.75}
.body{flex:1;padding:6mm 12mm 0;display:flex;flex-direction:column;gap:4mm}
.shot{display:flex;gap:4mm;align-items:center}
.shot img{width:108mm;border-radius:8px;border:1px solid var(--ln);box-shadow:0 4px 14px rgba(11,19,48,.10)}
.shot.big img{width:128mm}
.shot p{font-size:10px;color:var(--mu);line-height:1.5}
[dir=rtl] .shot.big img{width:128mm}
.shot p{font-size:10.5px;line-height:1.7}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:3.2mm}
.q{background:var(--bg);border:1px solid var(--ln);border-radius:9px;padding:3.4mm 4mm}
.q h3{font-size:12.3px;font-weight:800;color:var(--navy);margin-bottom:4px;display:flex;gap:6px;align-items:baseline}
[dir=rtl] .q h3{font-weight:700;font-size:13px}
.q h3 b{color:var(--pur);font-size:11px;min-width:16px}
.q p{font-size:10.6px;line-height:1.52;color:#2A3346}
[dir=rtl] .q p{font-size:11.2px;line-height:1.72}
.q.wide{grid-column:1/-1}
.cta{margin:0 12mm 0;background:var(--navy);color:#fff;border-radius:12px;padding:5mm 6mm;display:flex;gap:6mm;align-items:center}
.cta .t{flex:1}
.cta h2{font-size:16.5px;font-weight:800;line-height:1.25;margin-bottom:4px}
[dir=rtl] .cta h2{font-weight:700;font-size:16px;line-height:1.5}
.cta .s{font-size:11.5px;color:var(--cy);font-weight:600;margin-bottom:8px}
.cta .c{font-size:10.6px;opacity:.92;line-height:1.7}
.cta .c b{color:var(--am);font-weight:700}
.cta .qr{background:#fff;border-radius:8px;padding:6px;text-align:center;width:31mm}
.cta .qr svg{width:100%;height:auto;display:block}
.cta .qr span{display:block;color:var(--navy);font-size:8.4px;font-weight:700;margin-top:3px;line-height:1.3}
.shot.ph{justify-content:center;gap:7mm}
.shot.ph img{width:44mm;border-radius:14px}
.shot.ph p{max-width:70mm;font-size:11px}
.legal{padding:3mm 12mm 5mm;font-size:9px;color:var(--mu);display:flex;justify-content:space-between}
.legal .pn{font-weight:700}
"""

def qr_svg(text):
    img = qrcode.make(text, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1)
    b = io.BytesIO(); img.save(b); s = b.getvalue().decode()
    return s[s.find('<svg'):]

def card(n, q, a, wide=False):
    return f'<div class="q{" wide" if wide else ""}"><h3><b>{n:02d}</b><span>{q}</span></h3><p>{a}</p></div>'

def page(lang):
    t = T[lang]; ar = lang == 'ar'; name = 'جلوبال لينك' if ar else 'Global Link'
    wa_url = f'https://wa.me/{WA}?text=' + urllib.parse.quote(t['wa_text'])
    top = f'<div class="top"><div class="brand"><img src="img/logo.png" alt=""><span>{name}</span></div><div class="lbl">{t["lbl"]}</div></div>'
    qa = t['qa']; p1, p2 = qa[:SPLIT], qa[SPLIT:]
    g1 = ''.join(card(i + 1, q, a) for i, (q, a) in enumerate(p1))
    g2 = ''.join(card(SPLIT + i + 1, q, a, wide=(i == len(p2) - 1 and len(p2) % 2 == 1)) for i, (q, a) in enumerate(p2))
    contact = (f'<b>{t["wa_l"]}</b> <span dir="ltr">{WA_SHOW}</span> · <b>{t["mail_l"]}</b> {EMAIL} · <b>{t["web_l"]}</b> {SITE}')
    cta = (f'<div class="cta"><div class="t"><h2>{t["cta_h"]}</h2><div class="s">{t["cta_p"]}</div><div class="c">{contact}</div></div>'
           f'<div class="qr">{qr_svg(wa_url)}<span>{t["qr"]}</span></div></div>')
    legal = lambda n: f'<div class="legal"><span>{t["foot"]}</span><span class="pn" dir="ltr">{n} / 2</span></div>'
    html = f'''<!DOCTYPE html><html lang="{lang}" dir="{'rtl' if ar else 'ltr'}"><head><meta charset="utf-8"><title>{t['title']}</title><style>{CSS}</style></head>
<body dir="{'rtl' if ar else 'ltr'}">
<section class="pg"><div class="hero">{top}<div class="tag">{t['tag']}</div><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p></div>
<div class="body"><div class="shot"><img src="img/{IMG1}" alt="{t['cap']}"><p>{t['cap']}</p></div><div class="grid">{g1}</div></div>
{legal(1)}</section>
<section class="pg"><div class="hero sm">{top}</div>
<div class="body"><div class="grid">{g2}</div><div class="shot ph"><img src="img/{IMG2}" alt="{t['cap2']}"><p>{t['cap2']}</p></div></div>
<div style="height:4mm"></div>{cta}{legal(2)}</section>
</body></html>'''
    return html

def md(lang):
    t = T[lang]; strip = lambda s: s.replace('<em>', '').replace('</em>', '').replace('&amp;', '&')
    out = [f"# {strip(t['h1'])}", '', t['lead'], '']
    for i, (q, a) in enumerate(t['qa'], 1): out += [f'**{i}. {q}**', '', a, '']
    out += [f"**{t['cta_h']}**", '', t['cta_p'], '', f"{t['wa_l']}: {WA_SHOW} · {t['mail_l']}: {EMAIL} · {t['web_l']}: {SITE}", '', f"_{t['foot']}_", '']
    return '\n'.join(out)

jobs = []
for lang in ('en', 'ar'):
    n = f'{NAME}-{lang.upper()}'
    open(f'{OUT}/{n}.html', 'w').write(page(lang)); jobs.append(n)
    open(f'{DIST}/{n}.md', 'w').write(md(lang))
json.dump(jobs, open(OUT + '/jobs.json', 'w'))
print('built', jobs)
