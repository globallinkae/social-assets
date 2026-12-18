#!/usr/bin/env python3
"""Item 20ap (18 Dec 2026): SAMPLE "access log & audit" screen for the private-offices page.
Replaces qms-compliance.jpg there (a blurred REAL Eastwinds QMS screen, kept only on the marine page,
where Eastwinds is the named proof). Every name and figure is INVENTED. Output: img/office-audit.jpg
Run: python3 shots_v3.py   (needs Playwright)"""
import os, subprocess
D = os.path.dirname(os.path.abspath(__file__))
src = open(D + '/shots.py', encoding='utf-8').read()
exec(src[:src.index('for name, html in S.items():')])   # BASE, LAP, PH, lap(), phone(), T, OUT
S = {}
NOTE = '<div style="position:absolute;right:18px;bottom:10px;font-size:12px;color:#8A93AB">Sample screen · invented data</div>'
def lapn(*a): return lap(*a).replace('</body>', NOTE + '</body>').replace('<body>', '<body style="position:relative">')

S['office-audit'] = lapn('Sample Private Office', ['Overview', 'Approvals', 'Properties', 'Companies', 'Documents', 'Renewals', 'Access log'], 'Access log',
  'Access log & audit', 'Export audit report', [('Views this week', '214', ''), ('Changes this week', '37', ''), ('Approvals with PIN', '9', 'g'), ('Access requests', '2', 'a')],
  'Latest activity', 'Every view and change is recorded', ['Time', 'User', 'Role', 'Action', 'Item', 'Folder', 'Result'],
  [(['09:42', '<b>Office manager</b>', 'Admin', 'Viewed', 'Title deed · Villa 7', 'Properties', T('Allowed', 'ok')], 0),
   (['09:31', '<b>Accountant</b>', 'Finance', 'Uploaded', 'Rent cheques · Tower A', 'Leases', T('Saved', 'ok')], 0),
   (['09:18', '<b>Principal</b>', 'Approver', 'Approved with PIN', 'Trade licence renewal', 'Companies', T('Approved', 'ok')], 0),
   (['08:57', '<b>PRO</b>', 'Documents', 'Opened', 'Holding company · board file', 'Companies', T('Blocked', 'x')], 1),
   (['08:40', '<b>Property officer</b>', 'Property', 'Edited', 'Lease · Unit 402', 'Leases', T('Saved', 'ok')], 0),
   (['08:12', '<b>Driver</b>', 'Staff', 'Requested access', 'Vehicle insurance', 'Fleet', T('Waiting', 'w')], 0)],
  'Access by role, down to each company, property or folder', 'Review 2 requests')

for name, html in S.items():
    w, h = 1440, 900
    p = f"{D}/.{name}.html"; open(p, 'w').write(html)
    subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{OUT}/{name}.png'}});await b.close();}})();"""], check=True)
    os.remove(p)
    from PIL import Image
    im = Image.open(f"{OUT}/{name}.png").convert('RGB'); im.thumbnail((1400, 900))
    im.save(f"{OUT}/{name}.jpg", quality=82, optimize=True, progressive=True); os.remove(f"{OUT}/{name}.png")
    print('ok', name)
