#!/usr/bin/env python3
"""Item 20ax - clean DRAFT replacements for the live-plan batch-3 images of 20-24 Dec that show
REAL client screens (17 Dec rule: screens use sample data only). Same method as build.py (20r).
i10 / l10: real Eastwinds daily supervision report -> SAMPLE marine DSR list (20as, invented yards/vessels).
i13 / l13: real accounting dashboard / real UEC overview -> SAMPLE HR overview / SAMPLE manpower payroll.
i14 / l14: real CKA tablet sign-in (children's first names) / real CKA EYFS record -> SAMPLE nursery screens.
i12 / l12 keep the public LumiTech website (approved client, public site, no data) - unchanged.
Run: python3 build_ax.py  -> out/<name>.jpg (1080x1350)."""
import os
from PIL import Image
from build import swap, card, OUT, V2

IG = {
    'i10-daily-qr': (V2 + '/marine-dsr.jpg', (540, 560), False),
    'i13-new-year': (V2 + '/hr-overview.jpg', (650, 600), False),
    'i14-tablet-door': (V2 + '/nursery-tab.jpg', (700, 700), False),
}
LI = [  # text exactly as tools/batch3.py; only the screen changes
    ('l10-reporting', 'Project reporting', 'A report retyped at night is a report that arrives late — and with errors.',
     'Filed once from site, sent as a verified PDF, it reaches the client the same day.', 'Today', 'reports reach the client', V2 + '/marine-dsr.jpg', 'demo.global-link.ae'),
    ('l13-plan-2027', 'Planning 2027', 'The best time to replace spreadsheets is before the new year’s first payroll.',
     'Book in December, go live in January — most portals take 2 to 3 weeks.', '2–3 wks', 'to go live', V2 + '/mp-pay.jpg', 'demo.global-link.ae'),
    ('l14-safeguarding', 'Nurseries', 'A paper register is a safeguarding record. Treat it like one.',
     'Tablet check-in with PIN and photo gives every arrival and collection a time, a name and a witness.', 'Every', 'arrival recorded', V2 + '/nursery-tab.jpg', 'demo.global-link.ae'),
]
if __name__ == '__main__':
    names = []
    for n, (shot, seed, ph) in IG.items(): swap(n, shot, seed, ph); names.append(n); print('ig', n)
    for row in LI: card(*row); names.append(row[0]); print('li', row[0])
    for n in names:
        Image.open(f'{OUT}/{n}.png').convert('RGB').save(f'{OUT}/{n}.jpg', quality=90, optimize=True, progressive=True); os.remove(f'{OUT}/{n}.png')
    print('done')
