#!/usr/bin/env python3
"""QA for the social post drafts (phase 2 item 20n).
Checks src/social-jan2027: content.py (captions + image text) and dist/ (images, calendar.csv, captions.md, xlsx).
Usage: python3 qa.py [--json out/report.json]   -> prints problems + warnings, writes dist/QA-REPORT.md + dist/posts.csv
Rules: claude/social-rulebook.md + standing rules + platform limits (Instagram: 5 hashtags per post since Dec 2025,
caption 2,200 chars; LinkedIn: 3,000 chars)."""
import os, re, sys, csv, json, datetime, unicodedata, importlib.util
from collections import Counter

D = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(D + '/../' + (sys.argv[sys.argv.index('--src') + 1] if '--src' in sys.argv else 'social-jan2027'))
DAILY = '--daily' in sys.argv   # sets that post every day (e.g. social-bridge-dec) — weekends allowed
DIST_SRC = SRC + '/dist'
OUTD = D + '/dist' + ('' if SRC.endswith('social-jan2027') else '/' + os.path.basename(SRC)); os.makedirs(OUTD, exist_ok=True)
spec = importlib.util.spec_from_file_location('content', SRC + '/content.py'); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
POSTS = C.POSTS

IG_MAX_TAGS = 5            # Instagram limit announced 18 Dec 2025 (@creators): five hashtags per post / reel
IG_MAX_CHARS = 2200; LI_MAX_CHARS = 3000
LI_TAGS = (3, 6); IG_EMOJI = 3; LI_EMOJI = 1
IG_HOOK = 125              # Instagram feed shows about the first 125 characters before "more"
BANNED = [r'civic\s*cent', r'المركز المدني', r'al\s*falaj', r'الفلج', r'\bdubai\b', r'دبي', r'burj', r'mr\.?\s*cleaner', r'darsgah', r'\bhamdan\b', r'\bRs\.?\s?\d', r'\bPKR\b',
          r'غلوبال', r'جلوبل\b', r'technology solutions', r's\.p\.c', r'revolutionary', r'cutting-edge', r'game-changing', r'best in the uae',
          r'we provide e-invoicing', r'lorem', r'\{\{', r'\[price\]', r'TODO']
# 20ba (20 Dec): Abrar 19 Dec 22:06 - no self-booking; CTA = "Request a free 20-minute online demo" (team confirms, Mon-Thu).
# Standing rule 20 Dec: never name Abrar or call anyone founder in Global Link material.
CTA_BANNED = [r'\bbook(ing)?\b[^.\n]{0,40}\b(demo|call|time|meeting)', r'احجز', r'\{BOOKING_URL\}', r'muhammad\s+abrar', r'\babrar\b',
              r'محمد\s*أبرار', r'أبرار', r'\bfounders?\b', r'مؤسس(?![اةي])']
BANNED += CTA_BANNED
PRICE = r'(AED|د\.إ|درهم|\$|USD)\s?\d|\d[\d,]*\s?(AED|درهم)'
URDU = re.compile('[ٹڈڑںھہےۓ]')
AR_GLOSSARY = [  # (pattern, decided wording)
    (r'(مواقع|شاشات?|بيانات|ورقة) تجريبي', 'نموذجية / نموذج (sample screens and demo sites)'),
    (r'تصدير إلى Excel', 'إكسل in Arabic text'),
    (r'المكتوبة باليد', 'بخط اليد'),
    (r'جاهز(ة)? لمحركات? (البحث|جوجل)', 'جاهز للظهور في جوجل'),
    (r'ملف حماية الأجور', 'ملف نظام حماية الأجور'),
    (r'قيد الاستخدام اليومي', 'يُستخدم يومياً'),
    (r'أنظمة تشغيل', 'أنظمة لإدارة العمليات'),
    (r'شاهده أثناء العمل', 'شاهد النظام وهو يعمل'),
]
CLIENTS_OK = ['UEC', 'CKA', 'Creative Kids Academy', 'Eastwinds', 'LumiTech', 'Al Ain Community Center']
PEOPLE_OK = ['Rizwan Ulhaq', 'Marwa Balasmeh']
NOT_PEOPLE = ['Nursery Director', 'Managing Director', 'Eastwinds Marine']   # quotes approved in the facts bank (LinkedIn only)
UAE_HOLIDAYS_2027 = {datetime.date(2027, 1, 1)}  # 1 Jan in the bridge set is the greeting post (warning only)  # New Year; Ramadan starts ~8 Feb 2027 (outside January)

