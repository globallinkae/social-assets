# -*- coding: utf-8 -*-
"""Industry landing pages (sets 1-5, 34 industries + COMMON): Arabic copy QA (phase 2 item 20z).
Usage: python3 qa_ar.py [--selftest] [--out DIR]
Checks every EN/AR pair in src/industry-lp*/content.py (en/ar dicts, proof/proof_ar, needs_en/needs_ar, COMMON):
 structure (same keys / list lengths, no empty AR) · numbers in EN also in AR · Latin leftovers in AR (allow-list:
 codes, product names, approved client names) · Latin punctuation (, ; ?) · Urdu/Persian letters · banned terms
 (Al Falaj, wrong Arabic brand spelling, new legal name, Rs, prices) · glossary (wording decided in reviews)
 · <em> markup kept in h1 · AR much longer/shorter than EN (warning)."""
import os, re, sys, json, copy, importlib.util
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SETS = ['industry-lp', 'industry-lp-2', 'industry-lp-3', 'industry-lp-4', 'industry-lp-5', 'industry-lp-6']
ALLOW = {'PDF', 'SIF', 'PIN', 'WPS', 'QR', 'NFC', 'CCTV', 'AMC', 'PPM', 'BOQ', 'TRN', 'VAT', 'GPS', 'CKA', 'Connect', 'Al', 'Ain',
         'Center', 'Eastwinds', 'Marine', 'Consultancy', 'UEC', 'LumiTech', 'ISO', 'NCR', 'DSR', 'Salik', 'HSE', 'SLA', 'LPO', 'IT'}
URDU = re.compile('[ٹپچڈڑژکگںھہۃیے]')
BANNED = [(r'فلج|Falaj', 'Al Falaj'), (r'غلوبال|جلوبل لينك|قلوبال|جلوبال لنك', 'Arabic brand spelling is جلوبال لينك'),
          (r'Technology Solutions|تكنولوجي سوليوشنز', 'new legal name not applied yet'), (r'\bRs\b|روبية', 'Rs'),
          (r'\bAED\b|درهم', 'no prices on the landing pages'),
          (r'Civic Center|المركز المدني', 'client name is Al Ain Community Center / مركز العين المجتمعي (17 Dec)')]
GLOSSARY = [  # (bad, better) — decided in the 20u / 20x / 20y / 20z / 20al reviews
 ('(تجريبي)', '(نموذج) for sample screens'), ('أي غموض', 'أي إدخال غير واضح'), ('أنظمة تشغيل', 'أنظمة لإدارة العمليات'),
 ('المواعيد الفائتة|مواعيد فائتة', 'التغيّب عن المواعيد'), ('ملف حماية الأجور', 'ملف نظام حماية الأجور (20u)'),
 ('نفس اليوم', 'اليوم نفسه'), ('غرفة خادمة', 'غرفة للعاملة المنزلية'), ('للكراجات', 'لورش ومراكز صيانة السيارات'),
 ('المفارش', 'البياضات'), ('لوحة المديرة', 'لوحة الإدارة'), ('صرف الوصفات', 'pharmacy pages: dispensing stays in the licensed system'),
 ('موعد واحد فائت|توصيلة', 'تفويت موعد / طلب يُسلَّم (20al)'), ('سهلة البحث', 'في متناول البحث (20al)'), ('فقط من تحدد', 'لا يراها إلا من تحدد (20al)')]
