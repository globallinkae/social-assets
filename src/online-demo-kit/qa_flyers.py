"""v1.9 / SOP v1.4 check (item 20bv): portal flyers in the demo kit recaps and the enquiry SOP.
python3 qa_flyers.py [--selftest]  → prints problems; exit 1 if any."""
import os, sys, csv, importlib.util, copy
D = os.path.dirname(os.path.abspath(__file__))
def load(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
kit = load('kit', D + '/content.py'); sop = load('sop2', D + '/../enquiry-sop/content.py'); sk = load('sk', D + '/../sales-kit/content.py')
FD = D + '/../portal-flyers/dist/'

def check(kit_msgs, sop_mod):
    p = []
    files = [f for _, _, _, f in sop_mod.PORTAL_FLYERS]
    if len(files) != 13 or len(set(files)) != 13: p.append('SOP PORTAL_FLYERS must list 13 different files')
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
    csvt = open(D + '/../enquiry-sop/dist/sop-messages.csv', encoding='utf-8-sig').read()
    if 'FLYER-ADD-O' not in csvt: p.append('SOP csv missing FLYER-ADD-O (rebuild?)')
    return p

if '--selftest' in sys.argv:
    caught = 0
    m2 = copy.deepcopy(kit.MESSAGES); [m.update(wa_ar=m['wa_ar'].replace(kit.PORTAL_RECAPS[0]['wa_ar'], '')) for m in m2 if m['key'] == 'thanks-portal']; caught += bool(check(m2, sop))
    m3 = [m for m in copy.deepcopy(kit.MESSAGES) if m['key'] != 'thanks-portal-o']; caught += bool(check(m3, sop))
    import types; s4 = types.SimpleNamespace(**{k: getattr(sop, k) for k in ('PORTAL_FLYERS', 'PORTAL_OVERVIEW_EN', 'PORTAL_OVERVIEW_AR', 'FLYER_ADD', 'FLYER_ADD_O')}); s4.PORTAL_FLYERS = sop.PORTAL_FLYERS[:-1] + [('P13', 'x', 'y', 'Global-Link-Portal-Flyer-P13-missing.pdf')]; caught += bool(check(kit.MESSAGES, s4))
    m5 = copy.deepcopy(kit.MESSAGES); [m.update(wa_en=m['wa_en'] + ' founder') for m in m5 if m['key'] == 'thanks-portal']; caught += bool(check(m5, sop))
    print(f'selftest {caught}/4 faults caught'); sys.exit(0 if caught == 4 else 1)
probs = check(kit.MESSAGES, sop)
print(f'qa_flyers: {len(probs)} problems'); [print(' -', x) for x in probs]; sys.exit(1 if probs else 0)
