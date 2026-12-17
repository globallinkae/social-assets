#!/usr/bin/env python3
"""Item 20am (17 Dec 2026): SAMPLE screens that replace the blurred REAL client screens on the
nurseries, contracting and manpower pages (CKA dashboard / staff phone / class tablet / policy phone,
UEC payroll / phone / overview / payslip, Eastwinds DSR + QMS compliance).
Every company, person and figure here is INVENTED. Figures add up. Output: img/<name>.jpg
Run: python3 shots_v2.py   (needs Playwright; does not touch the other screens)"""
import os, subprocess
D = os.path.dirname(os.path.abspath(__file__))
src = open(D + '/shots.py', encoding='utf-8').read()
exec(src[:src.index('for name, html in S.items():')])   # BASE, LAP, PH, lap(), phone(), T, OUT (S is rebuilt below)
S = {}
NOTE = '<div style="position:absolute;right:18px;bottom:10px;font-size:12px;color:#8A93AB">Sample screen · invented data</div>'
NOTE_PH = '<div style="position:absolute;left:0;right:0;bottom:160px;text-align:center;font-size:20px;color:#8A93AB">Sample screen · invented data</div>'
def lapn(*a): return lap(*a).replace('</body>', NOTE + '</body>').replace('<body>', '<body style="position:relative">')
def phn(*a): return phone(*a).replace('</body>', NOTE_PH + '</body>')

# ---------------- nurseries
S['nursery'] = lapn('Sample Nursery', ['Today', 'Children', 'Classes', 'Daily reports', 'Parents', 'Fees', 'Staff', 'Policies'], 'Today',
  'Today at a glance', '+ Send notice', [('Children in', '118 / 126', 'g'), ('Staff on site', '24', ''), ('Daily reports sent', '97', 'g'), ('Fees overdue', '6', 'a')],
  'Classes · Wednesday', 'Sign-in by class tablet', ['Class', 'Room', 'Teacher', 'Children in', 'Absent', 'Reports sent', 'Status'],
  [(['<b>Babies</b>', 'Room 1', 'Ms. Clara', '12 / 12', '0', '10', T('On track', 'ok')], 0),
   (['<b>Toddlers A</b>', 'Room 2', 'Ms. Hana', '17 / 18', '1', '15', T('On track', 'ok')], 0),
   (['<b>Toddlers B</b>', 'Room 3', 'Ms. Priya', '16 / 18', '2', '11', T('Reports due', 'w')], 1),
   (['<b>Pre-KG A</b>', 'Room 4', 'Ms. Noor', '24 / 26', '2', '22', T('On track', 'ok')], 0),
   (['<b>Pre-KG B</b>', 'Room 5', 'Ms. Emma', '25 / 26', '1', '21', T('On track', 'ok')], 0),
   (['<b>FS1</b>', 'Room 6', 'Ms. Sara', '24 / 26', '2', '18', T('On track', 'ok')], 0)],
  '2 medicine forms to check · 1 allergy note updated today', 'Open daily report')
S['nursery-ph'] = phn('Parent app', 'Today', 'Signed in 07:42 · Toddlers A', 'Great day!', 'Open daily report',
  [('Lunch', 'Ate all of it', T('Done', 'ok')), ('Nap', '12:30 – 14:05', T('Done', 'ok')), ('Fees · Term 2', 'Due 05 Jan', T('Pay', 'w'))], ['Home', 'Reports', 'Fees', 'Me'], 'Home')
S['nursery-policy-ph'] = phn('Staff app', 'Policies', 'Read and sign', '2 to sign', 'Open next policy',
  [('Medicine policy', 'Updated 01 Dec', T('Sign', 'w')), ('Child protection', 'Updated 01 Dec', T('Sign', 'w')), ('Health & safety', 'Signed 12 Nov', T('Signed', 'ok'))], ['Home', 'Tasks', 'Policies', 'Me'], 'Policies')
TAB = BASE + """
body{width:1440px;height:900px;background:#F4F6FA;position:relative;padding:34px 44px}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:28px}.top h1{font-size:38px}.top span{font-size:20px;color:#6B7590}
.grid{display:grid;grid-template-columns:repeat(6,1fr);gap:20px}
.t{background:#fff;border-radius:20px;padding:56px 10px;text-align:center;box-shadow:0 1px 3px rgba(0,0,0,.08);font-size:28px;font-weight:600}
.t i{display:block;width:130px;height:130px;border-radius:50%;margin:0 auto 18px;font-style:normal;line-height:130px;font-size:52px;color:#fff;background:#5B2EE0}
.t.in{outline:4px solid #0E9F6E}.t.in i{background:#0E9F6E}.t small{display:block;font-size:20px;color:#6B7590;font-weight:500;margin-top:4px}"""
kids = [('A', 'Adam', 1), ('L', 'Lina', 1), ('Y', 'Yusuf', 0), ('M', 'Maya', 1), ('O', 'Omar', 1), ('S', 'Sofia', 0),
        ('Z', 'Zain', 1), ('R', 'Rayan', 1), ('E', 'Ella', 0), ('N', 'Nora', 1), ('K', 'Karim', 1), ('I', 'Ines', 1)]
