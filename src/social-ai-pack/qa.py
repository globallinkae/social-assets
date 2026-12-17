#!/usr/bin/env python3
"""QA for the AI timesheet-pack social drafts (priority P3). Uses the limits, banned terms and Arabic glossary of
src/social-qa/qa.py, plus P3 rules: no real client figures, UEC only as "in daily use at UEC", cost line present
and no per-page price, "Al Ain Civic Center" banned (real name: Al Ain Community Center).
Usage: python3 qa.py  -> prints problems / warnings, writes dist/QA-REPORT.md"""
import os, re, sys, json, subprocess, importlib.util
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
Q = open(D + '/../social-qa/qa.py', encoding='utf-8').read()
g = {'__file__': D + '/../social-qa/qa.py', '__name__': 'sq'}
exec(compile(Q.split('def P(')[0], 'social-qa', 'exec'), g)   # constants + helpers only
emojis, tags, strip_html = g['emojis'], g['tags'], g['strip_html']
from content import POSTS
problems, warns = [], []
def P(i, ch, m): problems.append((i, ch, m))
def W(i, ch, m): warns.append((i, ch, m))
BANNED = g['BANNED'] + [r'civic\s*center', r'\b650\b', r'400\+', r'per page.{0,20}(AED|\$|cents?)']
reel = open(D + '/reel-captions.md', encoding='utf-8').read()
blocks = re.findall(r'```\n(.*?)\n```', reel, re.S)
items = []
for p in POSTS:
    items += [(p['id'], 'Instagram', p['ig'], p['ig_tags']), (p['id'], 'LinkedIn', p['li'], p['li_tags'])]
    items.append((p['id'], 'image', ' '.join(strip_html(str(p.get(k, ''))) for k in ('tag', 'h', 'sub', 'note', 'foot', 'chips', 'steps')), ''))
for k, b in enumerate(blocks):
    body, _, tg = b.rpartition('\n\n'); items.append((['reel-tt', 'reel-ig'][k], 'TikTok' if k == 0 else 'Instagram', body, tg))
for pid, ch, cap, tg in items:
    txt = cap + ' ' + tg
    for b in BANNED:
        if re.search(b, txt, re.I): P(pid, ch, 'banned: ' + b)
    if re.search(g['PRICE'], txt): P(pid, ch, 'price')
    if g['URDU'].search(txt): P(pid, ch, 'Urdu letters')
    for pat, ok in g['AR_GLOSSARY']:
        if re.search(pat, txt): P(pid, ch, 'Arabic glossary: use ' + ok)
    for m in re.finditer(r'UEC', txt):
        if 'in daily use at UEC' not in txt: P(pid, ch, 'UEC named outside "in daily use at UEC"')
    if ch == 'image': continue
    n, e = len(tags(tg)), emojis(cap)
    if ch in ('Instagram',) and not (3 <= n <= g['IG_MAX_TAGS']): P(pid, ch, f'{n} hashtags (IG 3–5)')
    if ch == 'TikTok' and not (3 <= n <= 5): P(pid, ch, f'{n} hashtags (TikTok 3–5)')
    if ch == 'LinkedIn' and not (g['LI_TAGS'][0] <= n <= g['LI_TAGS'][1]): P(pid, ch, f'{n} hashtags (LI 3–6)')
    if ch == 'LinkedIn' and e > g['LI_EMOJI']: P(pid, ch, f'{e} emoji (LI ≤ 1)')
    if ch in ('Instagram', 'TikTok') and e > g['IG_EMOJI']: P(pid, ch, f'{e} emoji (≤ 3)')
    if ch == 'Instagram' and len(cap.split('\n')[0]) > g['IG_HOOK']: W(pid, ch, 'first line > 125 chars')
    if len(txt) > (g['LI_MAX_CHARS'] if ch == 'LinkedIn' else g['IG_MAX_CHARS']): P(pid, ch, 'too long')
    if ch == 'TikTok' and len(txt) > 2200: P(pid, ch, 'too long')
# cost line: a3 + a4 posts and the IG reel; never a price
for pid, ch, cap, tg in items:
    if pid in ('a3', 'a4', 'reel-ig') and ch != 'image' and not re.search(r'Claude API', cap): P(pid, ch, 'cost line missing')
# images
from PIL import Image
for p in POSTS:
    f = f"{D}/dist/images/{p['id']}-{p['theme'].lower().replace(' ', '-')}.jpg"
    if not os.path.exists(f): P(p['id'], 'image', 'missing ' + f); continue
    im = Image.open(f)
    if im.size != (1080, 1350) or im.mode != 'RGB': P(p['id'], 'image', f'size/mode {im.size} {im.mode}')
    if p['lang'] == 'ar' and not re.search('نموذج', p['note']): P(p['id'], 'image', 'Arabic sample note')
    if p['lang'] == 'en' and p.get('dev') and 'Sample' not in p.get('note', ''): P(p['id'], 'image', 'sample note missing')
# videos
for n, lim in (('ai-pack-tt', (16, 22)), ('ai-pack-ig', (16, 22))):
    f = f'{D}/../social-v2/videos/{n}.mp4'
    if not os.path.exists(f): P(n, 'video', 'missing'); continue
    o = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=width,height', '-of', 'json', f], capture_output=True, text=True).stdout
    j = json.loads(o); dur = float(j['format']['duration']); st = [s for s in j['streams'] if s.get('width')][0]
    if (st['width'], st['height']) != (1080, 1920): P(n, 'video', 'not 1080x1920')
    if not lim[0] <= dur <= lim[1]: W(n, 'video', f'{dur:.1f} s (style 16–21 s)')
print(f'{len(problems)} problems, {len(warns)} warnings')
for x in problems: print('PROBLEM', *x)
for x in warns: print('warning', *x)
L = ['# AI timesheet-pack social drafts · QA report', '', f'src/social-ai-pack/qa.py · {len(POSTS)} posts × 2 captions + 4 images + 2 reel captions + 2 videos', '',
     f'**{len(problems)} problems · {len(warns)} warnings**', '']
L += [f'- PROBLEM {a} · {b} · {c}' for a, b, c in problems] + [f'- warning {a} · {b} · {c}' for a, b, c in warns]
os.makedirs(D + '/dist', exist_ok=True); open(D + '/dist/QA-REPORT.md', 'w').write('\n'.join(L) + '\n')
sys.exit(1 if problems else 0)
