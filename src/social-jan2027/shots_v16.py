#!/usr/bin/env python3
"""v1.6 (18 Dec 2026): two SAMPLE screens for the January 2027 social drafts, so that no post shows a
real client screen any more (17 Dec rule: screens use sample data only, no real figures).
- img/site-checkin-ph.jpg : worker app, check-in inside the site geofence (p08)
- img/payslip-doc.jpg     : bilingual payslip, landscape, for the 'doc' frame of the list posts (p06, p16)
Every company, person and figure is INVENTED; the payslip adds up (1,600 + 225 + 300 - 100 = 2,025),
same sample worker as src/industry-lp mp-payslip-ph. Reuses the phone helper of src/industry-lp/shots.py.
Run: python3 shots_v16.py  (needs Node + Playwright, Pillow)"""
import os, subprocess
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
LP = os.path.join(D, '..', 'industry-lp')
src = open(LP + '/shots.py', encoding='utf-8').read()
g = {'__file__': LP + '/shots.py'}
exec(src[:src.index('S = {}')], g)
BASE, PH, phone = g['BASE'], g['PH'], g['phone']
T = lambda s, c='': f'<span class="tg {c}">{s}</span>'
OUT = D + '/img'
NOTE_PH = '<div style="position:absolute;left:0;right:0;bottom:160px;text-align:center;font-size:20px;color:#8A93AB">Sample screen · invented data</div>'
S = {}
S['site-checkin-ph'] = phone('Worker app · Sample Contracting', 'Check in', 'Project 12 · Block B', 'Inside the site area', 'Check in now',
  [('Shift', '07:00 – 17:00 · Team 4', T('Today')), ('Location', 'Inside the site geofence', T('OK', 'ok')),
   ('This week', '41 h · goes to your timesheet', T('Approved', 'ok'))], ['Home', 'Check-in', 'Pay', 'Me'], 'Check-in').replace('</body>', NOTE_PH + '</body>')
DOC = BASE + """
body{width:1248px;height:1098px;background:#fff;position:relative;overflow:hidden;padding:71px 87px}
.h{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:5px solid #141A33;padding-bottom:28px}
.h b{font-size:53px}.h small{display:block;color:#6B7590;font-size:34px;margin-top:6px}.h .ar{text-align:right;direction:rtl;font-size:40px;color:#6B7590}
.w{display:flex;justify-content:space-between;font-size:37px;color:#3A4560;padding:28px 0;border-bottom:2px solid #EEF0F5}
.r{display:flex;justify-content:space-between;font-size:42px;padding:23px 0;border-bottom:2px solid #EEF0F5}.r span:last-child{font-weight:700}
.r small{color:#6B7590;font-size:31px;margin-left:19px}
.t{display:flex;justify-content:space-between;font-size:53px;font-weight:800;padding-top:31px}
.p{margin-top:34px;background:#E0F7FB;color:#0E7490;border-radius:22px;padding:25px 37px;font-size:36px}
.n{position:absolute;right:46px;bottom:25px;font-size:29px;color:#8A93AB}"""
lines = [('Basic salary', 'الراتب الأساسي', '1,600.00'), ('Overtime · 18 h', 'العمل الإضافي', '225.00'),
         ('Food allowance', 'بدل الطعام', '300.00'), ('Deduction · advance', 'خصم سلفة', '−100.00')]
rows = ''.join(f'<div class=r><span>{a}<small>{b}</small></span><span>{c}</span></div>' for a, b, c in lines)
S['payslip-doc'] = f"""<html><head><style>{DOC}</style></head><body>
<div class=h><div><b>Payslip · November</b><small>Sample Manpower Services</small></div><div class=ar>قسيمة راتب · نوفمبر</div></div>
<div class=w><span>Worker W-1042 · R. Lama</span><span>232 normal hours · 18 OT</span></div>{rows}
<div class=t><span>Net pay AED</span><span>2,025.00</span></div><div class=p>Approved with a pin · paid through WPS</div>
<div class=n>Sample screen · invented data</div></body></html>"""

for name, html in S.items():
    w, h = (780, 1688) if name.endswith('-ph') else (1248, 1098)
    p = f"{D}/.{name}.html"; open(p, 'w').write(html)
    subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{OUT}/{name}.png'}});await b.close();}})();"""], check=True)
    os.remove(p)
    im = Image.open(f"{OUT}/{name}.png").convert('RGB'); im.thumbnail((600, 1300) if w == 780 else (624, 549))
    im.save(f"{OUT}/{name}.jpg", quality=84, optimize=True, progressive=True); os.remove(f"{OUT}/{name}.png")
    print('ok', name, im.size)
