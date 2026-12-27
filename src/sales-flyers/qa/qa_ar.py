# -*- coding: utf-8 -*-
"""Sales flyers + services overview: Arabic copy QA (phase 2 item 20ab, 15 Dec 2026).
Usage: python3 qa/qa_ar.py [--selftest] [--out DIR]   (run from src/sales-flyers)
Checks every EN/AR pair in content.py (COMMON, the 8 flyers, OV, OV_SERV) and WA_AR:
 structure (same keys / list lengths, no empty AR) · numbers in EN also in AR · Latin leftovers in AR (allow-list)
 · Latin punctuation (, ; ?) · Urdu/Persian letters · banned terms (Al Falaj, wrong Arabic brand spelling, new legal
 name, Rs) · prices (only AED 2,500 on flyer 01 / OV_SERV one-page) · glossary (wording decided in the 20u-20aa
 reviews) · <em> markup kept in h1 · AR much longer/shorter than EN (warning)."""
import os, re, sys, json, copy, importlib.util
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, '..', 'ar-voice')); from ar_voice import plural_you; sys.path.pop(0)   # 20cr one voice
ALLOW = {'PDF', 'SIF', 'PIN', 'WPS', 'QR', 'SSL', 'CKA', 'Connect', 'Al', 'Ain', 'Community', 'Center', 'Eastwinds', 'UEC',
         'LumiTech', 'Search', 'Console', 'Claude', 'API', 'Anthropic', 'QuickBooks', 'Online', 'Google', 'Analytics', 'Global', 'Link', 'International', 'LLC', 'PNG', 'SVG', 'Microsoft', 'Teams'}   # Microsoft Teams: product name (P7, 20 Dec)
URDU = re.compile('[ٹپچڈڑژکگںھہۃیے]')
BANNED = [(r'فلج|Falaj', 'Al Falaj'), (r'Civic Cent|المركز المدني', 'client name is Al Ain Community Center (17 Dec)'), (r'غلوبال|جلوبل لينك|قلوبال|جلوبال لنك', 'Arabic brand spelling is جلوبال لينك'),
          (r'Technology Solutions|تكنولوجي سوليوشنز', 'new legal name not applied yet'), (r'\bRs\b|روبية', 'Rs')]
GLOSSARY = [  # (bad regex, better) — decided in the 20u / 20y / 20z / 20aa reviews and this one
 ('تجريبي', 'نموذجي / (نموذج) for sample screens and demo sites'), ('أنظمة تشغيل', 'أنظمة لإدارة العمليات'),
 ('ملف حماية الأجور', 'ملف نظام حماية الأجور (20u)'), ('قيد الاستخدام', 'يُستخدم يومياً (20z / 20aa)'),
 ('نفس اليوم', 'اليوم نفسه'), ('أثناء العمل', 'شاهد النظام وهو يعمل (20z)'), ('لمحرك جوجل', 'جاهز للظهور في جوجل'),
 ('Excel', 'إكسل (20z)'), ('الشركات النامية', 'الشركات المتنامية (20y)'), ('يقرأه', 'يقرؤه (hamza)'),
 ('المكتوبة باليد', 'المكتوبة بخط اليد'), ('حيّ وجاهز', 'محدَّث دائماً وجاهز')]
NUM = re.compile(r'\d[\d,.:]*\d|\d')
WORDS = {'2': ('ساعتين', 'مرتين', 'يومين'), '4': ('أربع',), '1': ('واحد', 'واحدة', 'الأولى'), '5': ('الخمسة', 'خمس'), '20': ('20',)}
def load():
    s = importlib.util.spec_from_file_location('flyer_content', os.path.join(H, 'content.py'))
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
        if not isinstance(ar, (list, tuple)) or len(ar) != len(en): out.append(('structure', p, 'list length differs')); return
        for i, (a, b) in enumerate(zip(en, ar)): pairs(a, b, f'{p}[{i}]', out)
    elif isinstance(en, str):
        if not isinstance(ar, str) or not ar.strip(): out.append(('structure', p, 'empty AR')); return
        out.append(('pair', p, (en, ar)))
def collect(m):
    items = []
    pairs(m.COMMON['en'], m.COMMON['ar'], 'COMMON', items)
    for f in m.F: pairs(f['en'], f['ar'], 'flyer-' + f['num'], items)
    pairs(m.OV['en'], m.OV['ar'], 'OV', items)
    for k, (te, de, ta, da) in m.OV_SERV.items(): pairs([te, de], [ta, da], 'OV_SERV.' + k, items)
    for f in m.F:
        if f['slug'] not in m.WA_AR: items.append(('structure', 'WA_AR.' + f['slug'], 'missing Arabic QR text'))
        else: items.append(('pair', 'WA_AR.' + f['slug'], (f['wa_text'], m.WA_AR[f['slug']])))
    return items
