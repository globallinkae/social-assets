#!/usr/bin/env python3
"""Build industry landing pages SET 6 (equipment & crane rental, EN + AR) into out/lp/ and zip them into dist/.
Same look, form, WhatsApp and GA4 tracking as the month-1 ad pages (src/ads-month1/lp.py), whose helpers are reused.
Upload: contents of out/lp/ go into public_html/lp/ next to the month-1 pages (not uploaded)."""
import os, re, json, shutil, zipfile
from PIL import Image
from content import COMMON, P, ORDER
# 20cx: Arabic voice guard — stop the build if the Arabic uses plural "you" (print pieces speak in the singular; src/ar-voice/check_sheets.py)
import sys as _sys; _sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ar-voice')); from check_sheets import guard as _ar_guard; _ar_guard('industry-lp-6')
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out/lp'; DIST = D + '/dist'
src = open(D + '/../ads-month1/lp.py', encoding='utf-8').read()
exec(src[src.index("WA = '"):src.index('def head(')])          # WA, GA, CSS, WA_SVG, js()
exec(src[src.index('def topbar('):src.index('# ---------------- WEBSITES')])  # topbar(), foot()
CSS2 = CSS + """
.work img{object-fit:contain;background:#EEF1F7;padding:10px}
.pain .card{border-left:4px solid var(--am)}[dir=rtl] .pain .card{border-left:1px solid var(--ln);border-right:4px solid var(--am)}
.mods .card h3:before{content:"";display:inline-block;width:10px;height:10px;border-radius:3px;background:var(--pur);margin:0 10px 2px 0}
[dir=rtl] .mods .card h3:before{margin:0 0 2px 10px}
.xs{display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;background:var(--bg);border:1px solid var(--ln);border-radius:18px;padding:26px 28px}
.xs h3{font-size:21px;margin-bottom:4px}.xs p{color:var(--mu);max-width:640px}.btn.dk{background:var(--navy);color:#fff}
.hint{font-size:13px;color:var(--mu);margin-top:12px}
"""
if os.path.exists(D + '/out'): shutil.rmtree(D + '/out')
os.makedirs(OUT + '/img', exist_ok=True); os.makedirs(DIST, exist_ok=True)

def head(title, desc, lang, slug, og):
    d = ' dir="rtl"' if lang == 'ar' else ''
    me = f"{slug}{'-ar' if lang == 'ar' else ''}.html"; other = f"{slug}{'' if lang == 'ar' else '-ar'}.html"
    return f"""<!doctype html><html lang="{lang}"{d}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="index,follow">
<link rel="canonical" href="https://global-link.ae/lp/{me}">
<link rel="alternate" hreflang="{lang}" href="https://global-link.ae/lp/{me}"><link rel="alternate" hreflang="{'en' if lang == 'ar' else 'ar'}" href="https://global-link.ae/lp/{other}">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://global-link.ae/lp/img/{og}">
<link rel="icon" href="img/logo.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA}');</script>
<style>{CSS2}</style></head><body{d}>"""

