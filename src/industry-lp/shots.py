#!/usr/bin/env python3
"""Render sample portal screens (laptop 1440x900 + phone 780x1688) for the industry landing pages.
All company names, people and figures are INVENTED sample data (no client data). Output: img/<name>.jpg"""
import os, subprocess, json
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/img'; os.makedirs(OUT, exist_ok=True)
BASE = """*{box-sizing:border-box;margin:0;padding:0}body{font-family:Inter,sans-serif;color:#1B2333}"""
LAP = BASE + """
body{width:1440px;height:900px;background:#F4F6FA;display:flex}
.side{width:230px;background:#141A33;color:#C9D0E6;padding:26px 18px;font-size:15px}.side .lg{color:#fff;font-weight:700;font-size:18px;margin-bottom:30px;line-height:1.3}
.side div.i{padding:11px 12px;border-radius:8px;margin-bottom:4px}.side div.on{background:#2B3463;color:#fff;font-weight:600}
.main{flex:1;padding:28px 34px}.hd{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}
.hd h1{font-size:26px}.hd .b{background:#22D3EE;color:#03222A;font-weight:700;padding:11px 20px;border-radius:9px;font-size:15px}
.cards{display:flex;gap:16px;margin-bottom:18px}.card{flex:1;background:#fff;border-radius:12px;padding:16px 18px;box-shadow:0 1px 3px rgba(0,0,0,.06)}
.card .k{font-size:13px;color:#6B7590}.card .v{font-size:27px;font-weight:700;margin-top:4px}.g{color:#0E9F6E}.a{color:#D97706}.r{color:#DC2626}
.box{background:#fff;border-radius:12px;box-shadow:0 1px 3px rgba(0,0,0,.06);overflow:hidden}
.bh{display:flex;justify-content:space-between;padding:14px 18px;border-bottom:1px solid #E6E9F0;font-size:15px}.bh b{font-size:16px}
table{width:100%;border-collapse:collapse;font-size:15px}th{text-align:left;color:#6B7590;font-weight:600;padding:11px 18px;background:#FAFBFD;font-size:13px}
td{padding:12px 18px;border-top:1px solid #EEF0F5}tr.fl td{background:#FFF7E6}
.tg{background:#E0F7FB;color:#0E7490;font-weight:600;font-size:12px;padding:4px 10px;border-radius:20px;white-space:nowrap}.tg.w{background:#FDE7C2;color:#92400E}.tg.ok{background:#DCFCE7;color:#166534}.tg.x{background:#FEE2E2;color:#991B1B}
.ft{display:flex;justify-content:space-between;padding:14px 18px;border-top:1px solid #E6E9F0;font-size:15px}.ft .p{background:#141A33;color:#fff;padding:9px 18px;border-radius:8px;font-weight:600}"""
PH = BASE + """
body{width:780px;height:1688px;background:#F4F6FA;position:relative;overflow:hidden}
.st{height:110px;background:#141A33}.ah{background:#141A33;color:#fff;padding:30px 44px 80px}.ah small{color:#9AA6C8;font-size:26px}.ah h1{font-size:46px;margin-top:6px}
.big{margin:-40px 36px 34px;background:#fff;border-radius:28px;padding:46px 40px;box-shadow:0 10px 30px rgba(20,26,51,.10)}
.big .k{font-size:26px;color:#6B7590}.big .v{font-size:68px;font-weight:800;margin:10px 0 30px}.big .btn{background:#22D3EE;color:#03222A;text-align:center;font-weight:700;font-size:32px;border-radius:20px;padding:26px}
.li{margin:0 36px 24px;background:#fff;border-radius:22px;padding:42px 34px;display:flex;justify-content:space-between;align-items:center;font-size:28px;box-shadow:0 1px 3px rgba(0,0,0,.06)}
.li b{display:block;font-size:30px}.li span.s{color:#6B7590;font-size:24px}
.tg{background:#E0F7FB;color:#0E7490;font-weight:700;font-size:22px;padding:8px 18px;border-radius:30px;white-space:nowrap}.tg.w{background:#FDE7C2;color:#92400E}.tg.ok{background:#DCFCE7;color:#166534}
.nav{position:absolute;bottom:0;left:0;right:0;height:150px;background:#fff;border-top:1px solid #E6E9F0;display:flex;justify-content:space-around;align-items:center;font-size:22px;color:#6B7590}.nav .on{color:#5B2EE0;font-weight:700}"""

