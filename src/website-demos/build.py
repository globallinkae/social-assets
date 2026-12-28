#!/usr/bin/env python3
"""Global Link · Website demo set v2.2 — 12 sample websites (EN + AR) for fictional companies.
python3 build.py --zip      -> out/ (gallery + 14 sites) and dist/global-link-website-demos-v2.5-part1/2.zip
v1.0 (9 Dec): sites 1-6 (sites_a, sites_b). v2.0 (10 Dec, phase 2 item 14): + salon, gym, logistics (sites_c), trading, IT, marine (sites_d).
v2.1 (13 Dec, phase 2 item 20l): hreflang links on the Arabic pages fixed (they pointed to ar/ar/<page>.html and to themselves).
v2.2 (15 Dec, phase 2 item 20y): Arabic review of all 12 sites (about 75 wording fixes, EN unchanged) + qa/qa_ar.py; build otherwise unchanged.
v2.3 (27 Dec, phase 2 item 20cn): + training centre (sites_e: Talewood Training Institute), gallery says thirteen; other 12 sites unchanged.
v2.4 (28 Dec, phase 2 item 20cu): Arabic one voice (singular "you") in the nursery and restaurant sites (7 AR pages); everything else byte-identical.
v2.5 (28 Dec, phase 2 item 20cz): + accounting & tax firm (sites_f: Quillmark Accounting & Tax), new 'calc' icon, gallery says fourteen; other 13 sites unchanged.
Fonts: self-hosted woff2 (SIL OFL, from @fontsource) in fonts/. Photos: AI-generated, Global Link Image Library, in img/.
Nothing here is uploaded anywhere."""
import os, re, json, shutil, zipfile, urllib.parse, html as H
from PIL import Image
from sites_a import NURSERY, CONTRACTING, CLINIC
from sites_b import REALESTATE, RESTAURANT, CLEANING
from sites_c import SALON, GYM, LOGISTICS
from sites_d import TRADING, ITCO, MARINE
from sites_e import TRAINING
from sites_f import ACCOUNTING

D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; DIST = D + '/dist'
SITES = [NURSERY, CONTRACTING, CLINIC, REALESTATE, RESTAURANT, CLEANING, SALON, GYM, LOGISTICS, TRADING, ITCO, MARINE, TRAINING, ACCOUNTING]
WA = '971505242292'          # Global Link sales WhatsApp (same as the landing pages)
VERSION = '2.5'
PAGES = ['index', 'services', 'about', 'contact']

UI = {
 'en': dict(dir='ltr', other='العربية', ribbon='Demo website by <b>Global Link</b> · fictional company · AI-generated photos',
   ribbon_cta='Get a website like this', all_demos='All demos', menu='Menu',
   call='Call us', email='Email', wa='WhatsApp', addr='Address', hours='Opening hours', find='Find us',
   map='Your Google Map appears here', values_h='What we stand for', steps_h='How it works', gallery_h='A look inside',
   f_name='Full name', f_phone='Mobile number', f_email='Email', f_topic='Subject', f_msg='Message', f_send='Send message',
   f_ok='Thank you! This is a demo form — on your real website the message goes straight to your email and WhatsApp.',
   form_h='Send us a message', rights='All rights reserved.', privacy='Privacy policy', terms='Terms',
   built='Demo website designed and built by Global Link · global-link.ae', aed='AED', from_wa='Hello Global Link, I saw the {n} demo website and I would like a website like this.',
   phone='+971 2 000 0000', mail='hello@yourcompany.ae', learn='Learn more', view='View all', quote_ok='Demo only — on a real site this sends the quote request to your team.'),
 'ar': dict(dir='rtl', other='English', ribbon='موقع تجريبي من <b>جلوبال لينك</b> · شركة افتراضية · صور مُولَّدة بالذكاء الاصطناعي',
   ribbon_cta='اطلب موقعاً مثل هذا', all_demos='كل النماذج', menu='القائمة',
   call='اتصل بنا', email='البريد الإلكتروني', wa='واتساب', addr='العنوان', hours='أوقات العمل', find='موقعنا',
   map='تظهر هنا خريطة جوجل لموقعك', values_h='ما نؤمن به', steps_h='كيف نعمل', gallery_h='نظرة من الداخل',
   f_name='الاسم الكامل', f_phone='رقم الهاتف المتحرك', f_email='البريد الإلكتروني', f_topic='الموضوع', f_msg='الرسالة', f_send='أرسل الرسالة',
   f_ok='شكراً لك! هذا نموذج تجريبي، وفي موقعك الحقيقي تصل الرسالة مباشرة إلى بريدك وواتساب.',
   form_h='أرسل لنا رسالة', rights='جميع الحقوق محفوظة.', privacy='سياسة الخصوصية', terms='الشروط',
   built='موقع تجريبي من تصميم وتطوير جلوبال لينك · global-link.ae', aed='درهم', from_wa='مرحباً جلوبال لينك، شاهدت الموقع التجريبي {n} وأرغب في موقع مثله.',
   phone='+971 2 000 0000', mail='hello@yourcompany.ae', learn='اعرف المزيد', view='عرض الكل', quote_ok='للعرض فقط، وفي الموقع الحقيقي يُرسل طلب السعر إلى فريقك.'),
}

ICONS = {  # 24px stroke icons (own drawings)
 'star': '<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/>',
 'block': '<path d="M3 21h18M5 21V10l7-5 7 5v11M9 21v-6h6v6"/>',
 'plus': '<rect x="3" y="3" width="18" height="18" rx="5"/><path d="M12 8v8M8 12h8"/>',
 'key': '<circle cx="8" cy="12" r="4"/><path d="M12 12h9M17 12v3M20 12v2"/>',
 'leaf': '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15"/><path d="M5 19l8-8"/>',
 'spark': '<path d="M12 3v5M12 16v5M3 12h5M16 12h5M6 6l3 3M15 15l3 3M18 6l-3 3M9 15l-3 3"/>',
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'pin': '<path d="M12 21s-7-6.5-7-12a7 7 0 0114 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 'wa': '<path d="M4 20l1.3-4A8 8 0 1112 20a8 8 0 01-3.9-1z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 .8a4 4 0 01-1.8-1.8l.8-1-1-2z"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
 'scissors': '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.2 8.2L20 20M8.2 15.8L20 4"/>',
 'dumbbell': '<path d="M3 10v4M6 7v10M18 7v10M21 10v4M6 12h12"/>',
 'truck': '<path d="M2 6h12v10H2zM14 10h4l3 3v3h-7"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 'box': '<path d="M3 7.5L12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5l9 4.5 9-4.5M12 12v9"/>',
 'chip': '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M10 10h4v4h-4zM9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 'anchor': '<circle cx="12" cy="5" r="2.5"/><path d="M12 7.5V21M8 11h8M4 14a8 8 0 0016 0"/>',
 'cap': '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5M22 9v6"/>',
 'calc': '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8.5 7h7M9 11h.01M12 11h.01M15 11h.01M9 14.5h.01M12 14.5h.01M15 14.5h.01M9 18h.01M12 18h.01M15 18h.01"/>',
}
def ico(n, cls='i'): return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[n]}</svg>'
e = H.escape

