# -*- coding: utf-8 -*-
"""Month-1 ad landing pages (websites, ai-payroll) + month-1 ad copy: Arabic QA (phase 2 item 20aa, 15 Dec 2026).
Usage: python3 qa_ar.py [--selftest] [--out DIR]
Pairs every EN/AR string of lp.py (T, A) and copy.py (Google G: h/h_ar, d/d_ar; Meta M: en/ar) and checks:
 structure (same keys / list lengths, no empty AR) · numbers in EN also in AR · Latin leftovers in AR (allow-list)
 · Latin punctuation (, ; ?) · Urdu/Persian letters · banned terms (Al Falaj, wrong Arabic brand spelling, new legal
 name, Rs) · prices (only AED 2,500) · glossary (wording decided in the 20t/20u/20z/20aa reviews) · <em> kept in h1
 · Google RSA limits for AR (headline <= 30, description <= 90) · AR much longer/shorter than EN (warning)."""
import os, re, sys, json
D = os.path.dirname(os.path.abspath(__file__))
sys.path = [x for x in sys.path if os.path.abspath(x or '.') != D]  # this folder has its own copy.py
import copy
ALLOW = {'PDF', 'SIF', 'PIN', 'WPS', 'SSL', 'UEC', 'Al', 'Ain', 'Center', 'Claude', 'API', 'Anthropic', 'QuickBooks', 'Online', 'Eastwinds', 'Marine', 'LumiTech', 'LED', 'English'}
URDU = re.compile('[ٹپچڈڑژکگںھہۃیے]')
BANNED = [(r'فلج|Falaj', 'Al Falaj'), (r'غلوبال|جلوبل لينك|قلوبال|جلوبال لنك', 'Arabic brand spelling is جلوبال لينك'),
          (r'Technology Solutions|تكنولوجي سوليوشنز', 'new legal name not applied yet'), (r'\bRs\b|روبية', 'Rs'),
          (r'\b650\b', 'no UEC figures (650 staff) - rule 17 Dec'),
          (r'Civic Center|المركز المدني', 'client name is Al Ain Community Center / مركز العين المجتمعي (17 Dec)')]
GLOSSARY = [
 ('ملف حماية الأجور', 'ملف نظام حماية الأجور (20u)'), ('قيد الاستخدام اليومي', 'يُستخدم يومياً (20z)'),
 ('تستهلك أكثر وقت', 'تستغرق معظم وقت (20t)'), ('جداول العملاء', 'كشوف العملاء / كشف العميل'),
 ('(تجريبي)', '(نموذج) for sample screens'), ('أنظمة تشغيل', 'أنظمة لإدارة العمليات'), ('نفس اليوم', 'اليوم نفسه'),
 ('مسح ضوئي لجداول', 'نسخاً ممسوحة ضوئياً')]
NUM = re.compile(r'\d[\d,.:]*\d|\d')
WORDS = {'2': ('ساعتين', 'أسبوعين', 'أسبوعان'), '1': ('واحدة', 'واحد'), '4': ('أربع',)}
def load():
    src = open(os.path.join(D, 'lp.py'), encoding='utf-8').read().split('\nfor l in (')[0]
    src = src.replace("os.makedirs(OUT + '/img', exist_ok=True)", '')
    g = {'__file__': os.path.join(D, 'lp.py'), '__name__': 'lpq'}; exec(compile(src, 'lp.py', 'exec'), g)
    csrc = open(os.path.join(D, 'copy.py'), encoding='utf-8').read().split('\nerr = []')[0]
    c = {'__file__': os.path.join(D, 'copy.py'), '__name__': 'cq'}; exec(compile(csrc, 'copy.py', 'exec'), c)
    return dict(T=g['T'], A=g['A'], G=c['G'], M=c['M'])
def pairs(en, ar, p, out):
    if isinstance(en, dict):
        if not isinstance(ar, dict): out.append(('structure', p, 'AR is not a dict')); return
        for k in en:
            if k not in ar: out.append(('structure', p + '.' + k, 'missing in AR'))
            else: pairs(en[k], ar[k], p + '.' + k, out)
        for k in ar:
            if k not in en: out.append(('structure', p + '.' + k, 'extra in AR'))
    elif isinstance(en, (list, tuple)):
        if not isinstance(ar, (list, tuple)) or len(ar) != len(en): out.append(('structure', p, f'list length EN {len(en)} / AR {len(ar) if isinstance(ar,(list,tuple)) else "-"}')); return
        for i, (a, b) in enumerate(zip(en, ar)): pairs(a, b, f'{p}[{i}]', out)
    elif isinstance(en, str):
        if not isinstance(ar, str) or not ar.strip(): out.append(('structure', p, 'empty AR')); return
        out.append(('pair', p, (en, ar)))