def lap(brand, menu, on, title, btn, cards, box_title, box_right, cols, rows, foot_l, foot_r):
    side = ''.join(f'<div class="i{" on" if m == on else ""}">{m}</div>' for m in menu)
    cs = ''.join(f'<div class=card><div class=k>{k}</div><div class="v {c}">{v}</div></div>' for k, v, c in cards)
    th = ''.join(f'<th>{c}</th>' for c in cols)
    tr = ''.join(f'<tr class="{"fl" if fl else ""}">' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r, fl in rows)
    return f"""<html><head><style>{LAP}</style></head><body><div class=side><div class=lg>{brand}</div>{side}</div>
<div class=main><div class=hd><h1>{title}</h1><div class=b>{btn}</div></div><div class=cards>{cs}</div>
<div class=box><div class=bh><b>{box_title}</b><span>{box_right}</span></div><table><tr>{th}</tr>{tr}</table>
<div class=ft><span>{foot_l}</span><span class=p>{foot_r}</span></div></div></div></body></html>"""

def phone(sub, title, k, v, btn, items, nav, on):
    li = ''.join(f'<div class=li><div><b>{a}</b><span class=s>{b}</span></div>{t}</div>' for a, b, t in items)
    nv = ''.join(f'<div class="{"on" if n == on else ""}">{n}</div>' for n in nav)
    return f"""<html><head><style>{PH}</style></head><body><div class=st></div><div class=ah><small>{sub}</small><h1>{title}</h1></div>
<div class=big><div class=k>{k}</div><div class=v>{v}</div><div class=btn>{btn}</div></div>{li}<div class=nav>{nv}</div></body></html>"""

T = lambda s, c='': f'<span class="tg {c}">{s}</span>'
S = {}
# ---- clinic
S['clinic'] = lap('Sample Medical Centre', ['Dashboard', 'Appointments', 'Patients', 'Doctors & rota', 'Billing & insurance', 'Licences', 'Reports'], 'Appointments',
  'Appointments · Today', '+ New appointment', [('Booked today', '86', ''), ('Checked in', '41', 'g'), ('Waiting now', '6', 'a'), ('No-shows this week', '3', 'r')],
  'Tuesday 15 Dec · all clinics', 'Reminders sent by WhatsApp', ['Time', 'Patient', 'File no.', 'Doctor', 'Clinic', 'Payment', 'Status'],
  [(['09:00', '<b>A. Rahman</b>', 'P-20431', 'Dr. L. Haddad', 'Dental', 'Insurance', T('Checked in', 'ok')], 0),
   (['09:15', '<b>S. Joseph</b>', 'P-18802', 'Dr. M. Saleh', 'General', 'Card', T('With doctor')], 0),
   (['09:30', '<b>F. Khoury</b>', 'P-21107', 'Dr. L. Haddad', 'Dental', 'Insurance', T('Waiting', 'w')], 1),
   (['09:45', '<b>R. Menon</b>', 'P-19950', 'Dr. N. Farah', 'Dermatology', 'Cash', T('Confirmed')], 0),
   (['10:00', '<b>H. Nasser</b>', 'P-21233', 'Dr. M. Saleh', 'General', 'Insurance', T('Confirmed')], 0),
   (['10:15', '<b>L. Pereira</b>', 'P-17640', 'Dr. N. Farah', 'Dermatology', 'Card', T('Confirmed')], 0),
   (['10:30', '<b>O. Aziz</b>', 'P-21240', 'Dr. L. Haddad', 'Dental', 'Insurance', T('New patient')], 0)],
  '1 insurance approval pending · 2 staff licences renew in 30 days', 'Open daily report')
