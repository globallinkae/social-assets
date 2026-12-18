#!/usr/bin/env python3
"""Item 20av (19 Dec 2026): SAMPLE screens for the batch-3 draft videos r02 / r06 / r13 / r14 (17 Dec rule:
screens use sample data only). Makes img/nursery-staff-ph.jpg (invented nursery staff app: clock-in, rota, leave,
payslip) with the same phone template as src/industry-lp/shots_v2.py, and copies the existing sample screens
(industry-lp: nursery, nursery-tab, nursery-policy-ph, hr-overview, mp-pay, mp-ph, mp-payslip-ph;
sales-flyers: qms-sample) into img/. Every company, person and figure is INVENTED.
Run: python3 shots_b6.py   (needs Playwright)"""
import os, shutil, subprocess
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); S_ = os.path.abspath(D + '/..')
src = open(S_ + '/industry-lp/shots.py', encoding='utf-8').read()
exec(src[:src.index('S = {}')])      # BASE, LAP, PH, lap(), phone(), T
NOTE_PH = '<div style="position:absolute;left:0;right:0;bottom:160px;text-align:center;font-size:20px;color:#8A93AB">Sample screen · invented data</div>'
html = phone('Staff app · Sample Nursery', 'Good morning', 'Clocked in 07:38 · Room 2', 'On shift', 'Clock out',
             [('Rota this week', 'Sun–Thu · 07:30 – 15:30', T('View')), ('Leave', '2 days approved · 05–06 Jan', T('Approved', 'ok')),
              ('Payslip · November', 'Ready to view', T('Open', 'w'))], ['Home', 'Rota', 'Leave', 'Me'], 'Home').replace('</body>', NOTE_PH + '</body>')
p = D + '/.nursery-staff-ph.html'; open(p, 'w', encoding='utf-8').write(html); png = D + '/img/nursery-staff-ph.png'
subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:780,height:1688}}}});await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{png}'}});await b.close();}})();"""], check=True)
os.remove(p); im = Image.open(png).convert('RGB'); im.thumbnail((600, 1300)); im.save(D + '/img/nursery-staff-ph.jpg', quality=82, optimize=True, progressive=True); os.remove(png)
for f in ['nursery', 'nursery-tab', 'nursery-policy-ph', 'hr-overview', 'mp-pay', 'mp-ph', 'mp-payslip-ph']:
    shutil.copy(f'{S_}/industry-lp/img/{f}.jpg', f'{D}/img/{f}.jpg')
shutil.copy(f'{S_}/sales-flyers/img/qms-sample.jpg', f'{D}/img/qms-sample.jpg')
print('ok')
