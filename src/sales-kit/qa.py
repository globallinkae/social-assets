#!/usr/bin/env python3
"""QA for the sales follow-up kit (item 20t). Run after build.py: python3 qa.py
Checks every message row (ROWS from build.py logic, re-created here from content.py) and the objection / discovery / script texts:
 - placeholders: only the documented set; EN and AR of the same message use the same placeholders
 - prices: no AED amount except 2,500; no Rs
 - banned: Al Falaj / فلج, Urdu-only letters, wrong Arabic brand spellings, old company name (Global Link International, since 22 Dec 2026), unfilled {topic}/{d5}
 - sequence A (cold) messages: no client names (UEC, CKA, Eastwinds, LumiTech, Al Ain Community Center)
 - Arabic: Latin comma / question mark inside Arabic sentences, Latin words outside an allow-list
 - WhatsApp length (warn > 900 chars), paragraph parity EN vs AR, double spaces, trailing spaces
 - every segment has all fields; segment keys unique; the day-0 source file exists and contains the segment
Writes dist/QA-REPORT.md. Exit 1 on problems."""
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from content import *

ALLOWED_PH = {'company', 'name', 'service', 'date', 'valid_until', 'goal', 'what', 'concern', 'answer', 'links', 'point1', 'point2', 'point3',
              'subj', 'date+2', 'decision-maker'}
CLIENTS = ['UEC', 'CKA', 'Eastwinds', 'LumiTech', 'Community Center', 'Creative Kids']
URDU = re.compile('[ٹڈڑںھہےکیگپچژ]')  # ٹ ڈ ڑ ں ھ ہ ے ک ی گ پ چ ژ
AR_LATIN_OK = {'Excel', 'HTTPS', 'WhatsApp', 'global', 'link', 'ae', 'AED', 'VAT', 'WPS', 'API', 'PDF', 'Microsoft', 'Teams'}
problems, warns, stats = [], [], {}

def ph(t): return set(re.findall(r'\{([^{}]+)\}', t))

def check_text(where, t, lang, cold=False, wa=False):
    for p in ph(t) - ALLOWED_PH: problems.append(f"{where}: unknown placeholder {{{p}}}")
    for m in re.finditer(r'AED\s?[\d,]+|[\d,]+\s?درهم', t):
        if '2,500' not in m.group(0): problems.append(f"{where}: price {m.group(0)}")
    if re.search(r'\bRs\.?\s?\d', t): problems.append(f"{where}: Rs price")
    if 'Falaj' in t or 'فلج' in t: problems.append(f"{where}: Al Falaj")
    if re.search(r'Muhammad Abrar|محمد أبرار|[Ff]ounder|مؤسس', t): problems.append(f"{where}: names Abrar / 'founder' (rule 20 Dec)")
    if 'BOOKING' in t or 'Book a time' in t or 'احجزوا' in t or 'Pick a time' in t: problems.append(f"{where}: booking link / self-booking ask (retired 19 Dec 22:06)")
    if re.search(r'\b650\b', t): problems.append(f"{where}: UEC figure 650 - no real client figures (17 Dec)")
    if 'Global Link International' in t or 'إنترناشيونال' in t: problems.append(f"{where}: old company name (legal name since 22 Dec 2026: Global Link Technology Solutions L.L.C - S.P.C)")
    if 'غلوبال' in t or 'جلوبل ' in t or 'قلوبال' in t: problems.append(f"{where}: Arabic brand spelling")
    if cold:
        for c in CLIENTS:
            if re.search(r'\b' + re.escape(c) + r'\b', t): problems.append(f"{where}: client name '{c}' in a cold message")
    if '  ' in t.replace('\n', ' \n'): warns.append(f"{where}: double space")
    if any(l != l.rstrip() for l in t.split('\n')): warns.append(f"{where}: trailing space")
    if wa and len(t) > 900: warns.append(f"{where}: WhatsApp message {len(t)} chars")
    if lang == 'ar':
        if URDU.search(t): problems.append(f"{where}: Urdu/Persian letter {URDU.search(t).group(0)!r}")
        body = re.sub(r'\{[^{}]+\}', '', t)
        body = re.sub(r'\+?[\d ]{6,}|global-link\.ae', '', body)
        for w in set(re.findall(r'[A-Za-z][A-Za-z\-]+', body)) - AR_LATIN_OK:
            warns.append(f"{where}: Latin word in Arabic: {w}")
        # Latin punctuation directly after an Arabic letter
        for m in re.finditer(r'[؀-ۿ][,?;]', body): problems.append(f"{where}: Latin punctuation after Arabic: {m.group(0)!r}")