# ---------------------------------------------------------------- fonts
FONT_SRC = os.environ.get('FONTSOURCE', D + '/fonts')
def font_css(site, outdir):
    os.makedirs(outdir, exist_ok=True); css = []
    for fam, pkg, weights, subsets in site['fonts']:
        for w in weights:
            for sub in ('latin', 'arabic'):
                fn = f'{pkg}-{sub}-{w}-normal.woff2'
                src = next((p for p in (f'{FONT_SRC}/{fn}', f'{FONT_SRC}/{pkg}/files/{fn}') if os.path.exists(p)), None)
                if not src: continue
                shutil.copy(src, f'{outdir}/{fn}')
                rng = '' if sub == 'latin' and 'arabic' not in subsets else ''
                ur = ('U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212' if sub == 'latin'
                      else 'U+0600-06FF,U+0750-077F,U+0870-08FF,U+200C-200E,U+2010-2011,U+FB50-FDFF,U+FE70-FEFC')
                css.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url(fonts/{fn}) format('woff2');unicode-range:{ur}}}")
    return '\n'.join(css)

# ---------------------------------------------------------------- css
BASE_CSS = r"""
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--body),system-ui,sans-serif;font-size:17px;line-height:1.65}
[lang=ar] body{font-family:var(--body-ar),system-ui,sans-serif;font-size:17.5px;line-height:1.8}
img{max-width:100%;display:block}a{color:inherit}
h1,h2,h3{font-family:var(--head),serif;font-weight:var(--hw);line-height:1.12;margin:0 0 .5em;letter-spacing:-.01em}
[lang=ar] h1,[lang=ar] h2,[lang=ar] h3{font-family:var(--head-ar),sans-serif;letter-spacing:0;line-height:1.35}
.up h1,.up h2,.up h3,.up .kicker,.up .nav a,.up .btn{text-transform:uppercase;letter-spacing:.02em}
[lang=ar].up h1,[lang=ar].up h2{text-transform:none}
h1{font-size:clamp(36px,5.4vw,64px)}h2{font-size:clamp(28px,3.4vw,42px)}h3{font-size:21px}
p{margin:0 0 1em}.w{width:min(1180px,100% - 40px);margin-inline:auto}
section{padding:clamp(56px,8vw,96px) 0}.soft{background:var(--soft)}.soft2{background:var(--soft2)}
.kicker{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin-bottom:14px}
[lang=ar] .kicker{letter-spacing:0;font-size:15px}
.lead{font-size:clamp(18px,1.6vw,21px);color:var(--muted);max-width:640px}
.sec-h{max-width:720px;margin-bottom:38px}.sec-h p{color:var(--muted)}
.btn{display:inline-flex;align-items:center;gap:10px;padding:14px 24px;border-radius:var(--r);font-weight:700;text-decoration:none;border:2px solid transparent;font-size:16px;cursor:pointer;font-family:inherit;transition:transform .15s,box-shadow .15s}
.btn:hover{transform:translateY(-1px)}.btn .i{width:18px;height:18px}[dir=rtl] .btn .i.arr{transform:scaleX(-1)}
.btn.pr{background:var(--pr);color:var(--pr-ink)}.btn.gh{border-color:currentColor;color:inherit;background:transparent}
.cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.i{width:22px;height:22px;flex:none}
/* ribbon + header */
.ribbon{background:#0B1330;color:#E8ECF8;font-family:system-ui,sans-serif;font-size:13px;line-height:1.4}
[lang=ar] .ribbon{font-family:'Tajawal',var(--body-ar),system-ui,sans-serif;font-size:14px}
.ribbon .w{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:8px 0;flex-wrap:wrap}
.ribbon a{color:#fff;text-decoration:none;white-space:nowrap}.ribbon .rb{background:#22C55E;color:#062B14;font-weight:700;padding:5px 12px;border-radius:99px}
.ribbon .rl{display:flex;gap:14px;align-items:center}.ribbon .rl a.ad{opacity:.75;text-decoration:underline}
header.top{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--surface) 92%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
header.top .w{display:flex;align-items:center;gap:24px;height:76px}
.logo{display:flex;align-items:center;gap:12px;text-decoration:none;margin-inline-end:auto}
.logo .mk{width:44px;height:44px;border-radius:calc(var(--r) * .6 + 6px);background:var(--pr);color:var(--pr-ink);display:grid;place-items:center}
.logo .mk .i{width:24px;height:24px}.logo b{display:block;font-family:var(--head);font-weight:var(--hw);font-size:21px;line-height:1.05}
[lang=ar] .logo b{font-family:var(--head-ar);font-size:20px;line-height:1.3}
.logo small{display:block;font-size:12.5px;color:var(--muted);letter-spacing:.02em}
.nav{display:flex;gap:6px;align-items:center}.nav a{text-decoration:none;font-weight:600;font-size:15.5px;padding:8px 12px;border-radius:var(--r);color:var(--ink)}
.nav a.on{color:var(--accent-text)}.nav a:hover{background:var(--soft)}.nav .lang{border:1px solid var(--line)}
.nav .btn{padding:10px 18px;margin-inline-start:6px}
.burger{display:none;background:none;border:0;color:var(--ink);padding:8px;cursor:pointer}
@media (max-width:900px){.nav{display:none;position:absolute;top:76px;inset-inline:0;flex-direction:column;align-items:stretch;background:var(--surface);padding:12px 20px 20px;border-bottom:1px solid var(--line)}
 .nav.open{display:flex}.burger{display:block}.nav .btn{margin:6px 0 0;justify-content:center}}
/* hero */
.hero{position:relative;overflow:hidden}
.hero .grid{display:grid;grid-template-columns:1.05fr 1fr;gap:56px;align-items:center}
.hero .ph{position:relative}.hero .ph img{width:100%;aspect-ratio:4/3.4;object-fit:cover}
.h-split-blob .ph img{border-radius:46% 54% 40% 60% / 55% 45% 55% 45%;box-shadow:0 30px 60px -30px rgba(0,0,0,.35)}
.h-split-blob .ph:before{content:"";position:absolute;inset:auto auto -24px -24px;width:140px;height:140px;border-radius:50%;background:var(--accent);opacity:.25}
.h-split-blob .ph:after{content:"";position:absolute;top:-18px;inset-inline-end:10%;width:70px;height:70px;border-radius:50%;background:var(--pr);opacity:.85}
.h-split-blob h1 span,.h-split-card h1 span{color:var(--pr)}
.h-split-card .ph img{border-radius:calc(var(--r) * 2)}
.floatcard{position:absolute;bottom:22px;inset-inline-start:-28px;background:var(--surface);border-radius:var(--r);padding:16px 18px;box-shadow:0 18px 40px -18px rgba(15,42,58,.35);display:flex;gap:12px;align-items:center;font-size:14.5px;max-width:280px}
.floatcard .i{color:var(--pr);width:30px;height:30px}.floatcard b{display:block;font-size:16px}
.h-full{min-height:min(84vh,760px);display:flex;align-items:center;color:#fff}
.h-full .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.h-full .shade{position:absolute;inset:0}
.h-full-dark .shade{background:linear-gradient(90deg,rgba(10,12,16,.88),rgba(10,12,16,.55) 55%,rgba(10,12,16,.2))}
[dir=rtl] .h-full-dark .shade{background:linear-gradient(270deg,rgba(10,12,16,.88),rgba(10,12,16,.55) 55%,rgba(10,12,16,.2))}
.h-full-left .shade{background:linear-gradient(90deg,rgba(35,20,10,.82),rgba(35,20,10,.35) 60%,rgba(35,20,10,.05))}
[dir=rtl] .h-full-left .shade{background:linear-gradient(270deg,rgba(35,20,10,.82),rgba(35,20,10,.35) 60%,rgba(35,20,10,.05))}
.h-full-center .shade{background:linear-gradient(180deg,rgba(10,10,10,.25),rgba(10,10,10,.55))}
.h-full-navy .shade{background:linear-gradient(90deg,rgba(5,22,38,.9),rgba(5,22,38,.6) 55%,rgba(5,22,38,.15))}
[dir=rtl] .h-full-navy .shade{background:linear-gradient(270deg,rgba(5,22,38,.9),rgba(5,22,38,.6) 55%,rgba(5,22,38,.15))}
.h-full-navy .kicker{color:var(--accent)}.h-full-navy h1{font-size:clamp(40px,5.8vw,74px)}
.h-full .w{position:relative}.h-full-left .kicker,.h-full-center .kicker{color:#F3C77A}.h-full .txt{max-width:700px}.h-full .lead{color:rgba(255,255,255,.88)}
.h-full-center .txt{margin-inline:auto;text-align:center;max-width:860px}.h-full-center .lead{margin-inline:auto}
.h-full-center h1{font-size:clamp(42px,6.4vw,82px);font-weight:500}
.h-full-dark h1{font-size:clamp(44px,6.6vw,86px)}.h-full-dark .kicker{color:var(--accent)}
.h-full .btn.gh{color:#fff}
.search{display:flex;background:#fff;color:var(--ink);margin:34px auto 0;max-width:760px;box-shadow:0 20px 50px -20px rgba(0,0,0,.5)}
.search .tabs{display:flex}.search .tabs span{padding:18px 20px;font-weight:500;border-inline-end:1px solid var(--line);cursor:pointer}.search .tabs span.on{background:var(--soft)}
.search input{flex:1;border:0;padding:18px 20px;font:inherit;min-width:0}.search button{border:0;background:var(--accent);color:#fff;font:inherit;font-weight:500;padding:0 28px;cursor:pointer}
.h-split-quote{background:linear-gradient(135deg,var(--soft) 0%,var(--bg) 60%)}
.h-split-quote .ph{border-radius:calc(var(--r) * 1.4);overflow:hidden;min-height:520px;background-size:cover;background-position:center;display:flex;align-items:flex-end;padding:22px}
.qcard{background:var(--surface);border-radius:var(--r);padding:22px;box-shadow:0 18px 40px -18px rgba(13,33,64,.45);width:100%;max-width:360px}
.qcard h3{font-size:19px;margin-bottom:12px}.qcard select,.qcard input{width:100%;margin-bottom:10px}
.qcard .btn{width:100%;justify-content:center}
.qok{display:none;font-size:13.5px;color:var(--muted);margin-top:8px}
/* facts */
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:0;background:var(--surface);border:1px solid var(--line);border-radius:var(--r)}
.facts div{padding:22px 24px;border-inline-start:1px solid var(--line)}.facts div:first-child{border-inline-start:0}
.facts b{display:block;font-family:var(--head);font-weight:var(--hw);font-size:22px;line-height:1.2;color:var(--accent-text)}
[lang=ar] .facts b{font-family:var(--head-ar)}.facts span{color:var(--muted);font-size:14.5px}
.facts-wrap{margin-top:-48px;position:relative;z-index:2}.nofloat .facts-wrap{margin-top:0;padding-top:40px}
.h-full-dark + .facts-sec .facts{background:var(--dark);color:#fff;border-color:#333}.h-full-dark + .facts-sec .facts div{border-color:#333}
.h-full-dark + .facts-sec .facts span{color:#B9BEC7}
.h-full-dark + .facts-sec .facts b{color:var(--accent)}
/* cards */
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:26px}.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column}
.card img{aspect-ratio:4/3;object-fit:cover;width:100%}.card .b{padding:22px 24px 26px}.card p{color:var(--muted);margin:0}
.h-full-center ~ main .card,.realestate .card{border:0;background:transparent}.realestate .card .b{padding:18px 0 0}
.realestate .card img{aspect-ratio:4/5}
/* split */
.split{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:center}
.split img{width:100%;aspect-ratio:5/4;object-fit:cover;border-radius:var(--r)}
.ticks{list-style:none;padding:0;margin:20px 0 0;display:grid;gap:12px}
.ticks li{display:flex;gap:12px;align-items:flex-start}.ticks .i{color:var(--pr-ink);background:var(--accent);border-radius:50%;padding:4px;width:26px;height:26px;margin-top:1px}
/* gallery */
.gal{display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:240px 240px;gap:14px}
.gal img{width:100%;height:100%;object-fit:cover;border-radius:var(--r)}.gal img:first-child{grid-row:span 2}.gal img:nth-child(4){grid-column:span 2}
/* band */
.band{background:var(--dark);color:#fff;border-radius:calc(var(--r) * 1.2);padding:clamp(34px,5vw,60px);display:flex;justify-content:space-between;align-items:center;gap:30px;flex-wrap:wrap}
.band p{color:rgba(255,255,255,.8);margin:0;max-width:620px}.band h2{margin-bottom:.3em}
/* page head */
.phead{padding:clamp(56px,7vw,90px) 0 clamp(40px,5vw,60px);background:var(--soft);position:relative;overflow:hidden}
.phead .lead{margin:0}.up .phead,.dk-head .phead{background:var(--dark);color:#fff}.up .phead .lead,.dk-head .phead .lead{color:#C8CCD3}
.crumb{font-size:14px;color:var(--muted);margin-bottom:10px}.crumb a{text-decoration:none}
/* items */
.items{display:grid;gap:34px}
.item{display:grid;grid-template-columns:1fr 1.15fr;gap:44px;align-items:center;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);overflow:hidden}
.item img{width:100%;height:100%;min-height:300px;object-fit:cover}.item .b{padding:34px 34px 34px 0}[dir=rtl] .item .b{padding:34px 0 34px 34px}
.item:nth-child(even) img{order:2}.item:nth-child(even) .b{padding:34px 0 34px 34px}[dir=rtl] .item:nth-child(even) .b{padding:34px 34px 34px 0}
.item .meta{color:var(--accent-text);font-weight:700;font-size:14.5px;margin-bottom:6px}
.tags{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.tags span{background:var(--soft);border-radius:99px;padding:5px 12px;font-size:13.5px}
.lst{display:grid;grid-template-columns:repeat(3,1fr);gap:30px}
.lst .card .price{font-family:var(--head);font-size:24px;font-weight:600;margin:4px 0 6px}[lang=ar] .lst .card .price{font-family:var(--head-ar)}
.lst .card .meta{font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent)}[lang=ar] .lst .card .meta{letter-spacing:0;text-transform:none;font-size:14px}
.menu{display:grid;grid-template-columns:1fr 1fr;gap:28px 60px}
.menu h3{border-bottom:2px solid var(--pr);padding-bottom:8px;margin-bottom:12px;color:var(--pr)}
.dish{display:flex;gap:14px;align-items:baseline;padding:10px 0;border-bottom:1px dashed var(--line)}
.dish b{font-weight:700}.dish small{display:block;color:var(--muted);font-size:14.5px}.dish .pr{margin-inline-start:auto;font-weight:700;white-space:nowrap}
.extra{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.extra div{display:flex;gap:10px;align-items:flex-start;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:18px}
.extra .i{color:var(--accent-text)}
/* about */
.vals .card{padding:28px}.vals .num{width:44px;height:44px;border-radius:50%;background:var(--soft2);display:grid;place-items:center;font-weight:800;color:var(--accent-text);margin-bottom:14px}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;counter-reset:s}
.steps div{position:relative;padding-top:56px}.steps div:before{counter-increment:s;content:counter(s);position:absolute;top:0;inset-inline-start:0;width:42px;height:42px;border-radius:50%;background:var(--pr);color:var(--pr-ink);display:grid;place-items:center;font-weight:800}
.steps p{color:var(--muted);margin:0}
/* contact */
.cgrid{display:grid;grid-template-columns:.9fr 1.1fr;gap:44px;align-items:start}
.cinfo{display:grid;gap:14px}.cinfo .row{display:flex;gap:14px;align-items:flex-start;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:18px}
.cinfo .row .i{color:var(--accent-text);margin-top:3px}.cinfo small{display:block;color:var(--muted);font-size:13.5px}.cinfo a{text-decoration:none;font-weight:600}
.cinfo bdi,.ltr{direction:ltr;unicode-bidi:isolate}
.hrs{width:100%;border-collapse:collapse;font-size:15.5px}.hrs td{padding:3px 0}.hrs td:last-child{text-align:end;font-weight:600}
form.f{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:clamp(22px,3vw,34px)}
.f .r2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
label{display:block;font-size:14px;font-weight:600;margin-bottom:12px}
input,select,textarea{display:block;width:100%;margin-top:6px;padding:12px 14px;border:1px solid var(--line);border-radius:calc(var(--r) * .5 + 4px);font:inherit;font-size:16px;background:var(--bg);color:var(--ink)}
textarea{min-height:120px;resize:vertical}.f .btn{width:100%;justify-content:center}
.fok{display:none;margin-top:14px;padding:14px;border-radius:var(--r);background:var(--soft2);font-size:15px}
.map{margin-top:40px;height:300px;border-radius:var(--r);border:1px solid var(--line);position:relative;overflow:hidden;
 background:repeating-linear-gradient(0deg,transparent 0 38px,var(--line) 38px 40px),repeating-linear-gradient(90deg,transparent 0 38px,var(--line) 38px 40px),var(--soft);display:grid;place-items:center;text-align:center;color:var(--muted)}
.map .pinb{display:grid;place-items:center;gap:8px}.map .pinb .i{width:44px;height:44px;color:var(--pr)}
/* footer */
footer{background:var(--dark);color:#C9CDD6;padding:54px 0 26px;font-size:15px}
footer .fg{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:34px}footer b{color:#fff}footer a{text-decoration:none;color:#C9CDD6}
footer ul{list-style:none;padding:0;margin:10px 0 0;display:grid;gap:6px}
footer .bot{border-top:1px solid rgba(255,255,255,.12);margin-top:34px;padding-top:18px;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:13.5px}
footer .bot a{color:#8FE3B5}
.wa-float{position:fixed;bottom:20px;inset-inline-end:20px;width:56px;height:56px;border-radius:50%;background:#22C55E;color:#fff;display:grid;place-items:center;box-shadow:0 10px 24px -8px rgba(0,0,0,.45);z-index:30}
.wa-float .i{width:30px;height:30px}
.reveal{opacity:0;transform:translateY(18px);transition:opacity .6s,transform .6s}.reveal.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.reveal{opacity:1;transform:none;transition:none}}
@media (max-width:980px){.hero .grid,.split,.cgrid,.item{grid-template-columns:1fr}.g3,.lst{grid-template-columns:1fr 1fr}.facts,.extra,.steps,.g4{grid-template-columns:1fr 1fr}
 .facts div:nth-child(3){border-inline-start:0}.facts div:nth-child(n+3){border-top:1px solid var(--line)}
 .item .b,[dir=rtl] .item .b,.item:nth-child(even) .b,[dir=rtl] .item:nth-child(even) .b{padding:0 26px 28px}.item:nth-child(even) img{order:0}.item img{min-height:0;aspect-ratio:16/10}
 .menu{grid-template-columns:1fr}.floatcard{inset-inline-start:12px}footer .fg{grid-template-columns:1fr 1fr}}
@media (max-width:620px){body{font-size:16px}.g3,.lst,.facts,.extra,.g4,.f .r2{grid-template-columns:1fr}.steps{grid-template-columns:1fr 1fr}
 .facts div{border-inline-start:0!important;border-top:1px solid var(--line)}.facts div:first-child{border-top:0}
 .gal{grid-template-columns:1fr 1fr;grid-template-rows:180px 140px 140px}.gal img:first-child{grid-column:span 2;grid-row:auto}.gal img:nth-child(4){grid-column:auto}
 .search{flex-wrap:wrap}.search .tabs{width:100%}.search .tabs span{flex:1;text-align:center}.search input{padding:16px}.search button{padding:14px 20px}
 footer .fg{grid-template-columns:1fr}.h-split-quote .ph{min-height:420px;padding:14px}.ribbon .w{justify-content:center;text-align:center}
 header.top .w{height:68px}.nav{top:68px}.logo small{display:none}.logo b{font-size:18px}.logo .mk{width:38px;height:38px}}
"""