def collect(m):
    items = []
    for k in ('T', 'A'):
        en = {x: y for x, y in m[k]['en'].items() if x != 'lang'}; ar = {x: y for x, y in m[k]['ar'].items() if x != 'lang'}
        pairs(en, ar, ('websites' if k == 'T' else 'ai-payroll'), items)
    for name, c in m['G'].items():
        short = name.split('·')[0].strip()
        pairs(c['h'], c['h_ar'], short + '.h', items); pairs(c['d'], c['d_ar'], short + '.d', items)
    for name, c in m['M'].items():
        pairs(c['en'], c['ar'], name.split('·')[0].strip(), items)
    return items
def check(m):
    probs, warns, n = [], [], 0
    P = lambda k, w, s: probs.append(dict(kind=k, where=w, msg=s)); W = lambda k, w, s: warns.append(dict(kind=k, where=w, msg=s))
    for kind, p, x in collect(m):
        if kind == 'structure': P('structure', p, x); continue
        en, ar = x
        if en == ar: continue  # file names, brand names
        n += 1
        t = re.sub(r'<[^>]+>|https?://\S+|[\w.-]+\.(ae|com)\b', ' ', ar)
        if p.endswith('.title'): t = t.split('|')[0]
        for w in re.findall(r'[A-Za-z][A-Za-z+&-]*', t):
            if w not in ALLOW: P('latin', p, f'Latin word in Arabic: {w}')
        if re.search(r'[؀-ۿ]\s*[,;?]|[,;?]\s*[؀-ۿ]', re.sub(r'\d,\d', '', t)): P('punct', p, 'Latin , ; ? in Arabic (use ، ؛ ؟)')
        if URDU.search(ar): P('urdu', p, 'Urdu/Persian letter')
        for rx, why in BANNED:
            if re.search(rx, ar) or re.search(rx, en): P('banned', p, why)
        for rx in (r'AED\s*([\d,]+)', r'([\d,]+)\s*درهم'):
            for amt in re.findall(rx, en + ' ' + ar):
                if amt.replace(',', '') not in ('2500',): P('price', p, f'price {amt} (only AED 2,500 allowed)')
        for bad, better in GLOSSARY:
            if bad in ar: P('glossary', p, f'«{bad}» → {better}')
        for num in set(NUM.findall(re.sub(r'<[^>]+>', '', en))):
            k = num.replace(',', '')
            if k not in ar.replace(',', '') and not any(wd in ar for wd in WORDS.get(k, ())): P('number', p, f'EN number {num} missing in AR')
        if '<em>' in en and '<em>' not in ar: P('markup', p, '<em> missing in AR')
        if re.search(r'\.h\[\d+\]$', p) and len(ar) > 30: P('rsa', p, f'AR headline {len(ar)} > 30')
        if re.search(r'\.d\[\d+\]$', p) and len(ar) > 90: P('rsa', p, f'AR description {len(ar)} > 90')
        if len(en) > 25 and not (0.55 <= len(ar) / len(en) <= 1.6): W('length', p, f'AR/EN length {len(ar)}/{len(en)}')
    return n, probs, warns
def selftest(m):
    cases = [('T', ['ar', 'h1'], 'مواقع تمنح شركتك حضوراً راسخاً.', 'markup'), ('A', ['ar', 'tag'], 'قراءة المستندات, الرواتب', 'punct'),
             ('A', ['ar', 'offer'], 'قيد الاستخدام اليومي لدى شركة', 'glossary'), ('T', ['ar', 'cta2'], 'اطلب عرض سعر من 1,500 درهم', 'price'),
             ('A', ['ar', 'lead'], 'ارفع صور جداول الدوام Timesheets', 'latin'), ('T', ['ar', 'tag'], 'المواقع · غلوبال لينك', 'banned'),
             ('G', None, None, 'rsa')]
    ok = 0
    for k, path, val, want in cases:
        mm = copy.deepcopy(m)
        if k == 'G': first = next(iter(mm['G'])); mm['G'][first]['h_ar'][0] = 'عنوان طويل جداً يتجاوز الحد المسموح به للإعلانات'
        else: mm[k][path[0]][path[1]] = val
        _, pr, _ = check(mm); hit = any(x['kind'] == want for x in pr); ok += hit
        print(('OK  ' if hit else 'MISS'), want)
    print(f'selftest {ok}/{len(cases)}'); return ok == len(cases)
if __name__ == '__main__':
    m = load()
    if '--selftest' in sys.argv: sys.exit(0 if selftest(m) else 1)
    n, probs, warns = check(m)
    for x in probs: print('PROBLEM', x['kind'], x['where'], '-', x['msg'])
    for x in warns: print('warning', x['kind'], x['where'], '-', x['msg'])
    print(f'{n} EN/AR pairs · {len(probs)} problems · {len(warns)} warnings')
    if '--out' in sys.argv:
        o = sys.argv[sys.argv.index('--out') + 1]; os.makedirs(o, exist_ok=True)
        json.dump(dict(pairs=n, problems=probs, warnings=warns), open(os.path.join(o, 'ar-qa.json'), 'w'), ensure_ascii=False, indent=1)
    sys.exit(1 if probs else 0)
