#!/usr/bin/env python3
"""Item 20av (19 Dec 2026): which social-v2 draft videos still show a REAL client screen (17 Dec rule: sample data only).
python3 qa_real.py  -> one line per video with real screens, exit 1 if any; also lists img/ files no spec uses.
Public client WEBSITES (ew-web*, ew-phone, lt-*, aacc-web) are allowed: they are public pages, not client data."""
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from specs_b3 import VIDEOS
from specs_b4 import VIDEOS as V4; VIDEOS.update(V4)
from specs_b5 import VIDEOS as V5; VIDEOS.update(V5)
from specs_b6 import VIDEOS as V6; VIDEOS.update(V6)
from specs_b8 import VIDEOS as V8; VIDEOS.update(V8)
REAL = re.compile(r'^(?!.*-sample\.)(uec-|cka-|dsr-|qms-|ew-invoice|quiz-|ops-dashboard|po-licences)')  # *-sample.* = invented data
bad = {}; used = set()
for n, v in sorted(VIDEOS.items()):
    for s in v['scenes']:
        i = s.get('img')
        if not i: continue
        used.add(i)
        if REAL.match(i): bad.setdefault(n, []).append(i)
for n, l in bad.items(): print(f'REAL  {n}: {", ".join(dict.fromkeys(l))}')
other = {'logo.png', 'clean-payroll.jpg', 'clean-profit.jpg', 'po-entities.jpg', 'qms-sample-ar.jpg'}  # also read by src/live-plan-fix
unused = sorted(f for f in os.listdir(D + '/img') if f not in used and f not in other)
if unused: print('UNUSED img/:', ', '.join(unused))
print(f'{len(VIDEOS)} videos, {len(bad)} with real client screens')
sys.exit(1 if bad else 0)
