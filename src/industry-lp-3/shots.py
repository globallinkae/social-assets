#!/usr/bin/env python3
"""Render SAMPLE portal screens (laptop 1440x900 + phone 780x1688) for industry landing pages set 3.
Reuses the look and helpers of ../industry-lp/shots.py. All companies, people and figures are INVENTED (no client data).
Output: img/<name>.jpg   Run: NODE_PATH=$(npm root -g) python3 shots.py   (needs Playwright + Inter font)"""
import os, subprocess
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/img'; os.makedirs(OUT, exist_ok=True)
_src = open(D + '/../industry-lp/shots.py', encoding='utf-8').read()
exec(_src[_src.index('BASE = '):_src.index('S = {}')])   # BASE, LAP, PH, lap(), phone(), T()
S = {}
# ---- auto garages & workshops
S['garage'] = lap('Sample Auto Service', ['Dashboard', 'Job cards', 'Vehicles', 'Customers', 'Parts & stock', 'Invoices & VAT', 'Reports'], 'Job cards',
  'Job cards · Today', '+ New job card', [('Cars in workshop', '38', ''), ('Ready for pickup', '11', 'g'), ('Waiting approval', '6', 'a'), ('Parts on order', '9', '')],
  'Sunday 20 Dec · all bays', 'Customer approves extra work on WhatsApp', ['Job', 'Vehicle', 'Customer', 'Work', 'Technician', 'Bay', 'Status'],
  [(['JC-5521', '<b>Toyota Land Cruiser 2021</b>', 'Sample Fleet', '60,000 km service', 'V. Menon', '3', T('In progress')], 0),
   (['JC-5519', '<b>Nissan Patrol 2019</b>', 'R. Walker', 'AC compressor', 'H. Saleem', '5', T('Approval needed', 'w')], 1),
   (['JC-5517', '<b>Lexus ES 2022</b>', 'M. Darwish', 'Brake pads + discs', 'V. Menon', '2', T('Ready', 'ok')], 0),
   (['JC-5514', '<b>Mitsubishi Canter 2018</b>', 'Sample Logistics', 'Clutch replacement', 'J. Fernandes', '7', T('Parts ordered')], 0),
   (['JC-5512', '<b>Kia Sportage 2023</b>', 'L. Moreau', 'Inspection + tyres', 'H. Saleem', '1', T('Ready', 'ok')], 0),
   (['JC-5510', '<b>Ford Ranger 2020</b>', 'Sample Contracting', 'Suspension check', 'J. Fernandes', '4', T('Road test')], 0),
   (['JC-5507', '<b>Honda Accord 2017</b>', 'P. Rao', 'Engine diagnostics', 'V. Menon', '6', T('Diagnosing')], 0)],
  'Photos of every job saved on the job card · service reminders sent automatically', 'Invoice ready cars')
S['garage-ph'] = phone('Customer update', 'JC-5519 · Nissan Patrol', 'Extra work found · AC compressor', 'Photos + quote', 'Approve extra work',
  [('Inspection photos', '4 photos from the bay', T('View')), ('Estimated ready', 'Today 17:30', T('On time', 'ok')), ('Next service', '75,000 km · reminder on', T('Set', 'ok'))], ['Job', 'History', 'Invoices', 'Me'], 'Job')
# ---- interior fit-out
S['fitout'] = lap('Sample Interiors', ['Dashboard', 'Projects', 'BOQ & variations', 'Site diary', 'Snags', 'Purchasing', 'Invoices'], 'Projects',
  'Projects', '+ New project', [('Live projects', '17', ''), ('On programme', '13', 'g'), ('Open snags', '64', 'a'), ('Variations pending', '8', '')],
  'Fit-out projects · this month', 'Site diary and photos from the phone', ['Project', 'Client', 'Area', 'Progress', 'Site lead', 'Handover', 'Status'],
  [(['FO-2412', '<b>Office fit-out, 3rd floor</b>', 'Sample Consulting', '1,450 m²', '72%', 'A. Joseph', '18 Jan', T('On track', 'ok')], 0),
   (['FO-2409', '<b>Retail unit, mall level 1</b>', 'Sample Fashion', '320 m²', '91%', 'R. Bhatt', '29 Dec', T('Snagging')], 0),
   (['FO-2407', '<b>Clinic interior</b>', 'Sample Medical', '610 m²', '48%', 'S. Daniel', '02 Feb', T('Late materials', 'w')], 1),
   (['FO-2405', '<b>Restaurant kitchen + dining</b>', 'Sample Café Group', '540 m²', '63%', 'A. Joseph', '24 Jan', T('Variation', 'w')], 0),
   (['FO-2401', '<b>Villa interior</b>', 'Private client', '820 m²', '35%', 'M. Iyer', '20 Mar', T('On track', 'ok')], 0),
   (['FO-2398', '<b>Showroom refurbishment</b>', 'Sample Motors', '900 m²', '100%', 'R. Bhatt', '10 Dec', T('Handed over', 'ok')], 0)],
  'Variations priced and approved before the work starts', 'Send progress report')