S['clinic-ph'] = phone('Sample Medical Centre', 'My appointment', 'Tuesday 15 Dec · 09:30', 'Dental · Dr. Haddad', 'Confirm or reschedule',
  [('Reminder sent', 'WhatsApp · yesterday 18:00', T('Sent', 'ok')), ('Insurance', 'Approval requested', T('Pending', 'w')), ('Invoice', 'After your visit', T('PDF'))], ['Home', 'Visits', 'Invoices', 'Profile'], 'Visits')
# ---- cleaning
S['cleaning'] = lap('Sample Cleaning Services', ['Dashboard', 'Jobs today', 'Contracts', 'Teams', 'Quotes', 'Invoices', 'Supplies'], 'Jobs today',
  'Jobs · Today', '+ New job', [('Jobs today', '58', ''), ('Completed', '34', 'g'), ('In progress', '19', 'a'), ('Invoiced this month', 'AED 186,400', '')],
  'Wednesday 16 Dec · all teams', 'Photos before / after required', ['Time', 'Client / site', 'Service', 'Team', 'Check-in', 'Photos', 'Status'],
  [(['07:00', '<b>Marina Tower – lobby</b>', 'Daily contract', 'Team A', '06:52 · on site', '12', T('Done', 'ok')], 0),
   (['08:00', '<b>Villa 14, Khalifa City</b>', 'Deep cleaning', 'Team C', '07:58 · on site', '8', T('In progress')], 0),
   (['09:00', '<b>Office 1203, Al Reem</b>', 'Office cleaning', 'Team B', '09:21 · late', '—', T('Late start', 'w')], 1),
   (['10:00', '<b>Clinic, Mussafah</b>', 'Sanitising', 'Team D', '—', '—', T('Scheduled')], 0),
   (['11:00', '<b>Apartment 2204, Yas</b>', 'Move-out cleaning', 'Team A', '—', '—', T('Scheduled')], 0),
   (['13:00', '<b>Retail unit G-12</b>', 'Window cleaning', 'Team E', '—', '—', T('Scheduled')], 0),
   (['15:00', '<b>School, Al Ain</b>', 'Daily contract', 'Team F', '—', '—', T('Scheduled')], 0)],
  '1 team started late · client notified automatically', 'Invoice completed jobs')
S['cleaning-ph'] = phone('Team C · Supervisor', 'Villa 14', 'Deep cleaning · started 07:58', '3 of 6 rooms', 'Upload after photos',
  [('Kitchen', 'Before + after photos', T('Done', 'ok')), ('Living room', 'Before photo', T('In progress')), ('Bedrooms 1–3', 'Not started', T('To do', 'w'))], ['Today', 'Jobs', 'Check-in', 'Me'], 'Jobs')
