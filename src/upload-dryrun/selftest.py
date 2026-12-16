#!/usr/bin/env python3
"""Self-test for static.py: builds broken copies of the two zips and checks each fault is reported.
Usage: python3 selftest.py <landing-zip> <demos-zip> <tmpdir>"""
import os, subprocess, sys, zipfile, json, re
LPZ, WDZ, T = sys.argv[1:4]; os.makedirs(T, exist_ok=True); D = os.path.dirname(os.path.abspath(__file__))

def copy(src, dst, edit):
    with zipfile.ZipFile(src) as a, zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as b:
        for n in a.namelist():
            d = a.read(n); r = edit(n, d)
            if r is None: continue
            n2, d2 = r if isinstance(r, tuple) else (n, r); b.writestr(n2, d2)

def sub(path, old, new):
    return lambda n, d: (d.decode().replace(old, new, 1).encode() if n == path else d)

FAULTS = [
    ('missing image', 'lp', lambda n, d: None if n == 'lp/img/logo.png' else d, 'missing file'),
    ('type not in README', 'lp', sub('lp/marine.html', 'name="type" value="marine"', 'name="type" value="marine-x"'), 'not in README list'),
    ('bad canonical', 'lp', sub('lp/laundry.html', 'rel="canonical" href="https://global-link.ae/lp/laundry.html"', 'rel="canonical" href="https://global-link.ae/lp/laundry2.html"'), 'laundry'),
    ('junk file', 'lp', lambda n, d: [(n, d), ('lp/.DS_Store', b'x')][1] if n == 'lp/img/logo.png' else d, 'junk'),
    ('space in name', 'lp', lambda n, d: ('lp/img/logo copy.png', d) if n == 'lp/img/logo.png' else d, 'special characters'),
    ('root link in demo', 'demo', sub('website-demos/index.html', 'href="', 'href="/fonts/x.css" data-a="'), 'root-relative'),
    ('demo without noindex', 'demo', sub('website-demos/index.html', 'noindex', 'index'), 'noindex'),
]
ok = 0
for name, which, edit, expect in FAULTS:
    lz, wz = LPZ, WDZ
    if which == 'lp': lz = os.path.join(T, 'lp.zip'); copy(LPZ, lz, edit)
    else: wz = os.path.join(T, 'wd.zip'); copy(WDZ, wz, edit)
    root = os.path.join(T, 'r'); subprocess.run(['python3', D + '/static.py', lz, wz, root], capture_output=True)
    P = json.load(open(os.path.join(root, 'static.json')))['problems']
    hit = any(expect in p for p in P); ok += hit
    print(('caught ' if hit else 'MISSED ') + name, '|', next((p for p in P if expect in p), P[:1]))
print(f'selftest {ok}/{len(FAULTS)}'); sys.exit(0 if ok == len(FAULTS) else 1)
