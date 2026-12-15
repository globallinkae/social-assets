# -*- coding: utf-8 -*-
"""Website demo set: Arabic copy QA (phase 2 item 20y). Usage: python3 qa/qa_ar.py [--selftest] [--out DIR]
Checks every EN/AR pair of the 12 sites + the UI strings:
 structure (same keys, same list lengths, no empty AR text) · numbers in EN also in AR (prices, sizes, hours)
 · Latin leftovers in AR (allow-list of codes/brands) · Latin punctuation in AR (, ; ?) · Urdu/Persian letters
 · banned terms (Al Falaj, wrong Arabic brand spelling, Global Link legal names) · glossary (wording decided in reviews)
 · AR much longer/shorter than EN (warning)."""
import os, re, sys, json, copy
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, D)
ALLOW = {'QR', 'LED', 'PPR', 'UPVC', 'IP', 'NGL', 'Teams', 'SharePoint', 'OneDrive', 'B', 'M', 'SSL', 'PDF', 'LPO', 'ISO'}
URDU = re.compile('[ٹپچڈڑژکگںھہۃیے]')
BANNED = [(r'فلج|Falaj', 'Al Falaj'), (r'غلوبال|جلوبل لينك|قلوبال', 'Arabic brand spelling is جلوبال لينك'),
          (r'Technology Solutions|تكنولوجي سوليوشنز', 'new legal name not applied yet'), (r'\bRs\b|روبية', 'Rs')]
GLOSSARY = [  # (bad, better) — decided in the 20y review; stops the old wording coming back
 ('نفس اليوم', 'اليوم نفسه'), ('نفس يوم العمل', 'يوم العمل نفسه'), ('مسعفون', 'موظفون مدرَّبون على الإسعافات الأولية'),
 ('مقاول مباني', 'مقاول مبانٍ'), ('غرفة خادمة', 'غرفة للعاملة المنزلية'), ('مواد عزل', 'مواد منع التسرب (sealants)'),
 ('أعمال حديد', 'أعمال الصلب'), ('عرض سعر مُسعَّر', 'عرض سعر مفصّل'), ('لذوي الإعاقة', 'مهيّأ للكراسي المتحركة'),
 ('درهم /', 'درهماً شهرياً / سنوياً'), ('بيض مسلوق', 'بيض بوشيه (poached)'), ('الشركات النامية', 'الشركات المتنامية'),
 (r'(?<!ال)منطقة الصناعية', 'المنطقة الصناعية'), ('تصريح ضيف', 'دعوة ضيف')]
WORDS = {'6': ('السادسة', 'ست'), '3': ('ثلاث',), '4': ('أربع',), '5': ('خمس',), '10': ('عشر',)}  # numbers the AR copy writes in words
NUM = re.compile(r'\d[\d,.:]*\d|\d')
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
IMGKEY = re.compile(r"\.(img|split_img|kind)$|\.menu_imgs\[|\.gallery\[|\.cards\[\d+\]\[2\]$|\.icon$")
def check(sites, ui):
    probs, warns, rows = [], [], []
    def P(kind, where, msg): probs.append(dict(kind=kind, where=where, msg=msg))
    def W(kind, where, msg): warns.append(dict(kind=kind, where=where, msg=msg))
    items = []
    for s in sites:
        out = []; pairs(s['en'], s['ar'], s['slug'], out); items += out
    out = []; pairs(ui['en'], ui['ar'], 'UI', out); items += out
    for kind, p, x in items:
        if kind == 'structure': P('structure', p, x); continue
        en, ar = x
        if IMGKEY.search(p) or en == ar and not re.search('[A-Za-z]{3}', en): continue   # image keys, shared numbers / codes
        if p.startswith('UI.') and p.split('.')[1] in ('dir', 'other', 'phone', 'mail'): continue
        rows.append((p, len(en), len(ar)))
        t = re.sub(r'<[^>]+>|https?://\S+|[\w.-]+\.(ae|com)\b|\{n\}|\b[\w.]+@[\w.]+', ' ', ar)
        for w in re.findall(r'[A-Za-z][A-Za-z0-9]*', t):
            if w not in ALLOW: P('latin', p, f'Latin word "{w}" in Arabic: {ar[:70]}')
        if re.search(r'[,;?]', re.sub(r'\d,\d', '', t)): P('punctuation', p, f'Latin , ; ? in Arabic: {ar[:70]}')
        if URDU.search(ar): P('urdu', p, ar[:70])
        for rx, why in BANNED:
            if re.search(rx, ar) or re.search(rx, en): P('banned', p, why)
        for bad, good in GLOSSARY:
            if re.search(bad, ar): P('glossary', p, f'"{bad}" → use "{good}"')
        en_n = {n.replace(',', '') for n in NUM.findall(en)}; ar_n = {n.replace(',', '') for n in NUM.findall(ar)}
        miss = {n for n in en_n - ar_n if not any(w in ar for w in WORDS.get(n, ())) and n not in ('1', '2') and not ('24' in ar_n and n == '7')}   # "1 villa"/"2 beds" written in words; 24/7 → على مدار الساعة
        if miss and not (miss <= {'24', '7'} and 'مدار الساعة' in ar): P('numbers', p, f'EN numbers {sorted(miss)} not in AR: {ar[:70]}')
        if len(en) > 25 and not (0.55 <= len(ar) / len(en) <= 1.6): W('length', p, f'AR/EN length {len(ar)}/{len(en)}')
    return probs, warns, rows
def selftest(sites, ui):
    s = copy.deepcopy(sites); u = copy.deepcopy(ui)
    s[0]['ar']['home']['h1'] = 'مكان in the sun'                       # latin
    s[1]['ar']['home']['facts'][0] = ('أرضي + 13', s[1]['ar']['home']['facts'][0][1])   # number G+12 lost
    s[2]['ar']['nav'] = s[2]['ar']['nav'][:3]                          # structure
    s[3]['ar']['home']['lead'] += ' مع غلوبال لينك'                     # banned spelling
    s[4]['ar']['home']['intro_p'] = 'توصيل في نفس اليوم'               # glossary
    s[5]['ar']['home']['h1'] = 'مساحات نظيفة, بلا عناء'                 # punctuation
    s[6]['ar']['home']['kicker'] = 'صالون نسائی'                        # Persian yeh
    p, _, _ = check(s, u); kinds = {x['kind'] for x in p}
    need = {'latin', 'numbers', 'structure', 'banned', 'glossary', 'punctuation', 'urdu'}
    print('selftest:', f'{len(need & kinds)}/{len(need)} injected faults caught', '' if need <= kinds else f'MISSED {need - kinds}')
    return need <= kinds
if __name__ == '__main__':
    from build import SITES, UI
    if '--selftest' in sys.argv: sys.exit(0 if selftest(SITES, UI) else 1)
    probs, warns, rows = check(SITES, UI)
    for x in probs: print('PROBLEM', x['kind'], x['where'], '—', x['msg'])
    for x in warns: print('warning', x['kind'], x['where'], '—', x['msg'])
    print(f'{len(rows)} EN/AR pairs checked: {len(probs)} problems, {len(warns)} warnings')
    if '--out' in sys.argv:
        o = sys.argv[sys.argv.index('--out') + 1]; os.makedirs(o, exist_ok=True)
        json.dump(dict(pairs=len(rows), problems=probs, warnings=warns), open(o + '/ar-qa.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.exit(1 if probs else 0)