JS = r"""
(function(){var b=document.querySelector('.burger'),n=document.querySelector('.nav');if(b)b.addEventListener('click',function(){n.classList.toggle('open');b.setAttribute('aria-expanded',n.classList.contains('open'))});
document.querySelectorAll('form.f').forEach(function(f){f.addEventListener('submit',function(ev){ev.preventDefault();if(!f.reportValidity())return;f.querySelector('.fok').style.display='block';f.querySelector('button').disabled=true})});
document.querySelectorAll('.qcard,.search').forEach(function(q){q.addEventListener('submit',function(ev){ev.preventDefault();var o=q.querySelector('.qok');if(o)o.style.display='block';else location.href=q.getAttribute('data-go')})});
document.querySelectorAll('.search .tabs span').forEach(function(s){s.addEventListener('click',function(){s.parentNode.querySelectorAll('span').forEach(function(x){x.classList.remove('on')});s.classList.add('on')})});
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{threshold:.12});document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)})}
else document.querySelectorAll('.reveal').forEach(function(el){el.classList.add('in')});
var y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear();})();
"""

def theme_css(t):
    acc_text = t.get('accent_text', t['accent'] if t['hero'] not in ('full-dark',) else '#B37C00')
    return (f":root{{--bg:{t['bg']};--surface:{t['surface']};--ink:{t['ink']};--muted:{t['muted']};--pr:{t['primary']};--pr-ink:{t['primary_ink']};"
            f"--accent:{t['accent']};--accent-text:{acc_text};--soft:{t['soft']};--soft2:{t['soft2']};--line:{t['line']};--dark:{t['dark']};--r:{t['radius']};"
            f"--head:{t['head_en']};--body:{t['body_en']};--head-ar:{t['head_ar']};--body-ar:{t['body_ar']};--hw:{t['head_weight']}}}")