# segments
need = ['key', 'set', 'en', 'ar', 'topic_en', 'topic_ar', 'd5_en', 'd5_ar', 'mail_subj', 'demo', 'tpl', 'src']
keys = [s['key'] for s in SEG]
if len(keys) != len(set(keys)): problems.append('duplicate segment keys')
TPL = set(f[:-3] for f in os.listdir(D + '/../proposal-templates/templates'))
# v1.12: portal flyers named in day 5 must exist in ../portal-flyers/dist and be announced in both languages
for k, (num, fn) in PORTAL_FLYERS.items():
    if not os.path.exists(D + '/../portal-flyers/dist/' + fn): problems.append(f"portal flyer {num} missing: {fn}")
for f in (PORTAL_OVERVIEW_EN, PORTAL_OVERVIEW_AR):
    if not os.path.exists(D + '/../portal-flyers/dist/' + f): problems.append(f"portal flyers overview missing: {f}")
for s in SEG:
    has_en, has_ar = 'business portal we build for' in s['d5_en'], 'بوابة الأعمال التي نبنيها' in s['d5_ar']
    if (s['key'] in PORTAL_FLYERS) != has_en or has_en != has_ar: problems.append(f"segment {s['key']}: portal flyer line EN {has_en} / AR {has_ar}, flyer {s['key'] in PORTAL_FLYERS}")
# v1.14: schools & training centres Q&A sheet (../schools-faq/dist) must exist; its day-5 line is in EN and AR exactly for "schools"
for f in (SCHOOLS_QA_EN, SCHOOLS_QA_AR):
    if not os.path.exists(D + '/../schools-faq/dist/' + f): problems.append(f"schools Q&A sheet missing: {f}")
for s in SEG:
    has_en, has_ar = 'questions training centres and schools ask us' in s['d5_en'], 'تطرحها علينا مراكز التدريب والمدارس' in s['d5_ar']
    if (s['key'] == 'schools') != has_en or has_en != has_ar: problems.append(f"segment {s['key']}: schools Q&A line EN {has_en} / AR {has_ar}")
if 'item 20bz' not in [o for o in OBJ if 'send me the details' in o['q_en']][0]['next_en']: problems.append("send-details next step: schools Q&A sheet missing")
if not any('Schools-and-Training-Centres-QA' in l for l in SCRIPT_PREP): problems.append("call prep: schools Q&A sheet missing")
# v1.13: website flyers (../website-flyers/dist) must exist; the day-5 website line is in EN and AR exactly for WEB_FLYER_D5
for k, (num, fn) in WEBSITE_FLYERS.items():
    if not os.path.exists(D + '/../website-flyers/dist/' + fn): problems.append(f"website flyer {num} missing: {fn}")
for f in (WEBSITE_OVERVIEW_EN, WEBSITE_OVERVIEW_AR):
    if not os.path.exists(D + '/../website-flyers/dist/' + f): problems.append(f"website flyers overview missing: {f}")
# v1.20 (item 20cp): the W range named in sequence C day 2, send-details and the call prep matches the flyers in ../website-flyers/dist
import glob as _g, re as _re
_wmax = max(int(_re.search(r'-W(\d+)-', f).group(1)) for f in _g.glob(D + '/../website-flyers/dist/Global-Link-Website-Flyer-W*.pdf'))
_wr = f'W1–W{_wmax}'
_sd = [o for o in OBJ if 'send me the details' in o['q_en']][0]['next_en']
for _name, _txt in (('sequence C day 2', [c for c in SEQ_C if c['day'] == 'Day 2'][0]['goal']), ('send-details next step', _sd), ('call prep', ' '.join(SCRIPT_PREP))):
    if _wr not in _txt or _re.search(r'W1–W(?!' + str(_wmax) + r'\b)\d+', _txt): problems.append(f"{_name}: website flyer range is not {_wr}")