S['fitout-ph'] = phone('Site app', 'FO-2409 · Retail unit', 'Snag list · handover walk', '12 open snags', 'Add snag with photo',
  [('Ceiling panel alignment', 'Zone B · joinery', T('Open', 'w')), ('Paint touch-up, column 4', 'Painter · today', T('Fixed', 'ok')), ('Glass door closer', 'Supplier visit Thu', T('Booked'))], ['Today', 'Snags', 'Diary', 'Me'], 'Snags')
# ---- events & exhibitions
S['events'] = lap('Sample Events Co.', ['Dashboard', 'Events', 'Quotes & budgets', 'Suppliers', 'Crew & shifts', 'Equipment', 'Invoices'], 'Events',
  'Events', '+ New event', [('Events this month', '26', ''), ('Confirmed', '19', 'g'), ('Quotes pending', '7', 'a'), ('Crew booked', '148', '')],
  'Upcoming · next 30 days', 'Run sheet shared with crew and suppliers', ['Event', 'Client', 'Venue', 'Date', 'Guests', 'Producer', 'Status'],
  [(['EV-1184', '<b>Annual staff gala</b>', 'Sample Bank', 'Hotel ballroom', '22 Dec', '600', 'D. Costa', T('Confirmed', 'ok')], 0),
   (['EV-1181', '<b>Product launch</b>', 'Sample Motors', 'Showroom', '27 Dec', '250', 'N. Rahman', T('Set-up day')], 0),
   (['EV-1179', '<b>Exhibition stand 48 m²</b>', 'Sample Tech', 'Exhibition centre', '05 Jan', '—', 'K. Silva', T('Artwork late', 'w')], 1),
   (['EV-1176', '<b>Conference, 2 days</b>', 'Sample Energy', 'Conference hall', '12 Jan', '420', 'D. Costa', T('Quote sent')], 0),
   (['EV-1172', '<b>School graduation</b>', 'Sample Academy', 'Auditorium', '18 Jan', '900', 'N. Rahman', T('Confirmed', 'ok')], 0),
   (['EV-1170', '<b>Wedding reception</b>', 'Private client', 'Beach venue', '23 Jan', '350', 'K. Silva', T('Deposit paid', 'ok')], 0)],
  'Budget vs actual for every event · supplier POs in one place', 'Open run sheet')
S['events-ph'] = phone('Crew app', 'Annual staff gala', '22 Dec · Hotel ballroom', 'Call time 14:00', 'Check in on site',
  [('Run sheet', '18:30 doors · 19:15 welcome', T('View')), ('My role', 'Stage manager · team of 6', T('Lead', 'ok')), ('Equipment', 'LED wall, 2 mics, lectern', T('Loaded', 'ok'))], ['Today', 'Events', 'Shifts', 'Me'], 'Today')
# ---- security services
S['security'] = lap('Sample Security Services', ['Dashboard', 'Sites', 'Guards & roster', 'Patrols', 'Incidents', 'Licences', 'Payroll'], 'Guards & roster',
  'Roster · Tonight', '+ Fill a shift', [('Guards on duty', '286', ''), ('Sites covered', '41', 'g'), ('Open shifts', '4', 'a'), ('Licences expiring (30 days)', '17', 'r')],
  'Night shift 19:00 – 07:00 · all sites', 'Guards check in by phone at the site', ['Site', 'Client', 'Post', 'Guard', 'Check-in', 'Last patrol', 'Status'],
  [(['<b>Tower 5 lobby</b>', 'Sample Properties', 'Main desk', 'E. Mensah', '18:52', '21:10', T('On post', 'ok')], 0),
   (['<b>Warehouse 12</b>', 'Sample Logistics', 'Gate 2', 'R. Gurung', '18:57', '20:45', T('On post', 'ok')], 0),
   (['<b>Retail mall</b>', 'Sample Retail', 'Car park', '—', '—', '—', T('Not checked in', 'w')], 1),
   (['<b>Hospital annex</b>', 'Sample Healthcare', 'Entrance', 'S. Ali', '18:49', '21:05', T('On post', 'ok')], 0),
   (['<b>Labour camp B</b>', 'Sample Contracting', 'Main gate', 'P. Tamang', '19:02', '20:30', T('Patrol late', 'w')], 0),
   (['<b>School campus</b>', 'Sample Academy', 'Night watch', 'J. Owusu', '18:55', '21:00', T('On post', 'ok')], 0)],
  'Supervisor alerted when a post is not covered within 10 minutes', 'Send cover guard')
