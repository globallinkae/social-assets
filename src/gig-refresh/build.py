#!/usr/bin/env python3
"""Build Fiverr / Upwork gig images (phase 2 item 17).
out/<code>-<n>-<w>x<h>.html  ->  node render.js out dist/images  (PNG->JPG via Pillow below).
Sizes: Fiverr 1280x769 (all 3 images per gig); Upwork catalog thumbnail 1280x960 (image 1 only); portfolio covers 1280x960.
Fonts: ../website-demos/fonts (OFL, self-hosted)."""
import os, shutil, json
from content import GIGS, PORTFOLIO, AR_CHIP

D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/fonts'); shutil.copytree(D + '/img', OUT + '/img')
FONTS = ['manrope-latin-400-normal', 'manrope-latin-600-normal', 'manrope-latin-800-normal',
         'ibm-plex-sans-arabic-arabic-400-normal', 'ibm-plex-sans-arabic-arabic-600-normal', 'ibm-plex-sans-arabic-arabic-700-normal']
for f in FONTS: shutil.copy(f'{D}/../website-demos/fonts/{f}.woff2', OUT + '/fonts/')
AR = 'unicode-range:U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200E;'
def ff(fam, f, w, rng=''): return f"@font-face{{font-family:'{fam}';src:url(fonts/{f}.woff2) format('woff2');font-weight:{w};{rng}}}"
FACES = ''.join([ff('Man', 'manrope-latin-400-normal', 400), ff('Man', 'manrope-latin-600-normal', 600), ff('Man', 'manrope-latin-800-normal', 800),
                 ff('Plex', 'ibm-plex-sans-arabic-arabic-400-normal', 400, AR), ff('Plex', 'ibm-plex-sans-arabic-arabic-600-normal', 600, AR),
                 ff('Plex', 'ibm-plex-sans-arabic-arabic-700-normal', 700, AR)])

