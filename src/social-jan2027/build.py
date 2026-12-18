#!/usr/bin/env python3
"""Build the January 2027 social post drafts (phase 2 item 15).
out/html/pNN.html -> render.js (Playwright, 1080x1350) -> dist/images/pNN-*.jpg
plus dist/Global-Link-Social-January-2027.xlsx, calendar.csv, captions.md, contact-sheet.pdf.
Images come from earlier builds in this repo (library photos + screens). Fonts from ../website-demos/fonts (OFL).
DRAFTS ONLY - nothing is sent to Buffer."""
import os, shutil, subprocess, csv, datetime, html, sys
from content import POSTS

D = os.path.dirname(os.path.abspath(__file__))
OUT = D + '/out'; DIST = D + '/dist'
SRC_IMG = [D + '/img', D + '/../sales-flyers/img', D + '/../industry-lp/img', D + '/../industry-lp-2/img', D + '/../website-demos/img']
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/html/img'); os.makedirs(OUT + '/html/fonts')
os.makedirs(DIST + '/images', exist_ok=True)

def find(name):
    for d in SRC_IMG:
        if os.path.exists(f'{d}/{name}'): return f'{d}/{name}'
    sys.exit('missing image ' + name)

def img(name):
    if not os.path.exists(f'{OUT}/html/img/{name}'): shutil.copy(find(name), f'{OUT}/html/img/{name}')
    return 'img/' + name

FONTS = ['manrope-latin-400-normal', 'manrope-latin-600-normal', 'manrope-latin-800-normal',
         'ibm-plex-sans-arabic-arabic-400-normal', 'ibm-plex-sans-arabic-arabic-600-normal', 'ibm-plex-sans-arabic-arabic-700-normal',
         'ibm-plex-sans-arabic-latin-400-normal', 'ibm-plex-sans-arabic-latin-600-normal', 'ibm-plex-sans-arabic-latin-700-normal']
for f in FONTS: shutil.copy(f'{D}/../website-demos/fonts/{f}.woff2', OUT + '/html/fonts/')
AR = 'unicode-range:U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F;'
def ff(fam, f, w, r=''): return f"@font-face{{font-family:'{fam}';src:url(fonts/{f}.woff2) format('woff2');font-weight:{w};{r}}}"
FACES = ''.join([ff('Man', 'manrope-latin-400-normal', 400), ff('Man', 'manrope-latin-600-normal', 600), ff('Man', 'manrope-latin-800-normal', 800),
    ff('Plex', 'ibm-plex-sans-arabic-arabic-400-normal', 400, AR), ff('Plex', 'ibm-plex-sans-arabic-arabic-600-normal', 600, AR),
    ff('Plex', 'ibm-plex-sans-arabic-arabic-700-normal', 700, AR), ff('PlexL', 'ibm-plex-sans-arabic-latin-400-normal', 400),
    ff('PlexL', 'ibm-plex-sans-arabic-latin-600-normal', 600), ff('PlexL', 'ibm-plex-sans-arabic-latin-700-normal', 700)])

