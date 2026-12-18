#!/usr/bin/env python3
"""Item 20as (18 Dec 2026): SAMPLE screens for the marine page (EN + AR). They replace the blurred REAL
Eastwinds screens (dsr-laptop, dsr-phone, qms-ncr-phone, qms-compliance) under the 17 Dec rule
"screens use sample data only". Eastwinds stays named as the client (proof band + its public website shot).
Every company, vessel, yard, person and figure here is INVENTED. Figures add up.
Output: img/marine-dsr.jpg, img/marine-dsr-ph.jpg, img/marine-ncr-ph.jpg, img/marine-qms.jpg
Run: python3 shots_marine.py   (needs Playwright)"""
import os, subprocess
D = os.path.dirname(os.path.abspath(__file__)); IMG = D + '/img'
LP = os.path.join(D, '..', 'industry-lp')
src = open(LP + '/shots.py', encoding='utf-8').read()
exec(src[:src.index('for name, html in S.items():')])   # BASE, LAP, PH, lap(), phone(), T
D = os.path.dirname(os.path.abspath(__file__)); OUT = IMG
NOTE = '<div style="position:absolute;right:18px;bottom:10px;font-size:12px;color:#8A93AB">Sample screen · invented data</div>'
NOTE_PH = '<div style="position:absolute;left:0;right:0;bottom:162px;text-align:center;font-size:20px;color:#8A93AB">Sample screen · invented data</div>'
def lapn(*a): return lap(*a).replace('</body>', NOTE + '</body>').replace('<body>', '<body style="position:relative">')
def phn(*a): return phone(*a).replace('</body>', NOTE_PH + '</body>')
BRAND = 'Sample Marine Consultancy'
MENU = ['Dashboard', 'Projects', 'Daily reports', 'NCRs & yard replies', 'Inspections', 'ISO 9001', 'Timesheets', 'Invoices']

S = {}
# hero laptop: daily supervision reports (manpower column adds up: 38+24+31+17+22+12 = 144)
S['marine-dsr'] = lapn(BRAND, MENU, 'Daily reports',
  'Daily supervision reports', '+ New report', [('Vessels under supervision', '6', ''), ('Reports today', '6 of 6', 'g'), ('Yard manpower today', '144', ''), ('Open NCRs', '5', 'a')],
  'Friday 18 Dec · all projects', 'Signed PDF sent to the owner', ['Report', 'Vessel / hull', 'Yard', 'Weather', 'Manpower', 'Inspections', 'Status'],
  [(['DSR-412', '<b>Hull 512 · 78 m OSV</b>', 'Sample Shipyard A', 'Fair · 24 °C', '38', '3 attended', T('Released', 'ok')], 0),
   (['DSR-411', '<b>Hull 507 · crew boat</b>', 'Sample Shipyard A', 'Fair · 24 °C', '24', '2 attended', T('Released', 'ok')], 0),
   (['DSR-410', '<b>Tug Sample Falcon</b>', 'Sample Dry Dock', 'Windy · 22 °C', '31', '1 rejected', T('NCR raised', 'w')], 1),
   (['DSR-409', '<b>Barge SB-21 · repair</b>', 'Sample Dry Dock', 'Windy · 22 °C', '17', '2 attended', T('Peer review')], 0),
   (['DSR-408', '<b>Hull 519 · landing craft</b>', 'Sample Shipyard B', 'Fair · 25 °C', '22', '1 attended', T('Released', 'ok')], 0),
   (['DSR-407', '<b>Survey · Sample Pearl</b>', 'Anchorage', 'Fair · 25 °C', '12', 'Condition survey', T('Draft')], 0)],
  'Photos, weather, manpower and inspections in every report · EN + AR PDF', 'Open today\'s PDFs')
# hero phone: writing the report on board
S['marine-dsr-ph'] = phn('Surveyor app · on board', 'Hull 512', 'Daily report · Friday 18 Dec', '38 yard staff', 'Release signed PDF',
  [('Weather', 'Fair · 24 °C · wind 12 kn', T('Done', 'ok')), ('Progress', 'Block 6 fit-up · 14 photos', T('Done', 'ok')),
   ('Inspections', '3 attended · tank 3P air test', T('Accepted', 'ok')), ('Remarks', 'Painting on hold · humidity', T('Note', 'w'))], ['Today', 'Reports', 'NCRs', 'Me'], 'Reports')
# shot 0: NCR to the yard on the phone
S['marine-ncr-ph'] = phn('NCRs & yard replies', 'NCR-058', 'Tug Sample Falcon · Sample Dry Dock', 'Major', 'Share NCR as PDF',
  [('Finding', 'Weld undercut · frame 42 port', T('Photo ×3')), ('Yard reply', 'Grind and re-weld by 20 Dec', T('Received', 'ok')),
   ('Correction', 'Re-inspection booked', T('Open', 'w')), ('Close-out', 'Surveyor sign-off', T('Pending', 'w'))], ['Today', 'Reports', 'NCRs', 'Me'], 'NCRs')
# shot 1: quality & compliance (ISO 9001) for a marine consultancy
S['marine-qms'] = lapn(BRAND, MENU, 'ISO 9001',
  'ISO 9001 · Quality & compliance', 'Export audit pack', [('Controlled forms', '86', ''), ('NCRs open (yard + internal)', '5', 'a'), ('Corrective actions overdue', '1', 'r'), ('Internal audits done', '7 of 10', 'g')],
  'Nonconformities and corrective actions', 'Root cause recorded on every NCR', ['Ref', 'Finding', 'Source', 'Clause', 'Owner', 'Due', 'Status'],
  [(['NCR-058', '<b>Weld undercut · frame 42</b>', 'Yard', '8.7', 'Site surveyor', '20 Dec', T('Yard replied', 'w')], 0),
   (['NCR-057', '<b>Coating DFT below spec</b>', 'Yard', '8.7', 'Coating inspector', '22 Dec', T('Open', 'w')], 0),
   (['NCR-056', '<b>Report released without peer review</b>', 'Internal', '8.5.1', 'Quality manager', '16 Dec', T('Overdue', 'x')], 1),
   (['NCR-055', '<b>Gauge calibration expired</b>', 'Internal', '7.1.5', 'QA engineer', '23 Dec', T('Action open', 'w')], 0),
   (['NCR-054', '<b>Old form revision used on board</b>', 'Internal', '7.5.3', 'Document controller', '24 Dec', T('Action open', 'w')], 0),
   (['NCR-053', '<b>Hydro test pressure not recorded</b>', 'Yard', '8.6', 'Site surveyor', '02 Dec', T('Closed', 'ok')], 0)],
  'Forms, revisions, risks, audits and management review in one portal', 'Open review pack')

if __name__ == '__main__':
    from PIL import Image
    for name, html in S.items():
        ph = name.endswith('-ph'); w, h = (780, 1688) if ph else (1440, 900)
        p = f"{D}/.{name}.html"; open(p, 'w', encoding='utf-8').write(html)
        subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{OUT}/{name}.png'}});await b.close();}})();"""], check=True)
        os.remove(p)
        im = Image.open(f"{OUT}/{name}.png").convert('RGB'); im.thumbnail((780, 1688) if ph else (1400, 900))
        im.save(f"{OUT}/{name}.jpg", quality=84, optimize=True, progressive=True); os.remove(f"{OUT}/{name}.png")
        print('ok', name)
