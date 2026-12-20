"""P10 name sweep scanner: every built file under src/*/dist (+ messages.md drafts, media captions in plan.json) must not
name Abrar ("Muhammad Abrar" / «محمد أبرار») or call anyone "founder" / «مؤسس». Internal staff steps that say only
"Abrar" (whose calendar to use) are allowed. Reads md/csv/txt/html/json/py-free text, PDFs (pdftotext), xlsx (openpyxl)
and zips (html/txt/php inside).
python3 scan.py            -> list of problems (exit 1 if any, except KNOWN)
python3 scan.py --selftest -> injects faults and checks they are caught."""
import re, sys, subprocess, zipfile, io, pathlib, json
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
PAT = re.compile(r'Muhammad\s+Abrar|محمد\s+أبرار|\bco-?founders?\b|\bfounders?\b|(?<![\u0600-\u06FF])(?:ال)?مؤسس(?:ها|نا)?(?![\u0600-\u06FF])', re.I)
# Known, outside the repo's reach: prospect per-row drafts of target-list set 1 (old copy kept in the repo; the OneDrive
# xlsx files are the working copies) — see README.
KNOWN = {'src/target-lists/dist/target-clients-all.csv', 'src/target-lists/dist/Global-Link-Target-Clients-v1.0.xlsx'}
SKIP_DIRS = {'node_modules', '.git', '__pycache__'}
ALLOW = re.compile(r'rule 20 Dec|standing rule|name / founder|Abrar\'s name / founder|20 Dec rule')
OLD = re.compile(r'(Demo-Kit-v1\.[01]\.pdf|SOP-v1\.0\.pdf|Enquiry-Log-v1\.0\.xlsx|landing-pages-all-v1\.|landing-pages-all-v2\.0)')

def texts(p):
    s = p.suffix.lower()
    try:
        if s == '.pdf':
            yield subprocess.run(['pdftotext', '-q', str(p), '-'], capture_output=True, text=True).stdout
        elif s == '.xlsx':
            from openpyxl import load_workbook
            wb = load_workbook(p, read_only=True)
            for ws in wb.worksheets:
                for row in ws.iter_rows(values_only=True):
                    yield ' | '.join(str(c) for c in row if c is not None)
        elif s == '.zip':
            with zipfile.ZipFile(p) as z:
                for n in z.namelist():
                    if n.endswith(('.html', '.htm', '.txt', '.php', '.md', '.csv', '.json')):
                        yield z.read(n).decode('utf-8', 'ignore')
        elif s in ('.md', '.csv', '.txt', '.html', '.htm', '.json', '.srt', '.vtt'):
            yield p.read_text(encoding='utf-8', errors='ignore')
    except Exception as e:
        yield ''

def files():
    for p in (ROOT / 'src').rglob('*'):
        if not p.is_file() or SKIP_DIRS & set(p.parts): continue
        rel = p.relative_to(ROOT).as_posix()
        if '/dist/' in rel or p.name == 'messages.md' or rel.endswith('.srt'):
            yield p, rel
    yield ROOT / 'plan.json', 'plan.json'

def scan(extra=()):
    probs, known = [], []
    items = list(files()) + list(extra)
    for p, rel in items:
        if OLD.search(p.name): continue           # superseded files kept for history (marked DO NOT USE)
        for t in texts(p) if isinstance(p, pathlib.Path) else [p]:
            for line in t.splitlines():
              if ALLOW.search(line): continue   # the rule itself quoted in change notes / QA reports
              for m in PAT.finditer(line):
                  (known if rel in KNOWN else probs).append(f'{rel}: "{m.group(0)}"')
    return probs, known

if __name__ == '__main__':
    if '--selftest' in sys.argv:
        faults = [('Kind regards,\nMuhammad Abrar\nGlobal Link', 'f1'), ('مع الأستاذ محمد أبرار', 'f2'),
                  ('Our founder will call you', 'f3'), ('كلمة المؤسس', 'f4'), ('Meet the co-founders', 'f5')]
        ok_txt = [('برامج للمؤسسات والشركات', 'ok1'), ('Global Link team · info@global-link.ae', 'ok2'), ("Check Abrar's calendar", 'ok3')]
        caught = sum(1 for t, n in faults if PAT.search(t)); fp = sum(1 for t, n in ok_txt if PAT.search(t))
        print(f'selftest: {caught}/{len(faults)} faults caught, {fp} false positives'); sys.exit(0 if caught == len(faults) and not fp else 1)
    probs, known = scan()
    from collections import Counter
    print('PROBLEMS:', len(probs))
    for k, v in Counter(x.split(':')[0] for x in probs).most_common(): print(f'  {v:4d}  {k}')
    for x in probs[:30]: print('   ', x)
    print('KNOWN (outside the repo, prospect drafts):', len(known))
    sys.exit(1 if probs else 0)
