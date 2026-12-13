#!/usr/bin/env python3
"""Static checks for the website demo set (src/website-demos/out) and the starter one-page kit samples
(src/starter-onepage/out). Usage: python3 lint.py <demos-out> <starter-out> [out-dir]
Writes <out-dir>/lint.json (problems + notes + per-page rows). Nothing is uploaded anywhere.

Checks per page: lang/dir, title + description, noindex (all are samples), demo/sample ribbon, local links / images /
CSS url() resolve, #anchors exist on the target page, language switch points to the counterpart page, every <img>
has alt, WhatsApp / tel / mailto formats, banned terms (Falaj, Rs, Urdu, national dress words, legal names,
placeholders), Global Link prices, Arabic brand spelling, English leftovers on Arabic pages, Western vs Arabic-Indic
digits mixed in one Arabic page, JSON-LD parses, duplicate titles, forms (demo forms send nothing; starter forms open
WhatsApp), robots.txt."""
import os, re, sys, json, html, collections
DEMOS, STARTER = sys.argv[1], sys.argv[2]; OUT = sys.argv[3] if len(sys.argv) > 3 else '.'
GL_WA = '971505242292'; PLACEHOLDER_WA = '971500000000'
BANNED = [r'falaj', r'\bRs\.?\s?\d', r'\bINR\b', r'urdu', r'darsgah', r'mr\.? cleaner', r'kandoora', r'abaya',
          r'global link international', r'technology solutions', r'lorem', r'\bTODO\b', r'\{\w+\}', r'\$\s?\d', r'\bUSD\b',
          r'undefined', r'\bNone\b', r'\bnull\b', r'الفلج', r'غلوبال لينك', r'جلوبل']