CSS = FACES + """
*{box-sizing:border-box;margin:0;padding:0}
:root{--navy:#0B1330;--am:#F5B82E;--cy:#22D3EE;--pur:#6D3BFF;--tx:#E8ECF7;--mu:#A9B2CC}
html,body{width:var(--W);height:var(--H);overflow:hidden;background:var(--navy)}
body{font-family:'Man','Plex',sans-serif;color:#fff;position:relative}
.bg{position:absolute;inset:0;background-size:cover;background-position:center right}
.sh{position:absolute;inset:0;background:linear-gradient(96deg,rgba(11,19,48,.98) 0%,rgba(11,19,48,.94) 38%,rgba(11,19,48,.72) 62%,rgba(11,19,48,.55) 100%)}
.sh2{position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,19,48,.93) 0%,rgba(11,19,48,.86) 55%,rgba(11,19,48,.96) 100%)}
.glow{position:absolute;width:640px;height:640px;border-radius:50%;background:radial-gradient(circle,rgba(109,59,255,.35),rgba(109,59,255,0) 70%);right:-120px;top:-160px}
.wrap{position:absolute;inset:0;padding:56px 56px 0;display:flex;flex-direction:column}
.main{flex:1;display:flex;align-items:center;gap:36px;min-height:0}
.foot{height:96px;flex:none;display:flex;align-items:center;justify-content:space-between;border-top:1px solid rgba(255,255,255,.1)}
.brand{display:flex;align-items:center;gap:12px}
.brand img{width:40px;height:40px;border-radius:9px;background:#fff;padding:3px}
.brand b{display:block;font-size:19px;font-weight:800;letter-spacing:.1px}
.brand span{display:block;font-size:13.5px;color:var(--mu);margin-top:1px}
.note{font-size:12.5px;color:var(--mu);border:1px solid rgba(255,255,255,.16);border-radius:99px;padding:6px 13px}
.tag{font-size:14px;font-weight:800;color:var(--am);letter-spacing:2.2px;text-transform:uppercase;margin-bottom:16px}
h1{font-size:50px;line-height:1.06;font-weight:800;letter-spacing:-1.2px;margin-bottom:24px}
h1 em,h2 em{font-style:normal;color:var(--am)}
.new{display:inline-block;background:var(--cy);color:var(--navy);font-size:12px;font-weight:800;letter-spacing:1px;border-radius:6px;padding:3px 8px;margin-left:10px;vertical-align:2px}
ul.bl{list-style:none;display:flex;flex-direction:column;gap:13px;margin-bottom:26px}
ul.bl li{display:flex;align-items:center;gap:12px;font-size:20px;font-weight:600;color:var(--tx)}
.ck{flex:none;width:24px;height:24px;border-radius:50%;background:var(--am);display:grid;place-items:center}
.ck:after{content:"";width:9px;height:5px;border-left:2.6px solid var(--navy);border-bottom:2.6px solid var(--navy);transform:rotate(-45deg) translate(1px,-1px)}
.chip{display:inline-flex;align-items:center;font-size:17px;font-weight:600;border:1px solid rgba(255,255,255,.3);border-radius:99px;padding:8px 18px;background:rgba(255,255,255,.05)}
.chip .ar{font-family:'Plex';font-weight:600;font-size:18px}
.txt{flex:0 0 548px}
.vis{flex:1;position:relative;height:100%;min-width:0}
/* laptop + phone */
.lap{position:absolute;left:0;right:30px;top:50%;transform:translateY(-54%);}
.lap .scr{background:#11172d;border:10px solid #1d2442;border-radius:16px 16px 6px 6px;box-shadow:0 30px 60px rgba(0,0,0,.45);aspect-ratio:16/10;overflow:hidden}
.lap .scr img{width:100%;height:100%;object-fit:cover;object-position:top left;display:block;background:#fff}
.lap .base{height:14px;margin:0 -26px;background:linear-gradient(#2a3256,#141a33);border-radius:0 0 14px 14px}
.ph{position:absolute;background:#0d1124;border:7px solid #232a4b;border-radius:30px;overflow:hidden;box-shadow:0 26px 50px rgba(0,0,0,.5);aspect-ratio:9/17.8}
.ph img{width:100%;height:100%;object-fit:cover;object-position:top center;display:block}
.lap ~ .ph{width:168px;right:0;bottom:calc(50% - 230px)}
.phones{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:22px}
.phones .ph{position:relative;width:206px}
.posts{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
.pc{width:262px;aspect-ratio:1080/1240;border-radius:14px;overflow:hidden;border:6px solid #1d2442;box-shadow:0 24px 50px rgba(0,0,0,.5);background:#fff}
.pc img{width:100%;height:100%;object-fit:cover;display:block}
.pc:nth-child(1){transform:rotate(-6deg) translate(30px,22px)}.pc:nth-child(2){position:relative;z-index:2;width:292px}.pc:nth-child(3){transform:rotate(6deg) translate(-30px,22px)}
.phones .ph:nth-child(2){transform:translateY(-26px);width:214px}
/* screens layout */
.s .main{flex-direction:column;align-items:stretch;justify-content:center;gap:30px}
h2{font-size:42px;line-height:1.1;font-weight:800;letter-spacing:-1px}
.row{display:flex;align-items:flex-end;gap:26px;justify-content:center}
.card{display:flex;flex-direction:column;align-items:center;gap:12px}
.card .fr{border:8px solid #1d2442;border-radius:14px;overflow:hidden;box-shadow:0 20px 44px rgba(0,0,0,.45);background:#fff}
.card .fr img{display:block;width:100%;height:100%;object-fit:cover;object-position:top left}
.card .cap{font-size:15.5px;font-weight:700;color:var(--tx);background:rgba(255,255,255,.08);border-radius:99px;padding:6px 14px}
.card.wide .fr{width:432px;aspect-ratio:16/10}
.card.tall .fr{width:166px;aspect-ratio:9/19.5;border-radius:26px;border-width:7px}
.card.post .fr{width:300px;aspect-ratio:1080/1240}
.row.w3 .card.wide .fr{width:356px}
.card.sheet .fr{width:250px;aspect-ratio:3/4}
.card.res .fr{width:410px;aspect-ratio:1.5}
.card.res .fr img,.card.sheet .fr img{object-position:center}
.arrow{align-self:center;font-size:44px;color:var(--am);font-weight:800;margin-bottom:40px}
/* get layout */
.g .main{gap:44px}
.g .left{flex:0 0 680px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:26px}
.tile{display:flex;align-items:center;gap:13px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:14px;padding:16px 18px;font-size:18px;font-weight:700;line-height:1.25}
.tile i{flex:none;width:34px;height:34px;border-radius:10px;background:rgba(245,184,46,.16);color:var(--am);display:grid;place-items:center;font-style:normal;font-weight:800;font-size:15px}
.steps{display:flex;gap:10px;margin-top:22px}
.steps div{flex:1;font-size:14.5px;font-weight:700;color:var(--mu);border-top:3px solid var(--pur);padding-top:9px}
.steps b{display:block;color:#fff;font-size:16px}
.pic{flex:1;align-self:stretch;margin:6px 0 30px;border-radius:22px;background-size:cover;background-position:center;position:relative;overflow:hidden;box-shadow:0 26px 50px rgba(0,0,0,.4)}
.pic .lab{position:absolute;left:18px;bottom:18px;right:18px;background:rgba(11,19,48,.86);border-radius:14px;padding:14px 16px;font-size:16px;font-weight:700}
.pic .lab span{display:block;font-family:'Plex';font-size:17px;font-weight:600;color:var(--am);margin-top:4px}
/* 4:3 */
.t43 h1{font-size:54px}
.t43 .txt{flex-basis:560px}
.t43 .lap ~ .ph{bottom:calc(50% - 250px)}
"""
STEPS = '<div class="steps"><div><b>1 · Demo</b>See it working</div><div><b>2 · Build</b>Your brand, your data</div><div><b>3 · Train</b>Recorded call</div><div><b>4 · Support</b>Fixes after delivery</div></div>'
AR_LINE = {'g1-hr': 'رواتب وحضور وانصراف — بالعربية والإنجليزية', 'g2-ops': 'إدارة العمليات من الهاتف والمكتب', 'g3-qms': 'نظام إدارة الجودة ISO 9001',
           'g4-web': 'موقع ثنائي اللغة بتصميم عربي صحيح', 'g6-nur': 'بوابة الحضانة مع تطبيق لأولياء الأمور', 'g8-soc': 'محتوى شهري بالعربية والإنجليزية',
           'g9-ai': 'الذكاء الاصطناعي يقرأ مستنداتك', 'g10-one': 'موقع من صفحة واحدة، جاهز خلال أيام'}