# ---------------------------------------------------------------- page parts
def wa_link(text): return f"https://wa.me/{WA}?text=" + urllib.parse.quote(text)

def header(s, lang, page):
    c = s[lang]; u = UI[lang]; t = s['theme']
    pre = '' if lang == 'en' else ''
    other = (f'ar/{page}.html' if lang == 'en' else f'../{page}.html')
    links = ''.join(f'<a href="{p}.html"{" class=on" if p == page else ""}>{e(lbl)}</a>' for p, lbl in zip(PAGES[:3], c['nav'][:3]))
    gal = '../index.html' if lang == 'en' else '../../index-ar.html'
    return f"""<div class="ribbon"><div class="w"><span>{u['ribbon']}</span><span class="rl"><a class="ad" href="{gal}">{u['all_demos']}</a><a class="rb" href="{wa_link(u['from_wa'].format(n=c['name']))}" target="_blank" rel="noopener">{u['ribbon_cta']}</a></span></div></div>
<header class="top"><div class="w"><a class="logo" href="index.html"><span class="mk">{ico(s['icon'])}</span><span><b>{e(c['name'])}</b><small>{e(c['logo_sub'])}</small></span></a>
<button class="burger" aria-label="{u['menu']}" aria-expanded="false">{ico('menu')}</button>
<nav class="nav">{links}<a class="lang" href="{other}" hreflang="{'ar' if lang == 'en' else 'en'}">{u['other']}</a><a class="btn pr" href="contact.html">{e(c['nav'][3])}</a></nav></div></header>"""