def emojis(s):
    n = 0
    for ch in s:
        o = ord(ch)
        if (0x1F300 <= o <= 0x1FAFF) or (0x2600 <= o <= 0x27BF) or o in (0x23F1, 0x23F0, 0x231A, 0x2705, 0x2B50): n += 1
    return n

def tags(s): return re.findall(r'#[\w؀-ۿ_]+', s)

def strip_html(s): return re.sub(r'<[^>]+>', '', s or '')

def image_text(p):
    parts = [p.get('tag'), p.get('h'), p.get('sub'), p.get('big'), p.get('foot'), p.get('note'), p.get('quote'), p.get('quote_by')]
    parts += p.get('items', []) + p.get('chips', []) + [a for st in p.get('steps', []) for a in st] + [t for _, t in p.get('tiles', [])]
    return ' '.join(strip_html(x) for x in parts if x)

def latin_words(s): return re.findall(r'[A-Za-z]{3,}', s)

problems, warns, rows = [], [], []
def P(pid, ch, msg): problems.append((pid, ch, msg))
def W(pid, ch, msg): warns.append((pid, ch, msg))

for p in POSTS:
    pid = p['id']
    imgtxt = image_text(p)
    for ch, cap, tg in (('Instagram', p['ig'], p['ig_tags']), ('LinkedIn', p['li'], p['li_tags'])):
        full = cap + '\n\n' + tg
        t = tags(tg); te = tags(cap)
        n = len(full); e = emojis(full)
        if ch == 'Instagram':
            if len(t) + len(te) > IG_MAX_TAGS: P(pid, ch, f'{len(t) + len(te)} hashtags (Instagram allows {IG_MAX_TAGS} per post since Dec 2025)')
            if n > IG_MAX_CHARS: P(pid, ch, f'caption {n} chars > {IG_MAX_CHARS}')
            if e > IG_EMOJI: P(pid, ch, f'{e} emoji > {IG_EMOJI}')
            if re.search(r'https?://|www\.', cap): W(pid, ch, 'URL in an Instagram caption (not clickable)')
            if not re.search(r'link in bio|الرابط في', cap, re.I): W(pid, ch, 'no "link in bio" call to action')
            first = cap.split('\n')[0]
            if len(first) > IG_HOOK: W(pid, ch, f'first line {len(first)} chars — cut off before "more"')
        else:
            if not (LI_TAGS[0] <= len(t) <= LI_TAGS[1]): P(pid, ch, f'{len(t)} hashtags (rulebook 3–6)')
            if n > LI_MAX_CHARS: P(pid, ch, f'caption {n} chars > {LI_MAX_CHARS}')
            if e > LI_EMOJI: P(pid, ch, f'{e} emoji > {LI_EMOJI}')
            if not re.search(r'https://|WhatsApp \+971|\?\s*$', cap.strip()): W(pid, ch, 'no link, WhatsApp or closing question')
        if len(set(x.lower() for x in t)) != len(t): P(pid, ch, 'duplicate hashtag')
        for b in BANNED:
            if re.search(b, full, re.I): P(pid, ch, f'banned term /{b}/')
        if re.search(PRICE, full): P(pid, ch, 'price in caption')
        if URDU.search(full): P(pid, ch, 'Urdu-only letter')
        for name in re.findall(r'— ([A-Z][a-z]+ [A-Z][a-z]+)', cap):
            if name in NOT_PEOPLE: continue
            if name not in PEOPLE_OK: P(pid, ch, f'named person not in the facts bank: {name}')
            if ch == 'Instagram': W(pid, ch, f'named person on Instagram: {name}')
        if p['lang'] == 'ar' and ch == 'Instagram':
            lat = [w for w in latin_words(cap) if w not in ('PDF', 'QR', 'PIN', 'EYFS', 'CKA', 'Connect', 'Excel', 'Creative', 'Kids', 'Academy')]
            if lat: W(pid, ch, 'Latin words in the Arabic caption: ' + ', '.join(sorted(set(lat))))
        if p['lang'] == 'ar' and 'جلوبال لينك' not in full and 'Global Link' not in full and 'global-link.ae' not in full: W(pid, ch, 'brand not named')
        rows.append(dict(post=pid, channel=ch, language=p['lang'], chars=n, hashtags=len(t) + len(te), emoji=e, first_line=len(cap.split('\n')[0])))
    # image text
    for b in BANNED:
        if re.search(b, imgtxt, re.I): P(pid, 'Image', f'banned term /{b}/')
    if re.search(PRICE, imgtxt): P(pid, 'Image', 'price on image')
    if emojis(strip_html(p.get('h', ''))): P(pid, 'Image', 'emoji in the headline')
    if URDU.search(imgtxt): P(pid, 'Image', 'Urdu-only letter')
    if 'من الخيال' in imgtxt + p['ig'] + p['li']: P(pid, 'Image', 'Arabic "من الخيال" reads oddly — use "افتراضيون"/"افتراضية"')
    if 'أكاديمية الأطفال المبدعين' in imgtxt + p['ig'] + p['li']: P(pid, 'Image', 'unofficial Arabic translation of Creative Kids Academy — keep the Latin name')
    # Arabic glossary shared with the landing pages / flyers / sales kit (items 20u-20ac)
    for bad, good in AR_GLOSSARY:
        if re.search(bad, imgtxt + '\n' + p['ig'] + '\n' + p['li']): P(pid, 'Arabic', f'glossary: /{bad}/ → {good}')
    if p['lang'] == 'ar':
        lat = [w for w in latin_words(imgtxt) if w not in ('PDF', 'QR', 'PIN', 'EYFS', 'CKA', 'Connect', 'Excel', 'English', 'global', 'link', 'demo')]
        if lat: W(pid, 'Image', 'Latin words on the Arabic image: ' + ', '.join(sorted(set(lat))))
    if len(p['alt']) > 250: W(pid, 'Alt', f'alt text {len(p["alt"])} chars (keep under ~250)')
    shots = [d[1] for d in p.get('dev', [])]
    sample = any(s.startswith(('ts-', 'cleaning', 'demo-', 'qms-sample', 'marine-', 's-', 'site-checkin', 'payslip-doc', 'mp-', 'nursery')) for s in shots)
    if sample and not p.get('note') and not re.search(r'sample|نموذج', p.get('sub', ''), re.I): P(pid, 'Image', 'sample/demo screens without a label')
    # 17 Dec rule: screens use sample data only — real (blurred) client screens are no longer allowed (item 20au)
    real = [s for s in shots if re.match(r'(uec-|cka-|dsr-laptop|dsr-phone|qms-ncr-phone|qms-compliance|qms-ar-dashboard)', s)]
    if real: P(pid, 'Image', 'real client screen: ' + ', '.join(real))
    if p.get('note') == 'Names hidden': P(pid, 'Image', 'note "Names hidden" belongs to real screens — use a sample note')

