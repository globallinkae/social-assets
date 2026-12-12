#!/usr/bin/env python3
"""Render SAMPLE portal screens (laptop 1440x900 + phone 780x1688) for industry landing pages set 4.
Reuses the look and helpers of ../industry-lp/shots.py. All companies, people and figures are INVENTED (no client data).
Output: img/<name>.jpg   Run: NODE_PATH=$(npm root -g) python3 shots.py   (needs Playwright + Inter font)"""
import os, subprocess
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/img'; os.makedirs(OUT, exist_ok=True)
_src = open(D + '/../industry-lp/shots.py', encoding='utf-8').read()
exec(_src[_src.index('BASE = '):_src.index('S = {}')])   # BASE, LAP, PH, lap(), phone(), T()
S = {}
# ---- AC & MEP maintenance
S['acmep'] = lap('Sample Technical Services', ['Dashboard', 'Work orders', 'AMC contracts', 'Assets', 'Technicians', 'Spare parts', 'Invoices'], 'Work orders',
  'Work orders · Today', '+ New work order', [('Open work orders', '142', ''), ('Completed today', '57', 'g'), ('Overdue PPM', '9', 'a'), ('AMCs renewing (30 days)', '21', '')],
  'Today · all teams', 'Customer signs on the technician\'s phone', ['WO', 'Customer', 'Site', 'Job', 'Technician', 'Visit', 'Status'],
  [(['WO-8841', '<b>Sample Properties</b>', 'Tower 2, Al Reem', 'Chiller PPM', 'A. Kumar', '09:00', T('Completed', 'ok')], 0),
   (['WO-8838', '<b>Sample Clinic</b>', 'Khalidiya', 'AC not cooling', 'R. Santos', '10:30', T('On site')], 0),
   (['WO-8836', '<b>Villa owner</b>', 'Khalifa City', 'Water leak, kitchen', 'M. Nair', '11:00', T('Parts needed', 'w')], 1),
   (['WO-8833', '<b>Sample School</b>', 'Mohammed Bin Zayed City', 'Fire alarm test', 'K. Thapa', '12:00', T('Scheduled')], 0),
   (['WO-8830', '<b>Sample Retail</b>', 'Mussafah', 'Duct cleaning', 'A. Kumar', '14:00', T('Scheduled')], 0),
   (['WO-8826', '<b>Sample Hotel</b>', 'Corniche', 'Pump room PPM', 'S. Pillai', '15:30', T('Scheduled')], 0),
   (['WO-8822', '<b>Sample Offices</b>', 'Al Danah', 'Light fittings', 'R. Santos', 'Yesterday', T('Invoiced', 'ok')], 0)],
  'PPM visits created automatically from every AMC contract', 'Plan tomorrow')
S['acmep-ph'] = phone('Technician app', 'WO-8836 · Villa owner', 'Water leak, kitchen · Khalifa City', 'On site 11:04', 'Get customer signature',
  [('Before & after photos', '3 before · 2 after', T('Added', 'ok')), ('Parts used', 'Flexible hose, valve', T('From van')), ('Next visit', 'AMC PPM · 14 Jan', T('Booked', 'ok'))], ['Today', 'Jobs', 'Parts', 'Me'], 'Jobs')
# ---- pest control
S['pest'] = lap('Sample Pest Control', ['Dashboard', 'Jobs', 'Contracts', 'Customers', 'Chemicals', 'Reports', 'Invoices'], 'Jobs',
  'Jobs · This week', '+ New job', [('Jobs this week', '264', ''), ('Done', '171', 'g'), ('Follow-ups due', '18', 'a'), ('Contracts renewing', '12', '')],
  'This week · all teams', 'Service report emailed after every visit', ['Job', 'Customer', 'Area', 'Treatment', 'Team', 'Date', 'Status'],
  [(['PC-4127', '<b>Sample Restaurant</b>', 'Al Reem', 'Monthly contract visit', 'Team 2', 'Mon', T('Report sent', 'ok')], 0),
   (['PC-4125', '<b>Villa owner</b>', 'Al Raha', 'Cockroach gel treatment', 'Team 1', 'Mon', T('Done', 'ok')], 0),
   (['PC-4122', '<b>Sample Warehouse</b>', 'Mussafah', 'Rodent bait stations', 'Team 3', 'Tue', T('Follow-up due', 'w')], 1),
   (['PC-4119', '<b>Sample Clinic</b>', 'Al Ain', 'General spray', 'Team 4', 'Tue', T('On the way')], 0),
   (['PC-4116', '<b>Sample Bakery</b>', 'Khalidiya', 'Flying insect control', 'Team 2', 'Wed', T('Scheduled')], 0),
   (['PC-4112', '<b>Apartment tenant</b>', 'Al Nahyan', 'Bed bug treatment, 2 visits', 'Team 1', 'Thu', T('Scheduled')], 0)],
  'Chemicals used and quantities logged on every job', 'Send reports')