def footer(s, lang):
    c = s[lang]; u = UI[lang]
    links = ''.join(f'<li><a href="{p}.html">{e(l)}</a></li>' for p, l in zip(PAGES, c['nav']))
    hrs = ''.join(f'<li>{e(a)}: <span class="ltr">{e(b)}</span></li>' for a, b in c['contact']['hours'])
    return f"""<footer><div class="w"><div class="fg"><div><b style="font-size:19px">{e(c['name'])}</b><p style="margin-top:10px;max-width:360px">{e(c['desc'])}</p></div>
<div><b>{u['menu']}</b><ul>{links}</ul></div><div><b>{u['find']}</b><ul><li>{e(c['contact']['address'])}</li><li><a href="tel:+97120000000" class="ltr">{u['phone']}</a></li><li><a href="mailto:{u['mail']}">{u['mail']}</a></li>{hrs}</ul></div></div>
<div class="bot"><span>© <span id="yr">2026</span> {e(c['name'])}. {u['rights']} · <a href="#" style="color:inherit">{u['privacy']}</a> · <a href="#" style="color:inherit">{u['terms']}</a></span><a href="https://global-link.ae" target="_blank" rel="noopener">{u['built']}</a></div></div></footer>
<a class="wa-float" href="{wa_link(u['from_wa'].format(n=c['name']))}" target="_blank" rel="noopener" aria-label="WhatsApp">{ico('wa')}</a>"""

def doc(s, lang, page, title, desc, body):
    t = s['theme']; u = UI[lang]; a = '' if lang == 'en' else '../'
    cls = (' up' if t['upper'] else '') + (' ' + s['slug'].split('-')[0]) + (' realestate' if s is REALESTATE else '')
    me = f'{page}.html'; oth = (f'ar/{page}.html' if lang == 'en' else f'../{page}.html')  # v2.1: AR pages sit in ar/, so their links are relative to it
    return f"""<!doctype html><html lang="{lang}" dir="{u['dir']}" class="{cls.strip()}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="noindex,nofollow">
<link rel="alternate" hreflang="{lang}" href="{me}"><link rel="alternate" hreflang="{'ar' if lang == 'en' else 'en'}" href="{oth}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta name="theme-color" content="{t['dark']}">
<link rel="icon" href="{a}assets/img/favicon.svg"><link rel="stylesheet" href="{a}assets/style.css"></head><body>
{header(s, lang, page)}<main>{body}</main>{footer(s, lang)}<script src="{a}assets/site.js" defer></script></body></html>"""

def im(s, key, lang, alt='', cls='', lazy=True):
    a = '' if lang == 'en' else '../'
    return f'<img src="{a}assets/img/{s["img"][key].replace(".jpg", "")}.jpg" alt="{e(alt)}"{" class=" + cls if cls else ""}{" loading=lazy" if lazy else ""}>'

def band(c, cta_href='contact.html'):
    h = c['home']
    return f'<section><div class="w"><div class="band reveal"><div><h2>{e(h["band_h"])}</h2><p>{e(h["band_p"])}</p></div><a class="btn pr" href="{cta_href}">{e(h["band_cta"])} {ico("arrow", "i arr")}</a></div></div></section>'

