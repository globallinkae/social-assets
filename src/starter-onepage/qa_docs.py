#!/usr/bin/env python3
"""Starter kit v1.10 (phase 2 item 20ad): check the kit's own docs against its code.

  python3 qa_docs.py              -> prints the result, writes qa/docs-QA-REPORT.md, exit 1 on problems
  python3 qa_docs.py --zip <kit>  -> also checks that the kit zip carries the current files (byte-identical)
  python3 qa_docs.py --selftest   -> injects faults into copies of the docs and checks each is caught

Checks
  INTAKE.md      business-type list (row 2) names every preset in EN and AR, nothing extra but "other";
                 numbers it promises match the builder (up to 6 photos = hero + about + 4 gallery, up to 6 services,
                 3 points); 13 rows numbered 1..13; never asks for a password / login / username;
                 Arabic column has no Latin words except brand / platform names; Arabic brand spelling.
  DELIVERY-CHECKLIST.md  theme list = themes.py; build / check commands use options build.py really has;
                 check.js usage matches check.js; hero width = validate.py; only price is AED 2,500.
  HANDOVER.md    EN + AR parts, same {placeholders}, no prices / passwords / rounds of changes, Arabic brand spelling.
  README.md      title version = build.py VERSION; preset / theme / sample counts; preset list = presets.py;
                 theme list = themes.py; every file the README lists exists.
"""
import os, re, sys, zipfile, hashlib, importlib.util, tempfile, shutil

D = os.path.dirname(os.path.abspath(__file__))

