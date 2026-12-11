#!/usr/bin/env python3
"""Fresh SAMPLE screens for the batch-3 videos that were blocked (r03 install, r04 cleaning, r11 private office).
All companies, people and figures are INVENTED; currency AED; no client names, no Rs, no real office details.
Laptop 1440x900, phone 780x1688 -> img/<name>.jpg.  Run: python3 shots_b4.py"""
import os, subprocess
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/img'
BASE = """*{box-sizing:border-box;margin:0;padding:0}body{font-family:Inter,sans-serif;color:#1B2333}
.smp{position:absolute;right:16px;bottom:12px;font-size:12px;color:#8A93AB;letter-spacing:.02em}"""
LAP = BASE + """
body{width:1440px;height:900px;background:#F4F6FA;display:flex;position:relative}
.side{width:230px;background:VAR_SIDE;color:#C9D0E6;padding:26px 18px;font-size:15px}.side .lg{color:#fff;font-weight:700;font-size:18px;margin-bottom:30px;line-height:1.3}
.side div.i{padding:11px 12px;border-radius:8px;margin-bottom:4px}.side div.on{background:rgba(255,255,255,.14);color:#fff;font-weight:600}
.main{flex:1;padding:28px 34px}.hd{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}
.hd h1{font-size:26px}.hd .b{background:VAR_AC;color:#fff;font-weight:700;padding:11px 20px;border-radius:9px;font-size:15px}
.cards{display:flex;gap:16px;margin-bottom:18px}.card{flex:1;background:#fff;border-radius:12px;padding:16px 18px;box-shadow:0 1px 3px rgba(0,0,0,.06)}
.card .k{font-size:13px;color:#6B7590}.card .v{font-size:27px;font-weight:700;margin-top:4px}.g{color:#0E9F6E}.a{color:#D97706}.r{color:#DC2626}
.box{background:#fff;border-radius:12px;box-shadow:0 1px 3px rgba(0,0,0,.06);overflow:hidden}
.bh{display:flex;justify-content:space-between;padding:14px 18px;border-bottom:1px solid #E6E9F0;font-size:15px}.bh b{font-size:16px}
table{width:100%;border-collapse:collapse;font-size:15px}th{text-align:left;color:#6B7590;font-weight:600;padding:11px 16px;background:#FAFBFD;font-size:13px}
td{padding:12px 16px;border-top:1px solid #EEF0F5}tr.fl td{background:#FFF7E6}td.n,th.n{text-align:right}
.tg{background:#E0F2FE;color:#075985;font-weight:600;font-size:12px;padding:4px 10px;border-radius:20px;white-space:nowrap}.tg.w{background:#FDE7C2;color:#92400E}.tg.ok{background:#DCFCE7;color:#166534}.tg.x{background:#FEE2E2;color:#991B1B}
.ft{display:flex;justify-content:space-between;align-items:center;padding:14px 18px;border-top:1px solid #E6E9F0;font-size:15px}.ft .p{background:VAR_SIDE;color:#fff;padding:9px 18px;border-radius:8px;font-weight:600}"""
PH = BASE + """
body{width:780px;height:1688px;background:#F4F6FA;position:relative;overflow:hidden}
.st{height:110px;background:VAR_SIDE}.ah{background:VAR_SIDE;color:#fff;padding:30px 44px 80px}.ah small{color:#B8C2DE;font-size:26px}.ah h1{font-size:46px;margin-top:6px}
.big{margin:-40px 36px 34px;background:#fff;border-radius:28px;padding:46px 40px;box-shadow:0 10px 30px rgba(20,26,51,.10)}
.big .k{font-size:26px;color:#6B7590}.big .v{font-size:60px;font-weight:800;margin:10px 0 30px}.big .btn{background:VAR_AC;color:#fff;text-align:center;font-weight:700;font-size:32px;border-radius:20px;padding:26px}
.li{margin:0 36px 24px;background:#fff;border-radius:22px;padding:38px 34px;display:flex;justify-content:space-between;align-items:center;font-size:28px;box-shadow:0 1px 3px rgba(0,0,0,.06)}
.li b{display:block;font-size:30px}.li span.s{color:#6B7590;font-size:24px}
.tg{background:#E0F2FE;color:#075985;font-weight:700;font-size:22px;padding:8px 18px;border-radius:30px;white-space:nowrap}.tg.w{background:#FDE7C2;color:#92400E}.tg.ok{background:#DCFCE7;color:#166534}
.nav{position:absolute;bottom:0;left:0;right:0;height:150px;background:#fff;border-top:1px solid #E6E9F0;display:flex;justify-content:space-around;align-items:center;font-size:22px;color:#6B7590}.nav .on{color:VAR_AC;font-weight:700}
.smp{bottom:160px;right:36px;font-size:20px}"""
SMP = '<div class=smp>Sample screen · invented data</div>'