def hero(s, lang):
    c = s[lang]; h = c['home']; u = UI[lang]; t = s['theme']; kind = t['hero']
    k = f'<span class="kicker">{e(h["kicker"])}</span>'
    ctas = f'<div class="cta"><a class="btn pr" href="contact.html">{e(h["cta1"])} {ico("arrow", "i arr")}</a><a class="btn gh" href="services.html">{e(h["cta2"])}</a></div>'
    if kind.startswith('full'):
        extra = ''
        if kind == 'full-center':
            sb = h['search']
            extra = f'<form class="search" data-go="services.html"><div class="tabs"><span class="on">{e(sb[0])}</span><span>{e(sb[1])}</span></div><input aria-label="{e(sb[2])}" placeholder="{e(sb[2])}"><button>{e(sb[3])}</button></form>'
            ctas = ''
        return f'<section class="hero h-full h-{kind}">{im(s, "hero", lang, cls="bg", lazy=False)}<div class="shade"></div><div class="w"><div class="txt">{k}<h1>{e(h["h1"])}</h1><p class="lead">{e(h["lead"])}</p>{ctas}{extra}</div></div></section>'
    if kind == 'split-quote':
        q = h['quote']; opts = ''.join(f'<option>{e(x)}</option>' for x in c['contact']['topics'])
        a = '' if lang == 'en' else '../'
        card = (f'<form class="qcard"><h3>{e(q[0])}</h3><label>{e(q[1])}<select>{opts}</select></label><label>{e(q[2])}<input placeholder="{"e.g. 2-bedroom apartment" if lang == "en" else "مثال: شقة بغرفتي نوم"}"></label>'
                f'<label>{e(q[3])}<input type="tel" placeholder="05X XXX XXXX" dir="ltr"></label><button class="btn pr">{e(q[4])}</button><div class="qok">{u["quote_ok"]}</div></form>')
        return f'<section class="hero h-split-quote"><div class="w grid"><div>{k}<h1>{e(h["h1"])}</h1><p class="lead">{e(h["lead"])}</p>{ctas}</div><div class="ph" style="background-image:url({a}assets/img/{s["img"]["hero"]})">{card}</div></div></section>'
    if kind == 'split-track':
        q = h['track']; a = '' if lang == 'en' else '../'
        card = (f'<form class="qcard"><h3>{e(q[0])}</h3><label>{e(q[1])}<input placeholder="{e(q[2])}" dir="ltr"></label>'
                f'<button class="btn pr">{e(q[3])}</button><div class="qok">{e(q[4])}</div></form>')
        return f'<section class="hero h-split-quote h-split-track"><div class="w grid"><div>{k}<h1>{e(h["h1"])}</h1><p class="lead">{e(h["lead"])}</p>{ctas}</div><div class="ph" style="background-image:url({a}assets/img/{s["img"]["hero"]})">{card}</div></div></section>'
    fc = ''
    if kind == 'split-card':
        fc = f'<div class="floatcard">{ico("clock")}<div><b>{e(h["facts"][0][0])}</b>{e(h["facts"][0][1])}</div></div>'
    return f'<section class="hero h-{kind}"><div class="w grid"><div>{k}<h1>{e(h["h1"])}</h1><p class="lead">{e(h["lead"])}</p>{ctas}</div><div class="ph">{im(s, "hero", lang, lazy=False)}{fc}</div></div></section>'

def home(s, lang):
    c = s[lang]; h = c['home']; u = UI[lang]; t = s['theme']
    facts = ''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in h['facts'])
    float_ = t['hero'].startswith('full')
    cards = ''.join(f'<a class="card reveal" href="services.html" style="text-decoration:none">{im(s, k, lang, a)}<div class="b"><h3>{e(a)}</h3><p>{e(b)}</p></div></a>' for a, b, k in h['cards'])
    ticks = ''.join(f'<li>{ico("check")}<span>{e(x)}</span></li>' for x in h['split_list'])
    gal = ''.join(im(s, k, lang) for k in h['gallery'])
    body = (hero(s, lang)
      + f'<div class="facts-sec{"" if float_ else " nofloat"}"><div class="w facts-wrap"><div class="facts">{facts}</div></div></div>'
      + f'<section><div class="w"><div class="sec-h reveal"><h2>{e(h["intro_h"])}</h2><p class="lead">{e(h["intro_p"])}</p></div><div class="g3">{cards}</div></div></section>'
      + f'<section class="soft"><div class="w split"><div class="reveal">{im(s, h["split_img"], lang)}</div><div class="reveal"><h2>{e(h["split_h"])}</h2><p class="lead">{e(h["split_p"])}</p><ul class="ticks">{ticks}</ul></div></div></section>'
      + f'<section><div class="w"><div class="sec-h reveal"><h2>{u["gallery_h"]}</h2></div><div class="gal reveal">{gal}</div></div></section>'
      + band(c))
    return doc(s, lang, 'index', c['title'], c['desc'], body)

def phead(c, lang, h1, lead):
    return f'<section class="phead"><div class="w"><div class="crumb"><a href="index.html">{e(c["nav"][0])}</a> / {e(h1)}</div><h1>{e(h1)}</h1><p class="lead">{e(lead)}</p></div></section>'

def services(s, lang):
    c = s[lang]; sp = c['special']; u = UI[lang]
    if sp.get('kind') == 'menu':
        secs = ''.join(f'<div class="reveal"><h3>{e(n)}</h3>' + ''.join(f'<div class="dish"><div><b>{e(d)}</b><small>{e(x)}</small></div><span class="pr">{e(p)}</span></div>' for d, x, p in items) + '</div>' for n, items in sp['sections'])
        main = f'<div class="menu">{secs}</div><div class="g3" style="margin-top:56px">' + ''.join(im(s, k, lang) .replace('<img', '<img style="border-radius:var(--r);aspect-ratio:4/3;object-fit:cover;width:100%"') for k in sp.get('menu_imgs', ('fish', 'plate', 'coffee'))) + '</div>'
    elif sp.get('priced'):
        main = '<div class="lst">' + ''.join(f'<div class="card reveal">{im(s, it["img"], lang, it["t"])}<div class="b"><div class="meta">{e(it["meta"])}</div><h3>{e(it["t"])}</h3><div class="price">{e(it["price"])}</div><p>{e(it["d"])}</p><div class="tags">' + ''.join(f'<span>{e(g)}</span>' for g in it['tags']) + '</div></div></div>' for it in sp['items']) + '</div>'
    else:
        main = '<div class="items">' + ''.join(f'<div class="item reveal">{im(s, it["img"], lang, it["t"])}<div class="b"><div class="meta">{e(it["meta"])}</div><h2 style="font-size:clamp(24px,2.6vw,32px)">{e(it["t"])}</h2><p>{e(it["d"])}</p><div class="tags">' + ''.join(f'<span>{e(g)}</span>' for g in it['tags']) + '</div></div></div>' for it in sp['items']) + '</div>'
    extra = ''.join(f'<div>{ico("check")}<span>{e(x)}</span></div>' for x in sp['extra'])
    body = (phead(c, lang, sp['h1'], sp['lead']) + f'<section><div class="w">{main}</div></section>'
            + f'<section class="soft" style="padding-top:60px;padding-bottom:60px"><div class="w"><h2 class="reveal">{e(sp["extra_h"])}</h2><div class="extra reveal" style="margin-top:22px">{extra}</div></div></section>' + band(c))
    return doc(s, lang, 'services', f"{sp['h1']} · {c['name']}", c['desc'], body)