CSS = FACES + """
*{box-sizing:border-box;margin:0;padding:0}
:root{--navy:#0B1330;--ink:#141A33;--tx:#1B2333;--mu:#5B6478;--ln:#E2E6F0;--bg:#F4F6FB;--pur:#5B2EE0;--cy:#22D3EE;--am:#F5B82E}
html,body{width:1080px;height:1350px;overflow:hidden;background:#fff}
body{font-family:'Man','Plex',sans-serif;color:var(--tx)}
body[dir=rtl]{font-family:'Plex','PlexL',sans-serif}
.pg{position:relative;width:1080px;height:1350px;overflow:hidden;display:flex;flex-direction:column}
.pg.dark{background:var(--navy);color:#fff}
.pg.light{background:linear-gradient(165deg,#F7F8FC 0%,#E9EDF7 60%,#DFE5F3 100%)}
.bgph{position:absolute;inset:0;background-size:cover;background-position:center}
.bgsh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,19,48,.92) 0%,rgba(11,19,48,.78) 38%,rgba(11,19,48,.86) 70%,rgba(11,19,48,.97) 100%)}
.z{position:relative;z-index:2}
.top{display:flex;align-items:center;justify-content:space-between;padding:52px 64px 0}
.brand{display:flex;align-items:center;gap:14px;font-weight:800;font-size:30px;letter-spacing:.2px}
.brand img{width:54px;height:54px;border-radius:12px;background:#fff;padding:4px}
.tag{background:var(--am);color:var(--navy);font-weight:800;font-size:22px;padding:10px 22px;border-radius:99px;letter-spacing:.5px;text-transform:uppercase}
[dir=rtl] .tag{text-transform:none;letter-spacing:0;font-weight:700;font-size:24px}
.head{padding:40px 64px 0}
h1{font-size:68px;line-height:1.07;font-weight:800;letter-spacing:-1.4px}
[dir=rtl] h1{letter-spacing:0;line-height:1.3;font-weight:700;font-size:64px}
h1 em{font-style:normal;color:var(--pur)}
.dark h1 em{color:var(--cy)}
.sub{font-size:29px;line-height:1.45;margin-top:20px;color:var(--mu);max-width:930px}
.dark .sub{color:#C9D2E8}
[dir=rtl] .sub{line-height:1.7;font-size:29px}
.foot{margin-top:auto;display:flex;align-items:center;justify-content:space-between;padding:0 64px;height:104px;background:var(--navy);color:#fff;font-size:27px;font-weight:600;flex:none}
.dark .foot{background:rgba(255,255,255,.07);border-top:1px solid rgba(255,255,255,.14)}
.foot .site{color:var(--cy);font-weight:800}
.foot .lg{opacity:.75;font-size:22px}
/* devices */
.stage{position:relative;flex:none;margin:0 auto;width:1080px}
.dev{position:absolute;overflow:hidden;background:#fff}
.dev img{display:block;width:100%;height:100%;object-fit:cover;object-position:top left}
.laptop{border:14px solid #111827;border-bottom-width:18px;border-radius:22px 22px 6px 6px;box-shadow:0 30px 60px rgba(5,10,30,.35)}
.laptop:after{content:"";position:absolute}
.base{position:absolute;height:20px;background:linear-gradient(#cfd5e2,#9aa3b8);border-radius:0 0 26px 26px;box-shadow:0 16px 30px rgba(5,10,30,.3)}
.phone{border:11px solid #0f1424;border-radius:46px;box-shadow:0 26px 50px rgba(5,10,30,.4)}
.tablet{border:16px solid #0f1424;border-radius:30px;box-shadow:0 26px 50px rgba(5,10,30,.35)}
.web{border-radius:14px;box-shadow:0 24px 50px rgba(5,10,30,.3);border:1px solid #cfd6e4}
.web .bar{height:34px;background:#EEF1F6;display:flex;align-items:center;gap:8px;padding:0 14px;border-bottom:1px solid #d9dfea}
.web .bar i{width:12px;height:12px;border-radius:50%;background:#cfd5e1;display:block}
.web .bar i:nth-child(1){background:#F87171}.web .bar i:nth-child(2){background:#FBBF24}.web .bar i:nth-child(3){background:#34D399}
.web img{height:calc(100% - 34px)}
.doc{border-radius:18px;box-shadow:0 26px 50px rgba(5,10,30,.35);border:1px solid #d6dbe7}
.doc img{object-fit:contain;background:#fff}
.chips{display:flex;flex-wrap:wrap;gap:14px;padding:0 64px;justify-content:center}
.chip{background:#fff;color:var(--navy);border:1px solid var(--ln);border-radius:99px;padding:14px 26px;font-size:25px;font-weight:700;display:flex;align-items:center;gap:12px;box-shadow:0 6px 16px rgba(11,19,48,.08)}
.chip:before{content:"";width:14px;height:14px;border-radius:50%;background:var(--pur);flex:none}
.dark .chip{background:rgba(255,255,255,.1);color:#fff;border-color:rgba(255,255,255,.22);box-shadow:none}
.dark .chip:before{background:var(--cy)}
[dir=rtl] .chip{font-weight:600;font-size:25px}
.note{font-size:20px;color:var(--mu);text-align:center;margin-top:14px}
.dark .note{color:#9FAACC}
.quote{margin:22px 64px 0;padding:20px 28px;border-left:6px solid var(--am);font-size:29px;font-weight:600;line-height:1.35}
[dir=rtl] .quote{border-left:0;border-right:6px solid var(--am)}
.quote span{display:block;font-size:21px;font-weight:600;opacity:.7;margin-top:6px}
/* stat */
.big{font-size:128px;font-weight:800;letter-spacing:-4px;line-height:1;color:var(--cy);margin-top:6px}
/* list layout */
.hero{position:relative;height:560px;flex:none;color:#fff}
.hero .bgsh{background:linear-gradient(180deg,rgba(11,19,48,.75) 0%,rgba(11,19,48,.35) 40%,rgba(11,19,48,.92) 100%)}
.hero .head{position:absolute;left:0;right:0;bottom:44px}
.hero h1 em{color:var(--cy)}
.items{padding:44px 64px 0;display:flex;flex-direction:column;gap:26px;position:relative}
.it{display:flex;align-items:center;gap:24px;font-size:37px;font-weight:600;color:var(--ink);line-height:1.25}
.it b{flex:none;width:62px;height:62px;border-radius:16px;background:var(--navy);color:#fff;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:800}
.it:nth-child(even) b{background:var(--pur)}
.items.withdoc .it{max-width:620px;font-size:33px}
/* steps */
.steps{padding:34px 64px 0;display:flex;flex-direction:column;gap:18px}
.st{display:flex;gap:26px;align-items:flex-start;background:var(--bg);border:1px solid var(--ln);border-radius:22px;padding:24px 28px}
.st b{flex:none;width:64px;height:64px;border-radius:50%;background:var(--pur);color:#fff;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:800}
.st h3{font-size:33px;font-weight:800;color:var(--navy)}
.st p{font-size:25px;color:var(--mu);margin-top:4px;line-height:1.4}
.stepsub{padding:22px 64px 0;font-size:27px;font-weight:700;color:var(--pur)}
/* mosaic */
.mos{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;padding:34px 64px 0}
.tile{position:relative;height:214px;border-radius:16px;overflow:hidden;background-size:cover;background-position:center}
.tile span{position:absolute;left:0;right:0;bottom:0;padding:30px 14px 12px;background:linear-gradient(transparent,rgba(11,19,48,.9));color:#fff;font-size:23px;font-weight:800}
.mossub{padding:26px 64px 0;font-size:30px;font-weight:700;color:var(--navy);text-align:center}
"""

