"""Item 20cs: one voice (singular) in the Arabic of the buyer Q&A sheets, how-a-project-works sheet, project start
checklist and the industry landing pages 1–6. Questions ending in «؟» are the CLIENT asking Global Link
(«هل تستبدلون …؟», «ماذا تحتاجون منا؟») and are skipped. Usage: python3 check_sheets.py [--selftest]"""
import ast, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ar_voice import plural_you
SRC = os.path.join(HERE, '..')
FLYERS = ['sales-flyers', 'website-flyers', 'portal-flyers']   # 20cy: flyer builds guarded too (content.py + extra)
PIECES = ['services-faq', 'schools-faq', 'nursery-faq', 'ai-reading-faq', 'project-steps', 'project-intake'] + \
         ['industry-lp'] + [f'industry-lp-{i}' for i in range(2, 7)]
AR = re.compile(r'[\u0621-\u064A]')
def problems_in(code, name):
    out = []
    for n in ast.walk(ast.parse(code)):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and AR.search(n.value):
            s = n.value.strip()
            if s.endswith('؟'): continue
            w = plural_you(s)
            if w: out.append(f'{name}:{n.lineno} plural "you" {w} in «{s[:80]}»')
    return out
def check_piece(piece, path=None):
    """20cx: problems in one piece's content.py (path = another content.py, e.g. for a fault-injection test)."""
    f = path or os.path.join(SRC, piece, 'content.py')
    return problems_in(open(f, encoding='utf-8').read(), piece)
def guard(piece, extra=()):
    """20cx: called by each sheet / industry-lp build.py right after `from content import ...`: a plural "you" in the
    Arabic of a print piece stops the build (exit 1) before any file is written.
    20cy: extra = more pieces (names under src/) or .py paths whose Arabic strings the build also prints — e.g. the
    website / portal flyers print the shared sales-flyers COMMON copy, the sales flyers build.py holds 2 Arabic strings."""
    probs = check_piece(piece)
    for e in extra:
        if e.endswith('.py'): probs += problems_in(open(e, encoding='utf-8').read(), os.path.relpath(e, SRC))
        else: probs += check_piece(e)
    if probs:
        for p in probs: print('ARABIC VOICE', p)
        print(f'{piece}: build stopped — {len(probs)} plural "you" in the Arabic (print pieces speak in the singular; see src/ar-voice)')
        sys.exit(1)
def guard_selftest():
    import tempfile
    ok = 0; tests = [("T={'ar':'نرسل لكم عرض سعر'}", True), ("T={'ar':'نرسل لك عرض سعر'}", False), ("T={'ar':'هل تستبدلون النظام؟'}", False)]
    for code, should_fail in tests:
        with tempfile.NamedTemporaryFile('w', suffix='.py', delete=False, encoding='utf-8') as t: t.write(code)
        ok += bool(check_piece('t', t.name)) == should_fail; os.unlink(t.name)
    # 20cy: extra files — a plural phrase only in an extra .py must also stop the build; a clean extra must not
    for code, should_fail in [("X='تواصلوا معنا'", True), ("X='تواصل معنا'", False)]:
        with tempfile.NamedTemporaryFile('w', suffix='.py', delete=False, encoding='utf-8') as t: t.write(code)
        tests.append(code)
        try:
            guard('services-faq', extra=(t.name,)); ok += not should_fail
        except SystemExit: ok += should_fail
        os.unlink(t.name)
    print(f'check_sheets guard selftest: {ok}/{len(tests)}'); return ok == len(tests)
def run():
    probs = []
    for d in PIECES + FLYERS:
        f = os.path.join(SRC, d, 'content.py')
        probs += problems_in(open(f, encoding='utf-8').read(), d)
    probs += problems_in(open(os.path.join(SRC, 'sales-flyers', 'build.py'), encoding='utf-8').read(), 'sales-flyers/build.py')
    for p in probs: print('PROBLEM', p)
    print(f'check_sheets: {len(PIECES) + len(FLYERS)} pieces, {len(probs)} problems'); return not probs
def selftest():
    bad = ["x='نرسل لكم عرض سعر'", "x='أرسلوا الملفات'", "x='إن أردتم أن تعمل'"]
    good = ["x='نرسل لك عرض سعر'", "x='هل تستبدلون نظام السجلات الطبية لدينا؟'", "x='يتصل العملاء ليسألوا عما جرى'"]
    c = sum(bool(problems_in(b, 't')) for b in bad); g = sum(not problems_in(x, 't') for x in good)
    print(f'check_sheets selftest: {c}/{len(bad)} faults caught, {g}/{len(good)} clean pass'); return c == len(bad) and g == len(good)
if __name__ == '__main__':
    sys.exit(0 if ((selftest() & guard_selftest()) if '--selftest' in sys.argv else run()) else 1)