S['pest-ph'] = phone('Technician app', 'PC-4122 · Sample Warehouse', 'Rodent bait stations · Mussafah', '24 stations', 'Finish & send report',
  [('Stations checked', '19 of 24', T('In progress')), ('Activity found', 'Stations 7 and 12', T('Photo', 'w')), ('Chemical used', 'Bait blocks · batch logged', T('Logged', 'ok'))], ['Today', 'Jobs', 'Stock', 'Me'], 'Jobs')
# ---- travel agencies
S['travel'] = lap('Sample Travel', ['Dashboard', 'Enquiries', 'Bookings', 'Customers', 'Visas', 'Suppliers', 'Invoices'], 'Bookings',
  'Bookings', '+ New booking', [('Bookings this month', '612', ''), ('Confirmed', '548', 'g'), ('Visas in process', '37', 'a'), ('Unpaid balances', '22', 'r')],
  'Departures · next 14 days', 'Itinerary and tickets sent on WhatsApp', ['Booking', 'Customer', 'Trip', 'Travellers', 'Agent', 'Departs', 'Status'],
  [(['TB-30418', '<b>Sample Engineering</b>', 'Corporate trip, Riyadh', '4', 'L. Mendes', '21 Dec', T('Ticketed', 'ok')], 0),
   (['TB-30415', '<b>A. Nasser family</b>', 'Holiday, Georgia', '5', 'P. Roy', '23 Dec', T('Paid', 'ok')], 0),
   (['TB-30411', '<b>J. Clarke</b>', 'Schengen visa + flights', '2', 'S. Iqbal', '28 Dec', T('Visa pending', 'w')], 1),
   (['TB-30409', '<b>Sample School</b>', 'Student tour, Singapore', '32', 'L. Mendes', '04 Jan', T('Balance due')], 0),
   (['TB-30406', '<b>M. Okafor</b>', 'Umrah package', '3', 'S. Iqbal', '06 Jan', T('Confirmed', 'ok')], 0),
   (['TB-30402', '<b>Sample Bank</b>', 'Conference, London', '6', 'P. Roy', '11 Jan', T('Quote sent')], 0)],
  'Margin per booking after supplier cost', 'Send reminders')
S['travel-ph'] = phone('Customer page', 'Booking TB-30415', 'Holiday · Georgia · 5 travellers', 'Departs 23 Dec', 'Download e-tickets',
  [('Flights', 'Out 23 Dec · back 30 Dec', T('Ticketed', 'ok')), ('Hotel', '6 nights · breakfast', T('Confirmed', 'ok')), ('Payment', 'Paid in full', T('Paid', 'ok'))], ['Trip', 'Documents', 'Pay', 'Help'], 'Trip')
# ---- pharmacies
S['pharmacy'] = lap('Sample Pharmacy Group', ['Dashboard', 'Sales & POS', 'Stock & expiry', 'Purchasing', 'Insurance claims', 'Branches', 'Reports'], 'Stock & expiry',
  'Stock & expiry', '+ Purchase order', [('Items in stock', '6,840', ''), ('Below minimum', '73', 'a'), ('Expiring in 90 days', '118', 'r'), ('Transfers today', '14', 'g')],
  'All branches · alerts first', 'Batch and expiry tracked for every item', ['Item', 'Batch', 'Branch', 'Qty', 'Min', 'Expiry', 'Status'],
  [(['<b>Paracetamol 500 mg, 24 tabs</b>', 'B24-7781', 'Al Reem', '42', '60', 'Aug 2027', T('Reorder', 'w')], 0),
   (['<b>Vitamin D3 1000 IU</b>', 'B24-6610', 'Khalidiya', '18', '20', 'Feb 2027', T('Expiring soon', 'w')], 1),
   (['<b>Baby formula, stage 1</b>', 'B25-0142', 'Al Ain', '36', '24', 'Nov 2027', T('OK', 'ok')], 0),
   (['<b>Hand sanitiser 500 ml</b>', 'B24-9935', 'Mussafah', '120', '40', 'Dec 2027', T('Transfer out')], 0),
   (['<b>Sunscreen SPF 50</b>', 'B24-5528', 'Al Reem', '9', '15', 'Jun 2027', T('Reorder', 'w')], 0),
   (['<b>Blood pressure monitor</b>', 'SN-series', 'Khalidiya', '6', '4', '—', T('OK', 'ok')], 0)],
  'Suggested orders from sales, minimum levels and expiry', 'Create purchase orders')
S['pharmacy-ph'] = phone('Branch app', 'Al Reem branch', 'Today · sales and alerts', '7 alerts', 'Scan to receive stock',
  [('Delivery orders', '12 WhatsApp orders today', T('3 to pack', 'w')), ('Insurance claims', '46 sent · 2 rejected', T('Review', 'w')), ('Stock count', 'Shelf C · 80 items', T('Start'))], ['Today', 'Stock', 'Orders', 'Me'], 'Today')