# ---- dist files
def fname(p): return f"{p['id']}-{p['theme'].lower().replace(' / ', '-').replace(' ', '-')}.jpg"
from PIL import Image
for p in POSTS:
    f = f'{DIST_SRC}/images/{fname(p)}'
    if not os.path.exists(f): P(p['id'], 'File', 'image missing ' + fname(p)); continue
    im = Image.open(f)
    if im.size != (1080, 1350): P(p['id'], 'File', f'image {im.size}')
    if im.format != 'JPEG' or im.mode != 'RGB': P(p['id'], 'File', f'{im.format} {im.mode}')
    sz = os.path.getsize(f)
    if sz > 8 * 1024 * 1024: P(p['id'], 'File', f'{sz} B > 8 MB')

cal = list(csv.DictReader(open(DIST_SRC + '/calendar.csv', encoding='utf-8-sig')))
if len(cal) != 2 * len(POSTS): P('-', 'Calendar', f'{len(cal)} rows')
byid = {p['id']: p for p in POSTS}
seen = Counter()
for r in cal:
    d = datetime.date.fromisoformat(r['date'])
    if d.weekday() > 4 and not DAILY: P(r['post'], 'Calendar', f'{d} is a weekend')
    if d in UAE_HOLIDAYS_2027: W(r['post'], 'Calendar', f'{d} public holiday')
    if r['time'] != '09:00': P(r['post'], 'Calendar', 'time ' + r['time'])
    seen[(r['post'], r['channel'])] += 1
    p = byid[r['post']]
    want_cap, want_tags = (p['ig'], p['ig_tags']) if r['channel'] == 'Instagram' else (p['li'], p['li_tags'])
    if r['caption'] != want_cap or r['hashtags'] != want_tags: P(r['post'], 'Calendar', f'{r["channel"]} caption/hashtags differ from content.py (rebuild)')
    if r['image'] != fname(p): P(r['post'], 'Calendar', 'image name differs')
for p in POSTS:
    for ch in ('Instagram', 'LinkedIn'):
        if seen[(p['id'], ch)] != 1: P(p['id'], 'Calendar', f'{ch} used {seen[(p["id"], ch)]}×')
days = Counter((r['date'], r['post']) for r in cal)
for (d, pid), n in days.items():
    if n > 1: P(pid, 'Calendar', f'same post on both channels on {d}')