LOGO = None
def top(p):
    return (f'<div class="top z"><div class="brand"><img src="{img("logo.png")}"><span>Global Link</span></div>'
            f'<div class="tag">{p["tag"]}</div></div>')

def foot(p):
    import re
    t = html.escape(p["foot"])
    if p['lang'] == 'ar':
        t = re.sub(r'([+0-9A-Za-z][+0-9A-Za-z .\-]*[0-9A-Za-z])', r'<bdi dir="ltr">\1</bdi>', t)
    return (f'<div class="foot z"><span>{t}</span>'
            f'<span class="lg"><bdi dir="ltr">@globallink.ae</bdi></span></div>')

def dev(kind, name, x, y, w, h):
    s = f'left:{x}px;top:{y}px;width:{w}px;height:{h}px'
    if kind == 'laptop':
        return (f'<div class="dev laptop" style="{s}"><img src="{img(name)}"></div>'
                f'<div class="base" style="left:{x-40}px;top:{y+h}px;width:{w+80}px"></div>')
    if kind == 'web':
        return f'<div class="dev web" style="{s}"><div class="bar"><i></i><i></i><i></i></div><img src="{img(name)}"></div>'
    return f'<div class="dev {kind}" style="{s}"><img src="{img(name)}"></div>'

def stage(devs, H, rtl=False):
    kinds = [k for k, _ in devs]; out = []
    def X(x, w): return 1080 - x - w if rtl else x
    if kinds == ['laptop', 'phone']:
        (_, a), (_, b) = devs
        out += [dev('laptop', a, X(70, 800), 20, 800, 500), dev('phone', b, X(790, 230), H - 470, 230, 470)]
    elif kinds == ['laptop']:
        out += [dev('laptop', devs[0][1], 110, 20, 860, 538)]
    elif kinds == ['phone']:
        out += [dev('phone', devs[0][1], 390, 0, 300, H - 10)]
    elif kinds == ['laptop', 'tablet', 'phone']:
        (_, a), (_, b), (_, c) = devs
        out += [dev('laptop', a, X(60, 700), 10, 700, 438), dev('tablet', b, X(640, 380), 150, 380, 280),
                dev('phone', c, X(470, 180), H - 370, 180, 370)]
    elif kinds == ['web', 'web', 'web']:
        out += [dev('web', devs[0][1], 64, 0, 640, 420), dev('web', devs[1][1], 376, 70, 640, 420),
                dev('web', devs[2][1], 220, 140, 640, 420)]
    elif kinds == ['web', 'web']:
        out += [dev('web', devs[0][1], X(64, 680), 0, 680, 445), dev('web', devs[1][1], X(336, 680), 120, 680, 445)]
    else:
        sys.exit('no stage for ' + str(kinds))
    return f'<div class="stage z" style="height:{H}px">' + ''.join(out) + '</div>'