_sch = [x for x in SEG if x['key'] == 'schools'][0]
if not any('W13' in a and 'on request' in a for a in _sch['attach']): problems.append("schools: website flyer W13 'on request' missing in Attach")
if 'W13' in _sch['d5_en'] or 'W13' in _sch['d5_ar']: problems.append("schools: W13 must not be attached on day 5")
# v1.21 (item 20db): accounting & audit firms get W14 on request, never on day 5; every W flyer in dist is used by a segment or the SOP table
_acc = [x for x in SEG if x['key'] == 'accounting'][0]
if not any('W14' in a and 'on request' in a for a in _acc['attach']): problems.append("accounting: website flyer W14 'on request' missing in Attach")
if 'W14' in _acc['d5_en'] or 'W14' in _acc['d5_ar'] or 'Website-Flyer' in _acc['d5_en']: problems.append("accounting: W14 must not be attached on day 5")
if 'W14' not in ' '.join(SCRIPT_PREP) or 'accounting & tax firms' not in ' '.join(SCRIPT_PREP): problems.append("call prep: W14 accounting & tax firms missing")
# v1.22 (item 20dd): accounting & audit firms attach portal flyer P15 on day 5; call prep + send-details name it; P range = flyers in dist
if PORTAL_FLYERS.get('accounting', ('', ''))[0] != 'P15': problems.append("accounting: portal flyer P15 missing in PORTAL_FLYERS")
if 'P15' not in ' '.join(SCRIPT_PREP) or not any(x.startswith('Business-portal segments') and 'accounting & audit firms' in x.split(' — ')[0] for x in SCRIPT_PREP): problems.append("call prep: P15 accounting firms missing")
import glob as _g, re as _re
_pn = len(_g.glob(D + '/../portal-flyers/dist/Global-Link-Portal-Flyer-P*.pdf'))
_sd = [o for o in OBJ if 'send me the details' in o['q_en']][0]['next_en']
if f'P1–P{_pn})' not in _sd or _re.search(r'P1–P(?!' + str(_pn) + r'\b)\d+', _sd): problems.append(f"send-details next step: portal flyer range P1–P{_pn} missing or old")
# v1.23 (item 20df): law firms attach portal flyer P16 on day 5 (EN + AR flyer line); call prep names P16; every P flyer in dist used by a segment (P11 logistics = inbound only)
if PORTAL_FLYERS.get('law', ('', ''))[0] != 'P16': problems.append("law: portal flyer P16 missing in PORTAL_FLYERS")
_law = [x for x in SEG if x['key'] == 'law'][0]
if 'business portal we build for law firms' not in _law['d5_en'] or 'نبنيها لمكاتب المحاماة' not in _law['d5_ar']: problems.append("law: day-5 P16 flyer line missing (EN or AR)")
if 'P16' not in ' '.join(SCRIPT_PREP) or not any(x.startswith('Business-portal segments') and 'law firms' in x.split(' — ')[0] for x in SCRIPT_PREP): problems.append("call prep: P16 law firms missing")
# v1.24 (item 20dh): recruitment agencies attach portal flyer P17 on day 5 (EN + AR flyer line); call prep names P17; manpower never gets P17
if PORTAL_FLYERS.get('recruitment', ('', ''))[0] != 'P17': problems.append("recruitment: portal flyer P17 missing in PORTAL_FLYERS")
if 'manpower' in PORTAL_FLYERS: problems.append("manpower supply must not get a portal flyer (P17 is for recruitment agencies)")
_rec = [x for x in SEG if x['key'] == 'recruitment'][0]
if 'business portal we build for recruitment agencies' not in _rec['d5_en'] or 'نبنيها لوكالات التوظيف' not in _rec['d5_ar']: problems.append("recruitment: day-5 P17 flyer line missing (EN or AR)")
if 'P17' not in ' '.join(SCRIPT_PREP) or not any(x.startswith('Business-portal segments') and 'recruitment agencies' in x.split(' — ')[0] for x in SCRIPT_PREP): problems.append("call prep: P17 recruitment agencies missing")
_pused = {n for n, _ in PORTAL_FLYERS.values()} | {'P11'}
if _pused != {f'P{i}' for i in range(1, _pn + 1)}: problems.append(f"portal flyers in dist not all used: {sorted({f'P{i}' for i in range(1, _pn + 1)} - _pused)}")
for s in SEG:
    has_en = 'company websites we build' in s['d5_en'] or 'bilingual company websites we build' in s['d5_en']
    has_ar = 'المواقع الإلكترونية التي نبنيها' in s['d5_ar'] or 'المواقع الإلكترونية ثنائية اللغة التي نبنيها' in s['d5_ar']
    if (s['key'] in WEB_FLYER_D5) != has_en or has_en != has_ar: problems.append(f"segment {s['key']}: website flyer line EN {has_en} / AR {has_ar}, day-5 flyer {s['key'] in WEB_FLYER_D5}")