def css(t, side, ac): return t.replace('VAR_SIDE', side).replace('VAR_AC', ac)

def lap(theme, brand, menu, on, title, btn, cards, box_title, box_right, cols, rows, foot_l, foot_r, num=()):
    side = ''.join(f'<div class="i{" on" if m == on else ""}">{m}</div>' for m in menu)
    cs = ''.join(f'<div class=card><div class=k>{k}</div><div class="v {c}">{v}</div></div>' for k, v, c in cards)
    th = ''.join(f'<th class="{"n" if i in num else ""}">{c}</th>' for i, c in enumerate(cols))
    tr = ''.join(f'<tr class="{"fl" if fl else ""}">' + ''.join(f'<td class="{"n" if i in num else ""}">{x}</td>' for i, x in enumerate(r)) + '</tr>' for r, fl in rows)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{css(LAP, *theme)}</style></head><body><div class=side><div class=lg>{brand}</div>{side}</div>
<div class=main><div class=hd><h1>{title}</h1><div class=b>{btn}</div></div><div class=cards>{cs}</div>
<div class=box><div class=bh><b>{box_title}</b><span>{box_right}</span></div><table><tr>{th}</tr>{tr}</table>
<div class=ft><span>{foot_l}</span><span class=p>{foot_r}</span></div></div></div>{SMP}</body></html>"""

def phone(theme, sub, title, k, v, btn, items, nav, on):
    li = ''.join(f'<div class=li><div><b>{a}</b><span class=s>{b}</span></div>{t}</div>' for a, b, t in items)
    nv = ''.join(f'<div class="{"on" if n == on else ""}">{n}</div>' for n in nav)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{css(PH, *theme)}</style></head><body><div class=st></div><div class=ah><small>{sub}</small><h1>{title}</h1></div>
<div class=big><div class=k>{k}</div><div class=v>{v}</div><div class=btn>{btn}</div></div>{li}<div class=nav>{nv}</div>{SMP}</body></html>"""

