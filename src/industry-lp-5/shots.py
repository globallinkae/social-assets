#!/usr/bin/env python3
"""Render SAMPLE portal screens (laptop 1440x900 + phone 780x1688) for industry landing pages set 5.
Reuses the look and helpers of ../industry-lp/shots.py. All companies, people and figures are INVENTED (no client data).
Output: img/<name>.jpg   Run: NODE_PATH=$(npm root -g) python3 shots.py   (needs Playwright + Inter font)"""
import os, subprocess
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/img'; os.makedirs(OUT, exist_ok=True)
_src = open(D + '/../industry-lp/shots.py', encoding='utf-8').read()
exec(_src[_src.index('BASE = '):_src.index('S = {}')])   # BASE, LAP, PH, lap(), phone(), T()
S = {}
# ---- engineering & design consultancies
S['eng'] = lap('Sample Engineering Consultants', ['Dashboard', 'Projects', 'Timesheets', 'Drawings', 'Inspections', 'RFIs', 'Invoices'], 'Projects',
  'Projects', '+ New project', [('Active projects', '86', ''), ('Hours this month', '9,420', ''), ('Over budget', '7', 'r'), ('Stages to invoice', '12', 'a')],
  'Active projects · hours against budget', 'Timesheets entered daily', ['Project', 'Client', 'Stage', 'Hours used', 'Budget', 'Lead engineer', 'Status'],
  [(['EP-2214', '<b>Sample Developments</b>', 'Detailed design', '1,840', '2,100', 'S. Menon', T('On track', 'ok')], 0),
   (['EP-2209', '<b>Sample School</b>', 'Authority approval', '620', '560', 'L. Brooks', T('Over budget', 'w')], 1),
   (['EP-2205', '<b>Sample Hospitality</b>', 'Site supervision', '2,310', '3,000', 'R. Haddad', T('On track', 'ok')], 0),
   (['EP-2198', '<b>Sample Logistics</b>', 'Concept design', '410', '600', 'P. Varma', T('Invoice due')], 0),
   (['EP-2193', '<b>Sample Retail</b>', 'Tender documents', '780', '900', 'S. Menon', T('In review')], 0),
   (['EP-2187', '<b>Sample Clinic</b>', 'Handover', '1,150', '1,200', 'L. Brooks', T('Closing')], 0)],
  'Drawing register: 3,904 drawings · latest revision only on site', 'Issue transmittal')
S['eng-ph'] = phone('Site inspection', 'EP-2205 · Sample Hospitality', 'Level 4 · MEP first fix', '6 findings', 'Send report',
  [('Photos', '14 photos added', T('Added', 'ok')), ('Drawing checked', 'M-401 · Rev C', T('Latest', 'ok')), ('Actions', '2 for the contractor', T('Open', 'w'))], ['Today', 'Projects', 'Hours', 'Me'], 'Projects')
# ---- law firms
S['legal'] = lap('Sample Legal Consultants', ['Dashboard', 'Matters', 'Hearings', 'Documents', 'Timesheets', 'Billing', 'Clients'], 'Matters',
  'Matters', '+ New matter', [('Open matters', '412', ''), ('Hearings this week', '38', 'a'), ('Hours this month', '3,160', ''), ('Unbilled time', '9%', 'g')],
  'Next hearings · all lawyers', 'Reminders 3 days and 1 day before', ['Matter', 'Client', 'Type', 'Court', 'Lawyer', 'Next hearing', 'Status'],
  [(['M-5520', '<b>Sample Trading</b>', 'Commercial claim', 'Abu Dhabi Courts', 'H. Saleh', '17 Dec', T('Memo filed', 'ok')], 0),
   (['M-5517', '<b>Sample Contracting</b>', 'Construction dispute', 'Arbitration', 'J. Morgan', '18 Dec', T('Prepare', 'w')], 1),
   (['M-5511', '<b>Sample Holdings</b>', 'Lease renewal', '—', 'N. Faris', '—', T('Drafting')], 0),
   (['M-5506', '<b>Sample Clinic</b>', 'Employment case', 'Labour court', 'H. Saleh', '22 Dec', T('Scheduled')], 0),
   (['M-5498', '<b>Sample Logistics</b>', 'Debt recovery', 'Abu Dhabi Courts', 'R. Iyer', '05 Jan', T('Scheduled')], 0),
   (['M-5490', '<b>Sample Bank</b>', 'Contract review', '—', 'J. Morgan', '—', T('Invoiced', 'ok')], 0)],
  'Every document filed under its matter', 'Send client updates')