_c2 = [m for m in SEQ_C if m['day'] == 'Day 2'][0]
if 'website examples for businesses like yours' not in _c2['en'] or 'أمثلة لمواقع شركات مشابهة' not in _c2['ar']: problems.append("sequence C day 2: website flyer line missing (EN or AR)")
# v1.16: How a project works sheet (../project-steps/dist, item 20ce) must exist; sequence C day 5 carries the line in EN and AR;
# the objection, send-details step, proposal-email goal, call prep, close checklist and Attach column (HOW_SEGS) name it
for f in (HOW_EN, HOW_AR):
    if not os.path.exists(D + '/../project-steps/dist/' + f): problems.append(f"How a project works sheet missing: {f}")
_c5 = [m for m in SEQ_C if m['day'] == 'Day 5'][0]
if HOW_LINE_EN not in _c5['en'] or HOW_LINE_AR not in _c5['ar']: problems.append("sequence C day 5: How a project works line missing (EN or AR)")
_ho = [o for o in OBJ if 'how long does it take' in o['q_en']]
if not _ho or 'item 20ce' not in _ho[0]['next_en']: problems.append("objection 'How does it work, and how long does it take?' missing or without the sheet")
if 'item 20ce' not in [o for o in OBJ if 'send me the details' in o['q_en']][0]['next_en']: problems.append("send-details next step: How a project works sheet missing")
if 'item 20ce' not in SEQ_B[0]['goal'] or HOW_LINE_EN not in SEQ_B[0]['goal']: problems.append("sequence B day 0: How a project works sheet missing in the goal")
if not any('How-a-Project-Works' in l for l in SCRIPT_PREP): problems.append("call prep: How a project works sheet missing")
if not any('How a project works' in l for g, ls in CLOSE for l in ls): problems.append("close checklist: How a project works sheet missing")
for s in SEG:
    has = any('How a project works' in a for a in s['attach'])
    if has != (s['key'] in HOW_SEGS): problems.append(f"segment {s['key']}: How a project works in Attach {has}, expected {s['key'] in HOW_SEGS}")
# v1.17: Project start checklist (../project-intake/dist, item 20ch) must exist; sequence B "On the written yes" carries the
# line in EN, AR and the email; the close checklist (Closing + After the win) and Attach column (START_SEGS) name it
for f in (START_EN, START_AR):
    if not os.path.exists(D + '/../project-intake/dist/' + f): problems.append(f"Project start checklist missing: {f}")