def foot(note): return f'<div class="foot"><div class="brand"><img src="img/logo.png" alt=""><div><b>Global Link Technology Solutions</b><span>Abu Dhabi · business systems and websites</span></div></div>{f"<div class=note>{note}</div>" if note else ""}</div>'
def page(w, h, body, cls=''): return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}{" t43" if h > 800 else ""}" style="--W:{w}px;--H:{h}px">{body}</body></html>'
def chip(): return f'<span class="chip">English&nbsp;·&nbsp;<span class="ar">العربية</span></span>'

def hero(g, w, h):
    bl = ''.join(f'<li><span class="ck"></span>{b}</li>' for b in g['bullets'])
    new = '<span class="new">NEW</span>' if g.get('new') else ''
    if g.get('posts'): vis = '<div class="posts">' + ''.join(f'<div class="pc"><img src="img/{p}.jpg" alt=""></div>' for p in g['posts']) + '</div>'
    elif g.get('phones'): vis = '<div class="phones">' + ''.join(f'<div class="ph"><img src="img/{p}.jpg" alt=""></div>' for p in g['phones']) + '</div>'
    else: vis = f'<div class="lap"><div class="scr"><img src="img/{g["laptop"]}.jpg" alt=""></div><div class="base"></div></div><div class="ph"><img src="img/{g["phone"]}.jpg" alt=""></div>'
    body = (f'<div class="bg" style="background-image:url(img/{g["bg"]}.jpg)"></div><div class="sh"></div><div class="glow"></div><div class="wrap"><div class="main">'
            f'<div class="txt"><div class="tag">{g["tag"]}{new}</div><h1>{g["h1"]}</h1><ul class="bl">{bl}</ul>{chip()}</div><div class="vis">{vis}</div></div>{foot(g.get("note"))}</div>')
    return page(w, h, body)

def screens(g, w, h):
    kind = g.get('s_kind'); cards = []
    for i, (img, cap) in enumerate(g['screens']):
        if kind == 'post': c = 'post'
        elif kind == 'flow': c = 'sheet' if i == 0 else 'res'
        else: c = 'tall' if ('ph' in img.split('-') or img.endswith('-phone') or img.startswith('ph-')) else 'wide'
        cards.append(f'<div class="card {c}"><div class="fr"><img src="img/{img}.jpg" alt=""></div><div class="cap">{cap}</div></div>')
    if kind == 'flow': row = cards[0] + '<div class="arrow">→</div>' + cards[1] + cards[2]
    else: row = ''.join(cards)
    w3 = ' w3' if sum('card wide' in c for c in cards) == 3 else ''
    body = (f'<div class="bg" style="background-image:url(img/{g["bg"]}.jpg)"></div><div class="sh2"></div><div class="glow"></div><div class="wrap s"><div class="main">'
            f'<h2>{g["s_title"]}</h2><div class="row{w3 if kind != 'flow' else ''}">{row}</div></div>{foot(g.get("s_note", g.get("note")))}</div>')
    return page(w, h, body, 's')

def get(g, w, h):
    tiles = ''.join(f'<div class="tile"><i>{i+1:02d}</i>{t}</div>' for i, t in enumerate(g['get']))
    body = (f'<div class="glow"></div><div class="wrap g"><div class="main"><div class="left"><div class="tag">{g["name"]}</div><h2>What you <em>get</em></h2>'
            f'<div class="grid">{tiles}</div>{STEPS}</div><div class="pic" style="background-image:url(img/{g["photo"]}.jpg)">'
            f'<div class="lab">Arabic and English in every screen<span dir="rtl" style="text-align:left">{AR_LINE[g["code"]]}</span></div></div></div>{foot("")}</div>')
    return page(w, h, body, 'g')

jobs = []
for g in GIGS:
    for n, fn in ((1, hero), (2, screens), (3, get)):
        name = f'{g["code"]}-{n}'
        open(f'{OUT}/{name}.html', 'w').write(fn(g, 1280, 769)); jobs.append([name, 1280, 769])
    name = f'{g["code"]}-1-thumb'
    open(f'{OUT}/{name}.html', 'w').write(hero(g, 1280, 960)); jobs.append([name, 1280, 960])
for p in PORTFOLIO:
    open(f'{OUT}/{p["code"]}.html', 'w').write(hero(p, 1280, 960)); jobs.append([p['code'], 1280, 960])
json.dump(jobs, open(OUT + '/jobs.json', 'w'))
print(len(jobs), 'pages')
