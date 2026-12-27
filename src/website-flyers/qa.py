#!/usr/bin/env python3
"""QA for the company-website flyers (item 20bw): run after build.py + overview.py.
Checks every built HTML page: no prices / AED, no banned or retired wording, legal name + licence present,
request-demo CTA present, sample-screen note present, no person named; QR codes (WhatsApp) at version <= 11
(modules >= 0.4 mm at 29 mm print size). --selftest injects faults that must be caught."""
import os, re, sys, json, glob
import qrcode
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'
BANNED = [r'AED', r'درهم', r'\bprices?\b', r'Civic', r'Al Falaj', r'BOOKING', r'Book a', r'احجز', r'[Ff]ounder', r'مؤسس(?!ات|ة)',
          r'Abrar', r'أبرار', r'International', r'إنترناشيونال', r'UEC', r'CKA', r'Eastwinds', r'trial', r'free trial', r'\d+\s*%', r'LumiTech', r'Community Center', r'From \w']
MUST = ['Global Link Technology Solutions L.L.C – S.P.C', 'CN-6932282', 'Request a free 20-minute online demo (Microsoft Teams)',
        'اطلب عرضاً مجانياً لمدة 20 دقيقة عبر Microsoft Teams', 'info@global-link.ae', 'Sample site from the Global Link demo set',
        'موقع نموذجي من مجموعة مواقع جلوبال لينك النموذجية', 'جلوبال لينك لحلول تقنية المعلومات']

def text_of(html):
    html = re.sub(r'<style>.*?</style>', ' ', html, flags=re.S); html = re.sub(r'<svg.*?</svg>', ' ', html, flags=re.S)
    return re.sub(r'<[^>]+>', ' ', html)

# overview sheet (20bs): no screens, so no sample note; every flyer in SERIES must be listed with its number + tag
MUST_OV = {'en': ['Global Link Technology Solutions L.L.C – S.P.C', 'CN-6932282', 'Request a free 20-minute online demo (Microsoft Teams)', 'info@global-link.ae'],
           'ar': ['جلوبال لينك لحلول تقنية المعلومات', 'CN-6932282', 'اطلب عرضاً مجانياً لمدة 20 دقيقة عبر Microsoft Teams', 'info@global-link.ae']}

def ov_must(name):
    from content import F
    lang = 'ar' if name.endswith('-AR.html') else 'en'
    return MUST_OV[lang] + [fl[lang]['tag'] for fl in F] + [fl['num'] for fl in F]

# 20bt: the trading page describes the CLIENT's own prices (module wording from the checked landing page), not ours
ALLOW = ['from your price list', 'supplier prices', 'Stock, prices, customer balance']

def shot_lang(name, html):
    # 20bw: the English page must show the English demo site, the Arabic page the Arabic one
    out = []
    secs = re.findall(r'<section class="pg[^"]*"([^>]*)>(.*?)</section>', html, flags=re.S)
    for attrs, body in secs:
        lang = 'ar' if 'dir="rtl"' in attrs else 'en'; other = 'en' if lang == 'ar' else 'ar'
        imgs = re.findall(r'<img src="img/([^"]+)"', body)
        demo = [i for i in imgs if i != 'logo.png']
        if len(demo) != 2: out.append(f'{name}: {lang} page has {len(demo)} demo screens')
        for i in demo:
            if f'-{other}.jpg' in i or f'-{other}-ph.jpg' in i: out.append(f'{name}: {lang} page shows {i}')
    if len(secs) != 2: out.append(f'{name}: {len(secs)} pages')
    return out

# 20cq (27 Dec 2026): one voice in the Arabic — the flyers address the owner in the singular (headline, lead, CTA band
# «اطلب … معك»), so plural "you" forms are flagged: pronoun suffix -كم, 2nd-person plural present ت…ون, plural imperative …وا / …ونا.
VOICE_OK = {'حكم', 'تحكم', 'التحكم', 'بالتحكم', 'محكم', 'بحكم'}
VOICE = [r'\S+كم', r'[وف]?ت\S+ون(?:ها|ه|هم)?', r'[^ي\s]\S*(?:وا|ونا)']   # ي… = 3rd person (e.g. «قبل أن يتصلوا بك»), allowed

