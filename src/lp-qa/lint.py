#!/usr/bin/env python3
"""Static checks across ALL Global Link landing pages (month-1 + industry sets 1-4) in one lp/ folder.
Usage: python3 lint.py <lp-dir>  -> prints problems + writes pages.csv (one row per page) next to the script output dir.
Checks: lang/dir, title + description length, canonical + hreflang pair, counterpart page exists, local links/images
resolve, form type = page slug, GA4 id, WhatsApp number, banned terms, AED amounts (only 2,500 allowed),
legal name not shown, duplicate titles/descriptions, Latin leftovers in Arabic visible text,
Arabic voice (20cx: plural "you" in the visible Arabic, via ../ar-voice/check_lp.py)."""
import os, re, sys, csv, html, collections
D = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else '.'
GA = 'G-LHDRMET5RN'; WA = '971505242292'
BANNED = [r'falaj', r'\bRs\.?\s?\d', r'\bINR\b', r'urdu', r'darsgah', r'mr\.? cleaner', r'kandoora', r'abaya',
          r'global link international', r'technology solutions', r'lorem', r'TODO', r'\{\w+\}', r'\$\d', r'USD', r'civic center']
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ar-voice')); from check_lp import page_hits as _lp_voice   # 20cx
probs = []; rows = []; titles = collections.defaultdict(list); descs = collections.defaultdict(list)
def P(f, m): probs.append(f'{f}: {m}')
def visible(t):
    t = re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>', ' ', t)
    return html.unescape(re.sub(r'<[^>]+>', ' ', t))
pages = sorted(f for f in os.listdir(D) if f.endswith('.html'))
for f in pages:
    t = open(os.path.join(D, f), encoding='utf-8').read(); slug = f[:-5]; ar = slug.endswith('-ar'); base = slug[:-3] if ar else slug
    m = re.search(r'<html lang="(\w+)"(?: dir="(\w+)")?', t); lang, dr = (m.group(1), m.group(2)) if m else (None, None)
    if ar and (lang != 'ar' or dr != 'rtl'): P(f, f'lang/dir {lang}/{dr}')
    if not ar and lang != 'en': P(f, f'lang {lang}')
    ti = (re.search(r'<title>(.*?)</title>', t, re.S) or [None, ''])[1].strip(); de = (re.search(r'<meta name="description" content="([^"]*)"', t) or [None, ''])[1]
    titles[ti].append(f); descs[de].append(f)
    if not ti: P(f, 'no title')
    if not (50 <= len(de) <= 200): P(f, f'description length {len(de)}')
    can = (re.search(r'<link rel="canonical" href="([^"]+)"', t) or [None, ''])[1]
    if can != f'https://global-link.ae/lp/{f}': P(f, f'canonical {can}')
    alts = dict(re.findall(r'hreflang="(\w+)" href="([^"]+)"', t))
    other = base + ('.html' if ar else '-ar.html')
    if not os.path.exists(os.path.join(D, other)): P(f, f'counterpart {other} missing')
    if alts.get('en', '').split('/')[-1] != base + '.html' or alts.get('ar', '').split('/')[-1] != base + '-ar.html': P(f, f'hreflang {alts}')
    for ref in re.findall(r'(?:href|src)="([^"#]+)"', t):
        if re.match(r'(https?:|mailto:|tel:|//|data:|javascript:)', ref) or ref.startswith('/'): continue
        if not os.path.exists(os.path.join(D, ref.split('?')[0])): P(f, f'broken local ref {ref}')
    for ref in re.findall(r'href="(https://global-link\.ae/lp/[^"#?]+)"', t):
        if not os.path.exists(os.path.join(D, ref.split('/lp/')[1])): P(f, f'absolute lp link to missing page {ref}')
    ty = re.findall(r'name="type" value="([^"]*)"', t)
    if ty and ty[0] != {'websites': 'website'}.get(base, base): P(f, f'form type {ty[0]} != {base}')
    if not ty: P(f, 'no form type field')
    if ar:   # 20cx: Arabic voice — landing pages speak in the singular (src/ar-voice/check_lp.py; FAQ questions skipped)
        vw = _lp_voice(os.path.join(D, f))
        if vw: P(f, f'arabic voice: plural "you" {vw}')
    if '/contact.php' not in t: P(f, 'form not posting to /contact.php')
    if GA not in t: P(f, 'GA4 id missing')
    if 'generate_lead' not in t: P(f, 'generate_lead missing')
    was = set(re.findall(r'wa\.me/(\d+)', t)) | set(re.findall(r"'(9715\d{8})'", t))
    if was - {WA}: P(f, f'other WhatsApp numbers {was - {WA}}')
    if not was and WA not in t: P(f, 'no WhatsApp number')
    vis = visible(t); low = (vis + ' ' + t).lower()
    for b in BANNED:
        for mm in re.finditer(b, vis, re.I): P(f, f'banned/placeholder "{mm.group(0)}" …{vis[max(0,mm.start()-40):mm.end()+40].strip()}…')
    for mm in re.finditer(r'(?:AED|د\.إ|درهم)\s?([\d,٬٠-٩]+)|([\d,]+)\s?(?:AED|درهم)', vis):
        amt = (mm.group(1) or mm.group(2)).replace(',', '').replace('٬', '')
        if amt and amt != '2500' and f.startswith(('websites', 'ai-payroll')) is False: P(f, f'AED amount {mm.group(0)}')
        elif amt and amt != '2500': P(f, f'AED amount (month-1 page) {mm.group(0)}')
    if ar:
        body = re.sub(r'\s+', ' ', vis)
        lat = [w for w in re.findall(r'[A-Za-z][A-Za-z ,\'’\-]{24,}', body) if not re.search(r'Global Link|WhatsApp|Google|Excel|PDF|ISO|WPS|QR|NFC|Eastwinds', w)]
        for w in lat: P(f, f'English text on Arabic page: "{w.strip()[:70]}"')
    rows.append({'page': f, 'lang': 'ar' if ar else 'en', 'industry': base, 'title': ti, 'description_len': len(de),
                 'bytes': len(t.encode()), 'images': len(re.findall(r'<img ', t)), 'form_type': ty[0] if ty else ''})
for k, v in titles.items():
    if len(v) > 1: P(','.join(v), f'duplicate title "{k[:60]}"')
for k, v in descs.items():
    if len(v) > 1 and k: P(','.join(v), 'duplicate description')
imgs = {os.path.join('img', x) for x in os.listdir(os.path.join(D, 'img'))}
used = set()
for f in pages: used |= set(re.findall(r'(img/[^"\')\s]+)', open(os.path.join(D, f), encoding='utf-8').read()))
for x in sorted(imgs - used): P('img', f'unused image {x}')
with open(os.path.join(OUT, 'pages.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, rows[0].keys()); w.writeheader(); w.writerows(rows)
print('\n'.join(probs)); print(f'pages {len(pages)} problems {len(probs)}')
