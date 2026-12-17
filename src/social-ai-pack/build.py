#!/usr/bin/env python3
"""Build the AI timesheet-pack social drafts (priority P3, 17 Dec 2026): 4 post images (1080x1350) + captions.
Reuses the look and helpers of src/social-jan2027/build.py (CSS, top/foot/dev/stage, list/stat/showcase/steps
layouts) and adds a 'pack' layout (paper stack -> "Read with AI" -> laptop).
Run: python3 shots.py && python3 build.py   -> dist/images/aN-*.jpg, dist/captions.md, dist/posts.csv
DRAFTS ONLY - not in plan.json, not in Buffer."""
import os, sys, csv, subprocess, html
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
J = D + '/../social-jan2027/build.py'
g = {'__file__': D + '/build.py', '__name__': 'jan'}
exec(compile(open(J, encoding='utf-8').read().split('# ---- schedule')[0], J, 'exec'), g)
POSTS, img, dev, top, foot, chips, page0, OUT, DIST, CSS = (g[k] for k in ('POSTS', 'img', 'dev', 'top', 'foot', 'chips', 'page', 'OUT', 'DIST', 'CSS'))

CSS2 = """
.stk{position:absolute;filter:drop-shadow(0 26px 40px rgba(5,10,30,.35))}
.arrow{position:absolute;background:var(--pur);color:#fff;font-weight:800;font-size:28px;padding:14px 26px;border-radius:99px;box-shadow:0 14px 30px rgba(91,46,224,.45);white-space:nowrap;z-index:4}
[dir=rtl] .arrow{font-weight:700}
"""
def page(p):
    if p['layout'] != 'pack': return page0(p)
    rtl = p['lang'] == 'ar'; H = 560
    X = (lambda x, w: 1080 - x - w) if rtl else (lambda x, w: x)
    lab = 'اقرأ بالذكاء الاصطناعي ←' if rtl else 'Read with AI →'
    st = (f'<div class="stage z" style="height:{H}px">'
          f'<img class="stk" src="{img(p["dev"][0][1])}" style="left:{X(10, 520)}px;top:20px;width:520px;height:520px">'
          + dev('laptop', p['dev'][1][1], X(420, 620), 90, 620, 388) +
          f'<div class="arrow" style="{"right" if rtl else "left"}:530px;top:16px">{lab}</div></div>')
    body = [top(p), f'<div class="head z"><h1>{p["h"]}</h1><div class="sub">{p["sub"]}</div></div>',
            '<div style="height:24px"></div>' + st, '<div style="height:22px"></div>' + chips(p),
            f'<div class="note z">{p["note"]}</div>', foot(p)]
    return (f'<!doctype html><html lang="{p["lang"]}"><head><meta charset="utf-8"><style>{CSS}{CSS2}</style></head>'
            f'<body dir="{"rtl" if rtl else "ltr"}"><div class="pg light">' + ''.join(body) + '</div></body></html>')

def fname(p): return f"{p['id']}-{p['theme'].lower().replace(' ', '-')}.jpg"
# render.js only picks up pNN.html -> write as p01.. and map back
for k, p in enumerate(POSTS, 1): open(f"{OUT}/html/p{k:02d}.html", 'w').write(page(p))
if '--html' in sys.argv: sys.exit()
subprocess.run(['node', D + '/../social-jan2027/render.js', OUT + '/html', OUT + '/png'], check=True)
from PIL import Image
for k, p in enumerate(POSTS, 1):
    Image.open(f"{OUT}/png/p{k:02d}.png").convert('RGB').save(f"{DIST}/images/{fname(p)}", quality=90, optimize=True)

md = ['# Global Link · social drafts · AI reading of a paper timesheet pack', '',
      'DRAFTS ONLY — not in plan.json, not in Buffer, not scheduled. Priority P3 (17 Dec 2026).',
      '4 posts for LinkedIn + Instagram (a4 = Arabic: Instagram caption in Arabic, LinkedIn EN + AR). Each post has one 1080×1350 image (images/).',
      'Sample screens only (invented company, sites and workers). Suggested order: a1 → a2 → a3 → a4, one per working day, the two channels on different days.',
      'The reel draft (TikTok + Instagram versions) is in reel/ with its own captions in reel-captions.md.', '']
rows = []
for p in POSTS:
    md += [f"## {p['id'].upper()} · {p['pillar']} · {p['theme']}" + (' · Arabic' if p['lang'] == 'ar' else ''),
           f"Image: `images/{fname(p)}`  ", f"Alt text: {p['alt']}", '', '**Instagram**', '', '```', p['ig'] + '\n\n' + p['ig_tags'], '```', '',
           '**LinkedIn**', '', '```', p['li'] + '\n\n' + p['li_tags'], '```', '']
    for ch, cap, tags in (('Instagram', p['ig'], p['ig_tags']), ('LinkedIn', p['li'], p['li_tags'])):
        rows.append(dict(post=p['id'], channel=ch, language=('AR' if ch == 'Instagram' else 'EN + AR') if p['lang'] == 'ar' else 'EN',
                         image=fname(p), caption=cap, hashtags=tags, alt_text=p['alt'], status='draft'))
open(DIST + '/captions.md', 'w').write('\n'.join(md))
with open(DIST + '/posts.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print('done', len(POSTS), 'posts')