# ---- IT firm
S['itdesk'] = lap('Sample IT Solutions', ['Dashboard', 'Service desk', 'AMC contracts', 'Projects', 'Assets', 'Quotes & invoices', 'Reports'], 'Service desk',
  'Service desk', '+ New ticket', [('Open tickets', '27', ''), ('Inside SLA', '96%', 'g'), ('Due in 2 hours', '4', 'a'), ('AMC renewals (30 days)', '6', '')],
  'All clients · this week', 'SLA clock running', ['Ticket', 'Client', 'Issue', 'Priority', 'Engineer', 'SLA left', 'Status'],
  [(['T-4821', '<b>Sample Logistics</b>', 'CCTV recorder offline', 'High', 'R. Das', '1 h 40 m', T('On site')], 1),
   (['T-4819', '<b>Sample Clinic</b>', 'Firewall VPN users', 'Medium', 'A. Karim', '5 h 10 m', T('Remote')], 0),
   (['T-4816', '<b>Sample Trading</b>', 'Access control door 3', 'Medium', 'J. Cruz', '7 h 30 m', T('Parts ordered', 'w')], 0),
   (['T-4812', '<b>Sample School</b>', 'Wi-Fi coverage block B', 'Low', 'R. Das', '2 days', T('Planned')], 0),
   (['T-4809', '<b>Sample Hotel</b>', 'Server backup failed', 'High', 'A. Karim', '—', T('Resolved', 'ok')], 0),
   (['T-4805', '<b>Sample Contracting</b>', 'New laptops x12', 'Low', 'M. Ali', '—', T('Resolved', 'ok')], 0)],
  'Client gets updates automatically · AMC hours tracked per contract', 'Close & invoice')
S['itdesk-ph'] = phone('Engineer app', 'T-4821', 'Sample Logistics · CCTV', 'SLA 1 h 40 m', 'Check in on site',
  [('Site photos', 'Before / after', T('Required', 'w')), ('Parts used', 'From van stock', T('Add')), ('Client signature', 'On the phone', T('At close'))], ['Tickets', 'Map', 'Stock', 'Me'], 'Tickets')
# ---- retail
S['retail'] = lap('Sample Retail Group', ['Dashboard', 'Sales by store', 'Stock', 'Purchase orders', 'Tenants & leases', 'Promotions', 'Reports'], 'Stock',
  'Stock · All stores', '+ Purchase order', [('Sales today', 'AED 48,920', ''), ('Items below minimum', '14', 'a'), ('Stock value', 'AED 1.28 m', ''), ('Transfers pending', '3', '')],
  'Low stock and fast movers', 'Updated live from the tills', ['SKU', 'Item', 'Store', 'On hand', 'Minimum', 'Sold (7 days)', 'Action'],
  [(['GR-1042', '<b>Arabic coffee 500 g</b>', 'Al Ain', '18', '40', '126', T('Reorder', 'w')], 1),
   (['GR-2210', '<b>Dates premium 1 kg</b>', 'Abu Dhabi', '22', '30', '88', T('Transfer')], 0),
   (['HB-0318', '<b>Oud perfume 100 ml</b>', 'Dubai', '9', '12', '31', T('Reorder', 'w')], 0),
   (['EL-7730', '<b>Phone charger USB-C</b>', 'Al Ain', '64', '25', '142', T('OK', 'ok')], 0),
   (['HM-5521', '<b>Prayer mat</b>', 'Abu Dhabi', '40', '20', '37', T('OK', 'ok')], 0),
   (['GR-1188', '<b>Saffron 4 g</b>', 'Dubai', '11', '15', '24', T('Reorder', 'w')], 0)],
  'Purchase orders drafted automatically from minimum levels', 'Review 3 orders')
S['retail-ph'] = phone('Manager app', 'Today', 'Sales · 3 stores', 'AED 48,920', 'Open sales report',
  [('Al Ain', 'AED 21,340 · 412 receipts', T('+8%', 'ok')), ('Abu Dhabi', 'AED 16,880 · 297 receipts', T('+3%', 'ok')), ('Dubai', 'AED 10,700 · 188 receipts', T('−4%', 'w'))], ['Home', 'Stock', 'Orders', 'Me'], 'Home')
