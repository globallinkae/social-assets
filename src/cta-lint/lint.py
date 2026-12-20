"""Repo-wide guard for retired / banned wording (item 20bb, 20 Dec 2026).

Why: since Abrar's 19 Dec 22:06 / 22:09 changes there is NO self-booking for clients — every call to action is
"Request a free 20-minute online demo (Microsoft Teams) — our team will confirm a time with you, Monday to Thursday".
Since the 20 Dec standing rule, Global Link material never names Abrar and never calls anyone "founder".
Older rules: "Al Ain Community Center" (never "Civic Center"); no "Al Falaj" anywhere.

name-sweep/scan.py checks BUILT files (PDF text, xlsx cells, zips). This lint checks every TEXT file in the repo
(sources, specs, voice-over lines, captions, md, csv, json, html, js) so an old line cannot come back on the next
rebuild. Usage:
    python3 src/cta-lint/lint.py            # report, exit 1 on problems
    python3 src/cta-lint/lint.py --selftest # injected faults must be caught, allowed lines must pass
    python3 src/cta-lint/lint.py --md dist/LINT-REPORT.md
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
TEXT = {'.py', '.md', '.txt', '.csv', '.json', '.html', '.js', '.php', '.svg', '.css'}
SKIP_DIRS = {'.git', 'node_modules', '__pycache__'}

RULES = [
    ('booking-link', re.compile(r'\{BOOKING_URL\}')),
    ('self-booking', re.compile(r"\bbook(?:ing)?\s+(?:a|an|your|my|me|in)\s+(?:free\s+)?(?:\d+[- ]minute\s+)?"
                                r"(?:(?:private|live|online|quick|short)\s+)*(?:demo|call|time)\b", re.I)),
    ('self-booking', re.compile(r'\bcould we book\b|\bbook my demo\b', re.I)),
    ('self-booking', re.compile(r'احجز\S*\s+(?:\S+\s+)?(?:عرض|مكالمة)')),
    ('names-abrar', re.compile(r'Muhammad\s+Abrar|محمد\s+أبرار')),
    ('founder', re.compile(r'\b(?:co-?)?founders?\b', re.I)),
    ('founder', re.compile(r'(?:ال)?مؤسس(?![اةيه])')),
    ('civic', re.compile(r'Civic\s+Cent(?:er|re)', re.I)),
    ('al-falaj', re.compile(r'Al[\s-]?Falaj|الفلج', re.I)),
]

# Whole files that may contain these words, with the reason. Keep this list short and specific.
ALLOW_FILES = {
    # tools that define or replace the banned strings
    'src/cta-lint/lint.py': 'this lint (pattern table + self-test)',
    'src/cta-lint/README.md': 'documents the rules',
    'src/name-sweep/sweep.py': 'replacement table', 'src/name-sweep/scan.py': 'pattern table',
    'src/name-sweep/README.md': 'documents the sweep',
    'src/social-qa/qa.py': 'pattern table', 'src/target-msg-qa/qa.py': 'pattern table + self-test faults',
    'src/sales-kit/qa.py': 'pattern table', 'src/social-ai-pack/qa.py': 'pattern table',
    'src/sales-flyers/qa/qa_ar.py': 'pattern table', 'src/lp-ar-qa/qa_ar.py': 'pattern table',
    'src/ads-month1/qa_ar.py': 'pattern table', 'src/lp-qa/lint.py': 'pattern table',
    'src/lp-qa/check_request.js': 'pattern table', 'src/lp-qa/cta_v2.py': 'old -> new replacement table',
    'src/social-cta-v2/apply.py': 'old -> new replacement table', 'src/demo-cta/p7_rework.py': 'old -> new replacement table',
    'src/demo-cta/p7_messages.py': 'superseded part-1 script (kept for history, output DO NOT USE)',
    'src/figure-pass/fixes_20ao.py': 'old -> new replacement table', 'src/lp-ar-qa/ar_fixes_v13.py': 'old -> new replacement table',
    'src/p5-name-fix/README.md': 'documents the Civic -> Community fix',
    'src/social-ai-pack/README.md': 'QA notes name the banned term', 'src/social-ai-pack/dist/README.md': 'QA notes name the banned term',
    'src/lp-qa/bundle.py': 'change-log line (Civic -> Community)', 'src/lp-qa/report.py': 'version history of the QA report',
    'src/lp-qa/dist/QA-REPORT.md': 'version history', 'src/lp-qa/dist/README-UPLOAD.txt': 'version history',
    # sources whose built pages are rewritten by src/lp-qa/cta_v2.py (bundle v2.1; check_request.js = 0 on all 74 pages)
    'src/industry-lp/content.py': 'base copy; CTA rewritten by lp-qa/cta_v2.py in bundle v2.1',
    'src/ads-month1/lp.py': 'base copy; CTA rewritten by lp-qa/cta_v2.py in bundle v2.1',
    'src/ads-month1/lp/ai-payroll.html': 'intermediate build; rewritten by cta_v2.py',
    'src/ads-month1/lp/ai-payroll-ar.html': 'intermediate build; rewritten by cta_v2.py',
    'src/lp-qa/aacc-fix/retail.html': 'hot-fix copy of the 17 Dec live page; superseded by bundle v2.1',
    'src/lp-qa/aacc-fix/retail-ar.html': 'hot-fix copy of the 17 Dec live page; superseded by bundle v2.1',
    'src/print-qa/dist/pages.csv': 'old print-QA report of v1.x PDFs (QR text); current flyers v1.4 say "request"',
    # internal staff procedure: "book a demo" = staff schedules it (allowed); not client-facing wording
    'src/enquiry-sop/content.py': 'internal staff steps', 'src/enquiry-sop/dist/enquiry-to-meeting-sop.md': 'internal staff steps',
    # client websites (starter kit): the CLIENT's visitors book visits / appointments — a product feature
    'src/starter-onepage/presets.py': 'client-site presets (visitors book visits/appointments)',
    # Image Library: stock description of invented people
    'library/catalogue.csv': 'photo descriptions (stock scenes, invented people)',
}
# Lines that only describe history or state the rule.
ALLOW_LINE = re.compile(r'standing rule|rule 20 Dec|never name|DO NOT USE|SUPERSEDED|retired|replaced (?:by|with)|replaces v|removed|Excluded on purpose|banned|fails on|→|->|\(was |'
                        r'\b(?:no|not|never|without)\s+(?:"|«|the\s+)?(?:Al Falaj|Al Ain Civic|Civic|founder|\{BOOKING_URL\})', re.I)
# Internal docs and QA tools describe the rules; they are not Global Link material. Client-facing md (kits, captions) IS scanned.
DOC_OR_TOOL = re.compile(r'(^|/)(README[^/]*|QA-REPORT[^/]*|QA-RESULTS[^/]*|RULES\.md|LINT-REPORT\.md|qa[^/]*\.py|lint[^/]*\.py|check[^/]*\.js|selftest[^/]*)$')
REPORT_ONLY = {'plan.json': 'live social plan (run by the social scheduled task) — reported, never edited here'}


def scan_text(rel, text):
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        for rule, rx in RULES:
            m = rx.search(line)
            if m and not ALLOW_LINE.search(line):
                out.append((rel, n, rule, line.strip()[:160]))
                break
    return out


def files():
    for p in sorted(ROOT.rglob('*')):
        if p.is_file() and p.suffix.lower() in TEXT and not (SKIP_DIRS & set(p.relative_to(ROOT).parts)):
            yield p


def run():
    problems, allowed, report_only = [], {}, []
    for p in files():
        rel = p.relative_to(ROOT).as_posix()
        try:
            text = p.read_text(encoding='utf-8')
        except (UnicodeDecodeError, OSError):
            continue
        hits = scan_text(rel, text)
        if not hits:
            continue
        if rel in ALLOW_FILES or DOC_OR_TOOL.search(rel):
            allowed[rel] = len(hits); ALLOW_FILES.setdefault(rel, 'internal doc / QA tool (describes the rules)')
        elif rel in REPORT_ONLY:
            report_only += hits
        else:
            problems += hits
    return problems, allowed, report_only


def selftest():
    bad = ['Book a free demo. Link in bio.', 'Could we book a 20-minute online demo on Microsoft Teams?',
           'Book a time that suits you: {BOOKING_URL}', 'Book your free demo.', 'Book my demo',
           'احجز عرضاً مجانياً لمدة 20 دقيقة', 'احجزوا عرضاً توضيحياً', 'Muhammad Abrar · Global Link',
           'Our founder will call you', 'كلمة المؤسس', 'Trusted by Al Ain Civic Center', 'Al Falaj office']
    good = ['Request a free 20-minute online demo (Microsoft Teams)', 'Our team will confirm a time with you, Monday to Thursday.',
            'Could we show you a free 20-minute online demo on Microsoft Teams?', 'نخدم المؤسسات والشركات', 'مؤسسة تعليمية',
            'Book a visit', 'Customers book a slot', 'Book now', 'Online booking for clinics', 'الحجز عبر الإنترنت', 'احجز موعداً', 'If you\'ve been meaning to replace Excel', 'Al Ain Community Center', 'Global Link team']
    miss = [b for b in bad if not scan_text('t', b)]
    false = [g for g in good if scan_text('t', g)]
    ok = not miss and not false
    print(f'selftest: {len(bad) - len(miss)}/{len(bad)} faults caught, {len(good) - len(false)}/{len(good)} clean lines pass'
          + ('' if ok else f'\n missed: {miss}\n false: {false}'))
    return ok


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(0 if selftest() else 1)
    problems, allowed, report_only = run()
    lines = ['# cta-lint report', '', f'Problems: **{len(problems)}**', '']
    lines += [f'- `{r}:{n}` [{k}] {t}' for r, n, k, t in problems]
    lines += ['', f'Report only ({len(report_only)}):'] + [f'- `{r}:{n}` [{k}] {t} — {REPORT_ONLY[r]}' for r, n, k, t in report_only]
    lines += ['', f'Allowed files ({len(allowed)}):'] + [f'- `{r}` ({c} lines) — {ALLOW_FILES[r]}' for r, c in sorted(allowed.items())]
    txt = '\n'.join(lines) + '\n'
    if '--md' in sys.argv:
        out = pathlib.Path(sys.argv[sys.argv.index('--md') + 1]); out.parent.mkdir(parents=True, exist_ok=True); out.write_text(txt, encoding='utf-8')
    print(txt if len(txt) < 6000 else txt[:6000] + '\n…')
    sys.exit(1 if problems else 0)