def chips(p):
    if not p.get('chips'): return ''
    return '<div class="chips z">' + ''.join(f'<div class="chip">{c}</div>' for c in p['chips']) + '</div>'

def page(p):
    rtl = p['lang'] == 'ar'; L = p['layout']; body = []
    if L == 'list':
        body.append(f'<div class="hero"><div class="bgph" style="background-image:url({img(p["photo"])})"></div><div class="bgsh"></div>'
                    f'{top(p)}<div class="head z"><h1>{p["h"]}</h1></div></div>')
        hasdoc = bool(p.get('dev'))
        body.append(f'<div class="items{" withdoc" if hasdoc else ""}">' +
                    ''.join(f'<div class="it"><b>{i+1}</b><span>{t}</span></div>' for i, t in enumerate(p['items'])) + '</div>')
        if hasdoc:
            k, n = p['dev'][0]
            body.append(f'<div class="dev doc" style="position:absolute;right:50px;top:610px;width:350px;height:310px;z-index:3"><img src="{img(n)}"></div>')
            if p.get('note'): body.append(f'<div class="note z" style="position:absolute;right:50px;top:932px;width:350px;margin:0;font-size:18px">{p["note"]}</div>')
        cls = 'light'
    elif L == 'stat':
        body.append(f'<div class="bgph" style="background-image:url({img(p["photo"])})"></div><div class="bgsh"></div>')
        body.append(top(p))
        body.append(f'<div class="head z"><div class="big">{p["big"]}</div><h1 style="font-size:56px;margin-top:10px">{p["h"]}</h1>'
                    f'<div class="sub">{p["sub"]}</div></div>')
        body.append('<div style="height:40px"></div>' + stage(p['dev'], 560, rtl))
        cls = 'dark'
    elif L == 'showcase':
        dark = bool(p.get('photo'))
        if dark: body.append(f'<div class="bgph" style="background-image:url({img(p["photo"])})"></div><div class="bgsh"></div>')
        body.append(top(p))
        body.append(f'<div class="head z"><h1>{p["h"]}</h1><div class="sub">{p["sub"]}</div></div>')
        H = 560 if not p.get('quote') else 520
        if p.get('quote') and len(p['dev']) == 3 and p['dev'][0][0] == 'web': H = 560
        body.append('<div style="height:34px"></div>' + stage(p['dev'], H, rtl))
        body.append('<div style="height:26px"></div>' + chips(p))
        if p.get('quote'): body.append(f'<div class="quote z">{p["quote"]}<span>— {p["quote_by"]}</span></div>')
        if p.get('note'): body.append(f'<div class="note z">{p["note"]}</div>')
        cls = 'dark' if dark else 'light'
    elif L == 'steps':
        body.append(f'<div class="hero" style="height:520px"><div class="bgph" style="background-image:url({img(p["photo"])})"></div><div class="bgsh"></div>'
                    f'{top(p)}<div class="head z"><h1>{p["h"]}</h1></div></div>')
        body.append('<div class="steps">' + ''.join(f'<div class="st"><b>{i+1}</b><div><h3>{a}</h3><p>{b}</p></div></div>'
                                                    for i, (a, b) in enumerate(p['steps'])) + '</div>')
        body.append(f'<div class="stepsub">{p["sub"]}</div>')
        cls = 'light'
    elif L == 'mosaic':
        body.append(top(p).replace('class="top z"', 'class="top z" style="color:var(--navy)"'))
        body.append(f'<div class="head"><h1>{p["h"]}</h1></div>')
        body.append('<div class="mos">' + ''.join(f'<div class="tile" style="background-image:url({img(f)})"><span>{t}</span></div>' for f, t in p['tiles']) + '</div>')
        body.append(f'<div class="mossub">{p["sub"]}</div>')
        cls = 'light'
    body.append(foot(p))
    return (f'<!doctype html><html lang="{p["lang"]}"><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body dir="{"rtl" if rtl else "ltr"}"><div class="pg {cls}">' + ''.join(body) + '</div></body></html>')