tiles = ''.join(f'<div class="t{" in" if s else ""}"><i>{a}</i>{n}<small>{"In · 07:5" + str(k % 10) if s else "Tap to sign in"}</small></div>' for k, (a, n, s) in enumerate(kids))
S['nursery-tab'] = f"""<html><head><style>{TAB}</style></head><body><div class=top><h1>Toddlers A · Who is here?</h1><span>Wednesday · 9 of 12 signed in</span></div>
<div class=grid>{tiles}</div>{NOTE}</body></html>"""

# ---------------- contracting
S['site-report'] = lapn('Sample Contracting', ['Dashboard', 'Projects', 'Daily site reports', 'Attendance', 'Timesheets', 'Payroll', 'HSE', 'Billing'], 'Daily site reports',
  'Daily site report · Project 12', 'Sign off & save PDF', [('Manpower on site', '146', ''), ('Hours today', '1,168', ''), ('Incidents', '0', 'g'), ('Open snags', '4', 'a')],
  'Wednesday · Warehouse extension, Mussafah', 'Weather: clear · 26°C', ['Trade', 'Foreman', 'Workers', 'Hours', 'Work done', 'Photos', 'Status'],
  [(['<b>Civil</b>', 'R. Thapa', '58', '464', 'Slab pour, grid C–E', '12', T('Done', 'ok')], 0),
   (['<b>Steel</b>', 'J. Cruz', '34', '272', 'Roof purlins, bay 3', '8', T('Done', 'ok')], 0),
   (['<b>MEP</b>', 'S. Kumar', '26', '208', 'Cable trays, level 1', '6', T('In progress')], 0),
   (['<b>Finishing</b>', 'A. Okafor', '18', '144', 'Blockwork, office block', '5', T('Delayed', 'w')], 1),
   (['<b>Logistics</b>', 'M. Ali', '10', '80', 'Material receipt, 4 trucks', '4', T('Done', 'ok')], 0)],
  '146 workers · 1,168 hours · signed by the site engineer', 'Approve report')
S['hr-overview'] = lapn('Sample Contracting', ['Dashboard', 'Staff', 'Documents', 'Attendance', 'Timesheets', 'Payroll', 'WPS', 'Reports'], 'Dashboard',
  'HR overview', '+ Add employee', [('Active staff', '412', ''), ('On site today', '386', 'g'), ('Documents expiring (30 days)', '9', 'a'), ('Payroll status', 'Draft', '')],
  'Alerts', 'Sorted by due date', ['Employee', 'Trade', 'Project', 'Alert', 'Due', 'Owner', 'Status'],
  [(['<b>K. Shrestha</b>', 'Mason', 'Project 12', 'Visa renewal', '24 Dec', 'PRO', T('In progress', 'w')], 1),
   (['<b>D. Mensah</b>', 'Steel fixer', 'Project 08', 'Emirates ID', '28 Dec', 'PRO', T('Planned')], 0),
   (['<b>P. Reyes</b>', 'Electrician', 'Project 12', 'Medical test', '02 Jan', 'HR', T('Planned')], 0),
   (['<b>T. Gurung</b>', 'Driver', 'Head office', 'Driving licence', '06 Jan', 'HR', T('Planned')], 0),
   (['<b>H. Saleem</b>', 'Foreman', 'Project 05', 'Labour card', '10 Jan', 'PRO', T('Planned')], 0)],
  'Reminders at 60 / 30 / 7 days · every document stored once', 'Open document list')
S['hse'] = lapn('Sample Contracting', ['Dashboard', 'Projects', 'HSE', 'Inspections', 'Incidents', 'Training', 'Documents', 'Reports'], 'HSE',
  'Quality & safety · This month', 'New inspection', [('Inspections done', '48 / 52', 'g'), ('Toolbox talks', '22', ''), ('Open actions', '7', 'a'), ('Lost-time incidents', '0', 'g')],
  'Open actions', 'Closed with photo evidence', ['Action', 'Project', 'Found in', 'Owner', 'Due', 'Photos', 'Status'],
  [(['<b>Guard rail missing, level 2</b>', 'Project 12', 'Weekly inspection', 'HSE officer', '18 Dec', '2', T('Overdue', 'x')], 1),
   (['<b>Fire extinguisher service</b>', 'Project 08', 'Monthly check', 'Store keeper', '22 Dec', '1', T('Open', 'w')], 0),
   (['<b>Scaffold tag expired</b>', 'Project 05', 'Daily check', 'Foreman', '19 Dec', '1', T('Open', 'w')], 0),
   (['<b>First-aid box refill</b>', 'Project 12', 'Monthly check', 'Nurse', '20 Dec', '0', T('Open', 'w')], 0),
   (['<b>Housekeeping, laydown area</b>', 'Project 08', 'Weekly inspection', 'Foreman', '—', '3', T('Closed', 'ok')], 0)],
  'Every inspection, action and training record in one place', 'Monthly HSE report')