# ---- printing & signage
S['print'] = lap('Sample Print & Signs', ['Dashboard', 'Quotes', 'Jobs', 'Artwork', 'Production', 'Installation', 'Invoices'], 'Jobs',
  'Jobs in production', '+ New quote', [('Live jobs', '96', ''), ('Artwork approved', '61', 'g'), ('Waiting approval', '14', 'a'), ('Installs this week', '19', '')],
  'Production board · this week', 'Client approves artwork proofs online', ['Job', 'Client', 'Item', 'Qty', 'Machine', 'Due', 'Status'],
  [(['PJ-7720', '<b>Sample Motors</b>', 'Showroom wall graphics', '14 m²', 'Large format', '20 Dec', T('Printing')], 0),
   (['PJ-7717', '<b>Sample Clinic</b>', 'Shopfront 3D letters', '1 sign', 'CNC + LED', '22 Dec', T('Proof sent', 'w')], 1),
   (['PJ-7715', '<b>Sample Events Co.</b>', 'Roll-up banners', '40', 'Large format', '19 Dec', T('Ready', 'ok')], 0),
   (['PJ-7712', '<b>Sample Bank</b>', 'Brochures A4, 8 pages', '5,000', 'Offset', '24 Dec', T('Approved', 'ok')], 0),
   (['PJ-7709', '<b>Sample Café Group</b>', 'Menus + stickers', '1,200', 'Digital', '21 Dec', T('Finishing')], 0),
   (['PJ-7705', '<b>Sample Logistics</b>', 'Vehicle branding', '6 vans', 'Vinyl', '27 Dec', T('Install booked')], 0)],
  'Every job costed: material, machine time and install', 'Print job sheets')
S['print-ph'] = phone('Install app', 'PJ-7705 · Sample Logistics', 'Vehicle branding · 6 vans', 'Install 27 Dec', 'Upload finished photos',
  [('Site & access', 'Client depot · Mussafah', T('Confirmed', 'ok')), ('Team', '2 installers · van 3', T('Booked', 'ok')), ('Sign-off', 'Client signs on the phone', T('Pending', 'w'))], ['Today', 'Jobs', 'Photos', 'Me'], 'Jobs')
# ---- accounting & audit firms
S['accounting'] = lap('Sample Accounting & Audit', ['Dashboard', 'Clients', 'Engagements', 'Deadlines', 'Documents', 'Timesheets', 'Invoices'], 'Deadlines',
  'Deadlines · Next 30 days', '+ New engagement', [('Active clients', '318', ''), ('Due this month', '74', 'a'), ('Filed', '52', 'g'), ('Waiting for client', '19', 'r')],
  'VAT, corporate tax and audit deadlines', 'Clients upload documents to their own portal', ['Client', 'Task', 'Period', 'Partner', 'Manager', 'Due', 'Status'],
  [(['<b>Sample Trading</b>', 'VAT return', 'Q4', 'R. Shah', 'N. George', '28 Jan', T('In review')], 0),
   (['<b>Sample Contracting</b>', 'Audit fieldwork', 'FY 2026', 'H. Malik', 'D. Pereira', '15 Feb', T('Planned')], 0),
   (['<b>Sample Clinic</b>', 'Corporate tax return', 'FY 2025', 'R. Shah', 'A. Varghese', '31 Dec', T('Docs missing', 'w')], 1),
   (['<b>Sample Holdings</b>', 'Monthly bookkeeping', 'Dec', 'H. Malik', 'N. George', '10 Jan', T('In progress')], 0),
   (['<b>Sample Restaurant</b>', 'VAT return', 'Nov', 'R. Shah', 'A. Varghese', '28 Dec', T('Filed', 'ok')], 0),
   (['<b>Sample Logistics</b>', 'Payroll & WPS', 'Dec', 'H. Malik', 'D. Pereira', '01 Jan', T('Ready', 'ok')], 0)],
  'Hours on every engagement · fees vs time', 'Send document reminders')
S['accounting-ph'] = phone('Client portal', 'Sample Clinic', 'Corporate tax return · FY 2025', '3 documents needed', 'Upload documents',
  [('Bank statements', 'Jan – Dec 2025', T('Uploaded', 'ok')), ('Fixed asset list', 'Requested by your accountant', T('Needed', 'w')), ('Invoice', 'Q4 bookkeeping', T('View'))], ['Home', 'Tasks', 'Files', 'Me'], 'Tasks')
if __name__ == '__main__':
    import sys
    only = sys.argv[1:]
    for name, html in S.items():
        if only and name not in only: continue
        w, h = (780, 1688) if name.endswith('-ph') else (1440, 900)
        p = f"{D}/.{name}.html"; open(p, 'w').write(html)
        subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{OUT}/{name}.png'}});await b.close();}})();"""], check=True)
        os.remove(p)
        im = Image.open(f"{OUT}/{name}.png").convert('RGB'); im.thumbnail((600, 1300) if w == 780 else (1400, 900))
        im.save(f"{OUT}/{name}.jpg", quality=82, optimize=True, progressive=True); os.remove(f"{OUT}/{name}.png")
        print('ok', name)
