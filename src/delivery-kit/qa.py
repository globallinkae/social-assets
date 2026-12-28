#!/usr/bin/env python3
"""QA for the delivery & hand-over kit. python3 qa.py  |  python3 qa.py --selftest
Checks every EN/AR message pair in content.py:
 - placeholders: only those in PLACEHOLDERS; EN and AR use the same set
 - no prices (AED / درهم / Rs), no Al Falaj, no new legal name, no client names, no change-round counts
 - no password / PIN / code ever handed over in the message itself (only "in person" / "privately" wording)
 - Arabic: brand spelling جلوبال لينك, Urdu/Persian letters, Latin words outside an allow-list, Latin ? ; , inside Arabic
 - every number in EN also appears in AR; same number of list lines; WhatsApp length (warn > 1,000 chars)
 - glossary shared with the sales kit / landing pages
 - structure: every system has welcome EN+AR, training, checks; PRODUCTS keys match SYS keys
Writes dist/QA-REPORT.md. Exit 1 on problems."""
import os, re, sys, copy, importlib
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
CLIENTS = ['UEC', 'CKA', 'Eastwinds', 'LumiTech', 'Community Center', 'AACC', 'Creative Kids']
URDU = re.compile('[ٹڈڑںھہےکیگپچژ]')
AR_LATIN_OK = {'https', 'portal_url', 'test_url', 'domain', 'Google', 'Search', 'Console', 'Analytics', 'Business', 'Profile', 'PIN', 'ISO', 'WhatsApp', 'Microsoft', 'Teams'}
GLOSSARY = [('ملف حماية الأجور', 'ملف نظام حماية الأجور'), ('Excel', 'إكسل'), ('لمحرك جوجل', 'جاهز للظهور في جوجل'), ('غلوبال', 'جلوبال'),
            ('أنظمة تشغيل', 'أنظمة لإدارة العمليات'), ('نفس اليوم', 'اليوم نفسه'), ('المكتوبة باليد', 'المكتوبة بخط اليد'), ('يقرأه', 'يقرؤه'),
            ('تجده فرق', 'يجده فريق'), ('أي ملاحظة', 'أي شيء غير صحيح'), ('إصلاح الأخطاء المجانية', 'الإصلاح المجاني للأخطاء'),
            ('يكون هاتفك في الموقع', 'أن تكون في موقع العمل')]
SECRET = re.compile(r'(password|PIN|code|كلمة المرور|كلمات المرور|رمز)', re.I)
SAFE = re.compile(r'(in person|privately|sets? their own|never|do not|not send|شخصياً|بشكل خاص|يختار كل شخص|عدم|لا تشارك)', re.I)

def pairs(c):
    out = [(f"KICK_MSG.{m['id']}", m['en'], m['ar']) for m in c.KICK_MSG]
    out += [(f"WEB_MSG.{m['id']}", m['en'], m['ar']) for m in c.WEB_MSG]
    out += [(f"SYS_MSG.{m['id']}", m['en'], m['ar']) for m in c.SYS_MSG]
    out += [(f"SYS.{s['key']}.welcome", s['welcome_en'], s['welcome_ar']) for s in c.SYS]
    out += [(f"SYS.{s['key']}.system", s['system_en'], s['system_ar']) for s in c.SYS]
    out += [(f"SYS.{s['key']}.users", s['users_en'], s['users_ar']) for s in c.SYS]
    out += [(f"PRODUCTS.{p['key']}", p['en'], p['ar']) for p in c.PRODUCTS]
    return out