def about(s, lang):
    c = s[lang]; a = c['about']; u = UI[lang]
    story = ''.join(f'<p>{e(p)}</p>' for p in a['story'])
    vals = ''.join(f'<div class="card reveal"><div class="num">{i + 1}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(a['values']))
    steps = ''.join(f'<div class="reveal"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in a['steps'])
    body = (phead(c, lang, a['h1'], a['lead'])
      + f'<section><div class="w split"><div class="reveal">{story}</div><div class="reveal">{im(s, a["img"], lang)}</div></div></section>'
      + f'<section class="soft"><div class="w"><h2 class="reveal">{u["values_h"]}</h2><div class="g3 vals" style="margin-top:28px">{vals}</div></div></section>'
      + f'<section><div class="w"><h2 class="reveal">{u["steps_h"]}</h2><div class="steps" style="margin-top:30px">{steps}</div></div></section>' + band(c))
    return doc(s, lang, 'about', f"{a['h1']} · {c['name']}", c['desc'], body)

def contact(s, lang):
    c = s[lang]; k = c['contact']; u = UI[lang]
    hrs = ''.join(f'<tr><td>{e(a)}</td><td class="ltr">{e(b)}</td></tr>' for a, b in k['hours'])
    opts = ''.join(f'<option>{e(x)}</option>' for x in k['topics'])
    info = (f'<div class="cinfo"><div class="row">{ico("pin")}<div><small>{u["addr"]}</small>{e(k["address"])}</div></div>'
            f'<div class="row">{ico("phone")}<div><small>{u["call"]}</small><a href="tel:+97120000000" class="ltr">{u["phone"]}</a></div></div>'
            f'<div class="row">{ico("mail")}<div><small>{u["email"]}</small><a href="mailto:{u["mail"]}">{u["mail"]}</a></div></div>'
            f'<div class="row">{ico("wa")}<div><small>{u["wa"]}</small><a href="#" class="ltr">+971 50 000 0000</a></div></div>'
            f'<div class="row">{ico("clock")}<div style="flex:1"><small>{u["hours"]}</small><table class="hrs">{hrs}</table></div></div></div>')
    form = (f'<form class="f" novalidate><h3>{u["form_h"]}</h3><div class="r2"><label>{u["f_name"]}<input required autocomplete="name"></label><label>{u["f_phone"]}<input required type="tel" dir="ltr" autocomplete="tel" inputmode="tel"></label></div>'
            f'<div class="r2"><label>{u["f_email"]}<input type="email" dir="ltr" autocomplete="email"></label><label>{u["f_topic"]}<select>{opts}</select></label></div>'
            f'<label>{u["f_msg"]}<textarea></textarea></label><button class="btn pr" type="submit">{u["f_send"]}</button><div class="fok">{u["f_ok"]}</div></form>')
    body = (phead(c, lang, k['h1'], k['lead']) + f'<section><div class="w"><div class="cgrid">{info}{form}</div>'
            f'<div class="map"><div class="pinb">{ico("pin")}<span>{u["map"]}<br>{e(k["address"])}</span></div></div></div></section>')
    return doc(s, lang, 'contact', f"{c['nav'][3]} · {c['name']}", c['desc'], body)

# ---------------------------------------------------------------- gallery (index of all demos)
def gallery(lang):
    ar = lang == 'ar'
    T = {'title': 'نماذج مواقع من جلوبال لينك' if ar else 'Sample websites by Global Link',
         'lead': 'أربعة عشر موقعاً تجريبياً كاملاً لشركات افتراضية، كل موقع بالعربية والإنجليزية، ويعمل على الهاتف والكمبيوتر. اختر النموذج الأقرب لنشاطك وسنصمم موقعك بأسلوبك وألوانك ومحتواك.' if ar else
                 'Fourteen complete demo websites for fictional companies, each in English and Arabic. Pick the style closest to your business and we will build yours with your own brand, photos and content.',
         'note': 'الشركات والعناوين والأسعار في هذه النماذج افتراضية، والصور مُولَّدة بالذكاء الاصطناعي.' if ar else 'Companies, addresses and prices in these demos are fictional; photos are AI-generated.',
         'open': 'افتح النموذج' if ar else 'Open demo', 'other': 'English' if ar else 'العربية', 'otherlink': 'index.html' if ar else 'index-ar.html',
         'cta': 'اطلب موقعاً لشركتك' if ar else 'Get a website for your business',
         'wa': 'مرحباً جلوبال لينك، شاهدت نماذج المواقع وأرغب في موقع لشركتي.' if ar else 'Hello Global Link, I saw your sample websites and I would like a website for my company.',
         'inc': 'كل موقع يشمل' if ar else 'Every website includes',
         'incl': (['العربية والإنجليزية مع اتجاه صحيح من اليمين إلى اليسار', 'تصميم متجاوب للهاتف والتابلت', 'نموذج تواصل وزر واتساب', 'أساسيات تحسين محركات البحث وسرعة التحميل', 'شهادة SSL ونسخ احتياطي', 'تعديلات مجانية في السنة الأولى'] if ar else
                  ['English + proper right-to-left Arabic', 'Mobile-first, works on every screen', 'Contact form and WhatsApp button', 'SEO basics and fast loading', 'SSL certificate and backups', 'Free updates in the first year'])}
    cards = ''
    for s in SITES:
        c = s[lang]; ind = s['industry'][1 if ar else 0]
        href = f"{s['slug']}/{'ar/' if ar else ''}index.html"
        cards += (f'<a class="gc" href="{href}" style="--c:{s["theme"].get("gallery", s["theme"]["primary"])}"><img src="shots/{s["slug"]}{"-ar" if ar else ""}.jpg" alt="{e(c["name"])}" loading="lazy">'
                  f'<div class="gb"><small>{e(ind)}</small><b>{e(c["name"])}</b><span>{e(c["home"]["h1"])}</span><em>{T["open"]} {"←" if ar else "→"}</em></div></a>')
    inc = ''.join(f'<li>{x}</li>' for x in T['incl'])
    font = "'Tajawal',system-ui,sans-serif" if ar else "'Poppins',system-ui,sans-serif"
    return f"""<!doctype html><html lang="{lang}" dir="{'rtl' if ar else 'ltr'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{T['title']}</title><meta name="description" content="{T['lead']}"><meta name="robots" content="noindex,nofollow"><link rel="icon" href="shots/gl-logo.png">
<style>@font-face{{font-family:'Poppins';font-weight:400;src:url(shots/poppins-latin-400-normal.woff2) format('woff2')}}@font-face{{font-family:'Poppins';font-weight:700;src:url(shots/poppins-latin-700-normal.woff2) format('woff2')}}
@font-face{{font-family:'Tajawal';font-weight:400;src:url(shots/tajawal-arabic-400-normal.woff2) format('woff2')}}@font-face{{font-family:'Tajawal';font-weight:700;src:url(shots/tajawal-arabic-700-normal.woff2) format('woff2')}}
*{{box-sizing:border-box}}body{{margin:0;font-family:{font};background:#F4F6FB;color:#0B1330;line-height:1.6}}a{{color:inherit}}
.w{{width:min(1200px,100% - 32px);margin-inline:auto}}header{{background:#0B1330;color:#fff;padding:18px 0}}header .w{{display:flex;justify-content:space-between;align-items:center;gap:12px}}
header img{{width:40px;height:40px;border-radius:10px}}header .l{{display:flex;gap:12px;align-items:center;font-weight:700;font-size:19px;text-decoration:none}}header nav a{{color:#C9D1EA;text-decoration:none;margin-inline-start:16px}}
.top{{background:linear-gradient(135deg,#0B1330,#3B2A8C);color:#fff;padding:64px 0 120px}}h1{{font-size:clamp(32px,5vw,54px);line-height:1.15;margin:0 0 14px}}.top p{{max-width:760px;color:#D6DCF0;font-size:18px;margin:0}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin-top:-80px}}.gc{{background:#fff;border-radius:18px;overflow:hidden;text-decoration:none;box-shadow:0 16px 40px -24px rgba(11,19,48,.45);display:flex;flex-direction:column;transition:transform .2s}}
.gc:hover{{transform:translateY(-4px)}}.gc img{{width:100%;aspect-ratio:16/11;object-fit:cover;object-position:top;border-bottom:4px solid var(--c)}}.gb{{padding:18px 20px 22px;display:flex;flex-direction:column;gap:4px;flex:1}}
.gb small{{color:var(--c);font-weight:700;text-transform:uppercase;letter-spacing:.08em;font-size:12px}}[dir=rtl] .gb small{{letter-spacing:0;font-size:14px}}.gb b{{font-size:20px}}.gb span{{color:#55607A;font-size:15px}}.gb em{{font-style:normal;font-weight:700;color:var(--c);margin-top:auto;padding-top:10px}}
.inc{{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center;background:#fff;border-radius:18px;padding:34px;margin:44px 0}}.inc ul{{margin:0;padding-inline-start:20px;columns:2;gap:24px}}.inc li{{margin-bottom:8px}}
.btn{{display:inline-block;background:#22C55E;color:#062B14;font-weight:700;padding:14px 24px;border-radius:12px;text-decoration:none}}.note{{color:#6A7390;font-size:14px;padding-bottom:40px}}
@media (max-width:900px){{.grid{{grid-template-columns:1fr 1fr}}.inc{{grid-template-columns:1fr}}}}@media (max-width:600px){{.grid{{grid-template-columns:1fr}}.inc ul{{columns:1}}}}
</style></head><body><header><div class="w"><a class="l" href="https://global-link.ae"><img src="shots/gl-logo.png" alt="">Global Link</a><nav><a href="{T['otherlink']}">{T['other']}</a></nav></div></header>
<section class="top"><div class="w"><h1>{T['title']}</h1><p>{T['lead']}</p></div></section>
<main class="w"><div class="grid">{cards}</div>
<div class="inc"><div><h2 style="margin:0 0 12px">{T['inc']}</h2><ul>{inc}</ul></div><div style="text-align:center"><a class="btn" href="{wa_link(T['wa'])}" target="_blank" rel="noopener">{T['cta']}</a></div></div>
<p class="note">{T['note']}</p></main></body></html>"""

# ---------------------------------------------------------------- build
def favicon(s):
    t = s['theme']
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="24" height="24" rx="6" fill="{t["primary"]}"/><g transform="translate(4 4) scale(.667)" fill="none" stroke="{t["primary_ink"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{ICONS[s["icon"]]}</g></svg>'

def build(shots_only=False):
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT + '/shots', exist_ok=True)
    for s in SITES:
        root = f"{OUT}/{s['slug']}"; os.makedirs(root + '/ar', exist_ok=True); os.makedirs(root + '/assets/img', exist_ok=True)
        css = font_css(s, root + '/assets/fonts') + '\n' + theme_css(s['theme']) + BASE_CSS
        open(root + '/assets/style.css', 'w', encoding='utf-8').write(css)
        open(root + '/assets/site.js', 'w', encoding='utf-8').write(JS)
        open(root + '/assets/img/favicon.svg', 'w', encoding='utf-8').write(favicon(s))
        for f in sorted(set(s['img'].values())):
            img = Image.open(f'{D}/img/{f}').convert('RGB'); img.thumbnail((1600, 1600) if f == s['img']['hero'] else (1200, 1200))
            img.save(f'{root}/assets/img/{f}', quality=78, optimize=True, progressive=True)
        for lang in ('en', 'ar'):
            pre = root + ('' if lang == 'en' else '/ar')
            for name, fn in (('index', home), ('services', services), ('about', about), ('contact', contact)):
                html = fn(s, lang)
                bad = re.sub(r'<(script|style)[\s\S]*?</\1>', '', html)
                assert '{' not in bad.replace('{"', ''), f"{s['slug']} {lang} {name}: brace"
                open(f'{pre}/{name}.html', 'w', encoding='utf-8').write(html)
    for f in ('poppins-latin-400-normal.woff2', 'poppins-latin-700-normal.woff2', 'tajawal-arabic-400-normal.woff2', 'tajawal-arabic-700-normal.woff2'):
        shutil.copy(f'{D}/fonts/{f}', f'{OUT}/shots/{f}')
    shutil.copy(D + '/gl-logo.png', OUT + '/shots/gl-logo.png')
    open(OUT + '/index.html', 'w', encoding='utf-8').write(gallery('en'))
    open(OUT + '/index-ar.html', 'w', encoding='utf-8').write(gallery('ar'))
    if os.path.isdir(D + '/shots'):
        for f in os.listdir(D + '/shots'):
            if f.endswith('.jpg'):   # gallery thumbnails: shown ~380 px wide, so 800 px is plenty
                im = Image.open(f'{D}/shots/{f}').convert('RGB'); im.thumbnail((800, 800)); im.save(f'{OUT}/shots/{f}', quality=80, optimize=True, progressive=True)
            else: shutil.copy(f'{D}/shots/{f}', f'{OUT}/shots/{f}')
    # 20cx: Arabic voice guard over the built sample sites (singular "you"; src/ar-voice/check_sites.py)
    import sys; sys.path.insert(0, os.path.join(D, '..', 'ar-voice')); from check_sites import guard as _ar_guard; _ar_guard(OUT, 'website-demos')

def pack():
    """v2.3: the full set is just over 20 MB, so it ships as two zips (< 20 MB each) that unpack into the same
    website-demos/ folder: part 1 = README-UPLOAD + gallery + sites 1-7, part 2 = sites 8-14 (v2.5)."""
    os.makedirs(DIST, exist_ok=True)
    slugs = [s['slug'] for s in SITES]; half = (len(slugs) + 1) // 2
    parts = {1: set(slugs[:half]) | {''}, 2: set(slugs[half:])}
    for n, keep in parts.items():
        z = f'{DIST}/global-link-website-demos-v{VERSION}-part{n}.zip'
        if os.path.exists(z): os.remove(z)
        with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
            if n == 1: zf.write(D + '/README-UPLOAD.txt', 'README-UPLOAD.txt')
            for r, _, fs in os.walk(OUT):
                rel = os.path.relpath(r, OUT); top = '' if rel in ('.', 'shots') else rel.split(os.sep)[0]
                if top not in keep: continue
                for f in sorted(fs):
                    p = os.path.join(r, f); zf.write(p, 'website-demos/' + os.path.relpath(p, OUT))
        sz = os.path.getsize(z); print('zip', z, sz); assert sz < 20_000_000, 'part over 20 MB'

if __name__ == '__main__':
    import sys
    build()
    if '--zip' in sys.argv: pack()
    print('built', OUT)