# ---- private office
S['office'] = lap('Sample Private Office', ['Overview', 'Approvals', 'Properties', 'Companies', 'Documents', 'Renewals', 'Staff'], 'Renewals',
  'Renewals & approvals', '+ Add document', [('Waiting for your approval', '5', 'a'), ('Renewals in 60 days', '12', ''), ('Rent cheques this month', '18', ''), ('Overdue', '0', 'g')],
  'Next 60 days', 'Reminders at 60 / 30 / 7 days', ['Item', 'Entity', 'Type', 'Expires', 'Owner', 'Days left', 'Status'],
  [(['Trade licence', '<b>Holding company</b>', 'Licence', '28 Dec 2026', 'PRO', '19', T('In progress', 'w')], 1),
   (['Tenancy · Unit 402', '<b>Tower A</b>', 'Lease', '05 Jan 2027', 'Property', '27', T('Renewal offer')], 0),
   (['Vehicle insurance', '<b>Fleet · 3 cars</b>', 'Insurance', '12 Jan 2027', 'Admin', '34', T('Quotes in')], 0),
   (['Residence visa', '<b>Driver</b>', 'Visa', '20 Jan 2027', 'PRO', '42', T('Planned')], 0),
   (['Maintenance AMC', '<b>Villa compound</b>', 'Contract', '01 Feb 2027', 'Property', '54', T('Planned')], 0),
   (['Office lease', '<b>Head office</b>', 'Lease', '—', 'Admin', '—', T('Renewed', 'ok')], 0)],
  'Every document stored once, with access by role and a full audit log', 'Approve 5 items')
S['office-ph'] = phone('Approvals', 'Waiting for you', 'Trade licence renewal', 'AED 14,250', 'Approve with PIN',
  [('Tenancy renewal · Unit 402', 'Offer attached', T('Review', 'w')), ('Vehicle insurance', '3 quotes compared', T('Review', 'w')), ('Office supplies', 'AED 1,180', T('Approved', 'ok'))], ['Home', 'Approvals', 'Docs', 'Me'], 'Approvals')

# ---- staff rota / attendance (generic, used by clinics + cleaning)
S['rota'] = lap('Sample Services Co.', ['Dashboard', 'Today on site', 'Rota', 'Attendance', 'Leave', 'Documents', 'Payroll'], 'Attendance',
  'Attendance · This week', 'Export to payroll', [('On duty now', '64', 'g'), ('Late today', '2', 'a'), ('On leave', '5', ''), ('Documents expiring (30 days)', '7', 'r')],
  'Week 51 · all teams', 'Check-in by phone with location', ['Name', 'Team', 'Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Hours'],
  [(['<b>M. Santos</b>', 'Team A', '8', '8', '8', '9', '8', '<b>41</b>'], 0),
   (['<b>K. Boateng</b>', 'Team A', '8', '8', '8', '8', '8', '<b>40</b>'], 0),
   (['<b>R. Gurung</b>', 'Team B', '8', '8', '8', T('Late', 'w'), '8', '<b>39.5</b>'], 1),
   (['<b>N. Fernando</b>', 'Team C', '8', T('Leave'), T('Leave'), '8', '8', '<b>24</b>'], 0),
   (['<b>A. Mahmoud</b>', 'Team C', '9', '8', '8', '8', '8', '<b>41</b>'], 0),
   (['<b>J. Dela Cruz</b>', 'Team D', '8', '8', '10', '8', '8', '<b>42</b>'], 0),
   (['<b>S. Rai</b>', 'Team D', '8', '8', '8', '8', '8', '<b>40</b>'], 0)],
  '1 shift over 10 hours flagged · 7 visas or IDs renew in the next 30 days', 'Approve week')

for name, html in S.items():
    w, h = (780, 1688) if name.endswith('-ph') else (1440, 900)
    p = f"{D}/.{name}.html"; open(p, 'w').write(html)
    subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{OUT}/{name}.png'}});await b.close();}})();"""], check=True)
    os.remove(p)
    from PIL import Image
    im = Image.open(f"{OUT}/{name}.png").convert('RGB'); im.thumbnail((600, 1300) if w == 780 else (1400, 900))
    im.save(f"{OUT}/{name}.jpg", quality=82, optimize=True, progressive=True); os.remove(f"{OUT}/{name}.png")
    print('ok', name)
