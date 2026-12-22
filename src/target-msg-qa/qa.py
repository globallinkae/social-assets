#!/usr/bin/env python3
"""QA for the first-message drafts of target client lists sets 1-5 (phase-2 item 20u).
Reads src/target-lists*/messages.md (drafts only - no prospect data) and checks:
 - structure: every segment has WhatsApp (EN), WhatsApp (AR), Email (EN); email has a Subject line
 - placeholders: only {company} and {hook}; WhatsApp EN and AR use the same set; {hook} only in emails
 - sign-off: WhatsApp ends with the short sign-off, email with name + legal name + phone + website
 - prices: no AED amount except 2,500, no Rs; no Al Falaj; no old company name (Global Link International); Arabic brand spelling (جلوبال لينك)
 - cold messages: no client names (UEC, CKA, Eastwinds, LumiTech, Al Ain Community Center, Creative Kids)
 - no UEC figure ("650 staff in under 2 hours") in any WhatsApp message (rule 17 Dec: no real client figures; 20ao)
 - opt-out line present in EN and AR WhatsApp ("won't message again" / «لن أراسلكم مجدداً»)
 - Arabic: Urdu/Persian letters, Latin words outside an allow-list, Latin , ? ; after an Arabic letter,
   glossary (one term per idea across all sets): «ملف نظام حماية الأجور», «كشوف الدوام» (not جداول الدوام)
 - WhatsApp length (warn > 900 chars), double / trailing spaces
Usage: python3 qa.py [--selftest]   Writes dist/QA-REPORT.md and dist/messages-check.csv. Exit 1 on problems."""
import csv, os, re, sys, pathlib
HERE = pathlib.Path(__file__).parent; SRC = HERE.parent
SETS = [('Set 1', 'target-lists'), ('Set 2', 'target-lists-2'), ('Set 3', 'target-lists-3'), ('Set 4', 'target-lists-4'), ('Set 5', 'target-lists-5')]
CLIENTS = ['UEC', 'CKA', 'Eastwinds', 'LumiTech', 'Community Center', 'Creative Kids']
URDU = re.compile('[ٹڈڑںھہےکیگپچژ]')
AR_LATIN_OK = {'WhatsApp', 'AED', 'VAT', 'WPS', 'Excel', 'Microsoft', 'Teams'}
GLOSSARY_BAD = {'ملف حماية الأجور': 'use «ملف نظام حماية الأجور»', 'جداول الدوام': 'use «كشوف الدوام»',
                'جدول دوام': 'use «كشف دوام»', 'أنظمة تشغيل': '«أنظمة تشغيل» reads as "operating systems"'}
KINDS = ['WhatsApp (EN)', 'WhatsApp (AR)', 'Email (EN)']

def parse(md):
    segs = []
    for sec in re.split(r'\n## ', md)[1:]:
        title = sec.split('\n', 1)[0].strip()
        if not re.match(r'\d+\. ', title): continue
        blocks = {}
        for k in KINDS:
            m = re.search(r'### ' + re.escape(k) + r'\n(.*?)(?=\n### |\n---|\Z)', sec, re.S)
            if m: blocks[k] = m.group(1).strip('\n')
        segs.append((title, blocks))
    return segs