T = lambda s, c='': f'<span class="tg {c}">{s}</span>'
S = {}
# ---------- r03 install / after-sales (trading, LED & AV supply-and-install) ----------
IN = ('#10233F', '#2563EB')
S['inst-orders'] = lap(IN, 'Sample Trading &amp; Installations', ['Dashboard', 'Quotes', 'Orders', 'Installations', 'Service visits', 'Warranty &amp; AMC', 'Invoices'], 'Installations',
  'Installations · Timeline', '+ Book installation', [('Signed this month', 'AED 412,800', ''), ('Installs this week', '14', ''), ('Waiting for site ready', '3', 'a'), ('Handed over (30 days)', '26', 'g')],
  'From signed quote to hand-over', 'Client updated at every step', ['Order', 'Client / site', 'Item', 'Signed', 'Install date', 'Technician', 'Status'],
  [(['SO-2417', '<b>Sample Mall · atrium</b>', 'LED screen 4×2 m', '07 Dec', '13 Dec', 'Team 2', T('Scheduled')], 0),
   (['SO-2412', '<b>Sample Clinic, Al Ain</b>', 'Queue display set', '05 Dec', '12 Dec', 'Team 1', T('On site')], 0),
   (['SO-2409', '<b>Sample School</b>', 'Classroom screens ×18', '03 Dec', '—', '—', T('Site not ready', 'w')], 1),
   (['SO-2401', '<b>Sample Hotel lobby</b>', 'Video wall 3×3', '28 Nov', '10 Dec', 'Team 3', T('Testing')], 0),
   (['SO-2396', '<b>Sample Showroom</b>', 'Facade LED signage', '25 Nov', '08 Dec', 'Team 2', T('Handed over', 'ok')], 0),
   (['SO-2390', '<b>Sample Office tower</b>', 'Meeting room AV ×6', '21 Nov', '04 Dec', 'Team 1', T('Handed over', 'ok')], 0)],
  'Warranty starts automatically at hand-over', 'Open hand-over forms')
S['inst-service'] = lap(IN, 'Sample Trading &amp; Installations', ['Dashboard', 'Quotes', 'Orders', 'Installations', 'Service visits', 'Warranty &amp; AMC', 'Invoices'], 'Warranty &amp; AMC',
  'Warranty &amp; service', '+ Service visit', [('Service visits due (30 days)', '22', ''), ('Warranties ending (60 days)', '9', 'a'), ('AMC renewals', 'AED 96,500', ''), ('Repeat orders this quarter', '31', 'g')],
  'Next 60 days', 'Reminders at 60 / 30 / 7 days', ['Client', 'Installed', 'Warranty ends', 'Next service', 'AMC offer', 'Status'],
  [(['<b>Sample Hotel lobby</b>', 'Video wall · Dec 2025', '10 Jan 2027', '05 Jan', 'AED 18,000 / yr', T('Offer sent')], 0),
   (['<b>Sample Mall · car park</b>', 'Guidance signs · Jan 2026', '22 Jan 2027', '15 Jan', 'AED 24,500 / yr', T('Renewal due', 'w')], 1),
   (['<b>Sample Bank branch</b>', 'Queue system · Feb 2026', '14 Feb 2027', '02 Feb', 'AED 9,800 / yr', T('Planned')], 0),
   (['<b>Sample Clinic, Al Ain</b>', 'Displays · Dec 2026', 'Dec 2027', '12 Mar', 'AED 6,200 / yr', T('Planned')], 0),
   (['<b>Sample Office tower</b>', 'Meeting AV · Dec 2026', 'Dec 2027', '04 Mar', 'AED 15,000 / yr', T('Renewed', 'ok')], 0)],
  'Every visit logged with photos, parts and client signature', 'Send renewal offers')
S['inst-tech-ph'] = phone(IN, 'Technician app · Team 2', 'SO-2417', 'Sample Mall · atrium', 'LED screen 4×2 m', 'Check in on site',
  [('Site photos', 'Before / after', T('Required', 'w')), ('Test checklist', '12 points', T('0 / 12')), ('Client signature', 'On this phone', T('At hand-over'))], ['Today', 'Jobs', 'Stock', 'Me'], 'Jobs')