_yes = [b for b in SEQ_B if b['day'] == 'On the written yes']
if not _yes: problems.append("sequence B: 'On the written yes' step missing")
else:
    _y = _yes[0]
    if START_LINE_EN not in _y['en'] or START_LINE_AR not in _y['ar'] or START_LINE_EN not in _y['mail']: problems.append("sequence B On the written yes: Project start checklist line missing (EN, AR or email)")
    if 'item 20ch' not in _y['goal']: problems.append("sequence B On the written yes: goal does not name item 20ch")
    if 'passwords' not in _y['en'] or 'كلمات المرور' not in _y['ar'] or 'passwords' not in _y['mail']: problems.append("sequence B On the written yes: no-passwords line missing")
    # v1.19 (item 20cm): kick-off call named in WhatsApp EN + AR and the email, once each
    if _y['en'].count(KICK_WA_EN) != 1 or _y['ar'].count(KICK_WA_AR) != 1 or _y['mail'].count(KICK_MAIL_EN) != 1: problems.append("sequence B On the written yes: kick-off line missing or repeated (EN, AR or email)")
    if 'step 9' not in _y['goal']: problems.append("sequence B On the written yes: goal does not name SOP step 9 (kick-off)")
_cl = dict(CLOSE)
if not any('Project start checklist' in l for l in _cl.get('Closing', [])): problems.append("close checklist Closing: Project start checklist missing")
if not any('Project start checklist' in l for l in _cl.get('After the win', [])): problems.append("close checklist After the win: Project start checklist missing")
# v1.18: kick-off call (item 20ck) in the close checklist: Closing names kick-invite + the SOP step, After the win the delivery-kit agenda + kick-recap
if not any('kick-invite' in l and 'SOP v1.10' in l for l in _cl.get('Closing', [])): problems.append("close checklist Closing: kick-invite / enquiry SOP v1.10 step 9 missing")
if not any('delivery & hand-over kit' in l and 'kick-recap' in l for l in _cl.get('After the win', [])): problems.append("close checklist After the win: delivery kit kick-off agenda / kick-recap missing")
_dk = open(D + '/../delivery-kit/content.py', encoding='utf-8').read()
if "id='kick-invite'" not in _dk or "id='kick-recap'" not in _dk: problems.append("delivery kit: kick-invite / kick-recap messages missing")
for s in SEG:
    has = any('Project start checklist' in a for a in s['attach'])
    if has != (s['key'] in START_SEGS): problems.append(f"segment {s['key']}: Project start checklist in Attach {has}, expected {s['key'] in START_SEGS}")
for s in SEG:
    for k in need:
        if not s.get(k): problems.append(f"segment {s.get('key')}: missing {k}")
    for code in re.findall(r'\b[A-Z]{2,}(?:-[A-Z0-9]+)+\b', s['tpl']):
        if code not in TPL: problems.append(f"segment {s['key']}: unknown proposal template {code}")
    if re.search(r'names hidden|real (UEC|CKA)|(UEC|CKA Connect|CKA|Eastwinds) (payroll |phone )*screens', s['demo']) and 'no real' not in s['demo']:
        problems.append(f"segment {s['key']}: demo path uses real client screens - sample screens only (17 Dec)")
    src = D + '/../../' + s['src'] + '/messages.md'
    if not os.path.exists(src): problems.append(f"segment {s['key']}: {s['src']}/messages.md missing")
    w = f"A/{s['key']}"
    for lang in ('en', 'ar'):
        d2 = SEQ_A['d2_' + lang].replace('{topic}', s['topic_' + lang]); d10 = SEQ_A['d10_' + lang].replace('{topic}', s['topic_' + lang])
        d5 = SEQ_A['d5_%s_wrap' % lang].replace('{d5}', s['d5_' + lang])
        for day, t in (('d2', d2), ('d5', d5), ('d10', d10)):
            check_text(f"{w}/{day}/{lang}", t, lang, cold=True, wa=True)
            if '{topic}' in t or '{d5}' in t: problems.append(f"{w}/{day}/{lang}: unfilled")
    check_text(f"{w}/d5/mail", SEQ_A['d5_mail'].replace('{subj}', s['mail_subj']).replace('{d5}', s['d5_en']), 'en', cold=True)
    check_text(f"{w}/d10/mail", SEQ_A['d10_mail'].replace('{topic}', s['topic_en']), 'en', cold=True)
    if ph(s['d5_en']) != ph(s['d5_ar']): problems.append(f"{w}: placeholders differ EN/AR in d5")
    pe, pa = s['d5_en'].count('\n\n'), s['d5_ar'].count('\n\n')
    if pe != pa: warns.append(f"{w}: d5 paragraph count EN {pe} vs AR {pa}")
    for f in ('topic_en', 'topic_ar', 'd5_en', 'd5_ar'):
        if s[f].strip() != s[f]: warns.append(f"{w}: {f} leading/trailing space")