# ---------------- manpower
S['mp-pay'] = lapn('Sample Manpower Services', ['Dashboard', 'Workers', 'Clients', 'Timesheets', 'Payroll', 'WPS', 'Invoices', 'Reports'], 'Payroll',
  'Payroll · November', 'Create WPS file', [('Workers in this run', '486', ''), ('Hours from timesheets', '113,940', ''), ('Overtime hours', '9,812', 'a'), ('Ready for approval', '481', 'g')],
  'November · by client', 'Hours from client-approved timesheets', ['Client', 'Workers', 'Normal hrs', 'OT hrs', 'Timesheets', 'Approved by client', 'Status'],
  [(['<b>Client A · Facilities</b>', '142', '33,080', '2,640', 'AI-read · 142', '30 Nov', T('Approved', 'ok')], 0),
   (['<b>Client B · Construction</b>', '128', '29,950', '3,210', 'AI-read · 128', '30 Nov', T('Approved', 'ok')], 0),
   (['<b>Client C · Hospitality</b>', '96', '22,460', '1,490', 'AI-read · 96', '01 Dec', T('Approved', 'ok')], 0),
   (['<b>Client D · Logistics</b>', '74', '17,310', '1,722', 'AI-read · 74', '01 Dec', T('Approved', 'ok')], 0),
   (['<b>Client E · Retail</b>', '46', '11,140', '750', 'AI-read · 46', '—', T('5 cells to check', 'w')], 1)],
  '486 workers · 5 flagged cells waiting for a person to confirm', 'Send for approval')
S['mp-ph'] = phn('Worker app', 'My pay', 'November salary', 'Paid', 'Open payslip',
  [('Hours this month', '232 normal · 18 OT', T('Approved', 'ok')), ('Leave balance', '14 days', T('View')), ('Emirates ID', 'Renew by 20 Jan', T('Reminder', 'w'))], ['Home', 'Pay', 'Leave', 'Me'], 'Pay')
SLIP = BASE + """
body{width:780px;height:1688px;background:#F4F6FA;position:relative;overflow:hidden}
.st{height:110px;background:#141A33}.ah{background:#141A33;color:#fff;padding:30px 44px 70px}.ah small{color:#9AA6C8;font-size:26px}.ah h1{font-size:46px;margin-top:6px}
.c{margin:-36px 36px 26px;background:#fff;border-radius:28px;padding:36px 40px;box-shadow:0 10px 30px rgba(20,26,51,.10)}
.r{display:flex;justify-content:space-between;font-size:28px;padding:16px 0;border-bottom:1px solid #EEF0F5}.r span:last-child{font-weight:700}
.r.ar{direction:rtl;color:#6B7590;font-size:24px;border:0;padding:0 0 10px}.tot{display:flex;justify-content:space-between;font-size:36px;font-weight:800;padding-top:22px}
.w{margin:0 36px;background:#E0F7FB;color:#0E7490;border-radius:22px;padding:28px 34px;font-size:26px}"""
lines = [('Basic salary', 'الراتب الأساسي', '1,600.00'), ('Normal hours · 232', 'ساعات العمل العادية', '—'), ('Overtime · 18 h', 'العمل الإضافي', '225.00'),
         ('Food allowance', 'بدل الطعام', '300.00'), ('Deduction · advance', 'خصم سلفة', '−100.00')]
rows = ''.join(f'<div class=r><span>{a}<br><small style="color:#6B7590;font-size:22px">{b}</small></span><span>{c}</span></div>' for a, b, c in lines)
S['mp-payslip-ph'] = f"""<html><head><style>{SLIP}</style></head><body><div class=st></div><div class=ah><small>Sample Manpower Services</small><h1>Payslip · November</h1></div>
<div class=c><div class=r><span>Worker</span><span>W-1042 · R. Lama</span></div>{rows}<div class=tot><span>Net pay AED</span><span>2,025.00</span></div></div>
<div class=w>Paid through WPS · bank transfer 01 Dec</div>{NOTE_PH}</body></html>"""

for name, html in S.items():
    w, h = (780, 1688) if name.endswith('-ph') else (1440, 900)
    p = f"{D}/.{name}.html"; open(p, 'w').write(html)
    subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{OUT}/{name}.png'}});await b.close();}})();"""], check=True)
    os.remove(p)
    from PIL import Image
    im = Image.open(f"{OUT}/{name}.png").convert('RGB'); im.thumbnail((600, 1300) if w == 780 else (1400, 900))
    im.save(f"{OUT}/{name}.jpg", quality=82, optimize=True, progressive=True); os.remove(f"{OUT}/{name}.png")
    print('ok', name)