def run(texts):
    problems, warns, rows = [], [], []
    for setname, md in texts:
        segs = parse(md)
        exp = 4 if setname == 'Set 1' else 6
        if len(segs) != exp: problems.append(f"{setname}: {len(segs)} segments (expected {exp})")
        if not re.search(r'\(v1\.\d', md): warns.append(f"{setname}: no version in title")
        for title, b in segs:
            w0 = f"{setname} / {title}"
            for k in KINDS:
                if k not in b: problems.append(f"{w0}: missing {k}")
            for k, t in b.items():
                w = f"{w0} / {k}"; ar = k.endswith('(AR)'); wa = k.startswith('WhatsApp')
                ph = set(re.findall(r'\{([^{}]+)\}', t))
                for p in ph - {'company', 'hook'}: problems.append(f"{w}: unknown placeholder {{{p}}}")
                if wa and 'hook' in ph: problems.append(f"{w}: {{hook}} in a WhatsApp message")
                if 'company' not in ph: problems.append(f"{w}: no {{company}}")
                for m in re.finditer(r'AED\s?[\d,]+|[\d,]+\s?درهم', t):
                    if '2,500' not in m.group(0): problems.append(f"{w}: price {m.group(0)}")
                if re.search(r'\bRs\.?\s?\d', t): problems.append(f"{w}: Rs price")
                if 'Falaj' in t or 'فلج' in t: problems.append(f"{w}: Al Falaj")
                if 'Global Link International' in t or 'إنترناشيونال' in t: problems.append(f"{w}: old company name (legal name since 22 Dec 2026: Global Link Technology Solutions)")
                if re.search('غلوبال|قلوبال|جلوبل ', t): problems.append(f"{w}: Arabic brand spelling")
                for c in CLIENTS:
                    if re.search(r'\b' + re.escape(c) + r'\b', t): problems.append(f"{w}: client name '{c}' in a cold message")
                if '  ' in t: warns.append(f"{w}: double space")
                if re.search(r'Muhammad Abrar|محمد أبرار|[Ff]ounder|مؤسس', t): problems.append(f"{w}: names Abrar / 'founder' (rule 20 Dec)")
                if 'BOOKING' in t or 'Book a time' in t or 'احجزوا' in t or re.search(r'[Cc]ould we book', t): problems.append(f"{w}: booking link / self-booking ask (retired 19 Dec 22:06)")
                if ('20-minute' in t or '20 دقيقة' in t) and not ('Monday to Thursday' in t or 'من الإثنين إلى الخميس' in t): problems.append(f"{w}: demo ask without Monday-Thursday")
                if any(l != l.rstrip() for l in t.split('\n')): warns.append(f"{w}: trailing space")
                if wa:
                    last = t.strip().split('\n')[-1]
                    if not (last.startswith('Global Link team · ') or last.startswith('فريق جلوبال لينك · ')):
                        problems.append(f"{w}: sign-off missing")
                    if len(t) > 900: warns.append(f"{w}: {len(t)} chars")
                    optout = 'لن نراسلكم مجدداً' if ar else "won't message again"
                    if optout not in t: problems.append(f"{w}: opt-out line missing")
                else:
                    if not t.startswith('Subject: '): problems.append(f"{w}: no Subject line")
                    for s in ['Global Link team', 'Global Link Technology Solutions', '+971 50 524 2292', 'global-link.ae']:
                        if s not in t: problems.append(f"{w}: signature lacks {s}")
                if ar:
                    if URDU.search(t): problems.append(f"{w}: Urdu/Persian letter {URDU.search(t).group(0)!r}")
                    body = re.sub(r'\{[^{}]+\}|global-link\.ae', '', t)
                    for lw in sorted(set(re.findall(r'[A-Za-z][A-Za-z\-]+', body)) - AR_LATIN_OK):
                        warns.append(f"{w}: Latin word in Arabic: {lw}")
                    for m in re.finditer(r'[؀-ۿ][,?;]', body): problems.append(f"{w}: Latin punctuation after Arabic {m.group(0)!r}")
                    for bad, why in GLOSSARY_BAD.items():
                        if bad in t: problems.append(f"{w}: glossary - {why}")
                rows.append(dict(set=setname, segment=title, kind=k, chars=len(t), placeholders=' '.join(sorted(ph))))
            en, arb = b.get('WhatsApp (EN)', ''), b.get('WhatsApp (AR)', '')
            if re.search(r'\b650\b|ساعتين', en + arb): problems.append(f"{w0}: UEC figure (650 staff / under 2 hours) - no real client figures (17 Dec)")
            if set(re.findall(r'\{([^{}]+)\}', en)) != set(re.findall(r'\{([^{}]+)\}', arb)):
                problems.append(f"{w0}: EN / AR WhatsApp placeholders differ")
            if en.count('\n\n') != arb.count('\n\n'): warns.append(f"{w0}: EN / AR WhatsApp paragraph count differs")
    return problems, warns, rows

def load():
    return [(s, (SRC / d / 'messages.md').read_text(encoding='utf-8')) for s, d in SETS]

if __name__ == '__main__':
    texts = load()
    if '--selftest' in sys.argv:
        t = texts[0][1]
        bad = t.replace('مع ملف نظام حماية الأجور', 'مع ملف حماية الأجور', 1).replace('{company} team,', '{company} team, AED 900 {name}', 1) \
               .replace("and we won't message again", 'and that is all', 1).replace('فريق جلوبال لينك · ', 'فريق غلوبال لينك · ', 1) \
               .replace('Global Link team · global-link.ae', 'Muhammad Abrar · Global Link team · global-link.ae', 1) \
               .replace('Reply with a day that suits you (Monday to Thursday)', 'Book a time that suits you: {BOOKING_URL}', 1)
        p, _, _ = run([('selftest', bad)])
        kinds = ['glossary', 'price', 'placeholder', 'opt-out', 'brand spelling', 'names Abrar', 'booking link']
        miss = [k for k in kinds if not any(k in x for x in p)]
        p2, _, _ = run([('selftest', t.replace('\nCould we show you a free', '\nCould we book a', 1))])  # 20bb: "Could we book" ask
        if not any('booking link' in x for x in p2): miss.append('could-we-book')
        kinds = kinds + ['could-we-book']
        print('selftest:', 'OK - all', len(kinds), 'faults caught' if not miss else f'MISSED {miss}'); sys.exit(1 if miss else 0)
    problems, warns, rows = run(texts)
    out = HERE / 'dist'; out.mkdir(exist_ok=True)
    with open(out / 'messages-check.csv', 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=['set', 'segment', 'kind', 'chars', 'placeholders']); w.writeheader(); w.writerows(rows)
    rep = ['# Target-list first messages (sets 1-5) - QA report', '',
           f'Messages checked: {len(rows)} ({len(rows)//3} segments x WhatsApp EN + WhatsApp AR + email EN)', '',
           f'## Problems: {len(problems)}'] + [f'- {x}' for x in problems] + ['', f'## Warnings: {len(warns)}'] + [f'- {x}' for x in warns]
    (out / 'QA-REPORT.md').write_text('\n'.join(rep) + '\n', encoding='utf-8')
    print('\n'.join(rep)); sys.exit(1 if problems else 0)