def voice(name, html):
    out = []
    for attrs, body in re.findall(r'<section class="pg[^"]*"([^>]*)>(.*?)</section>', html, flags=re.S):
        if 'dir="rtl"' not in attrs: continue
        for w in re.findall(r'[\u0600-\u06FF\u0640]+', text_of(body)):
            if w in VOICE_OK: continue
            if any(re.fullmatch(v, w) for v in VOICE): out.append(f'{name}: plural "you" in Arabic "{w}" (use the singular, 20cq)')
    return out

def check_page(name, html):
    t = text_of(html); out = ([] if 'Overview' in name else shot_lang(name, html)) + voice(name, html)
    for a in ALLOW: t = t.replace(a, ' ')
    for b in BANNED:
        for m in re.finditer(b, t): out.append(f'{name}: banned "{m.group(0)}"')
    for m in (ov_must(name) if 'Overview' in name else MUST):
        if m not in t: out.append(f'{name}: missing "{m}"')
    return out

def qr_version(url):
    q = qrcode.QRCode(border=1); q.add_data(url); q.make(fit=True); return q.version

def run(pages, qrs):
    probs = []
    for n, h in pages.items(): probs += check_page(n, h)
    for slug, urls in qrs.items():
        for u in urls:
            if not u.startswith('https://wa.me/971505242292?text='): probs.append(f'{slug}: QR not WhatsApp')
            v = qr_version(u)
            if v > 11: probs.append(f'{slug}: QR version {v} > 11')
    return probs

def selftest(pages, qrs):
    n, h = next((k, v) for k, v in pages.items() if 'Overview' not in k)
    faults = [h.replace('Fixed quote', 'From AED 9,000'), h.replace('Global Link Technology Solutions L.L.C – S.P.C', 'Global Link International LLC'),
              h.replace('Request a free 20-minute', 'Book a free 20-minute'), h.replace('Sample site from the Global Link demo set', 'Screens from the UEC website'),
              h.replace('<h1>', '<h1>Founder Muhammad Abrar '), h.replace('Fixed quote', 'Our prices start low'), h.replace('-ar-ph.jpg', '-en-ph.jpg'),
              h.replace('Websites for', 'LumiTech websites for'), '<h1>حدّثونا عن عملكم '.join(h.rsplit('<h1>', 1))]
    caught = sum(1 for f in faults if check_page('t', f))
    ov = {k: v for k, v in pages.items() if 'Overview' in k}
    if ov:   # overview: a dropped industry and a price must be caught
        on, oh = next(iter(ov.items()))
        from content import F
        faults += ['ov-drop', 'ov-price']
        caught += 1 if check_page(on, oh.replace(F[-1]['en']['tag'], '').replace(F[-1]['ar']['tag'], '')) else 0
        caught += 1 if check_page(on, oh.replace('One clear quote', 'From AED 9,000').replace('عرض سعر واحد وواضح', 'ابتداءً من 9,000 درهم')) else 0
        clean_ov = not check_page(on, oh)
    else: clean_ov = True
    long_q = {'x': ['https://wa.me/971505242292?text=' + 'x' * 900]}
    caught += 1 if run({}, long_q) else 0
    clean = (0 if check_page('t', h) else 1) and clean_ov
    print(f'selftest {caught}/{len(faults) + 1} faults caught, clean page passes: {bool(clean)}')
    return caught == len(faults) + 1 and clean

if __name__ == '__main__':
    pages = {os.path.basename(p): open(p, encoding='utf-8').read() for p in sorted(glob.glob(OUT + '/Global-Link-Website-Flyer*.html'))}
    qrs = json.load(open(OUT + '/qr.json'))
    if '--selftest' in sys.argv: sys.exit(0 if selftest(pages, qrs) else 1)
    probs = run(pages, qrs)
    vers = {s: [qr_version(u) for u in us] for s, us in qrs.items()}
    rep = [f'# Website flyers QA', f'pages: {len(pages)}', f'QR versions (EN, AR): {vers}', f'problems: {len(probs)}'] + ['- ' + p for p in probs]
    print('\n'.join(rep))
    if '--md' in sys.argv: open(sys.argv[sys.argv.index('--md') + 1], 'w').write('\n'.join(rep) + '\n')
    sys.exit(1 if probs else 0)
