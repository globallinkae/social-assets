#!/usr/bin/env python3
"""Build "Project start checklist — what we need from you" (A4, 2 pages) EN + AR into dist/ (PDF + md). Item 20ch.
Needs: pip install qrcode; Node + Playwright. Fonts from ../website-demos/fonts (OFL), logo from ../sales-flyers/img.
Styles shared with ../project-steps (20ce). Render: python3 build.py && node ../sales-flyers/render.js $PWD/out $PWD/dist"""
import os, io, shutil, json, urllib.parse
import qrcode, qrcode.image.svg
from content import T, WA, WA_SHOW, SITE, EMAIL, NAME
# 20cx: Arabic voice guard — stop the build if the Arabic uses plural "you" (print pieces speak in the singular; src/ar-voice/check_sheets.py)
import sys as _sys; _sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ar-voice')); from check_sheets import guard as _ar_guard; _ar_guard('project-intake')

D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; DIST = D + '/dist'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/fonts'); os.makedirs(OUT + '/img'); os.makedirs(DIST, exist_ok=True)
shutil.copy(f'{D}/../sales-flyers/img/logo.png', OUT + '/img/')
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

.steps{display:flex;flex-direction:column;gap:3.8mm}
.st{display:flex;gap:4mm;background:var(--bg);border:1px solid var(--ln);border-radius:10px;padding:4.6mm 5mm;align-items:flex-start}
.st .n{flex:0 0 11mm;height:11mm;border-radius:50%;background:var(--pur);color:#fff;font-weight:800;font-size:16px;display:flex;align-items:center;justify-content:center}
.st h3{font-size:15px;font-weight:800;color:var(--navy);margin-bottom:3px}
[dir=rtl] .st h3{font-weight:700;font-size:14.5px}
.st p{font-size:11.8px;line-height:1.58;color:#2A3346}
.st p.b{color:var(--mu);margin-top:2px}
[dir=rtl] .st p{font-size:12px;line-height:1.75}
.sec{font-size:12px;font-weight:800;color:var(--pur);text-transform:uppercase;letter-spacing:.6px}
[dir=rtl] .sec{text-transform:none;letter-spacing:0;font-weight:700;font-size:13.5px}
.shots{display:grid;grid-template-columns:1fr 1fr;gap:4mm}
.shots figure img{width:100%;height:62mm;object-fit:cover;object-position:left top;border-radius:8px;border:1px solid var(--ln)}
.shots figcaption{font-size:9.6px;color:var(--mu);line-height:1.45;margin-top:1.5mm}
[dir=rtl] .shots figcaption{font-size:10.2px;line-height:1.65}
.tm{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}
.tm div{background:var(--bg);border:1px solid var(--ln);border-top:3px solid var(--cy);border-radius:9px;padding:3mm 3.6mm}
.tm b{display:block;font-size:12.2px;color:var(--navy);margin-bottom:3px}
.tm p{font-size:10.6px;line-height:1.5;color:#2A3346}
[dir=rtl] .tm p{font-size:11px;line-height:1.7}
.two{display:grid;grid-template-columns:1fr 1fr;gap:3mm}
.box{background:var(--bg);border:1px solid var(--ln);border-radius:9px;padding:3.4mm 4mm}
.box ul{list-style:none;margin-top:2mm}
.box li{font-size:10.8px;line-height:1.45;padding:1mm 0 1mm 5mm;position:relative;color:#2A3346}
[dir=rtl] .box li{padding:1mm 5mm 1mm 0;font-size:11.2px;line-height:1.6}
.box li:before{content:'';position:absolute;left:0;top:2.6mm;width:2.2mm;height:2.2mm;border-radius:50%;background:var(--cy)}
[dir=rtl] .box li:before{left:auto;right:0}
.box p{font-size:10.8px;line-height:1.5;color:#2A3346;margin-top:2mm}
[dir=rtl] .box p{font-size:11.2px;line-height:1.7}
.proof{font-size:10.6px;color:var(--navy);font-weight:600;line-height:1.5}
"""
CSS += """
.list{background:var(--bg);border:1px solid var(--ln);border-radius:10px;padding:3.5mm 5mm}
.list .sub{font-size:10.8px;color:var(--mu);margin-bottom:2mm}
[dir=rtl] .list .sub{font-size:11.2px}
.it{display:flex;gap:3.4mm;align-items:flex-start;padding:2.1mm 0;border-bottom:1px dashed var(--ln)}
.it:last-child{border-bottom:0}
.it .bx{flex:0 0 4.6mm;height:4.6mm;border:1.6px solid var(--navy);border-radius:3px;margin-top:.6mm;background:#fff}
.it .tx{flex:1;font-size:11.6px;line-height:1.5;color:#2A3346}
[dir=rtl] .it .tx{font-size:12px;line-height:1.7}
.it .pl{flex:0 0 auto;font-size:9px;font-weight:800;border-radius:99px;padding:1.5px 7px;margin-top:.4mm;white-space:nowrap}
[dir=rtl] .it .pl{font-size:9.6px;font-weight:700}
.pl.r{background:var(--am);color:var(--navy)}
.pl.o{background:#E9ECF4;color:var(--mu)}
.after{font-size:11px;line-height:1.55;color:var(--navy);font-weight:600;border-inline-start:3px solid var(--cy);padding:1mm 0 1mm 3.5mm}
[dir=rtl] .after{padding:1mm 3.5mm 1mm 0;font-size:11.4px;line-height:1.75}
.box ol{margin-top:2mm;padding-inline-start:5mm}
.box ol li{font-size:10.8px;line-height:1.5;padding:.8mm 0;color:#2A3346}
[dir=rtl] .box ol li{font-size:11.2px;line-height:1.65}
.cta h2{font-size:15px}
.box ol li:before{display:none}
.box ol li{padding-left:0;padding-right:0}
.notes{flex:1;min-height:20mm;border:1px solid var(--ln);border-radius:10px;padding:3mm 5mm;margin-bottom:3mm;display:flex;flex-direction:column}
.notes .ln{flex:1;background:repeating-linear-gradient(to bottom,transparent 0,transparent 7.4mm,var(--ln) 7.4mm,var(--ln) 7.7mm)}
"""

def qr_svg(text):
    img = qrcode.make(text, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1)
    b = io.BytesIO(); img.save(b); s = b.getvalue().decode()
    return s[s.find('<svg'):]

def items(t, xs):
    return ''.join(f'<div class="it"><div class="bx"></div><div class="tx">{x}</div>'
                   f'<span class="pl {"r" if r else "o"}">{t["req"] if r else t["opt"]}</span></div>' for r, x in xs)

def page(lang):
    t = T[lang]; ar = lang == 'ar'; name = 'جلوبال لينك' if ar else 'Global Link'
    wa_url = f'https://wa.me/{WA}?text=' + urllib.parse.quote(t['wa_text'])
    top = f'<div class="top"><div class="brand"><img src="img/logo.png" alt=""><span>{name}</span></div><div class="lbl">{t["lbl"]}</div></div>'
    ul = lambda xs: '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
    ol = lambda xs: '<ol>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ol>'
    web = f'<div class="sec">{t["web_h"]}</div><div class="list"><div class="sub">{t["web_n"]}</div>{items(t, t["web"])}</div><p class="after">{t["web_after"]}</p>'
    por = f'<div class="sec">{t["por_h"]}</div><div class="list"><div class="sub">{t["por_n"]}</div>{items(t, t["por"])}</div><p class="after">{t["por_after"]}</p>'
    two = (f'<div class="two"><div class="box"><div class="sec">{t["safe_h"]}</div>{ul(t["safe"])}</div>'
           f'<div class="box"><div class="sec">{t["next_h"]}</div>{ol(t["next"])}</div></div>')
    contact = (f'<b>{t["mail_l"]}</b> {EMAIL} · <b>{t["wa_l"]}</b> <span dir="ltr">{WA_SHOW}</span> · <b>{t["web_l"]}</b> {SITE}')
    cta = (f'<div class="cta"><div class="t"><h2>{t["send_h"]}</h2><div class="c">{contact}</div></div>'
           f'<div class="qr">{qr_svg(wa_url)}<span>{t["qr"]}</span></div></div>')
    legal = lambda n: f'<div class="legal"><span>{t["foot"]}</span><span class="pn" dir="ltr">{n} / 2</span></div>'
    return f"""<!DOCTYPE html><html lang="{lang}" dir="{'rtl' if ar else 'ltr'}"><head><meta charset="utf-8"><title>{t['title']}</title><style>{CSS}</style></head>
<body dir="{'rtl' if ar else 'ltr'}">
<section class="pg"><div class="hero">{top}<div class="tag">{t['tag']}</div><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p></div>
<div class="body">{web}<div class="notes"><div class="sec">{t["notes"]}</div><div class="ln"></div></div></div>
{legal(1)}</section>
<section class="pg"><div class="hero sm">{top}</div>
<div class="body">{por}{two}<div class="notes"><div class="sec">{t["notes"]}</div><div class="ln"></div></div></div>
<div style="height:4mm"></div>{cta}{legal(2)}</section>
</body></html>"""

def md(lang):
    t = T[lang]; strip = lambda s: s.replace('<em>', '').replace('</em>', '').replace('&amp;', '&').replace('<b>', '**').replace('</b>', '**')
    tick = lambda xs: [f'- [ ] {x}' + (f' — **{t["req"]}**' if r else '') for r, x in xs]
    out = [f"# {strip(t['h1'])}", '', strip(t['lead']), '']
    out += [f"## {t['web_h']}", '', f"_{t['web_n']}_", ''] + tick(t['web']) + ['', t['web_after'], '']
    out += [f"## {t['por_h']}", '', f"_{t['por_n']}_", ''] + tick(t['por']) + ['', t['por_after'], '']
    out += [f"## {t['safe_h']}", ''] + [f'- {x}' for x in t['safe']] + ['']
    out += [f"## {t['next_h']}", ''] + [f'{i}. {x}' for i, x in enumerate(t['next'], 1)] + ['']
    out += [f"**{t['send_h']}:** {t['mail_l']}: {EMAIL} · {t['wa_l']}: {WA_SHOW} · {t['web_l']}: {SITE}", '', f"_{t['foot']}_", '']
    return '\n'.join(out)

jobs = []
for lang in ('en', 'ar'):
    n = f'{NAME}-{lang.upper()}'
    open(f'{OUT}/{n}.html', 'w').write(page(lang)); jobs.append(n)
    open(f'{DIST}/{n}.md', 'w').write(md(lang))
json.dump(jobs, open(OUT + '/jobs.json', 'w'))
print('built', jobs)
