"""v1.9 / SOP v1.4 check (item 20bv): portal flyers in the demo kit recaps and the enquiry SOP.
v1.10 / SOP v1.5 (item 20by): also the company-website flyers W1–W12 + overview.
v1.11 / SOP v1.6 (item 20cb): also the schools & training centres buyer Q&A sheet (recap thanks-school, SOP table row).
v1.12 / SOP v1.7 (item 20cd): portal flyer P14 schools & training centres — 14 files in the SOP table, flyer line in thanks-school.
v1.13 / SOP v1.8 (item 20cg): How a project works sheet — proposal-web message, same files / line as the sales kit v1.16 and SOP HOW-ADD.
v1.14 / SOP v1.9 (item 20cj): Project start checklist — accept-web message, same files / line as the sales kit v1.17; SOP step 8, U3, START-ADD.
v1.15 (item 20cm): kick-off call named in accept-web (KICK_WA_* / KICK_MAIL_*), identical to the sales kit v1.19.
v1.16 / SOP v1.11 (item 20cp): website flyer W13 — the SOP table lists every W flyer in website-flyers/dist, the kit names the full W range.
v1.17 / SOP v1.12 (item 20db): website flyer W14 accounting & tax firms — W14 website vs system rule, 14 industries.
v1.19 / SOP v1.14 (item 20df): portal flyer P16 law firms — law-firm system (P16) vs website (overview) rule, 16 industries.
v1.20 / SOP v1.15 (item 20dh): portal flyer P17 recruitment agencies — recruitment system (P17) vs website (overview) rule, manpower supply keeps the timesheet route, 17 industries.
v1.18 / SOP v1.13 (item 20dd): portal flyer P15 accounting, audit & tax firms — the SOP table lists every P flyer in portal-flyers/dist, the kit names the full P range, W14 vs P15 rule, FLYER-ADD count.
python3 qa_flyers.py [--selftest]  → prints problems; exit 1 if any."""
import os, sys, csv, importlib.util, copy
D = os.path.dirname(os.path.abspath(__file__))
def load(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
kit = load('kit', D + '/content.py'); sop = load('sop2', D + '/../enquiry-sop/content.py'); sk = load('sk', D + '/../sales-kit/content.py')
FD = D + '/../portal-flyers/dist/'
WD = D + '/../website-flyers/dist/'

def check(kit_msgs, sop_mod):
    p = []
    files = [f for _, _, _, f in sop_mod.PORTAL_FLYERS]
    import glob as _g, re as _re
    pdist = sorted(os.path.basename(f) for f in _g.glob(FD + 'Global-Link-Portal-Flyer-P*.pdf'))
    if sorted(set(files)) != pdist or len(files) != len(pdist): p.append(f'SOP PORTAL_FLYERS must list the {len(pdist)} portal flyers in portal-flyers/dist exactly once')
    pr = f'P1–P{len(pdist)}'
    _ksrc = open(D + '/content.py', encoding='utf-8').read().split('REVIEW = [')[0].split('\n', 1)[1]
    if pr not in _ksrc or pr.replace('–', '…') not in _ksrc: p.append('demo kit: portal flyer range ' + pr + ' missing (checklist or thanks-portal)')
    if _re.search(r'P1[–…]P(?!' + str(len(pdist)) + r'\b)\d+', _ksrc): p.append('demo kit: old portal flyer range left')
    if f'{len(pdist)} industries' not in getattr(sop_mod, 'FLYER_ADD', {}).get('when', ''): p.append('SOP FLYER-ADD: industry count wrong')
    for f in files + [sop_mod.PORTAL_OVERVIEW_EN, sop_mod.PORTAL_OVERVIEW_AR]:
        if not os.path.exists(FD + f): p.append('file missing in portal-flyers/dist: ' + f)
    if not {fn for _, fn in sk.PORTAL_FLYERS.values()} <= set(files): p.append('sales kit flyer not in the SOP table')
    for n, e, a, f in sop_mod.PORTAL_FLYERS:
        if not a.strip() or not any('\u0600' <= c <= '\u06ff' for c in a): p.append(f'{n}: Arabic industry name missing')
        if f'-{n}-' not in f: p.append(f'{n}: number does not match file {f}')
    byk = {m['key']: m for m in kit_msgs}
    for r in kit.PORTAL_RECAPS:
        m = byk.get(r['key'])
        if not m: p.append('recap missing: ' + r['key']); continue
        for fld, line in (('wa_en', r['wa_en']), ('wa_ar', r['wa_ar']), ('mail_en', r['ml_en']), ('mail_ar', r['ml_ar'])):
            if m[fld].count(line) != 1: p.append(f"{r['key']} {fld}: flyer line not exactly once")
        if 'two-page sheet' not in m['wa_en'] + m['mail_en'] or 'ورقة من صفحتين' not in m['wa_ar'] + m['mail_ar']: p.append(f"{r['key']}: Q&A sheet line missing")
    for X in (sop_mod.FLYER_ADD, sop_mod.FLYER_ADD_O):
        if not X['en_text'] or not any('\u0600' <= c <= '\u06ff' for c in X['ar_text']): p.append(X['code'] + ': EN/AR text missing')
    for bad in ('{BOOKING_URL}', 'Book a time', 'Muhammad Abrar', 'founder', 'محمد أبرار', 'AED ', 'درهم'):
        if bad in repr([m for m in kit_msgs if m['key'].startswith('thanks-portal')]) + repr(sop_mod.FLYER_ADD) + repr(sop_mod.FLYER_ADD_O):
            p.append('retired / not allowed wording: ' + bad)
    wfiles = [f for _, _, _, f in sop_mod.WEBSITE_FLYERS]
    import glob, re
    wdist = sorted(os.path.basename(f) for f in glob.glob(WD + 'Global-Link-Website-Flyer-W*.pdf'))
    if sorted(set(wfiles)) != wdist or len(wfiles) != len(wdist): p.append(f'SOP WEBSITE_FLYERS must list the {len(wdist)} website flyers in website-flyers/dist exactly once')
    wr = f'W1–W{len(wdist)}'
    ksrc = open(D + '/content.py', encoding='utf-8').read().split('REVIEW = [')[0].split('\n', 1)[1]
    if wr not in ksrc or wr.replace('–', '…') not in ksrc: p.append('demo kit: website flyer range ' + wr + ' missing (checklist or thanks-web-w)')
    if re.search(r'W1[–…]W(?!' + str(len(wdist)) + r'\b)\d+', ksrc): p.append('demo kit: old website flyer range left')
    if not any('W13' in r_ and 'P14' in r_ for r_ in getattr(sop_mod, 'WEB_FLYER_RULES', [])): p.append('SOP: training centre website (W13) vs system (P14) rule missing')
    if not any('W14' in r_ and 'P15' in r_ for r_ in getattr(sop_mod, 'WEB_FLYER_RULES', [])): p.append('SOP: accounting firm website (W14) vs system (P15) rule missing')
    if not any('P16' in r_ and 'website flyers overview' in r_ for r_ in getattr(sop_mod, 'FLYER_RULES', [])): p.append('SOP: law firm system (P16) vs website (overview) rule missing')
    if not any('P17' in r_ and 'website flyers overview' in r_ and 'Manpower supply' in r_ for r_ in getattr(sop_mod, 'FLYER_RULES', [])): p.append('SOP: recruitment system (P17) vs website (overview) / manpower supply rule missing')
    if f'{len(wdist)} industries' not in getattr(sop_mod, 'WEB_FLYER_ADD', {}).get('when', ''): p.append('SOP WEB-FLYER-ADD: industry count wrong')
    for f in wfiles + [sop_mod.WEBSITE_OVERVIEW_EN, sop_mod.WEBSITE_OVERVIEW_AR]:
        if not os.path.exists(WD + f): p.append('file missing in website-flyers/dist: ' + f)
    if not {fn for _, fn in sk.WEBSITE_FLYERS.values()} <= set(wfiles): p.append('sales kit website flyer not in the SOP table')
    for n, e, a, f in sop_mod.WEBSITE_FLYERS:
        if not any('\u0600' <= c <= '\u06ff' for c in a): p.append(f'{n}: Arabic industry name missing')
        if f'-{n}-' not in f: p.append(f'{n}: number does not match file {f}')
    for r in kit.WEB_RECAPS:
        m = byk.get(r['key'])
        if not m: p.append('recap missing: ' + r['key']); continue
        for fld, line in (('wa_en', r['wa_en']), ('wa_ar', r['wa_ar']), ('mail_en', r['ml_en']), ('mail_ar', r['ml_ar'])):
            if m[fld].count(line) != 1: p.append(f"{r['key']} {fld}: website flyer line not exactly once")
        if 'portal flyer' in m['mail_subj_en'] or 'Business-portal' in m['when']: p.append(f"{r['key']}: portal wording left in a website recap")
        if any(x['wa_en'] in m['wa_en'] for x in kit.PORTAL_RECAPS): p.append(f"{r['key']}: portal flyer line in a website recap (one flyer only)")
    for X in (sop_mod.WEB_FLYER_ADD, sop_mod.WEB_FLYER_ADD_O):
        if not X['en_text'] or not any('\u0600' <= c <= '\u06ff' for c in X['ar_text']): p.append(X['code'] + ': EN/AR text missing')
    for bad in ('{BOOKING_URL}', 'Book a time', 'Muhammad Abrar', 'founder', 'محمد أبرار', 'AED ', 'درهم'):
        if bad in repr([m for m in kit_msgs if m['key'].startswith('thanks-web-')]) + repr(sop_mod.WEB_FLYER_ADD) + repr(sop_mod.WEB_FLYER_ADD_O):
            p.append('retired / not allowed wording (website): ' + bad)
    # v1.11 / SOP v1.6: schools & training centres Q&A sheet — files exist, same topic in kit recap, SOP table and sales kit day 5
    SD = D + '/../schools-faq/dist/'
    srow = [q for q in sop_mod.QA_SHEETS if 'Schools-and-Training-Centres' in q['file_en']]
    if len(srow) != 1: p.append('SOP QA_SHEETS: schools & training centres row missing')
    else:
        q = srow[0]
        for f in (q['file_en'], q['file_ar']):
            if not os.path.exists(SD + f): p.append('file missing in schools-faq/dist: ' + f)
        m = byk.get('thanks-school')
        if not m: p.append('recap missing: thanks-school')
        else:
            if q['topic_en'] not in m['wa_en'] or q['topic_en'] not in m['mail_en']: p.append('thanks-school: EN topic differs from the SOP')
            if q['topic_ar'] not in m['wa_ar'] or q['topic_ar'] not in m['mail_ar']: p.append('thanks-school: AR topic differs from the SOP')
            if 'calculator estimate' in m['when']: p.append('thanks-school: calculator line (no calculator for schools)')
            if any(x in repr(m) for x in ('{BOOKING_URL}', 'Book a time', 'Muhammad Abrar', 'founder', 'محمد أبرار', 'AED ', 'درهم')): p.append('thanks-school: retired / not allowed wording')
            F = kit.SCHOOL_FLYER  # v1.12: P14 flyer line exactly once in all four texts, file in the SOP table and the sales kit
            for fld, line in (('wa_en', F['wa_en']), ('wa_ar', F['wa_ar']), ('mail_en', F['ml_en']), ('mail_ar', F['ml_ar'])):
                if m[fld].count(line) != 1: p.append(f'thanks-school {fld}: P14 flyer line not exactly once')
            if F['file'] not in m['when'] or F['file'] not in files: p.append('thanks-school: P14 file not in the when line / SOP table')
            if sk.PORTAL_FLYERS.get('schools', ('', ''))[1] != F['file']: p.append('sales kit schools day 5: P14 flyer differs')
        sk_school = [x for x in sk.SEG if x['key'] == 'schools'][0]
        if q['topic_ar'].replace('أكثر ', '', 1) not in sk_school['d5_ar']: p.append('schools topic (AR) differs from the sales kit day 5')
    if 'schools & training centres Q&A sheet' not in ' '.join(l for _, ls in kit.CHECKLIST for l in ls): p.append('pre-demo checklist: schools sheet missing')
    # v1.13: How a project works sheet (item 20ce)
    HD = D + '/../project-steps/dist/'
    for f in (kit.HOW_EN, kit.HOW_AR):
        if not os.path.exists(HD + f): p.append('How sheet missing in project-steps/dist: ' + f)
    if (kit.HOW_EN, kit.HOW_AR) != (sk.HOW_EN, sk.HOW_AR) or (kit.HOW_LINE_EN, kit.HOW_LINE_AR) != (sk.HOW_LINE_EN, sk.HOW_LINE_AR): p.append('How sheet file / line differs from the sales kit')
    if not hasattr(sop_mod, 'HOW_SHEET') or (sop_mod.HOW_SHEET['file_en'], sop_mod.HOW_SHEET['file_ar']) != (kit.HOW_EN, kit.HOW_AR): p.append('SOP HOW_SHEET missing or different files')
    elif kit.HOW_EN not in sop_mod.HOW_ADD['when']: p.append('SOP HOW-ADD when line: file missing')
    pw = [m for m in kit_msgs if m['key'] == 'proposal-web']
    if len(pw) != 1: p.append('proposal-web message missing')
    else:
        m = pw[0]
        for fld, line in (('wa_en', kit.HOW_LINE_EN), ('mail_en', kit.HOW_LINE_EN), ('wa_ar', kit.HOW_LINE_AR), ('mail_ar', kit.HOW_LINE_AR)):
            if m[fld].count(line) != 1: p.append(f'proposal-web {fld}: How line not exactly once')
        if kit.HOW_EN not in m['when'] or kit.HOW_AR not in m['when']: p.append('proposal-web: file names missing in the when line')
        if any(x in repr(m) for x in ('{BOOKING_URL}', 'Book a time', 'Muhammad Abrar', 'founder', 'محمد أبرار', 'AED ', 'درهم', '%')): p.append('proposal-web: retired / not allowed wording')
        keys = [x['key'] for x in kit_msgs]
        if keys.index('proposal-web') + 1 != keys.index('fu2'): p.append('proposal-web must come straight before fu2')
    if 'How a project works sheet' not in ' '.join(l for _, ls in kit.CHECKLIST for l in ls): p.append('pre-demo checklist: How sheet missing')
    # v1.14: Project start checklist (item 20ch) — accept-web after fu5; SOP step 8 / U3 / START-ADD
    ID = D + '/../project-intake/dist/'
    for f in (kit.START_EN, kit.START_AR):
        if not os.path.exists(ID + f): p.append('Project start checklist missing in project-intake/dist: ' + f)
    if (kit.START_EN, kit.START_AR, kit.START_LINE_EN, kit.START_LINE_AR) != (sk.START_EN, sk.START_AR, sk.START_LINE_EN, sk.START_LINE_AR): p.append('Project start checklist file / line differs from the sales kit')
    if not hasattr(sop_mod, 'START_SHEET') or not hasattr(sop_mod, 'START_ADD') or (sop_mod.START_SHEET['file_en'], sop_mod.START_SHEET['file_ar']) != (kit.START_EN, kit.START_AR): p.append('SOP START_SHEET / START_ADD missing or different files')
    else:
        if kit.START_EN not in sop_mod.START_ADD['when']: p.append('SOP START-ADD when line: file missing')
        if 'passwords' not in sop_mod.START_ADD['en_text'] or 'كلمات المرور' not in sop_mod.START_ADD['ar_text']: p.append('SOP START-ADD: no-passwords line missing')
        if not any(c == 'U3' for c, _, _ in sop_mod.ABRAR_MSGS): p.append('SOP: U3 (written yes) missing')
        if not any(n == '8' and 'START-ADD' in w and 'U3' in w for n, _, w in sop_mod.STEPS): p.append('SOP step 8 (after a written yes) missing')
    aw = [m for m in kit_msgs if m['key'] == 'accept-web']
    if len(aw) != 1: p.append('accept-web message missing')
    else:
        m = aw[0]
        for fld, line in (('wa_en', kit.START_LINE_EN), ('mail_en', kit.START_LINE_EN), ('wa_ar', kit.START_LINE_AR), ('mail_ar', kit.START_LINE_AR)):
            if m[fld].count(line) != 1: p.append(f'accept-web {fld}: checklist line not exactly once')
        for fld, w in (('wa_en', 'passwords'), ('mail_en', 'passwords'), ('wa_ar', 'كلمات المرور'), ('mail_ar', 'كلمات المرور')):
            if w not in m[fld]: p.append(f'accept-web {fld}: no-passwords line missing')
        if kit.START_EN not in m['when'] or kit.START_AR not in m['when']: p.append('accept-web: file names missing in the when line')
        if any(x in repr(m) for x in ('{BOOKING_URL}', 'Book a time', 'Muhammad Abrar', 'founder', 'محمد أبرار', 'AED ', 'درهم', '%')): p.append('accept-web: retired / not allowed wording')
        # v1.15 (item 20cm): kick-off call named once in each field; text identical to the sales kit v1.19
        for fld, line in (('wa_en', kit.KICK_WA_EN), ('wa_ar', kit.KICK_WA_AR), ('mail_en', kit.KICK_MAIL_EN), ('mail_ar', kit.KICK_MAIL_AR)):
            if m[fld].count(line) != 1: p.append(f'accept-web {fld}: kick-off line not exactly once')
        if 'step 9' not in m['when'] or 'kick-invite' not in m['when']: p.append('accept-web when line: SOP step 9 / kick-invite missing')
        if (kit.KICK_WA_EN, kit.KICK_WA_AR, kit.KICK_MAIL_EN, kit.KICK_MAIL_AR) != (sk.KICK_WA_EN, sk.KICK_WA_AR, sk.KICK_MAIL_EN, sk.KICK_MAIL_AR): p.append('kick-off lines differ from the sales kit')
        if 'we will confirm the kick-off date' in m['mail_en']: p.append('accept-web mail_en: old kick-off sentence still there')
        keys = [x['key'] for x in kit_msgs]
        if keys.index('fu5') + 1 != keys.index('accept-web'): p.append('accept-web must come straight after fu5')
    csvt = open(D + '/../enquiry-sop/dist/sop-messages.csv', encoding='utf-8-sig').read()
    if 'FLYER-ADD-O' not in csvt: p.append('SOP csv missing FLYER-ADD-O (rebuild?)')
    if 'WEB-FLYER-ADD-O' not in csvt: p.append('SOP csv missing WEB-FLYER-ADD-O (rebuild?)')
    return p

if '--selftest' in sys.argv:
    caught = 0
    m2 = copy.deepcopy(kit.MESSAGES); [m.update(wa_ar=m['wa_ar'].replace(kit.PORTAL_RECAPS[0]['wa_ar'], '')) for m in m2 if m['key'] == 'thanks-portal']; caught += bool(check(m2, sop))
    m3 = [m for m in copy.deepcopy(kit.MESSAGES) if m['key'] != 'thanks-portal-o']; caught += bool(check(m3, sop))
    import types; s4 = types.SimpleNamespace(**{k: getattr(sop, k) for k in ('PORTAL_FLYERS', 'PORTAL_OVERVIEW_EN', 'PORTAL_OVERVIEW_AR', 'FLYER_ADD', 'FLYER_ADD_O', 'WEBSITE_FLYERS', 'WEBSITE_OVERVIEW_EN', 'WEBSITE_OVERVIEW_AR', 'WEB_FLYER_ADD', 'WEB_FLYER_ADD_O', 'QA_SHEETS')}); s4.PORTAL_FLYERS = sop.PORTAL_FLYERS[:-1] + [('P13', 'x', 'y', 'Global-Link-Portal-Flyer-P13-missing.pdf')]; caught += bool(check(kit.MESSAGES, s4))
    m5 = copy.deepcopy(kit.MESSAGES); [m.update(wa_en=m['wa_en'] + ' founder') for m in m5 if m['key'] == 'thanks-portal']; caught += bool(check(m5, sop))
    m6 = copy.deepcopy(kit.MESSAGES); [m.update(mail_ar=m['mail_ar'].replace(kit.WEB_RECAPS[0]['ml_ar'], '')) for m in m6 if m['key'] == 'thanks-web-w']; caught += bool(check(m6, sop))
    s7 = types.SimpleNamespace(**vars(s4)); s7.PORTAL_FLYERS = sop.PORTAL_FLYERS; s7.WEBSITE_FLYERS = sop.WEBSITE_FLYERS[:-1] + [('W12', 'x', 'y', 'Global-Link-Website-Flyer-W12-missing.pdf')]; caught += bool(check(kit.MESSAGES, s7))
    m8 = copy.deepcopy(kit.MESSAGES); [m.update(wa_en=m['wa_en'] + ' ' + kit.PORTAL_RECAPS[0]['wa_en']) for m in m8 if m['key'] == 'thanks-web-o']; caught += bool(check(m8, sop))
    m9 = copy.deepcopy(kit.MESSAGES); [m.update(wa_ar=m['wa_ar'].replace('مراكز التدريب والمدارس', 'الحضانات')) for m in m9 if m['key'] == 'thanks-school']; caught += bool(check(m9, sop))
    s10 = types.SimpleNamespace(**vars(s4)); s10.PORTAL_FLYERS = sop.PORTAL_FLYERS; s10.QA_SHEETS = sop.QA_SHEETS[:-1]; caught += bool(check(kit.MESSAGES, s10))
    m11 = copy.deepcopy(kit.MESSAGES); [m.update(wa_ar=m['wa_ar'].replace(kit.SCHOOL_FLYER['wa_ar'], '')) for m in m11 if m['key'] == 'thanks-school']; caught += bool(check(m11, sop))
    s12 = types.SimpleNamespace(**vars(s4)); s12.PORTAL_FLYERS = sop.PORTAL_FLYERS[:-1]; caught += bool(check(kit.MESSAGES, s12))
    m13 = copy.deepcopy(kit.MESSAGES); [m.update(mail_ar=m['mail_ar'].replace(kit.HOW_LINE_AR, '')) for m in m13 if m['key'] == 'proposal-web']; caught += bool(check(m13, sop))
    m14 = [m for m in copy.deepcopy(kit.MESSAGES) if m['key'] != 'proposal-web']; caught += bool(check(m14, sop))
    s15 = types.SimpleNamespace(**vars(s4)); s15.PORTAL_FLYERS = sop.PORTAL_FLYERS; caught += bool(check(kit.MESSAGES, s15))  # no HOW_SHEET
    m16 = copy.deepcopy(kit.MESSAGES); [m.update(wa_ar=m['wa_ar'].replace(kit.START_LINE_AR, '')) for m in m16 if m['key'] == 'accept-web']; caught += bool(check(m16, sop))
    m17 = copy.deepcopy(kit.MESSAGES); [m.update(mail_en=m['mail_en'].replace('Please never send passwords', 'Please send')) for m in m17 if m['key'] == 'accept-web']; caught += bool(check(m17, sop))
    s18 = types.SimpleNamespace(**{k: v for k, v in vars(sop).items() if k != 'START_ADD'}); caught += bool(check(kit.MESSAGES, s18))
    s19 = types.SimpleNamespace(**vars(sop)); s19.ABRAR_MSGS = [x for x in sop.ABRAR_MSGS if x[0] != 'U3']; caught += bool(check(kit.MESSAGES, s19))
    m20 = copy.deepcopy(kit.MESSAGES); _a = [m for m in m20 if m['key'] == 'accept-web'][0]; m20.remove(_a); m20.insert(0, _a); caught += bool(check(m20, sop))
    m21 = copy.deepcopy(kit.MESSAGES); [m.update(wa_ar=m['wa_ar'].replace(kit.KICK_WA_AR, '')) for m in m21 if m['key'] == 'accept-web']; caught += bool(check(m21, sop))
    m22 = copy.deepcopy(kit.MESSAGES); [m.update(mail_en=m['mail_en'].replace(kit.KICK_MAIL_EN, 'Once the first payment is received, we will confirm the kick-off date and the one person on your side who approves each stage.')) for m in m22 if m['key'] == 'accept-web']; caught += bool(check(m22, sop))
    m23 = copy.deepcopy(kit.MESSAGES); [m.update(when=m['when'].replace('step 9', 'step')) for m in m23 if m['key'] == 'accept-web']; caught += bool(check(m23, sop))
    s24 = types.SimpleNamespace(**vars(sop)); s24.WEBSITE_FLYERS = sop.WEBSITE_FLYERS[:-1]; caught += bool(check(kit.MESSAGES, s24))  # v1.16: W13 row dropped
    s25 = types.SimpleNamespace(**vars(sop)); s25.WEB_FLYER_RULES = [x for x in sop.WEB_FLYER_RULES if 'W13' not in x]; caught += bool(check(kit.MESSAGES, s25))  # v1.16: W13 / P14 rule dropped
    s26 = types.SimpleNamespace(**vars(sop)); s26.WEB_FLYER_RULES = [x for x in sop.WEB_FLYER_RULES if 'W14' not in x]; caught += bool(check(kit.MESSAGES, s26))  # v1.17: W14 rule + file rule dropped
    s27 = types.SimpleNamespace(**vars(sop)); s27.WEB_FLYER_ADD = dict(sop.WEB_FLYER_ADD, when=sop.WEB_FLYER_ADD['when'].replace('14 industries', '13 industries')); caught += bool(check(kit.MESSAGES, s27))  # v1.17: old count
    s28 = types.SimpleNamespace(**vars(sop)); s28.PORTAL_FLYERS = sop.PORTAL_FLYERS[:-1]; caught += bool(check(kit.MESSAGES, s28))  # v1.18: P15 row dropped
    s29 = types.SimpleNamespace(**vars(sop)); s29.FLYER_ADD = dict(sop.FLYER_ADD, when=sop.FLYER_ADD['when'].replace('17 industries', '14 industries')); caught += bool(check(kit.MESSAGES, s29))  # v1.18: old count
    s30 = types.SimpleNamespace(**vars(sop)); s30.WEB_FLYER_RULES = [x.replace('portal flyer P15', 'the portal flyers overview') for x in sop.WEB_FLYER_RULES]; caught += bool(check(kit.MESSAGES, s30))  # v1.18: accounting system rule back to overview
    s31 = types.SimpleNamespace(**vars(sop)); s31.FLYER_RULES = [x for x in sop.FLYER_RULES if 'P16' not in x]; caught += bool(check(kit.MESSAGES, s31))  # v1.19: law-firm rule dropped
    s32 = types.SimpleNamespace(**vars(sop)); s32.FLYER_ADD = dict(sop.FLYER_ADD, when=sop.FLYER_ADD['when'].replace('17 industries', '15 industries')); caught += bool(check(kit.MESSAGES, s32))  # v1.19: old count
    s33 = types.SimpleNamespace(**vars(sop)); s33.FLYER_RULES = [x for x in sop.FLYER_RULES if 'P17' not in x]; caught += bool(check(kit.MESSAGES, s33))  # v1.20: recruitment rule dropped
    s34 = types.SimpleNamespace(**vars(sop)); s34.FLYER_ADD = dict(sop.FLYER_ADD, when=sop.FLYER_ADD['when'].replace('17 industries', '16 industries')); caught += bool(check(kit.MESSAGES, s34))  # v1.20: old count
    s35 = types.SimpleNamespace(**vars(sop)); s35.PORTAL_FLYERS = sop.PORTAL_FLYERS[:-1]; caught += bool(check(kit.MESSAGES, s35))  # v1.20: P17 row dropped
    print(f'selftest {caught}/34 faults caught'); sys.exit(0 if caught == 34 else 1)
probs = check(kit.MESSAGES, sop)
print(f'qa_flyers: {len(probs)} problems'); [print(' -', x) for x in probs]; sys.exit(1 if probs else 0)
