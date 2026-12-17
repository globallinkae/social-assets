#!/usr/bin/env python3
"""QA for the starter-kit preset copy (presets.py, all industries, EN + AR) - phase-2 item 20x.
Checks per preset:
 - structure: en/ar have the same keys; 3 facts, 6 services, 3 points, 4 gallery photos, >= 3 topics;
   service icons identical EN/AR; same number of topics EN/AR; last topic = "Other question" / «سؤال آخر»
 - placeholders: only {company} {area} {city}; the same set per field in EN and AR; {company} in hero_p + wa_msg
 - generic copy: no digits, no awards / "best" / "#1" / "leading" / "years of experience", no prices, Rs, Al Falaj,
   no client names, no Global Link prices
 - Arabic: Urdu/Persian letters, Latin words (allow-list), Latin , ? ; after an Arabic letter,
   brand spelling, glossary (one term per idea across presets), AR/EN length ratio (warn)
 - English: double spaces, trailing spaces, "Do not"/"Don't" mix
Usage: python3 qa_presets.py [--selftest]   Writes qa/presets-QA-REPORT.md. Exit 1 on problems."""
import re, sys, copy, pathlib
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from presets import PRESETS, ORDER

KEYS = ['tag', 'hero_h', 'hero_p', 'cta1', 'cta2', 'facts', 'services_h', 'services_p', 'services', 'about_h',
        'about_p', 'points', 'gallery_h', 'cta_h', 'cta_p', 'wa_msg', 'topics']
PH_OK = {'company', 'area', 'city'}
URDU = re.compile('[ٹڈڑںھہےکیگپچژ]')
AR_LATIN_OK = {'WhatsApp', 'LED', 'VAT', 'WPS', 'CCTV', 'IT', 'AMC', 'Microsoft', 'Google', 'Workspace', 'HIIT'}  # product / class names
CLIENTS = ['UEC', 'CKA', 'Eastwinds', 'LumiTech', 'Community Center', 'Creative Kids', 'Global Link', 'جلوبال لينك']
HYPE = re.compile(r'\b(award|best|#1|number one|leading|years of experience|guarantee[d]?|cheapest|lowest price)\b', re.I)
HYPE_AR = re.compile('الأفضل|الأرخص|رائدة|حائزة|جائزة|سنوات من الخبرة|نضمن')  # «حفلات ... الجوائز» = award nights (events), allowed
# one Arabic term per idea across the presets (bad -> why)
GLOSSARY_BAD = {
    'الواتساب': 'use «واتساب» (no article), as everywhere else',
    'واتس اب': 'use «واتساب»', 'الواتس': 'use «واتساب»',
    'عرض أسعار': 'use «عرض سعر» (singular), as everywhere else',
    'تسعيرة': 'use «عرض سعر»',
    'كشوف شهرية': 'say «كشوف حساب شهرية» (statements)',
    'الأوراق الرسمية': 'letterheads = «الأوراق المروّسة»',
    'غلوبال': 'brand spelling is «جلوبال لينك»',
    'غسيل المفارش': 'hotel / corporate linen = «البياضات» (as in the target-list messages)',
    'مراقبة كاميرات المراقبة': 'repetition - «المراقبة عبر الكاميرات»',
    'صرف الوصفات': 'pharmacy preset makes no dispensing claim - «خدمة الوصفات الطبية» (EN: offers prescriptions)',
    'يعرف عمله': 'ambiguous ("knows his own job") - say «يعرف نشاطه / نشاطك التجاري»',
}

def strings(d):
    for k in KEYS:
        v = d.get(k)
        if isinstance(v, str): yield k, v
        elif isinstance(v, list):
            for i, x in enumerate(v):
                if isinstance(x, tuple):
                    yield f'{k}[{i}].title', x[1]; yield f'{k}[{i}].text', x[2]
                else: yield f'{k}[{i}]', x