# ---------- r04 cleaning: bookings, crews, payroll, profit per job ----------
CL = ('#0E3B34', '#0D9488')
S['clean-profit'] = lap(CL, 'Sample Cleaning Services', ['Dashboard', 'Bookings', 'Jobs today', 'Crews', 'Profit per job', 'Crew payroll', 'Invoices'], 'Profit per job',
  'Profit per job · Today', 'Export report', [('Revenue today', 'AED 24,860', ''), ('Crew cost', 'AED 9,140', ''), ('Supplies', 'AED 1,310', ''), ('Profit today', 'AED 14,410 · 58%', 'g')],
  'Wednesday 16 Dec · completed jobs', 'Crew hours from phone check-in', ['Job', 'Client / site', 'Service', 'Crew', 'Hours', 'Price', 'Cost', 'Profit'],
  [(['J-8804', '<b>Sample Tower – lobby</b>', 'Daily contract', 'Crew A · 3', '9.0', 'AED 1,450', 'AED 540', '<b class=g>AED 910</b>'], 0),
   (['J-8806', '<b>Villa, Khalifa City</b>', 'Deep cleaning', 'Crew C · 4', '22.0', 'AED 2,200', 'AED 1,420', '<b class=g>AED 780</b>'], 0),
   (['J-8809', '<b>Office 1203, Al Reem</b>', 'Office cleaning', 'Crew B · 2', '7.5', 'AED 600', 'AED 690', '<b class=r>−AED 90</b>'], 1),
   (['J-8811', '<b>Clinic, Mussafah</b>', 'Sanitising', 'Crew D · 2', '4.0', 'AED 950', 'AED 310', '<b class=g>AED 640</b>'], 0),
   (['J-8814', '<b>Apartment, Yas</b>', 'Move-out cleaning', 'Crew A · 3', '6.0', 'AED 1,100', 'AED 420', '<b class=g>AED 680</b>'], 0),
   (['J-8817', '<b>Retail unit G-12</b>', 'Window cleaning', 'Crew E · 2', '3.5', 'AED 700', 'AED 260', '<b class=g>AED 440</b>'], 0)],
  '1 job below cost · office contract price under review', 'Open job J-8809', num=(4, 5, 6, 7))
S['clean-payroll'] = lap(CL, 'Sample Cleaning Services', ['Dashboard', 'Bookings', 'Jobs today', 'Crews', 'Profit per job', 'Crew payroll', 'Invoices'], 'Crew payroll',
  'Crew payroll · December', 'Create WPS file', [('Crew members', '146', ''), ('Jobs completed', '1,284', ''), ('Overtime hours', '312', 'a'), ('Payroll ready', 'AED 418,600', 'g')],
  'Hours and jobs counted from the job records', 'No timesheets to collect', ['Name', 'Crew', 'Jobs', 'Hours', 'Overtime', 'Allowances', 'Net pay'],
  [(['<b>M. Santos</b>', 'Crew A', '64', '208', '12', 'AED 300', '<b>AED 2,940</b>'], 0),
   (['<b>K. Boateng</b>', 'Crew A', '61', '204', '8', 'AED 300', '<b>AED 2,860</b>'], 0),
   (['<b>R. Gurung</b>', 'Crew B', '58', '210', '14', 'AED 300', '<b>AED 2,990</b>'], 0),
   (['<b>N. Fernando</b>', 'Crew C', '49', '176', '0', 'AED 250', '<b>AED 2,410</b>'], 0),
   (['<b>J. Dela Cruz</b>', 'Crew D', '66', '216', '18', 'AED 300', '<b>AED 3,080</b>'], 1),
   (['<b>S. Rai</b>', 'Crew E', '57', '200', '6', 'AED 250', '<b>AED 2,780</b>'], 0)],
  '1 crew member over 10 hours on 2 days · flagged for review', 'Approve payroll', num=(2, 3, 4, 5, 6))
S['clean-crew-ph'] = phone(CL, 'Crew C · Supervisor', 'Villa, Khalifa City', 'Deep cleaning · 4 crew', 'Checked in 07:58', 'Job done · upload photos',
  [('Kitchen', 'Before + after photos', T('Done', 'ok')), ('Living room', 'After photo', T('Done', 'ok')), ('Bedrooms 1–3', 'Client checklist', T('In progress'))], ['Today', 'Jobs', 'Check-in', 'Me'], 'Jobs')