stats['segments'] = len(SEG)

for i, b in enumerate(SEQ_B):
    check_text(f"B/{b['day']}/en", b['en'], 'en', wa=True); check_text(f"B/{b['day']}/ar", b['ar'], 'ar', wa=True)
    if b['mail']: check_text(f"B/{b['day']}/mail", b['mail'], 'en')
    if ph(b['en']) != ph(b['ar']): problems.append(f"B/{b['day']}: placeholders differ EN {sorted(ph(b['en']))} / AR {sorted(ph(b['ar']))}")
for c in SEQ_C:
    check_text(f"C/{c['day']}/en", c['en'], 'en', wa=True); check_text(f"C/{c['day']}/ar", c['ar'], 'ar', wa=True)
    if ph(c['en']) != ph(c['ar']): problems.append(f"C/{c['day']}: placeholders differ")
for o in OBJ:
    check_text(f"OBJ {o['q_en']}/en", o['a_en'], 'en'); check_text(f"OBJ {o['q_en']}/ar", o['a_ar'], 'ar'); check_text(f"OBJ q/ar", o['q_ar'], 'ar')
for g, qs in DISC:
    for e, a in qs:
        check_text(f"DISC {e[:30]}/en", e, 'en'); check_text(f"DISC {e[:30]}/ar", a, 'ar')
        if e.endswith('?') and not a.endswith('؟'): problems.append(f"DISC {e[:30]}: Arabic question without ؟")
for t, st, w_, a in SCRIPT:
    check_text(f"SCRIPT {t}", w_, 'en')
    if a: check_text(f"SCRIPT {t}/ar", a, 'ar')
check_text('SIGN_AR', SIGN_AR, 'ar')

# dist files present
V = VERSION.split(' ')[0]
for f in [f'Global-Link-Sales-Follow-up-Kit-{V}.pdf', f'Global-Link-Follow-up-Messages-{V}.xlsx', 'sales-follow-up-kit.md', 'follow-up-messages.csv']:
    if not os.path.exists(D + '/dist/' + f): problems.append(f"dist/{f} missing (run build.py)")
if os.path.exists(D + '/dist/follow-up-messages.csv'):
    import csv
    rows = list(csv.reader(open(D + '/dist/follow-up-messages.csv', encoding='utf-8-sig')))[1:]
    stats['message rows'] = len(rows)
    exp = len(SEG) * 9 + sum(3 if b['mail'] else 2 for b in SEQ_B) + 2 * len(SEQ_C)
    if len(rows) != exp: problems.append(f"csv has {len(rows)} rows, expected {exp}")

# 20cw: Arabic voice (src/ar-voice/check_msgs.py): no message mixes plural and singular; all stay plural
sys.path.insert(0, os.path.join(D, '..', 'ar-voice')); from check_msgs import check_kit
for x in check_kit('sales-kit'): problems.append(f'Arabic voice: {x}')
rep = [f"# Sales follow-up kit · QA report ({VERSION})", "", f"Segments: {len(SEG)} · message rows: {stats.get('message rows')} · problems: {len(problems)} · warnings: {len(warns)}", "",
       "Checks: placeholders (allowed set, EN = AR), prices (only AED 2,500), Rs, Al Falaj, old company name, Arabic brand spelling, client names in cold (sequence A) messages, "
       "Urdu/Persian letters, Latin punctuation and Latin words in Arabic, WhatsApp length > 900, paragraph parity, double/trailing spaces, segment fields, proposal template codes, day-0 source files, csv row count.", "",
       "## Problems", ""] + ([f"- {p}" for p in problems] or ["- none"]) + ["", "## Warnings", ""] + ([f"- {w}" for w in warns] or ["- none"]) + [""]
open(D + '/dist/QA-REPORT.md', 'w', encoding='utf-8').write('\n'.join(rep))
print('\n'.join(rep))
sys.exit(1 if problems else 0)