# preset key -> (English label in INTAKE row 2, Arabic label in INTAKE row 2)
LABELS = {
    'nursery': ('nursery', 'حضانة'), 'clinic': ('clinic', 'عيادة'), 'cleaning': ('cleaning', 'تنظيف'),
    'contracting': ('contracting', 'مقاولات'), 'restaurant': ('restaurant/café', 'مطعم/مقهى'),
    'salon': ('salon', 'صالون'), 'realestate': ('real estate', 'عقارات'), 'trading': ('trading', 'تجارة'),
    'gym': ('gym', 'نادي رياضي'), 'it': ('IT services', 'خدمات تقنية المعلومات'),
    'logistics': ('logistics', 'خدمات لوجستية'), 'marine': ('marine services', 'خدمات بحرية'),
    'garage': ('auto garage', 'ورشة سيارات'), 'fitout': ('interior fit-out', 'تجهيزات داخلية'),
    'events': ('events', 'فعاليات'), 'laundry': ('laundry', 'مغسلة'), 'carrental': ('car rental', 'تأجير سيارات'),
    'security': ('security services', 'خدمات أمنية'),
    'mep': ('AC & MEP maintenance', 'صيانة التكييف والأعمال الكهروميكانيكية'),
    'accounting': ('accounting & tax', 'المحاسبة والضرائب'), 'pest': ('pest control', 'مكافحة الحشرات'),
    'printing': ('printing & signage', 'الطباعة واللوحات الإعلانية'), 'travel': ('travel agency', 'وكالة سفر'),
    'pharmacy': ('pharmacy', 'صيدلية'),
    'catering': ('catering', 'خدمات تموين'), 'engineering': ('engineering consultancy', 'استشارات هندسية'),
    'recruitment': ('recruitment agency', 'وكالة توظيف'), 'law': ('law firm', 'مكتب محاماة'),
    'joinery': ('furniture & joinery', 'نجارة وأثاث'),
}
OTHER = ('other', 'غير ذلك')
# Latin words allowed inside the Arabic column of INTAKE.md
AR_LATIN_OK = {'PNG', 'SVG', 'WhatsApp'}
BAD_AR_BRAND = ['غلوبال', 'جلوبل لينك', 'قلوبال']


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(D, name + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def read(f, docs=None):
    if docs and f in docs: return docs[f]
    return open(os.path.join(D, f), encoding='utf-8').read()


def table_rows(md):
    rows = []
    for line in md.splitlines():
        m = re.match(r'^\|\s*(\d+)\s*\|(.*)\|(.*)\|\s*$', line)
        if m: rows.append((int(m.group(1)), m.group(2).strip(), m.group(3).strip()))
    return rows


def check(docs=None):
    P, W = [], []  # problems, warnings
    presets = load('presets').PRESETS; themes = load('themes').THEMES
    build = read('build.py'); validate = read('validate.py'); checkjs = read('check.js')
    version = re.search(r"^VERSION = '([\d.]+)'", build, re.M).group(1)

    # ---------- INTAKE.md ----------
    intake = read('INTAKE.md', docs); rows = table_rows(intake)
    nums = [r[0] for r in rows]
    if nums != list(range(1, 14)): P.append(f'INTAKE: table rows numbered {nums}, expected 1..13')
    row = {r[0]: r for r in rows}
    if 2 in row:
        def items(cell):
            m = re.search(r'\(([^()]*)\)', cell)
            return [x.strip(' *') for x in re.split(r'[,،]', m.group(1))] if m else []
        en, ar = items(row[2][1]), items(row[2][2])
        for k in presets:
            if k not in LABELS: P.append(f'qa_docs: preset "{k}" has no INTAKE label in LABELS'); continue
            le, la = LABELS[k]
            if le not in en: P.append(f'INTAKE row 2 (EN): business type "{le}" (preset {k}) missing')
            if la not in ar: P.append(f'INTAKE row 2 (AR): business type «{la}» (preset {k}) missing')
        want_en = {LABELS[k][0] for k in presets if k in LABELS} | {OTHER[0]}
        want_ar = {LABELS[k][1] for k in presets if k in LABELS} | {OTHER[1]}
        for x in en:
            if x not in want_en: P.append(f'INTAKE row 2 (EN): "{x}" is not a preset')
        for x in ar:
            if x not in want_ar: P.append(f'INTAKE row 2 (AR): «{x}» is not a preset')
        if len(en) != len(ar): P.append(f'INTAKE row 2: EN lists {len(en)} types, AR {len(ar)}')
    else:
        P.append('INTAKE: row 2 (business type) missing')
    nphotos = 2 + 4  # hero + about + 4 gallery (build.py pads the gallery to 4)
    if 6 in row and not re.search(rf'\b{nphotos}\b', row[6][1]): P.append(f'INTAKE row 6: photo count should be {nphotos} (hero + about + 4 gallery)')
    if 7 in row and '6' not in row[7][1]: P.append('INTAKE row 7: services should be "up to 6" (validate.py LIST_LEN)')
    if 8 in row and not row[8][1].lower().startswith('three'): P.append('INTAKE row 8: should ask for three points (validate.py LIST_LEN points = 3)')
    for n, e, a in rows:
        if re.search(r'\b(login|log-in|username|user name)\b', e, re.I): P.append(f'INTAKE row {n}: asks for a login / username')
        if re.search(r'password', e, re.I) and not re.search(r'no passwords?', e, re.I): P.append(f'INTAKE row {n}: mentions a password without "no passwords"')
        if re.search(r'كلمة المرور|كلمات المرور|كلمة السر', a) and 'دون كلمات مرور' not in a and 'لا نطلب' not in a:
            P.append(f'INTAKE row {n} (AR): mentions a password')
        for w in re.findall(r'[A-Za-z][A-Za-z.&-]*', re.sub(r'\*\*', '', a)):
            if w not in AR_LATIN_OK: P.append(f'INTAKE row {n} (AR): Latin word "{w}"')
        for b in BAD_AR_BRAND:
            if b in a: P.append(f'INTAKE row {n} (AR): brand spelled «{b}» (use جلوبال لينك)')
    for b in BAD_AR_BRAND:
        if b in intake: P.append(f'INTAKE: brand spelled «{b}» (use جلوبال لينك)')
    if 'جلوبال لينك' not in intake: W.append('INTAKE: Arabic note does not name جلوبال لينك')

    # ---------- DELIVERY-CHECKLIST.md ----------
    dc = read('DELIVERY-CHECKLIST.md', docs)
    m = re.search(r'theme \(([^)]*)', dc)
    listed = [t.strip() for t in re.split(r',| — ', m.group(1))] if m else []
    listed = [t for t in listed if re.fullmatch(r'[a-z]+', t)]
    if set(listed) != set(themes): P.append(f'CHECKLIST: themes listed {sorted(listed)} ≠ themes.py {sorted(themes)}')
    for opt in re.findall(r'build\.py (--[a-z-]+)', dc):
        if f"'{opt}'" not in build: P.append(f'CHECKLIST: build.py has no option {opt}')
    for opt in re.findall(r'build\.py (--[a-z-]+)', read('README.md', docs)):
        if f"'{opt}'" not in build: P.append(f'README: build.py has no option {opt}')
    usage = re.search(r'usage: (.*)', checkjs).group(1)
    if 'node check.js http://localhost:8741' not in usage: W.append('check.js usage line changed — re-read the checklist step')
    if 'node check.js http://localhost:8741' not in dc: P.append('CHECKLIST: no check.js step')
    if 'http.server 8741' not in dc: P.append('CHECKLIST: check.js step does not start the local server on port 8741')
    hw = re.search(r'w < (\d+)', validate).group(1)
    if f'{hw} px' not in dc: P.append(f'CHECKLIST: hero width should say {hw} px (validate.py)')
    for amt in re.findall(r'AED\s?([\d,]+)', dc + intake):
        if amt != '2,500': P.append(f'docs: price AED {amt} (only "from AED 2,500" may appear)')
    if re.search(r'Max(imum)? one round', dc, re.I):
        W.append('CHECKLIST says one round of changes; proposal WEB-1P says two — Abrar to decide (see work queue 20v / 20w)')

    # ---------- HANDOVER.md ----------
    ho = read('HANDOVER.md', docs)
    if '## English' not in ho or '## العربية' not in ho: P.append('HANDOVER: needs an English and an Arabic section')
    else:
        en_part = ho.split('## English')[1].split('## العربية')[0]; ar_part = ho.split('## العربية')[1].split('## Notes')[0]
        pe, pa = set(re.findall(r'\{(\w+)\}', en_part)), set(re.findall(r'\{(\w+)\}', ar_part))
        if pe != pa: P.append(f'HANDOVER: placeholders EN {sorted(pe - pa)} / AR {sorted(pa - pe)} differ')
        if 'جلوبال لينك' not in ar_part: P.append('HANDOVER (AR): should name جلوبال لينك')
        if re.search(r'password|كلمة المرور|كلمة السر', en_part + ar_part, re.I): P.append('HANDOVER: message mentions a password')
        if re.search(r'AED|درهم|\d{3,}', en_part + ar_part): P.append('HANDOVER: message carries a price / amount')
        if re.search(r'\b(round|unlimited)\b', en_part, re.I): P.append('HANDOVER: rounds of changes are not decided yet (WEB-1P vs checklist) — leave them out')
        for b in BAD_AR_BRAND:
            if b in ar_part: P.append(f'HANDOVER (AR): brand spelled «{b}»')
    if 'HANDOVER.md' not in dc: P.append('CHECKLIST: hand-over step does not point to HANDOVER.md')

    # ---------- README.md ----------
    rd = read('README.md', docs)
    t = re.match(r'# Starter one-page website kit v([\d.]+)', rd)
    if not t or t.group(1) != version: P.append(f'README: title says v{t.group(1) if t else "?"}, build.py VERSION is {version}')
    nsamples = len([f for f in os.listdir(os.path.join(D, 'samples')) if f.endswith('.json')])
    for pat, want, what in [(r'\*\*(\d+) industry presets\*\*', len(presets), 'presets'), (r'\*\*(\d+) themes\*\*', len(themes), 'themes'),
                            (r'(\d+) sample client files', nsamples, 'sample files'), (r'--samples` \((\d+) sample sites', nsamples, 'sample sites'),
                            (r'the (\d+) themes', len(themes), 'themes (files list)')]:
        m = re.search(pat, rd)
        if not m: P.append(f'README: no "{what}" count found'); continue
        if int(m.group(1)) != want: P.append(f'README: says {m.group(1)} {what}, actual {want}')
    if nsamples != len(presets): W.append(f'{nsamples} sample files for {len(presets)} presets')
    th = re.search(r'\*\*\d+ themes\*\*[^:]*: ([^\n]*)', rd)
    if th:
        named = set(re.findall(r'\b([a-z]+)\b(?: \(v[\d.]+\))?', th.group(1).split('. Any')[0]))
        if named != set(themes): P.append(f'README: theme list {sorted(named)} ≠ themes.py')
    for f in re.findall(r'^- `([^`]+)`', rd, re.M):
        f = f.split()[0].rstrip('/')
        if '*' in f or '<' in f or f == 'qa': continue  # qa/ (test client) is not shipped in the kit zip
        if not os.path.exists(os.path.join(D, f)): P.append(f'README lists `{f}` but it does not exist')
    return P, W, version


def check_zip(zp):
    P = []
    with zipfile.ZipFile(zp) as z:
        names = set(z.namelist())
        for f in ('build.py', 'presets.py', 'themes.py', 'check.js', 'README.md', 'INTAKE.md', 'DELIVERY-CHECKLIST.md',
                  'HANDOVER.md', 'clients/_template.json', 'validate.py', 'qa_presets.py', 'qa_docs.py'):
            n = 'starter-onepage/' + f
            if n not in names: P.append(f'kit zip: {f} missing'); continue
            if hashlib.md5(z.read(n)).hexdigest() != hashlib.md5(open(os.path.join(D, f), 'rb').read()).hexdigest():
                P.append(f'kit zip: {f} differs from the repo copy')
        for f in sorted(os.listdir(os.path.join(D, 'samples'))):
            if 'starter-onepage/samples/' + f not in names: P.append(f'kit zip: samples/{f} missing')
    return P


def selftest():
    faults = [
        ('INTAKE.md', 'furniture & joinery, other', 'other', 'EN preset missing'),
        ('INTAKE.md', 'نجارة وأثاث، غير ذلك', 'غير ذلك', 'AR preset missing'),
        ('INTAKE.md', 'name of their hosting company', 'hosting login of their hosting company', 'asks for login'),
        ('INTAKE.md', 'Up to 6 real photos', 'Up to 8 real photos', 'photo count'),
        ('INTAKE.md', 'جلوبال لينك', 'غلوبال لينك', 'brand spelling'),
        ('INTAKE.md', 'روابط حسابات التواصل', 'روابط Instagram التواصل', 'Latin in Arabic'),
        ('DELIVERY-CHECKLIST.md', ', drive —', ' —', 'theme missing'),
        ('DELIVERY-CHECKLIST.md', 'build.py --check', 'build.py --verify', 'unknown option'),
        ('DELIVERY-CHECKLIST.md', 'AED 2,500', 'AED 1,900', 'price'),
        ('README.md', '**29 industry presets**', '**22 industry presets**', 'preset count'),
        ('HANDOVER.md', 'التجديد: تتجدد الاستضافة لدى {hosting_company}', 'التجديد: تتجدد الاستضافة', 'handover placeholder'),
        ('HANDOVER.md', 'updates in the first year are free.', 'updates in the first year are free (AED 500 a month after that).', 'handover price'),
    ]
    base = {f: read(f) for f in ('INTAKE.md', 'DELIVERY-CHECKLIST.md', 'README.md', 'HANDOVER.md')}
    p0, _, _ = check(base)
    if p0: print('selftest needs a clean start:', p0); return False
    ok = 0
    for f, old, new, what in faults:
        if old not in base[f]: print(f'  skip ({what}): "{old}" not in {f}'); continue
        docs = dict(base); docs[f] = base[f].replace(old, new, 1)
        p, _, _ = check(docs)
        print(f'  {"caught" if p else "MISSED"}: {what}' + (f' → {p[0]}' if p else '')); ok += bool(p)
    print(f'selftest {ok}/{len(faults)}'); return ok == len(faults)


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--selftest' in a: sys.exit(0 if selftest() else 1)
    P, W, version = check()
    if '--zip' in a: P += check_zip(a[a.index('--zip') + 1])
    rep = [f'# Starter kit v{version} · docs QA (qa_docs.py)', '', f'Problems: {len(P)} · warnings: {len(W)}', '']
    rep += [f'- PROBLEM: {x}' for x in P] + [f'- warning: {x}' for x in W]
    os.makedirs(os.path.join(D, 'qa'), exist_ok=True)
    open(os.path.join(D, 'qa', 'docs-QA-REPORT.md'), 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
    print('\n'.join(rep)); sys.exit(1 if P else 0)