S['legal-ph'] = phone('Lawyer app', 'M-5517 · Sample Contracting', 'Hearing today · Arbitration', '2 h 15 min', 'Save time entry',
  [('Outcome', 'Adjourned to 12 Jan', T('Added', 'ok')), ('Client update', 'Shown on client portal', T('Sent', 'ok')), ('Next deadline', 'Reply memo · 05 Jan', T('Reminder', 'w'))], ['Today', 'Matters', 'Time', 'Me'], 'Time')
# ---- catering & central kitchens
S['catering'] = lap('Sample Catering Services', ['Dashboard', 'Orders', 'Production', 'Recipes', 'Stock', 'Deliveries', 'Invoices'], 'Production',
  'Production plan · Tomorrow', '+ New order', [('Meals tomorrow', '8,640', ''), ('Contract clients', '46', ''), ('Batches expiring (3 days)', '11', 'r'), ('Purchase orders', '9', 'a')],
  'By shift and kitchen', 'Quantities worked out from recipes', ['Client', 'Menu', 'Meals', 'Kitchen', 'Shift', 'Delivery', 'Status'],
  [(['<b>Sample School</b>', 'Lunch menu B', '1,250', 'Kitchen 1', 'Morning', '11:30', T('Confirmed', 'ok')], 0),
   (['<b>Sample Construction</b>', 'Labour camp, 3 meals', '3,400', 'Kitchen 2', 'Night', '05:00', T('Confirmed', 'ok')], 0),
   (['<b>Sample Hospital</b>', 'Staff canteen', '920', 'Kitchen 1', 'Morning', '12:00', T('Numbers changed', 'w')], 1),
   (['<b>Sample Airline Office</b>', 'Corporate lunch', '180', 'Kitchen 3', 'Morning', '12:30', T('Confirmed', 'ok')], 0),
   (['<b>Sample Events Co.</b>', 'Gala dinner buffet', '650', 'Kitchen 3', 'Afternoon', '19:00', T('Menu signed', 'ok')], 0),
   (['<b>Sample Offices</b>', 'Daily breakfast', '240', 'Kitchen 1', 'Night', '07:30', T('Pending')], 0)],
  'Temperature and hygiene checks logged every shift', 'Print production sheets')
S['catering-ph'] = phone('Driver app', 'Run 4 · Mussafah', 'Sample Construction · 3,400 meals', '05:12 arrived', 'Get client signature',
  [('Food temperature', '68 °C on arrival', T('OK', 'ok')), ('Containers', '142 out · 138 back', T('4 missing', 'w')), ('Next stop', 'Sample School · 11:30', T('On time', 'ok'))], ['Runs', 'Stops', 'Checks', 'Me'], 'Stops')
# ---- recruitment agencies
S['recruit'] = lap('Sample Recruitment', ['Dashboard', 'Jobs', 'Candidates', 'Shortlists', 'Interviews', 'Placements', 'Invoices'], 'Jobs',
  'Open jobs', '+ New job order', [('Open jobs', '128', ''), ('Candidates in database', '46,300', ''), ('Shortlists waiting', '17', 'a'), ('Placements this month', '39', 'g')],
  'Open jobs · all consultants', 'CVs read by AI into clean records', ['Job', 'Client', 'Role', 'Location', 'Consultant', 'Deadline', 'Status'],
  [(['J-9081', '<b>Sample Engineering</b>', 'Site engineer (MEP)', 'Abu Dhabi', 'A. Rahman', '20 Dec', T('Shortlist sent', 'ok')], 0),
   (['J-9078', '<b>Sample Hospital</b>', 'Staff nurse × 6', 'Al Ain', 'M. Cruz', '28 Dec', T('Interviews')], 0),
   (['J-9074', '<b>Sample Bank</b>', 'Finance manager', 'Abu Dhabi', 'E. Walsh', '15 Jan', T('Client feedback due', 'w')], 1),
   (['J-9070', '<b>Sample Hotel</b>', 'Front office team × 4', 'Abu Dhabi', 'M. Cruz', '10 Jan', T('Sourcing')], 0),
   (['J-9066', '<b>Sample Retail</b>', 'Store manager', 'Dubai', 'A. Rahman', '12 Jan', T('Offer made')], 0),
   (['J-9061', '<b>Sample Logistics</b>', 'Fleet supervisor', 'Mussafah', 'E. Walsh', '—', T('Placed', 'ok')], 0)],
  'Placement fees and replacement periods tracked', 'Send shortlists')
S['recruit-ph'] = phone('Client shortlist', 'J-9074 · Finance manager', 'Sample Bank · 4 candidates', 'Reply needed', 'Book interviews',
  [('Candidate 1', '12 years · CPA · Arabic, English', T('Interview', 'ok')), ('Candidate 2', '9 years · ACCA · English', T('Interview', 'ok')), ('Candidate 3', '7 years · CMA · English, Hindi', T('Maybe', 'w'))], ['Shortlists', 'Interviews', 'Offers', 'Me'], 'Shortlists')