# ---- schedule: Mon 4 Jan 2027, 4 weeks x Mon-Fri. LinkedIn day d = post d; Instagram = next post in the same week
# (Fri -> Mon), so the two channels never carry the same post on the same day.
start = datetime.date(2027, 1, 4)
days = [start + datetime.timedelta(days=w * 7 + d) for w in range(4) for d in range(5)]
sched = []
for i, day in enumerate(days):
    w, d = divmod(i, 5)
    ig_post = POSTS[w * 5 + (d + 1) % 5]
    sched.append((day, POSTS[i], ig_post))
when = {}
for day, li, ig in sched:
    when.setdefault(li['id'], {})['li'] = day; when.setdefault(ig['id'], {})['ig'] = day

def fname(p): return f"{p['id']}-{p['theme'].lower().replace(' / ', '-').replace(' ', '-')}.jpg"

for p in POSTS:
    open(f"{OUT}/html/{p['id']}.html", 'w').write(page(p))
if '--html' in sys.argv: sys.exit()
subprocess.run(['node', D + '/render.js', OUT + '/html', OUT + '/png'], check=True)
from PIL import Image
for p in POSTS:
    Image.open(f"{OUT}/png/{p['id']}.png").convert('RGB').save(f"{DIST}/images/{fname(p)}", quality=90, optimize=True)

# ---- captions.md
def full(c, t): return c + '\n\n' + t
md = ['# Global Link · social post drafts · January 2027', '',
      'DRAFTS ONLY — not in Buffer, not scheduled. 20 posts, Mon–Fri 4–29 Jan 2027, 09:00 Dubai.',
      'Each post has one 1080×1350 image (images/) and two captions. LinkedIn gets post N on day N; Instagram gets the next post of the same week (Friday → Monday), so the two channels never show the same post on the same day.',
      'Arabic posts (Thursdays): Instagram caption in Arabic, LinkedIn caption English + Arabic.', '']
for p in POSTS:
    md += [f"## {p['id'].upper()} · {p['pillar']} · {p['theme']}" + (' · Arabic' if p['lang'] == 'ar' else ''),
           f"Image: `images/{fname(p)}`  ", f"LinkedIn: {when[p['id']]['li']:%a %d %b %Y} 09:00 · Instagram: {when[p['id']]['ig']:%a %d %b %Y} 09:00  ",
           f"Alt text: {p['alt']}", '', '**Instagram**', '', '```', full(p['ig'], p['ig_tags']), '```', '', '**LinkedIn**', '', '```', full(p['li'], p['li_tags']), '```', '']
open(DIST + '/captions.md', 'w').write('\n'.join(md))