def check(m):
    probs, warns, n = [], [], 0
    P = lambda k, w, x: probs.append(dict(kind=k, where=w, msg=x)); W = lambda k, w, x: warns.append(dict(kind=k, where=w, msg=x))
    for kind, p, x in collect(m):
        if kind == 'structure': P('structure', p, x); continue
        en, ar = x
        if en == ar and not re.search('[A-Za-z]{3}', en): continue
        n += 1
        t = re.sub(r'<[^>]+>|https?://\S+|[\w.-]+\.(ae|com)\b', ' ', ar)
        for w in re.findall(r'[A-Za-z][A-Za-z0-9]*', t):
            if w not in ALLOW: P('latin', p, f'Latin word "{w}" in Arabic: {ar[:70]}')
        if re.search(r'[,;?]', re.sub(r'\d,\d', '', t)): P('punctuation', p, f'Latin , ; ? in Arabic: {ar[:70]}')
        if URDU.search(ar): P('urdu', p, ar[:70])
        for rx, why in BANNED:
            if re.search(rx, ar) or re.search(rx, en): P('banned', p, why)
        price_ok = p.startswith('flyer-01') or p.startswith('OV_SERV.one-page')
        if re.search(r'\bAED\b|درهم', en + ar) and not (price_ok and re.search(r'2,500', en + ar)): P('price', p, 'only "From AED 2,500" (flyer 01) allowed')
        for bad, good in GLOSSARY:
            if re.search(bad, ar): P('glossary', p, f'"{bad}" → {good}')
        if not p.startswith('WA_AR.'):   # QR texts are the client writing to us
            for w in plural_you(re.sub(r'<[^>]+>', ' ', ar)): P('voice', p, f'plural "you" «{w}» — the flyers use the singular (20cr)')
        if ('<em>' in en) != ('<em>' in ar): P('markup', p, '<em> highlight missing in one language')
        en_n = {v.replace(',', '') for v in NUM.findall(re.sub(r'<[^>]+>', '', en))}; ar_n = {v.replace(',', '') for v in NUM.findall(ar)}
        miss = {v for v in en_n - ar_n if not any(w in ar for w in WORDS.get(v, ()))}
        if miss: P('numbers', p, f'EN numbers {sorted(miss)} not in AR: {ar[:70]}')
        if len(en) > 25 and not (0.55 <= len(ar) / len(en) <= 1.6): W('length', p, f'AR/EN length {len(ar)}/{len(en)}')
    return probs, warns, n
def selftest(m):
    mm = type('M', (), {})(); 
    for k in ('COMMON', 'F', 'OV', 'OV_SERV', 'WA_AR'): setattr(mm, k, copy.deepcopy(getattr(m, k)))
    mm.F[0]['ar']['h1'] = 'موقع from one page'                                  # latin + markup
    mm.F[1]['ar']['lead'] += ' مع غلوبال لينك'                                   # banned spelling
    mm.F[2]['ar']['tag'] = 'ذكاء, وأتمتة'                                          # punctuation
    mm.F[3]['ar']['note'] = 'شاشات تجريبية'                                        # glossary
    mm.F[2]['en']['proof'][0] = ('48 hours', 'x')                                 # numbers (EN number missing in AR)
    mm.F[4]['ar']['feats'] = mm.F[4]['ar']['feats'][:5]                            # structure
    mm.F[5]['ar']['tag'] = 'الجودة کاملة'                                          # Persian kaf
    mm.F[6]['ar']['lead'] += ' بسعر 9,000 درهم'                                    # price
    mm.F[7]['ar']['lead'] += ' أخبرونا عن عملكم.'                                    # voice (20cr)
    p, _, _ = check(mm); kinds = {x['kind'] for x in p}
    need = {'latin', 'markup', 'banned', 'punctuation', 'glossary', 'numbers', 'structure', 'urdu', 'price', 'voice'}
    print('selftest:', f'{len(need & kinds)}/{len(need)} injected faults caught', '' if need <= kinds else f'MISSED {need - kinds}')
    return need <= kinds
if __name__ == '__main__':
    m = load()
    if '--selftest' in sys.argv: sys.exit(0 if selftest(m) else 1)
    probs, warns, n = check(m)
    for x in probs: print('PROBLEM', x['kind'], x['where'], '—', x['msg'])
    for x in warns: print('warning', x['kind'], x['where'], '—', x['msg'])
    print(f'{n} EN/AR pairs checked: {len(probs)} problems, {len(warns)} warnings')
    if '--out' in sys.argv:
        o = sys.argv[sys.argv.index('--out') + 1]; os.makedirs(o, exist_ok=True)
        json.dump(dict(pairs=n, problems=probs, warnings=warns), open(os.path.join(o, 'ar-qa.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.exit(1 if probs else 0)