used = set()
def page(slug, lang):
    p = P[slug]; t = p[lang]; c = COMMON[lang]; alt = f"{slug}{'' if lang == 'ar' else '-ar'}.html"
    lap, ph = p['hero']; used.update([lap, ph, p['og']] + [i for i, _ in p['shots']])
    pain = ''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in t['pain'])
    mods = ''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in t['mods'])
    shots = ''.join(f'<figure><img src="img/{i}" alt="{t["caps"][k]}" loading="lazy"><figcaption>{t["caps"][k]}</figcaption></figure>' for i, k in p['shots'])
    proof = p.get('proof_ar' if lang == 'ar' else 'proof') or c['trust']
    band = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in proof)
    ps = p.get('proof_s_ar' if lang == 'ar' else 'proof_s_en')
    how = ''.join(f'<div class="card"><div class="num">{k+1}</div><h3>{a}</h3><p>{b}</p></div>' for k, (a, b) in enumerate(c['how']))
    f = c['f']; opts = ''.join(f'<option>{o}</option>' for o in p['needs_ar' if lang == 'ar' else 'needs_en'])
    need_lbl = 'ماذا تحتاج؟' if lang == 'ar' else 'What do you need?'
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'] + c['faq_common'])
    web = f"websites{'-ar' if lang == 'ar' else ''}.html"
    phimg = f'<img class="ph" src="img/{ph}" alt="">' if ph else ''
    html = head(t['title'], t['desc'], lang, slug, p['og']) + topbar(lang, alt, c['wa'], c['lang']) + f"""
<section class="hero"><div class="w"><div><span class="tag">{t['tag']}</span><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p>
<div class="cta"><a class="btn wa" data-wa href="#">{c['chat']}</a><a class="btn gh" href="#demo">{c['demo']}</a></div><div class="offer">● {t['offer']}</div></div>
<div class="shot"><img class="lap" src="img/{lap}" alt="">{phimg}</div></div></section>
<section class="pain"><div class="w"><h2>{c['pain_h']}</h2><div class="g3" style="margin-top:26px">{pain}</div></div></section>
<section class="alt mods"><div class="w"><h2>{c['mods_h']}</h2><div class="g3" style="margin-top:26px">{mods}</div></div></section>
<section><div class="w"><h2>{c['screens_h']}</h2><div class="work" style="margin-top:26px">{shots}</div><p class="hint">{c['screens_note']}</p>
<div class="band" style="margin-top:34px">{band}</div>{f'<p class="sub" style="margin:14px 0 0;font-size:14px">{ps}</p>' if ps else ''}</div></section>
<section class="alt"><div class="w"><h2>{c['how_h']}</h2><div class="flow" style="margin-top:26px">{how}</div></div></section>
<section id="demo"><div class="w split"><div><h2>{c['form_h']}</h2><p class="sub">{c['form_s']}</p><div class="faq"><h3 style="margin:10px 0 4px">{c['faq_h']}</h3>{faq}</div></div>
<form id="lead" novalidate><div class="row2"><label>{f['name']}<input name="name" required autocomplete="name"></label><label>{f['company']}<input name="company" autocomplete="organization"></label></div>
<div class="row2"><label>{f['phone']}<input name="phone" required type="tel" autocomplete="tel" inputmode="tel"></label><label>{f['email']}<input name="email" type="email" autocomplete="email"></label></div>
<label>{need_lbl}<select name="need">{opts}</select></label><label>{f['msg']}<textarea name="message"></textarea></label>
<input type="hidden" name="type" value="{slug}"><button class="btn pr" type="submit">{f['send']}</button><div class="ok">{f['ok']}</div></form></div></section>
<section style="padding-top:0"><div class="w"><div class="xs"><div><h3>{c['web_h']}</h3><p>{c['web_p']}</p></div><a class="btn dk" href="{web}">{c['web_btn']}</a></div></div></section>
""" + foot(lang) + js(slug, t['wa_text']) + '</body></html>'
    assert '{' not in re.sub(r'<(script|style)[\s\S]*?</\1>', '', html), slug + lang + ': unformatted brace'
    open(f"{OUT}/{slug}{'-ar' if lang == 'ar' else ''}.html", 'w', encoding='utf-8').write(html)

for s in ORDER:
    for l in ('en', 'ar'): page(s, l)
used.discard(None); used.add('logo.png')
for f in sorted(used):
    src_f = f"{D}/img/{f}"
    if f.endswith('.png'): shutil.copy(src_f, f"{OUT}/img/{f}"); continue
    im = Image.open(src_f).convert('RGB'); im.thumbnail((1400, 1400) if im.width > im.height else (600, 1300))
    im.save(f"{OUT}/img/{f}", quality=80, optimize=True, progressive=True)
shutil.copy(D + '/README-UPLOAD.txt', D + '/out/README-UPLOAD.txt')
z = f"{DIST}/global-link-industry-pages-set6-v1.0.zip"
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
    for root, _, files in os.walk(D + '/out'):
        for fn in sorted(files): zf.write(os.path.join(root, fn), os.path.relpath(os.path.join(root, fn), D + '/out'))
print('pages', len(os.listdir(OUT)) - 1, 'images', len(os.listdir(OUT + '/img')), 'zip', round(os.path.getsize(z) / 1e6, 2), 'MB')