# ---- calendar.csv + xlsx
rows = []
for day, li, ig in sched:
    for ch, p, cap, tags in (('LinkedIn', li, li['li'], li['li_tags']), ('Instagram', ig, ig['ig'], ig['ig_tags'])):
        rows.append(dict(date=day.isoformat(), day=day.strftime('%a'), time='09:00', channel=ch, post=p['id'], pillar=p['pillar'],
                         theme=p['theme'], language=('AR' if ch == 'Instagram' else 'EN + AR') if p['lang'] == 'ar' else 'EN',
                         image=fname(p), caption=cap, hashtags=tags, alt_text=p['alt'], status='draft'))
with open(DIST + '/calendar.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.drawing.image import Image as XImg
wb = Workbook(); ws = wb.active; ws.title = 'About'
NAVY = PatternFill('solid', fgColor='0B1330'); LIGHT = PatternFill('solid', fgColor='EEF1F8'); AMB = PatternFill('solid', fgColor='FFF4D6')
about = [('Global Link · social post drafts · January 2027', True),
         ('Phase 2 item 15 · built 11 Dec 2026 · v1.1 13 Dec 2026 (QA item 20n: Instagram 5 hashtags, Arabic fixes p04 / p09 / p19) · v1.2 14 Dec 2026 (item 20o: names and pay figures blurred on the UEC / CKA screens in p02, p06, p07, p08, p09, p16) · v1.3 14 Dec 2026 (item 20q: p04 now shows the Eastwinds Arabic QMS dashboard) · v1.4 15 Dec 2026 (item 20ac: Arabic wording of p04 / p14 / p19 aligned with the landing pages and flyers) · v1.5 17 Dec 2026 (priority P5: client name Al Ain Community Center + its current home-page screen in p17) · v1.6 18 Dec 2026 (item 20an: SAMPLE screens with invented data in p02, p06, p07, p08, p09, p16 instead of real UEC / CKA screens; UEC staff count and payroll time removed from p02 / p08) · v1.7 18 Dec 2026 (item 20au: SAMPLE screens in p04, p12, p13 instead of real Eastwinds screens — no post shows a real client screen)', False), ('', False),
         ('DRAFTS ONLY — nothing is in Buffer, nothing is scheduled or posted.', True),
         ('20 posts × 2 channels = 40 entries, Mon–Fri 4–29 Jan 2027 at 09:00 Dubai (LinkedIn + Instagram).', False),
         ('Weekly rhythm: Mon tip · Tue client story · Wed product screen · Thu Arabic · Fri behind the build / websites / industries / call to action.', False),
         ('Same day = different post on each channel (Instagram shows the next post of the week). Each image is used once per channel.', False),
         ('Images: images/ folder (1080×1350 JPG). Captions: Calendar sheet and captions.md (with hashtags and alt text).', False),
         ('Client names used: UEC, CKA Connect / Creative Kids Academy, Eastwinds, LumiTech, Al Ain Community Center. No prices. No Al Falaj.', False),
         ('Every screen is a sample with invented data (labelled on the image); demo websites are labelled too. Client websites (LumiTech, Al Ain Community Center, Eastwinds) are their public home pages.', False),
         ('Weekends (Sat–Sun) and TikTok are not in this set — TikTok needs videos (item 18).', False), ('', False),
         ('To review before scheduling: Arabic wording (p04, p09, p14, p19), the quotes (UEC, CKA, Eastwinds, LumiTech), the Eastwinds "integrated management portal" line, and whether to keep the Status column for tracking.', False)]
for i, (t, b) in enumerate(about, 1):
    c = ws.cell(i, 1, t); c.font = Font(bold=b, size=14 if i == 1 else 11, color='0B1330')
ws.column_dimensions['A'].width = 150

cal = wb.create_sheet('Calendar')
hdr = ['Date', 'Day', 'Time', 'Channel', 'Post', 'Pillar', 'Theme', 'Language', 'Image file', 'Caption', 'Hashtags', 'Alt text', 'Status']
cal.append(hdr)
for c in cal[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = NAVY; c.alignment = Alignment(vertical='center')
for r in rows:
    cal.append([datetime.date.fromisoformat(r['date']), r['day'], r['time'], r['channel'], r['post'], r['pillar'], r['theme'], r['language'],
                r['image'], r['caption'], r['hashtags'], r['alt_text'], r['status']])
widths = [12, 6, 7, 11, 7, 16, 13, 10, 30, 80, 40, 50, 12]
for i, wd in enumerate(widths): cal.column_dimensions[chr(65 + i)].width = wd
thin = Side(style='thin', color='D9DEEA')
for row in cal.iter_rows(min_row=2):
    for c in row:
        c.alignment = Alignment(wrap_text=True, vertical='top'); c.border = Border(bottom=thin)
    row[0].number_format = 'ddd d mmm yyyy'
    if row[3].value == 'LinkedIn':
        for c in row: c.fill = LIGHT
    if row[7].value != 'EN':
        row[9].alignment = Alignment(wrap_text=True, vertical='top', horizontal='right' if row[3].value == 'Instagram' else 'left')
cal.freeze_panes = 'A2'; cal.auto_filter.ref = f'A1:M{len(rows)+1}'
dv = DataValidation(type='list', formula1='"draft,approved,changes needed,scheduled,posted,skip"', allow_blank=True)
cal.add_data_validation(dv); dv.add(f'M2:M{len(rows)+1}')

pv = wb.create_sheet('Posts')
pv.append(['Post', 'Preview', 'Pillar / theme', 'LinkedIn date', 'Instagram date', 'Image file', 'Alt text'])
for c in pv[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = NAVY
for i, p in enumerate(POSTS, 2):
    th = f"{OUT}/thumb-{p['id']}.png"
    Image.open(f"{OUT}/png/{p['id']}.png").convert('RGB').resize((160, 200)).save(th)
    pv.cell(i, 1, p['id']); pv.add_image(XImg(th), f'B{i}')
    pv.cell(i, 3, f"{p['pillar']} · {p['theme']}" + (' · Arabic' if p['lang'] == 'ar' else ''))
    pv.cell(i, 4, when[p['id']]['li']).number_format = 'ddd d mmm'
    pv.cell(i, 5, when[p['id']]['ig']).number_format = 'ddd d mmm'
    pv.cell(i, 6, fname(p)); pv.cell(i, 7, p['alt'])
    pv.row_dimensions[i].height = 156
    for c in pv[i]: c.alignment = Alignment(wrap_text=True, vertical='top')
for col, wd in zip('ABCDEFG', [7, 24, 26, 13, 13, 30, 60]): pv.column_dimensions[col].width = wd
wb.save(DIST + '/Global-Link-Social-January-2027.xlsx')

# ---- contact sheet PDF (A4 landscape pages, 10 posts each) via Playwright
cs = ['<!doctype html><html><head><meta charset="utf-8"><style>@page{size:A4 landscape;margin:10mm}body{font-family:sans-serif;color:#0B1330}'
      '.p{page-break-after:always}.p:last-child{page-break-after:auto}h1{font-size:15px;margin-bottom:6px}.g{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}'
      '.c img{width:100%;border:1px solid #ccd;display:block}.c div{font-size:8.5px;margin-top:2px;line-height:1.3}</style></head><body>']
for k in range(2):
    cs.append(f'<div class="p"><h1>Global Link · social drafts January 2027 · posts {k*10+1}–{k*10+10} (DRAFTS — not scheduled)</h1><div class="g">')
    for p in POSTS[k * 10:(k + 1) * 10]:
        cs.append(f'<div class="c"><img src="../../dist/images/{fname(p)}"><div><b>{p["id"]}</b> {p["pillar"]} · {p["theme"]}<br>'
                  f'LI {when[p["id"]]["li"]:%a %d %b} · IG {when[p["id"]]["ig"]:%a %d %b}</div></div>')
    cs.append('</div></div>')
cs.append('</body></html>')
os.makedirs(OUT + '/cs', exist_ok=True); open(OUT + '/cs/index.html', 'w').write(''.join(cs))
subprocess.run(['node', D + '/render.js', '--pdf', OUT + '/cs/index.html', DIST + '/contact-sheet.pdf'], check=True)
print('done', len(POSTS), 'posts,', len(rows), 'calendar rows')