# ---------- r11 private office: several entities, licences, payroll by entity ----------
PO = ('#1E1B3A', '#7C3AED')
S['po-entities'] = lap(PO, 'Family Office Portal', ['Overview', 'Approvals', 'Companies', 'Licences', 'Properties', 'Payroll', 'Documents'], 'Companies',
  'Companies', '+ Add company', [('Companies', '9', ''), ('Licences renewing (60 days)', '3', 'a'), ('Staff across companies', '268', ''), ('Documents stored', '4,860', '')],
  'All companies · one view', 'Access by role · full audit log', ['Company', 'Activity', 'Trade licence', 'Expires', 'Staff', 'December payroll'],
  [(['<b>Holding company</b>', 'Investment', 'Active', '28 Dec 2026', '12', T('Ready', 'ok')], 1),
   (['<b>Real estate company</b>', 'Property management', 'Active', '14 Mar 2027', '38', T('Ready', 'ok')], 0),
   (['<b>Trading company</b>', 'General trading', 'Active', '02 Feb 2027', '56', T('Waiting approval', 'w')], 0),
   (['<b>Contracting company</b>', 'Fit-out', 'Active', '19 Jan 2027', '83', T('Ready', 'ok')], 0),
   (['<b>Services company</b>', 'Facility services', 'Active', '30 Apr 2027', '25', T('Ready', 'ok')], 0)],
  'Trade licence renewal started · PRO assigned', 'Open renewals')
S['po-payroll'] = lap(PO, 'Family Office Portal', ['Overview', 'Approvals', 'Companies', 'Licences', 'Properties', 'Payroll', 'Documents'], 'Payroll',
  'Payroll · December 2026', 'Create WPS files', [('Companies in this run', '9', ''), ('Staff paid', '268', ''), ('Total net pay', 'AED 1.62 m', ''), ('WPS files ready', '8 of 9', 'a')],
  'Payroll by company', 'Each company keeps its own WPS file and bank', ['Company', 'Staff', 'Gross', 'Deductions', 'Net pay', 'WPS file', 'Status'],
  [(['<b>Holding company</b>', '12', 'AED 214,000', 'AED 3,200', 'AED 210,800', 'Ready', T('Approved', 'ok')], 0),
   (['<b>Real estate company</b>', '38', 'AED 302,400', 'AED 4,100', 'AED 298,300', 'Ready', T('Approved', 'ok')], 0),
   (['<b>Trading company</b>', '56', 'AED 361,900', 'AED 6,350', 'AED 355,550', '—', T('Waiting for you', 'w')], 1),
   (['<b>Contracting company</b>', '83', 'AED 498,700', 'AED 9,800', 'AED 488,900', 'Ready', T('Approved', 'ok')], 0),
   (['<b>Services company</b>', '25', 'AED 141,200', 'AED 1,900', 'AED 139,300', 'Ready', T('Approved', 'ok')], 0)],
  'Private: runs on your own server · nothing shared outside the office', 'Approve with pin', num=(1, 2, 3, 4))
S['po-approve-ph'] = phone(PO, 'Approvals', 'Waiting for you', 'December payroll · Trading company', 'AED 355,550', 'Approve with pin',
  [('Trade licence renewal', 'Holding company · 19 days', T('Review', 'w')), ('Tenancy renewal', 'Unit 402 · offer attached', T('Review', 'w')), ('Payroll · 8 companies', 'WPS files ready', T('Approved', 'ok'))], ['Home', 'Approvals', 'Docs', 'Me'], 'Approvals')

if __name__ == '__main__':
    for name, html in S.items():
        w, h = (780, 1688) if name.endswith('-ph') else (1440, 900)
        p = f"{D}/.{name}.html"; open(p, 'w', encoding='utf-8').write(html)
        subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{OUT}/{name}.png'}});await b.close();}})();"""], check=True)
        os.remove(p)
        im = Image.open(f"{OUT}/{name}.png").convert('RGB')
        im.save(f"{OUT}/{name}.jpg", quality=86, optimize=True, progressive=True); os.remove(f"{OUT}/{name}.png")
        print('ok', name)