# ---- furniture & joinery
S['joinery'] = lap('Sample Furniture & Joinery', ['Dashboard', 'Quotes', 'Orders', 'Production', 'Materials', 'Installation', 'Invoices'], 'Production',
  'Production board', '+ New quote', [('Orders in workshop', '64', ''), ('In finishing', '18', ''), ('Waiting for materials', '5', 'a'), ('Installs this week', '14', 'g')],
  'All orders by workshop stage', 'Client approves drawings online', ['Order', 'Client', 'Item', 'Stage', 'Team', 'Install', 'Status'],
  [(['FJ-3307', '<b>Villa owner</b>', 'Kitchen, oak veneer', 'Assembly', 'Workshop A', '22 Dec', T('On time', 'ok')], 0),
   (['FJ-3304', '<b>Sample Offices</b>', 'Reception desk + wall panels', 'Finishing', 'Workshop B', '19 Dec', T('Quality check')], 0),
   (['FJ-3301', '<b>Sample Hotel</b>', 'Wardrobes × 40 rooms', 'Cutting', 'Workshop A', '08 Jan', T('Board short', 'w')], 1),
   (['FJ-3298', '<b>Apartment owner</b>', 'Fitted wardrobes', 'Ready', 'Workshop B', '18 Dec', T('Ready', 'ok')], 0),
   (['FJ-3295', '<b>Sample Clinic</b>', 'Cabinets + counters', 'Drawings', '—', '12 Jan', T('Approval sent')], 0),
   (['FJ-3290', '<b>Sample Restaurant</b>', 'Booth seating', 'Installed', 'Install team 2', '15 Dec', T('Invoiced', 'ok')], 0)],
  'Materials, hours and installation against the quoted price', 'Print cutting lists')
S['joinery-ph'] = phone('Install app', 'FJ-3307 · Villa owner', 'Kitchen · Khalifa City', 'Install 22 Dec', 'Client sign-off',
  [('Drawings', 'K-01 to K-06 · approved', T('Approved', 'ok')), ('Photos', '9 after installation', T('Added', 'ok')), ('Snags', 'Drawer soft-close', T('1 open', 'w'))], ['Today', 'Jobs', 'Photos', 'Me'], 'Jobs')
# ---- veterinary clinics
S['vet'] = lap('Sample Veterinary Clinic', ['Dashboard', 'Appointments', 'Pets & owners', 'Treatments', 'Stock', 'Grooming & boarding', 'Invoices'], 'Appointments',
  'Appointments · Today', '+ New appointment', [('Appointments today', '74', ''), ('Vaccinations due (7 days)', '126', 'a'), ('Boarding guests', '22', ''), ('Reminders sent', '310', 'g')],
  'Today · all vets', 'Vaccination reminders sent on WhatsApp', ['Time', 'Pet', 'Owner', 'Service', 'Vet', 'Room', 'Status'],
  [(['09:00', '<b>Milo</b> · cat', 'S. Clarke', 'Annual vaccination', 'Dr. Lina', 'Room 1', T('Done', 'ok')], 0),
   (['09:30', '<b>Rocky</b> · dog', 'A. Patel', 'Skin allergy check', 'Dr. Owen', 'Room 2', T('With vet')], 0),
   (['10:00', '<b>Luna</b> · dog', 'M. Hughes', 'Vaccination overdue', 'Dr. Lina', 'Room 1', T('Late', 'w')], 1),
   (['10:30', '<b>Coco</b> · rabbit', 'R. Dsouza', 'Dental check', 'Dr. Owen', 'Room 3', T('Checked in')], 0),
   (['11:00', '<b>Simba</b> · cat', 'K. Ahmed', 'Surgery follow-up', 'Dr. Lina', 'Room 2', T('Booked')], 0),
   (['11:30', '<b>Bella</b> · dog', 'J. Turner', 'Grooming', 'Groomer', 'Grooming', T('Booked')], 0)],
  'Medicines issued against every visit', 'Send reminders')
S['vet-ph'] = phone('Owner page', 'Luna · dog', 'Labrador · 28 kg · microchipped', 'Booster due', 'Book a visit',
  [('Vaccinations', 'Rabies due 18 Dec', T('Due', 'w')), ('Last visit', 'Skin check · 02 Nov', T('Notes')), ('Boarding', '24 – 31 Dec', T('Booked', 'ok'))], ['Pet', 'Visits', 'Bookings', 'Help'], 'Pet')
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