probs, notes, rows = [], [], []
def P(f, m): probs.append({'page': f, 'problem': m})
def N(f, m): notes.append({'page': f, 'note': m})
def visible(t):
    t = re.sub(r'(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>', ' ', t)
    t = re.sub(r'(?is)<!--.*?-->', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
ids_cache = {}
def ids(path):
    if path not in ids_cache:
        t = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
        ids_cache[path] = set(re.findall(r'\sid="([^"]+)"', t))
    return ids_cache[path]

def check_page(root, rel, kind, site):
    path = os.path.join(root, rel); t = open(path, encoding='utf-8').read(); d = os.path.dirname(path)
    tag = f'{kind}:{rel}'
    m = re.search(r'<html lang="(\w+)"(?: dir="(\w+)")?', t); lang, dr = (m.group(1), m.group(2)) if m else (None, None)
    ar = lang == 'ar'
    if ar and dr != 'rtl': P(tag, f'Arabic page without dir=rtl ({dr})')
    expect_ar = ('/ar/' in '/' + rel) or rel.endswith('ar.html') or rel.endswith('index-ar.html')
    if expect_ar != ar: P(tag, f'lang {lang} but file looks {"AR" if expect_ar else "EN"}')
    ti = (re.search(r'<title>(.*?)</title>', t, re.S) or [None, ''])[1].strip()
    de = (re.search(r'<meta name="description" content="([^"]*)"', t) or [None, ''])[1]
    if not ti: P(tag, 'no title')
    if not (40 <= len(de) <= 200): P(tag, f'description length {len(de)}')
    if 'noindex' not in t: P(tag, 'no noindex (sample/demo pages must not be indexed)')
    gallery = rel.startswith('index')
    if not gallery and not re.search(r'class="(ribbon|sample)"', t): P(tag, 'no demo/sample ribbon')
    # local refs
    refs = re.findall(r'(?:href|src)="([^"]+)"', t) + re.findall(r"url\(([^)'\"]+)\)", t)
    for ref in refs:
        ref = html.unescape(ref)
        if re.match(r'(https?:|mailto:|tel:|//|data:|javascript:|#)', ref): continue
        p, _, frag = ref.partition('#'); p = p.split('?')[0]
        tgt = os.path.normpath(os.path.join(d, p))
        if p.endswith('/'): tgt = os.path.join(tgt, 'index.html')
        if not os.path.exists(tgt): P(tag, f'broken local ref {ref}'); continue
        if frag and tgt.endswith('.html') and frag not in ids(tgt): P(tag, f'anchor #{frag} missing in {os.path.relpath(tgt, root)}')
    for frag in re.findall(r'href="#([^"]+)"', t):
        if frag not in ids(path): P(tag, f'in-page anchor #{frag} missing')
    if re.search(r'href="#"', t): N(tag, 'empty href="#" link(s)')
    for im in re.findall(r'<img\b[^>]*>', t):
        if not re.search(r'\salt="[^"]+"', im) and 'aria-hidden' not in im and 'alt=""' not in im: P(tag, f'img without alt {im[:80]}')
    # links out
    for num in re.findall(r'wa\.me/(\d+)', t):
        if not re.fullmatch(r'9715\d{8}', num): P(tag, f'WhatsApp number format {num}')
    for tel in re.findall(r'href="tel:([^"]+)"', t):
        if not re.fullmatch(r'\+971\d{8,9}|\+9718\d{5,7}|800\d{3,7}', tel.replace(' ', '')): P(tag, f'tel format {tel}')
    for ml in re.findall(r'href="mailto:([^"?]+)', t):
        if not re.fullmatch(r'[\w.+-]+@[\w-]+(\.[\w-]+)+', ml): P(tag, f'mailto format {ml}')
    vis = visible(t)
    for b in BANNED:
        for mm in re.finditer(b, vis, re.I): P(tag, f'banned/placeholder "{mm.group(0)}" …{vis[max(0, mm.start()-40):mm.end()+40].strip()}…')
    # Global Link prices: the only allowed Global Link price is AED 2,500; sample menu prices on fictional sites are OK
    if re.search(r'Global Link[^.]{0,80}AED|جلوبال لينك[^.]{0,80}درهم', vis): P(tag, 'Global Link sentence with an AED amount')
    aed = re.findall(r'(?:AED|د\.إ|درهم)\s?[\d,٬٠-٩.]+|[\d,٬٠-٩.]+\s?(?:AED|درهم)', vis)
    if ar:
        if re.search(r'Global Link', vis) and 'جلوبال لينك' not in vis: N(tag, 'Arabic page names Global Link only in Latin letters')
        lat = [w for w in re.findall(r'[A-Za-z][A-Za-z ,\'’&\-]{20,}', vis)
               if not re.search(r'Global Link|WhatsApp|Google|Instagram|LinkedIn|Facebook|TikTok|Microsoft|Excel|PDF|ISO|WPS|AED|hello@|Website by', w)]
        for w in lat: P(tag, f'English text on Arabic page: "{w.strip()[:80]}"')
        west = len(re.findall(r'\d', re.sub(r'\+?971[\d ]+|[\w.]+@[\w.]+|\d{4}', '', vis))); east = len(re.findall(r'[٠-٩]', vis))
        if west and east: N(tag, f'mixed digits on Arabic page (Western {west}, Arabic-Indic {east})')
    else:
        if re.search(r'[؀-ۿ]{4,}', vis.replace('العربية', '').replace('عربي', '')):
            arw = re.findall(r'[؀-ۿ][؀-ۿ ]{6,}', vis)
            arw = [w for w in arw if w.strip() not in ('العربية', 'عربي')]
            if arw: N(tag, f'Arabic text on English page: "{arw[0][:50]}"')
    for js in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try: json.loads(js)
        except Exception as e: P(tag, f'JSON-LD does not parse: {e}')
    forms = re.findall(r'<form\b[^>]*>', t)
    for fo in forms:
        act = (re.search(r'action="([^"]*)"', fo) or [None, ''])[1]
        if act not in ('', '#') and not act.endswith('send.php'): P(tag, f'form posts to {act}')
    rows.append({'page': tag, 'site': site, 'lang': lang, 'title': ti, 'desc_len': len(de), 'bytes': len(t.encode()),
                 'images': len(re.findall(r'<img ', t)), 'forms': len(forms), 'aed_mentions': len(aed),
                 'wa': sorted(set(re.findall(r'wa\.me/(\d+)', t)))})
    return ti, de

titles = collections.defaultdict(list)
for kind, root in (('demos', DEMOS), ('starter', STARTER)):
    for dp, dn, fn in sorted(os.walk(root)):
        if '/shots' in dp or '/assets' in dp: continue
        for f in sorted(fn):
            if not f.endswith('.html'): continue
            rel = os.path.relpath(os.path.join(dp, f), root); site = rel.split('/')[0] if '/' in rel else 'gallery'
            ti, de = check_page(root, rel, kind, site); titles[(kind, ti)].append(rel)
    # counterpart / language switch
    for r in [x for x in rows if x['page'].startswith(kind + ':')]:
        rel = r['page'].split(':', 1)[1]; t = open(os.path.join(root, rel), encoding='utf-8').read()
        if kind == 'demos':
            if rel.startswith('index'): other = 'index-ar.html' if rel == 'index.html' else 'index.html'
            elif '/ar/' in rel: other = rel.replace('/ar/', '/')
            else: s, p = rel.split('/', 1); other = f'{s}/ar/{p}'
        else:
            if rel == 'index.html': continue
            other = rel.replace('ar.html', 'index.html') if rel.endswith('/ar.html') else rel.replace('index.html', 'ar.html')
        if not os.path.exists(os.path.join(root, other)): P(r['page'], f'counterpart {other} missing'); continue
        target = os.path.relpath(os.path.join(root, other), os.path.dirname(os.path.join(root, rel)))
        hrefs = [os.path.normpath(h) for h in re.findall(r'href="([^"#?]+\.html)"', t)]
        if os.path.normpath(target) not in hrefs: P(r['page'], f'no language-switch link to {target}')
    for sd in sorted(os.listdir(root)):
        rp = os.path.join(root, sd, 'robots.txt')
        if kind == 'starter' and os.path.isdir(os.path.join(root, sd)) and sd != 'shots':
            if not os.path.exists(rp): P(f'starter:{sd}', 'robots.txt missing')
            elif 'Disallow: /' not in open(rp).read(): N(f'starter:{sd}', 'robots.txt allows crawling (page has noindex)')
for (kind, ti), v in titles.items():
    if len(v) > 1: P(f'{kind}:' + ','.join(v), f'duplicate title "{ti[:60]}"')
os.makedirs(OUT, exist_ok=True)
json.dump({'problems': probs, 'notes': notes, 'pages': rows}, open(os.path.join(OUT, 'lint.json'), 'w'), ensure_ascii=False, indent=1)
for p in probs: print('P', p['page'], '|', p['problem'])
for n in notes: print('N', n['page'], '|', n['note'])
print(f"pages {len(rows)} problems {len(probs)} notes {len(notes)}")