def check(c):
    P, W = [], []
    ph = lambda t: set(re.findall(r'\{([a-z_0-9+]+)\}', t))
    keys = set(c.PLACEHOLDERS)
    for where, en, ar in pairs(c):
        if ph(en) != ph(ar): P.append((where, 'placeholders', f'EN {sorted(ph(en))} vs AR {sorted(ph(ar))}'))
        for x in (ph(en) | ph(ar)) - keys: P.append((where, 'placeholders', f'unknown {{{x}}}'))
        for t, L in ((en, 'en'), (ar, 'ar')):
            if re.search(r'AED\s?\d|\d[\d,]*\s?درهم|\bRs\.?\s?\d', t): P.append((where, 'price', L))
            if 'Falaj' in t or 'فلج' in t: P.append((where, 'banned', 'Al Falaj'))
            if 'Technology Solutions' in t or 'S.P.C' in t: P.append((where, 'banned', 'new legal name'))
            for cl in CLIENTS:
                if re.search(r'\b' + re.escape(cl) + r'\b', t): P.append((where, 'client name', cl))
            if re.search(r'\b(one|two|three|four|\d)\s+rounds?\b|جولت', t, re.I): P.append((where, 'rounds', 'number of change rounds stated'))
            for line in t.split('\n'):
                if SECRET.search(line) and re.search(r'[:=]\s*\S*\d{3,}', line): P.append((where, 'secret', line.strip()[:60]))
                if SECRET.search(line) and not SAFE.search(line) and 'PIN' not in where and 'system' not in where:
                    if re.search(r'(your|كلمة المرور الخاصة|رمز PIN الخاص)', line, re.I) and not SAFE.search(line):
                        W.append((where, 'secret wording', line.strip()[:70]))
            if len(t) > 1000: W.append((where, 'length', f'{L} {len(t)} chars'))
            if '  ' in t: W.append((where, 'spacing', f'{L} double space'))
        if 'غلوبال' in ar or ('Global Link' in ar): P.append((where, 'brand', 'Arabic must use جلوبال لينك'))
        if URDU.search(ar): P.append((where, 'urdu', URDU.search(ar).group(0)))
        bare = re.sub(r'\{[^}]*\}|https?://\S+|[\w.-]+@[\w.-]+\w', '', ar)
        for w in re.findall(r'[A-Za-z][A-Za-z_]+', bare):
            if w not in AR_LATIN_OK: P.append((where, 'latin', w))
        for sent in re.split(r'\n', bare):
            if re.search(r'[؀-ۿ][^\n]*[?;]', sent) or re.search(r'[؀-ۿ] ?,', sent): P.append((where, 'punctuation', sent.strip()[:50]))
        for bad, good in GLOSSARY:
            if bad in ar: P.append((where, 'glossary', f'{bad} → {good}'))
        nen = re.findall(r'\d+', re.sub(r'\{[^}]*\}|https?://\S+', '', en)); nar = re.findall(r'\d+', re.sub(r'\{[^}]*\}|https?://\S+', '', ar))
        for n in nen:
            if n not in nar: P.append((where, 'numbers', f'{n} missing in AR'))
        le = len([l for l in en.split('\n') if re.match(r'\s*(-|\d\.)', l)]); la = len([l for l in ar.split('\n') if re.match(r'\s*(-|\d\.)', l)])
        if le != la: P.append((where, 'structure', f'list lines EN {le} vs AR {la}'))
    for k, t, rows in c.KICK_AGENDA:
        for a, b, x in rows:
            if re.search(r'AED\s?\d|Falaj|Technology Solutions', x): P.append((f'KICK_AGENDA.{k}', 'banned', b))
    if {p['key'] for p in c.PRODUCTS} != {s['key'] for s in c.SYS} | {'web'}: P.append(('PRODUCTS', 'structure', 'keys differ from SYS'))
    for s in c.SYS:
        if not s['train'] or not s['check']: P.append((f"SYS.{s['key']}", 'structure', 'missing training or checks'))
    # 20cw: Arabic voice (src/ar-voice/check_msgs.py) — mixed plural/singular, or singular outside the welcome texts
    sys.path.insert(0, os.path.join(D, '..', 'ar-voice')); from check_msgs import check_kit
    for x in check_kit('delivery-kit', c): P.append((x.split()[2].split(':')[0], 'voice', x))
    return P, W

def selftest():
    import content as base
    faults = {
        'price': lambda c: c.WEB_MSG[0].__setitem__('en', c.WEB_MSG[0]['en'] + ' AED 9,500'),
        'placeholders': lambda c: c.SYS_MSG[0].__setitem__('ar', c.SYS_MSG[0]['ar'].replace('{test_until}', 'قريباً')),
        'client name': lambda c: c.WEB_MSG[3].__setitem__('en', c.WEB_MSG[3]['en'] + ' Like UEC.'),
        'brand': lambda c: c.WEB_MSG[1].__setitem__('ar', c.WEB_MSG[1]['ar'].replace('جلوبال لينك', 'غلوبال لينك')),
        'latin': lambda c: c.SYS[0].__setitem__('welcome_ar', c.SYS[0]['welcome_ar'] + ' payslip'),
        'numbers': lambda c: c.SYS_MSG[1].__setitem__('ar', c.SYS_MSG[1]['ar'].replace('60 يوماً', 'ستين يوماً')),
        'rounds': lambda c: c.WEB_MSG[1].__setitem__('en', c.WEB_MSG[1]['en'] + ' Two rounds of changes are included.'),
        'secret': lambda c: c.SYS[0].__setitem__('welcome_en', c.SYS[0]['welcome_en'] + '\nYour PIN: 4821'),
        'urdu': lambda c: c.SYS[1].__setitem__('welcome_ar', c.SYS[1]['welcome_ar'].replace('ك', 'ک', 1)),
        'glossary': lambda c: c.KICK_MSG[0].__setitem__('ar', c.KICK_MSG[0]['ar'] + ' غلوبال'),
        'banned': lambda c: c.KICK_AGENDA[0][2].__setitem__(0, ('0–3', 'x', 'Price AED 2500')),
        'voice': lambda c: c.SYS_MSG[0].__setitem__('ar', c.SYS_MSG[0]['ar'] + ' وسنرسل إليك الرابط.'),
        'structure': lambda c: c.SYS_MSG[0].__setitem__('ar', c.SYS_MSG[0]['ar'].replace('- تجربة', 'تجربة', 1)),
    }
    ok = 0
    for kind, f in faults.items():
        c = importlib.reload(base); f(c)
        if any(k == kind for _, k, _ in check(c)[0]): ok += 1
        else: print('NOT caught:', kind)
    importlib.reload(base)
    print(f'selftest {ok}/{len(faults)}'); return ok == len(faults)

if __name__ == '__main__':
    if '--selftest' in sys.argv: sys.exit(0 if selftest() else 1)
    import content
    P, W = check(content)
    n = len(pairs(content))
    rep = [f"# Delivery & hand-over kit · QA ({content.VERSION})", "", f"{n} EN/AR pairs checked. **{len(P)} problems, {len(W)} warnings.**", ""]
    rep += [f"- PROBLEM {w} · {k} · {m}" for w, k, m in P] + [f"- warning {w} · {k} · {m}" for w, k, m in W]
    os.makedirs(D + '/dist', exist_ok=True); open(D + '/dist/QA-REPORT.md', 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
    print('\n'.join(rep)); sys.exit(1 if P else 0)
