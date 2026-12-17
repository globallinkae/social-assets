#!/usr/bin/env python3
"""SAMPLE screen for the ai-payroll landing pages v1.8 (17 Dec 2026): AI reading of a monthly timesheet pack.
Invented company and workers only - no UEC data, headcount or volumes. Reuses the laptop layout of
src/social-v2/shots_b4.py. Output: lp/img/ai-pack.jpg (1400 px wide).  Run: python3 shots_v18.py"""
import os, subprocess
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
src = open(D + '/../social-v2/shots_b4.py', encoding='utf-8').read()
g = {'__file__': D + '/../social-v2/shots_b4.py', '__name__': 'b4'}
exec(compile(src.split('S = {}')[0], 'shots_b4.py', 'exec'), g)
lap, T = g['lap'], g['T']

TH = ('#0B1330', '#5B2EE0')
HTML = lap(TH, 'Sample Manpower Services', ['Dashboard', 'Timesheet packs', 'Client sheets', 'Payroll', 'WPS &amp; payslips', 'Workers', 'QuickBooks'],
  'Timesheet packs', 'Timesheet pack · November 2026', 'Send to client sheet (draft)',
  [('Pages read', '186 of 186', 'g'), ('Matched the written total', '171', 'g'), ('Read again, now matching', '9', ''), ('Pages with cells to confirm', '6', 'a')],
  'Pages read by AI', 'Read in the background · nobody waits at the screen',
  ['Page', 'Worker', 'Sheet layout', 'Hours read', 'Written total', 'Check'],
  [(['p. 14', '<b>Ravi K.</b> · W-1042', 'Days in columns', '248', '248', T('Matches', 'ok')], 0),
   (['p. 15', '<b>Ahmed S.</b> · W-1077', 'One row per date', '236', '236', T('Read again · matches', 'ok')], 0),
   (['p. 16', '<b>Chen L.</b> · W-1103', 'EN / Chinese form', '230 + 12 OT', '242', T('Matches', 'ok')], 0),
   (['p. 17', '<b>Joseph M.</b> · W-1120', 'Rotated page', '22 Nov unclear', '244', T('1 cell to confirm', 'w')], 1),
   (['p. 18', 'Overtime form · W-1042', 'Overtime application', '+16 OT', '—', T('Counted once as OT')], 0),
   (['p. 19', '<b>Sunil P.</b> · new worker', 'Days in columns', '208', '208', T('Added · set billing rate', 'w')], 1),
   (['p. 20', 'Sheet dated October', '—', '—', '—', T('Other month', 'x')], 1)],
  'Close name match: “Mohd Rafiq” → W-1088 Mohammed Rafiq? · confirm', 'Review 6 flagged', num=(3, 4))

if __name__ == '__main__':
    p = f"{D}/.ai-pack.html"; png = f"{D}/.ai-pack.png"; open(p, 'w', encoding='utf-8').write(HTML)
    subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const pg=await b.newPage({{viewport:{{width:1440,height:900}}}});await pg.goto('file://{p}');await pg.evaluate(()=>document.fonts.ready);await pg.screenshot({{path:'{png}'}});await b.close();}})();"""], check=True)
    im = Image.open(png).convert('RGB'); im.thumbnail((1400, 1400))
    im.save(f"{D}/lp/img/ai-pack.jpg", quality=82, optimize=True, progressive=True)
    os.remove(p); os.remove(png); print('ok lp/img/ai-pack.jpg', im.size)