S['security-ph'] = phone('Guard app', 'Warehouse 12 · Gate 2', 'Night shift · checked in 18:57', 'Next patrol 21:45', 'Scan checkpoint',
  [('Patrol route', '8 checkpoints · 2 done', T('In progress')), ('Report incident', 'Photo, notes and time', T('Report', 'w')), ('My licence', 'Valid · 14 Aug 2027', T('OK', 'ok'))], ['Shift', 'Patrol', 'Incidents', 'Me'], 'Patrol')
# ---- laundry & dry cleaning
S['laundry'] = lap('Sample Laundry', ['Dashboard', 'Orders', 'Pickup & delivery', 'Customers', 'Price list', 'Invoices', 'Reports'], 'Orders',
  'Orders · Today', '+ New order', [('Orders today', '318', ''), ('Ready', '124', 'g'), ('Pickups booked', '57', ''), ('Overdue', '5', 'a')],
  'Today · all branches', 'Customers get a WhatsApp when the order is ready', ['Order', 'Customer', 'Items', 'Service', 'Branch', 'Due', 'Status'],
  [(['L-90412', '<b>A. Sharma</b>', '12 pcs', 'Wash & press', 'Al Reem', 'Today 18:00', T('Ready', 'ok')], 0),
   (['L-90409', '<b>Sample Hotel</b>', '86 kg linen', 'Hotel linen', 'Plant', 'Today 16:00', T('In wash')], 0),
   (['L-90405', '<b>J. Morgan</b>', '3 pcs', 'Dry clean', 'Khalidiya', 'Yesterday', T('Overdue', 'w')], 1),
   (['L-90401', '<b>Sample Clinic</b>', '40 uniforms', 'Wash & press', 'Plant', 'Tomorrow', T('Picked up')], 0),
   (['L-90398', '<b>N. Farouk</b>', '1 pc', 'Evening dress, dry clean', 'Al Reem', 'Today 20:00', T('Pressing')], 0),
   (['L-90395', '<b>Sample Restaurant</b>', '120 pcs', 'Table linen', 'Plant', 'Today 15:00', T('Out for delivery')], 0)],
  'Tagged items tracked from counter to plant to delivery', 'Plan tomorrow\'s pickups')
S['laundry-ph'] = phone('Customer app', 'Order L-90412', '12 pieces · wash & press', 'Ready today', 'Book delivery',
  [('Pickup', 'Tomorrow 09:00 – 11:00', T('Booked', 'ok')), ('Monthly plan', '18 of 40 pieces used', T('Active')), ('Wallet', 'Pay by card or on delivery', T('Pay'))], ['Orders', 'Pickup', 'Plans', 'Me'], 'Orders')
# ---- car rental
S['carrental'] = lap('Sample Car Rental', ['Dashboard', 'Bookings', 'Fleet', 'Contracts', 'Fines & Salik', 'Maintenance', 'Invoices'], 'Fleet',
  'Fleet', '+ New booking', [('Cars in fleet', '420', ''), ('On rent', '81%', 'g'), ('Due back today', '34', ''), ('Service due', '12', 'a')],
  'Fleet status · all branches', 'Check-out photos and fuel level on the phone', ['Plate', 'Car', 'Customer', 'Out', 'Due back', 'Km', 'Status'],
  [(['<b>AD 4 · 21847</b>', 'Toyota Camry 2024', 'K. Andersen', '15 Dec', '22 Dec', '1,240', T('On rent')], 0),
   (['<b>AD 7 · 30512</b>', 'Nissan Sunny 2023', 'Sample Contracting', 'Monthly', '05 Jan', '3,880', T('Monthly')], 0),
   (['<b>AD 1 · 18265</b>', 'Hyundai Tucson 2024', 'M. Haddad', '18 Dec', 'Today 18:00', '610', T('Due back', 'w')], 1),
   (['<b>AD 5 · 44190</b>', 'Kia Pegas 2023', '—', '—', '—', '48,200', T('Service due', 'w')], 0),
   (['<b>AD 2 · 27733</b>', 'Mitsubishi Pajero 2022', '—', '—', '—', '62,050', T('Available', 'ok')], 0),
   (['<b>AD 9 · 51608</b>', 'Toyota Hiace 2023', 'Sample Events', '19 Dec', '21 Dec', '420', T('On rent')], 0)],
  'Traffic fines and Salik matched to the contract automatically', 'Open today\'s returns')
S['carrental-ph'] = phone('Branch app', 'Return · AD 1 · 18265', 'Hyundai Tucson · M. Haddad', 'Due 18:00', 'Start return check',
  [('Photos', '8 angles · compare with check-out', T('Compare')), ('Fuel & km', 'Full · 610 km driven', T('OK', 'ok')), ('Fines & Salik', '2 Salik trips added', T('Added', 'w'))], ['Today', 'Fleet', 'Contracts', 'Me'], 'Today')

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