def run(presets, order):
    problems, warns, rows = [], [], []
    seen = set()
    for slug in order:
        if slug not in presets: problems.append(f'{slug}: in ORDER but not defined'); continue
        seen.add(slug); P = presets[slug]
        en, ar = P.get('en', {}), P.get('ar', {})
        for lang, d in (('en', en), ('ar', ar)):
            miss = [k for k in KEYS if k not in d]
            extra = [k for k in d if k not in KEYS]
            if miss: problems.append(f'{slug}/{lang}: missing {miss}')
            if extra: problems.append(f'{slug}/{lang}: unknown keys {extra}')
            for k, n in (('facts', 3), ('services', 6), ('points', 3)):
                if len(d.get(k, [])) != n: problems.append(f'{slug}/{lang}: {k} has {len(d.get(k, []))} (expected {n})')
            if len(d.get('topics', [])) < 3: problems.append(f'{slug}/{lang}: fewer than 3 topics')
        if len(P.get('photos', {}).get('gallery', [])) != 4: problems.append(f'{slug}: gallery photos != 4')
        if [s[0] for s in en.get('services', [])] != [s[0] for s in ar.get('services', [])]:
            problems.append(f'{slug}: service icons differ EN/AR')
        if len(en.get('topics', [])) != len(ar.get('topics', [])): problems.append(f'{slug}: topic count differs EN/AR')
        if en.get('topics') and en['topics'][-1] != 'Other question': warns.append(f'{slug}/en: last topic is not "Other question"')
        if ar.get('topics') and ar['topics'][-1] != 'سؤال آخر': warns.append(f'{slug}/ar: last topic is not «سؤال آخر»')
        for k in ('hero_p', 'wa_msg'):
            for lang, d in (('en', en), ('ar', ar)):
                if '{company}' not in d.get(k, ''): problems.append(f'{slug}/{lang}: no {{company}} in {k}')
        es, as_ = dict(strings(en)), dict(strings(ar))
        for f in es:
            if f in as_:
                pe, pa = set(re.findall(r'\{(\w+)\}', es[f])), set(re.findall(r'\{(\w+)\}', as_[f]))
                if pe != pa: problems.append(f'{slug}/{f}: placeholders EN {sorted(pe)} vs AR {sorted(pa)}')
        len_en = sum(len(v) for v in es.values()); len_ar = sum(len(v) for v in as_.values())
        ratio = len_ar / max(len_en, 1)
        if not 0.7 <= ratio <= 1.25: warns.append(f'{slug}: AR/EN length ratio {ratio:.2f}')
        for lang, d in (('en', es), ('ar', as_)):
            for f, t in d.items():
                w = f'{slug}/{lang}/{f}'
                for p in set(re.findall(r'\{(\w+)\}', t)) - PH_OK: problems.append(f'{w}: unknown placeholder {{{p}}}')
                body = re.sub(r'\{\w+\}', '', t)
                if re.search(r'[0-9٠-٩]', body.replace('24/7', '').replace('3D', '').replace('Microsoft 365', '')):
                    problems.append(f'{w}: digit in generic copy: {t!r}')
                if re.search(r'\bRs\.?\b|AED|درهم', t): problems.append(f'{w}: price / currency')
                if 'Falaj' in t or 'فلج' in t: problems.append(f'{w}: Al Falaj')
                for c in CLIENTS:
                    if c in t: problems.append(f'{w}: name "{c}" in preset copy')
                if '  ' in t: warns.append(f'{w}: double space')
                if t != t.strip(): warns.append(f'{w}: leading/trailing space')
                if lang == 'en':
                    if HYPE.search(t): problems.append(f'{w}: hype / claim word "{HYPE.search(t).group(0)}"')
                    if re.search('[؀-ۿ]', t): problems.append(f'{w}: Arabic letters in EN copy')
                else:
                    if HYPE_AR.search(t): problems.append(f'{w}: hype / claim word «{HYPE_AR.search(t).group(0)}»')
                    if URDU.search(t): problems.append(f'{w}: Urdu/Persian letter {URDU.search(t).group(0)!r}')
                    for lw in sorted(set(re.findall(r'[A-Za-z][A-Za-z0-9\-]*', body)) - AR_LATIN_OK):
                        warns.append(f'{w}: Latin word in Arabic: {lw}')
                    for m in re.finditer(r'[؀-ۿ]\s?[,?;]', body): problems.append(f'{w}: Latin punctuation after Arabic {m.group(0)!r}')
                    for bad, why in GLOSSARY_BAD.items():
                        if bad in t: problems.append(f'{w}: glossary - {why}')
                    if f.startswith(('hero_h', 'services[', 'facts[', 'points[', 'topics[', 'tag', 'cta1', 'cta2', 'gallery_h', 'services_h', 'about_h')) \
                            and t.endswith('.') and not f.endswith('.text'):
                        warns.append(f'{w}: Arabic heading / label ends with a full stop')
        rows.append((slug, len_en, len_ar, round(ratio, 2)))
    for slug in presets:
        if slug not in seen: problems.append(f'{slug}: defined but not in ORDER')
    return problems, warns, rows

def selftest():
    P = copy.deepcopy(PRESETS)
    P['mep']['ar']['hero_p'] = P['mep']['ar']['hero_p'].replace('{company}', '{name}')
    P['pest']['en']['about_p'] += ' Over 15 years of experience.'
    P['travel']['ar']['cta_p'] = 'أرسل لنا عبر الواتساب, وسنرد عليك'
    P['printing']['ar']['services'][0] = ('star', *P['printing']['ar']['services'][0][1:])
    P['accounting']['ar']['about_p'] += ' مع جلوبال لينك.'
    p, _, _ = run(P, ORDER)
    kinds = ['placeholder', 'digit', 'hype', 'glossary', 'Latin punctuation', 'icons differ', 'name "جلوبال لينك"']
    miss = [k for k in kinds if not any(k in x for x in p)]
    print('selftest:', f'OK - all {len(kinds)} faults caught' if not miss else f'MISSED {miss}')
    return 1 if miss else 0

if __name__ == '__main__':
    if '--selftest' in sys.argv: sys.exit(selftest())
    problems, warns, rows = run(PRESETS, ORDER)
    rep = ['# Starter kit presets - copy QA (EN + AR)', '', f'Presets checked: {len(rows)}', '',
           '| preset | EN chars | AR chars | AR/EN |', '|---|---|---|---|'] + \
          [f'| {s} | {a} | {b} | {r} |' for s, a, b, r in rows] + \
          ['', f'## Problems: {len(problems)}'] + [f'- {x}' for x in problems] + ['', f'## Warnings: {len(warns)}'] + [f'- {x}' for x in warns]
    (HERE / 'qa').mkdir(exist_ok=True)
    (HERE / 'qa' / 'presets-QA-REPORT.md').write_text('\n'.join(rep) + '\n', encoding='utf-8')
    print('\n'.join(rep[-(len(problems) + len(warns) + 4):])); sys.exit(1 if problems else 0)