NUM = re.compile(r'\d[\d,.:]*\d|\d')
WORDS = {'2': ('ساعتين', 'مرتين', 'يومين'), '3': ('ثلاث',), '4': ('أربع',), '1': ('واحد', 'واحدة')}
def load(name):
    p = os.path.join(S, name, 'content.py'); s = importlib.util.spec_from_file_location('c_' + name.replace('-', '_'), p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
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
def collect(mods):
    items = []
    c = mods['industry-lp'].COMMON; pairs({k: v for k, v in c['en'].items() if k != 'lang'}, {k: v for k, v in c['ar'].items() if k != 'lang'}, 'COMMON', items)
    for name, m in mods.items():
        for slug, d in m.P.items():
            pairs(d['en'], d['ar'], f'{name}:{slug}', items)
            for a, b in (('proof', 'proof_ar'), ('needs_en', 'needs_ar')):
                if d.get(a) or d.get(b): pairs(d.get(a), d.get(b), f'{name}:{slug}.{a}', items)
    return items
def check(mods):
    probs, warns, n = [], [], 0
    P = lambda k, w, m: probs.append(dict(kind=k, where=w, msg=m)); W = lambda k, w, m: warns.append(dict(kind=k, where=w, msg=m))
    for kind, p, x in collect(mods):
        if kind == 'structure': P('structure', p, x); continue
        en, ar = x
        if en == ar and not re.search('[A-Za-z]{3}', en): continue
        n += 1
        t = re.sub(r'<[^>]+>|https?://\S+|[\w.-]+\.(ae|com)\b|\b[\w.]+@[\w.]+', ' ', ar)
        if p.endswith('.title'): t = t.split('|')[0]
        for w in re.findall(r'[A-Za-z][A-Za-z0-9]*', t):
            if w not in ALLOW: P('latin', p, f'Latin word "{w}" in Arabic: {ar[:70]}')
        if re.search(r'[,;?]', re.sub(r'\d,\d', '', t)): P('punctuation', p, f'Latin , ; ? in Arabic: {ar[:70]}')
        if URDU.search(ar): P('urdu', p, ar[:70])
        for rx, why in BANNED:
            if re.search(rx, ar) or re.search(rx, en): P('banned', p, why)
        for bad, good in GLOSSARY:
            if re.search(re.escape(bad) if bad.startswith('(') else bad, ar):
                if not (bad == 'صرف الوصفات' and 'نظام' in ar): P('glossary', p, f'"{bad}" → {good}')
        if ('<em>' in en) != ('<em>' in ar): P('markup', p, '<em> highlight missing in one language')
        en_n = {v.replace(',', '') for v in NUM.findall(re.sub(r'<[^>]+>', '', en))}; ar_n = {v.replace(',', '') for v in NUM.findall(ar)}
        miss = {v for v in en_n - ar_n if not any(w in ar for w in WORDS.get(v, ()))}
        if miss: P('numbers', p, f'EN numbers {sorted(miss)} not in AR: {ar[:70]}')
        if len(en) > 25 and not (0.55 <= len(ar) / len(en) <= 1.6): W('length', p, f'AR/EN length {len(ar)}/{len(en)}')
    return probs, warns, n
def selftest(mods):
    class X: pass
    mm = {}
    for k, v in mods.items():
        o = X(); o.P = copy.deepcopy(v.P); o.COMMON = copy.deepcopy(v.COMMON); mm[k] = o
    a = mm['industry-lp'].P['nurseries']['ar']; a['h1'] = 'أدر حضانتك from one app'                     # latin + markup
    mm['industry-lp-2'].P['logistics']['ar']['lead'] += ' مع غلوبال لينك'                               # banned spelling
    mm['industry-lp-3'].P['laundry']['ar']['tag'] = 'مغاسل, وتنظيف'                                     # punctuation
    mm['industry-lp-4'].P['pest-control']['ar']['caps'][0] = 'شاشة (تجريبي)'                             # glossary
    mm['industry-lp-2'].P['marine']['proof_ar'][1] = ('ISO 9002', 'x')                                    # numbers (20as: contracting lost its figure in 20am)
    mm['industry-lp-2'].P['gyms']['ar']['mods'] = mm['industry-lp-2'].P['gyms']['ar']['mods'][:5]         # structure
    mm['industry-lp-3'].P['events']['ar']['tag'] = 'فعاليات ومعارض کبيرة'                                # Persian kaf
    p, _, _ = check(mm); kinds = {x['kind'] for x in p}
    need = {'latin', 'markup', 'banned', 'punctuation', 'glossary', 'numbers', 'structure', 'urdu'}
    print('selftest:', f'{len(need & kinds)}/{len(need)} injected faults caught', '' if need <= kinds else f'MISSED {need - kinds}')
    return need <= kinds
if __name__ == '__main__':
    mods = {n: load(n) for n in SETS}
    if '--selftest' in sys.argv: sys.exit(0 if selftest(mods) else 1)
    probs, warns, n = check(mods)
    for x in probs: print('PROBLEM', x['kind'], x['where'], '—', x['msg'])
    for x in warns: print('warning', x['kind'], x['where'], '—', x['msg'])
    print(f'{n} EN/AR pairs checked: {len(probs)} problems, {len(warns)} warnings')
    if '--out' in sys.argv:
        o = sys.argv[sys.argv.index('--out') + 1]; os.makedirs(o, exist_ok=True)
        json.dump(dict(pairs=n, problems=probs, warnings=warns), open(o + '/ar-qa.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.exit(1 if probs else 0)