md = open(DIST_SRC + '/captions.md', encoding='utf-8').read()
for p in POSTS:
    if (p['ig'] + '\n\n' + p['ig_tags']) not in md: P(p['id'], 'captions.md', 'Instagram text differs from content.py (rebuild)')
    if (p['li'] + '\n\n' + p['li_tags']) not in md: P(p['id'], 'captions.md', 'LinkedIn text differs from content.py (rebuild)')
try:
    from openpyxl import load_workbook
    import glob; ws = load_workbook(sorted(glob.glob(DIST_SRC + '/Global-Link-Social-*.xlsx'))[0])['Calendar']
    xl = {(r[4], r[3]): (r[9], r[10]) for r in ws.iter_rows(min_row=2, values_only=True)}
    for p in POSTS:
        if xl.get((p['id'], 'Instagram')) != (p['ig'], p['ig_tags']): P(p['id'], 'xlsx', 'Instagram row differs from content.py (rebuild)')
        if xl.get((p['id'], 'LinkedIn')) != (p['li'], p['li_tags']): P(p['id'], 'xlsx', 'LinkedIn row differs from content.py (rebuild)')
except Exception as ex: P('-', 'xlsx', f'cannot read: {ex}')

# ---- report
stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
print(f'{len(problems)} problems, {len(warns)} warnings')
for x in problems: print('P', *x)
for x in warns: print('W', *x)
L = [f'# Social drafts · QA report · src/{os.path.basename(SRC)}', '', f'Run {stamp} · src/social-qa/qa.py over src/{os.path.basename(SRC)} (content.py + dist/).', '',
     f'**{len(problems)} problems · {len(warns)} warnings** · {len(POSTS)} posts · {len(cal)} calendar rows · {len(POSTS)} images', '',
     '## Problems', ''] + ([f'- {a} · {b} · {c}' for a, b, c in problems] or ['- none']) + ['', '## Warnings (review, not blocking)', ''] + \
    ([f'- {a} · {b} · {c}' for a, b, c in warns] or ['- none']) + ['', '## Per caption', '', '| Post | Channel | Lang | Chars | Hashtags | Emoji | First line |', '|---|---|---|---|---|---|---|'] + \
    [f"| {r['post']} | {r['channel']} | {r['language']} | {r['chars']} | {r['hashtags']} | {r['emoji']} | {r['first_line']} |" for r in rows]
open(OUTD + '/QA-RESULTS.md', 'w').write('\n'.join(L) + '\n')
with open(OUTD + '/posts.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
if '--selftest' in sys.argv:
    tests = ['مواقع تجريبية لشركات خيالية', 'تصدير إلى Excel', 'أوراق الدوام المكتوبة باليد', 'جاهز لمحركات البحث',
             'ملف حماية الأجور', 'قيد الاستخدام اليومي', 'أنظمة تشغيل', 'شاهده أثناء العمل']
    ok = sum(1 for t in tests if any(re.search(b, t) for b, _ in AR_GLOSSARY))
    clean = ['مواقع نموذجية لشركات خيالية', 'تصدير إلى إكسل', 'المكتوبة بخط اليد', 'جاهز للظهور في جوجل', 'العرض التجريبي']
    fp = sum(1 for t in clean if any(re.search(b, t) for b, _ in AR_GLOSSARY))
    print(f'selftest glossary: {ok}/{len(tests)} caught, {fp} false positives')
    ct = ['Book a free 20-minute demo: https://global-link.ae', 'Then book a free 20-minute call', 'احجز عرضًا مجانيًا', 'Book your demo — link in bio.',
          'Muhammad Abrar, Lead Developer', 'Our founder built it', 'المؤسس محمد أبرار', '{BOOKING_URL}']
    cc = ['Request a free 20-minute online demo — link in bio.', 'اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة', 'للشركات والمؤسسات', 'مؤسسة تعليمية',
          'Your bookings in one place', 'appointment booking for clinics']
    ok2 = sum(1 for t in ct if any(re.search(b, t, re.I) for b in CTA_BANNED)); fp2 = sum(1 for t in cc if any(re.search(b, t, re.I) for b in CTA_BANNED))
    print(f'selftest CTA / name: {ok2}/{len(ct)} caught, {fp2} false positives')
    sys.exit(0 if ok == len(tests) and fp == 0 and ok2 == len(ct) and fp2 == 0 else 1)
if '--json' in sys.argv: json.dump(dict(problems=problems, warnings=warns), open(sys.argv[sys.argv.index('--json') + 1], 'w'), ensure_ascii=False, indent=1)
sys.exit(1 if problems else 0)
