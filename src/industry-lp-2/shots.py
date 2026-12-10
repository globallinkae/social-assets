#!/usr/bin/env python3
"""Render SAMPLE portal screens (laptop 1440x900 + phone 780x1688) for industry landing pages set 2.
Reuses the look and helpers of ../industry-lp/shots.py. All companies, people and figures are INVENTED (no client data).
Output: img/<name>.jpg   Run: python3 shots.py   (needs Playwright + Inter font)"""
import os, subprocess
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/img'; os.makedirs(OUT, exist_ok=True)
_src = open(D + '/../industry-lp/shots.py', encoding='utf-8').read()
exec(_src[_src.index('BASE = '):_src.index('S = {}')])   # BASE, LAP, PH, lap(), phone(), T()
S = {}
# ---- logistics
S['logistics'] = lap('Sample Logistics', ['Dashboard', 'Jobs & deliveries', 'Fleet', 'Drivers', 'Warehouse', 'Billing', 'Reports'], 'Jobs & deliveries',
  'Deliveries · Today', '+ New job', [('Jobs today', '142', ''), ('Delivered', '87', 'g'), ('On the road', '48', ''), ('Delayed', '3', 'a')],
  'Thursday 17 Dec · all routes', 'Proof of delivery on the driver app', ['Job', 'Customer', 'From → To', 'Vehicle', 'Driver', 'ETA', 'Status'],
  [(['J-30418', '<b>Sample Trading</b>', 'Mussafah → Al Ain', 'Truck 7T · 14', 'K. Perera', '11:40', T('On the road')], 0),
   (['J-30415', '<b>Sample Pharmacy</b>', 'KIZAD → Dubai', 'Van · 06', 'S. Iqbal', '—', T('Delivered', 'ok')], 0),
   (['J-30412', '<b>Sample Retail</b>', 'Jebel Ali → Sharjah', 'Truck 3T · 09', 'M. Thapa', '12:55', T('Delayed 25 min', 'w')], 1),
   (['J-30409', '<b>Sample Hotel</b>', 'Mussafah → Yas', 'Van · 02', 'R. Khan', '10:20', T('Arriving')], 0),
   (['J-30407', '<b>Sample Contracting</b>', 'ICAD → Ruwais', 'Flatbed · 21', 'A. Okafor', '15:30', T('Loading')], 0),
   (['J-30401', '<b>Sample Clinic</b>', 'Al Ain → Al Ain', 'Van · 11', 'J. Silva', '—', T('Delivered', 'ok')], 0),
   (['J-30398', '<b>Sample Foods</b>', 'KIZAD → Abu Dhabi', 'Reefer · 04', 'P. Nair', '—', T('Delivered', 'ok')], 0)],
  'Customer gets a tracking link and the signed POD by WhatsApp', 'Invoice delivered jobs')
S['logistics-ph'] = phone('Driver app', 'J-30418', 'Mussafah → Al Ain · 6 pallets', 'ETA 11:40', 'Capture proof of delivery',
  [('Pickup', 'Photo + seal number', T('Done', 'ok')), ('Vehicle check', 'Fuel, tyres, lights', T('Done', 'ok')), ('Customer signature', 'On the phone at drop-off', T('At delivery', 'w'))], ['Jobs', 'Map', 'Vehicle', 'Me'], 'Jobs')
# ---- real estate / property management
S['realestate'] = lap('Sample Property Management', ['Dashboard', 'Units', 'Tenants & leases', 'Rent & cheques', 'Maintenance', 'Owners', 'Reports'], 'Maintenance',
  'Maintenance requests', '+ New request', [('Units managed', '1,240', ''), ('Occupancy', '94%', 'g'), ('Open requests', '23', 'a'), ('Leases renewing (60 days)', '38', '')],
  'All buildings · this week', 'Tenants raise requests from their phone', ['Request', 'Building / unit', 'Issue', 'Contractor', 'Raised', 'Cost to', 'Status'],
  [(['M-7712', '<b>Tower B · 1406</b>', 'AC not cooling', 'Sample HVAC', 'Today 08:12', 'Landlord', T('Technician on way')], 0),
   (['M-7709', '<b>Villa 22 · Al Raha</b>', 'Water leak, kitchen', 'Sample Plumbing', 'Yesterday', 'Landlord', T('Urgent', 'w')], 1),
   (['M-7705', '<b>Tower A · 803</b>', 'Door lock', 'In-house', 'Yesterday', 'Tenant', T('Quote sent')], 0),
   (['M-7701', '<b>Residence C · G-04</b>', 'Light fittings', 'In-house', '14 Dec', 'Landlord', T('Done', 'ok')], 0),
   (['M-7698', '<b>Tower B · 2103</b>', 'Move-out inspection', 'In-house', '14 Dec', '—', T('Scheduled')], 0),
   (['M-7694', '<b>Villa 07 · Khalifa City</b>', 'Pool pump', 'Sample Pools', '13 Dec', 'Landlord', T('Done', 'ok')], 0)],
  '4 rent cheques due this week · 2 bounced-cheque follow-ups', 'Send owner statements')
S['realestate-ph'] = phone('Tenant app', 'Tower B · 1406', 'Request M-7712 · AC not cooling', 'Technician on the way', 'Track technician',
  [('Next rent cheque', '01 Jan 2027', T('Scheduled')), ('Lease renewal', 'Offer ready to review', T('Review', 'w')), ('Move-in report', 'Photos + signed PDF', T('PDF', 'ok'))], ['Home', 'Requests', 'Payments', 'Me'], 'Requests')
# ---- salons & spas
S['salon'] = lap('Sample Salon & Spa', ['Dashboard', 'Calendar', 'Clients', 'Services & prices', 'Staff & commission', 'Packages', 'Reports'], 'Calendar',
  'Bookings · Today', '+ New booking', [('Bookings today', '64', ''), ('Booked online', '71%', 'g'), ('Free slots left', '9', ''), ('No-shows this week', '2', 'a')],
  'Saturday 19 Dec · both branches', 'WhatsApp reminder 24 h before', ['Time', 'Client', 'Service', 'Stylist / therapist', 'Branch', 'Paid', 'Status'],
  [(['10:00', '<b>N. Haddad</b>', 'Hair colour + blow-dry', 'Rana', 'Al Reem', 'Package', T('Checked in', 'ok')], 0),
   (['10:30', '<b>M. Lopez</b>', 'Hot stone massage 60 min', 'Mai', 'Khalidiya', 'Card', T('In room')], 0),
   (['11:00', '<b>S. Kapoor</b>', 'Gel manicure', 'Joy', 'Al Reem', '—', T('Confirmed')], 0),
   (['11:30', '<b>D. Ivanova</b>', 'Facial · hydrating', 'Mai', 'Khalidiya', '—', T('Not confirmed', 'w')], 1),
   (['12:00', '<b>L. Mansour</b>', 'Keratin treatment', 'Rana', 'Al Reem', 'Deposit', T('Confirmed')], 0),
   (['12:30', '<b>A. Chen</b>', 'Pedicure + manicure', 'Joy', 'Al Reem', '—', T('New client')], 0),
   (['13:00', '<b>R. Yusuf</b>', 'Bridal trial', 'Rana', 'Khalidiya', 'Deposit', T('Confirmed')], 0)],
  'Commission for every stylist calculated automatically', 'Close the day')
S['salon-ph'] = phone('Sample Salon & Spa', 'Book a visit', 'Saturday 19 Dec · 11:30', 'Facial · with Mai', 'Confirm booking',
  [('Reminder', 'WhatsApp · 24 h before', T('On', 'ok')), ('My package', '4 of 10 visits left', T('Active')), ('Loyalty points', 'Next reward at 500', T('320', 'w'))], ['Book', 'Visits', 'Offers', 'Me'], 'Book')
# ---- gyms
S['gym'] = lap('Sample Fitness Club', ['Dashboard', 'Members', 'Check-ins', 'Classes', 'Trainers & PT', 'Payments', 'Reports'], 'Members',
  'Members', '+ New member', [('Active members', '1,860', ''), ('Check-ins today', '412', 'g'), ('Renewals (14 days)', '57', 'a'), ('Frozen', '23', '')],
  'Renewals due · next 14 days', 'Reminders by WhatsApp and app', ['Member', 'Plan', 'Expires', 'Visits (30 days)', 'Trainer', 'Auto-pay', 'Action'],
  [(['<b>K. Mehta</b>', '12 months', '21 Dec', '18', '—', 'Card', T('Auto-renew', 'ok')], 0),
   (['<b>F. Al Amiri</b>', '3 months', '22 Dec', '3', 'PT · Omar', '—', T('Low visits', 'w')], 1),
   (['<b>J. Turner</b>', '6 months', '24 Dec', '22', '—', '—', T('Offer sent')], 0),
   (['<b>S. Hassan</b>', 'Ladies 12 months', '26 Dec', '15', 'PT · Lina', 'Card', T('Auto-renew', 'ok')], 0),
   (['<b>B. Novak</b>', '1 month', '28 Dec', '9', '—', '—', T('Remind')], 0),
   (['<b>A. Rahimi</b>', 'Corporate', '30 Dec', '12', '—', 'Company', T('Invoice')], 0)],
  'Members with low visits flagged before they leave', 'Send renewal offers')
S['gym-ph'] = phone('Member app', 'Hi, Karan', 'Your plan · 12 months', 'QR check-in', 'Show my QR code',
  [('HIIT · 18:30 today', 'Studio 2 · 4 places left', T('Book')), ('PT session', 'Thu 07:00 with Omar', T('Booked', 'ok')), ('Renewal', '21 Dec · auto-pay on', T('Card', 'ok'))], ['Home', 'Classes', 'Progress', 'Me'], 'Home')
# ---- restaurants & cafés
S['restaurant'] = lap('Sample Café Group', ['Dashboard', 'Sales by branch', 'Stock & recipes', 'Purchasing', 'Staff & shifts', 'Hygiene checks', 'Reports'], 'Stock & recipes',
  'Stock & food cost', '+ Purchase order', [('Sales today', 'AED 36,480', ''), ('Food cost', '29.4%', 'g'), ('Items below par', '11', 'a'), ('Waste this week', 'AED 1,320', 'r')],
  'Below par · all branches', 'Counted at closing', ['Item', 'Branch', 'On hand', 'Par level', 'Used (7 days)', 'Supplier', 'Action'],
  [(['<b>Espresso beans 1 kg</b>', 'Corniche', '6', '12', '31', 'Sample Roasters', T('Order', 'w')], 1),
   (['<b>Fresh milk 2 L</b>', 'Al Reem', '18', '40', '220', 'Sample Dairy', T('Order', 'w')], 0),
   (['<b>Croissant dough</b>', 'Corniche', '40', '60', '310', 'Central kitchen', T('Transfer')], 0),
   (['<b>Halloumi 1 kg</b>', 'Al Ain', '4', '6', '14', 'Sample Foods', T('Order', 'w')], 0),
   (['<b>Takeaway cups 12 oz</b>', 'Al Reem', '900', '500', '1,640', 'Sample Packaging', T('OK', 'ok')], 0),
   (['<b>Avocado (case)</b>', 'Dubai Marina', '3', '4', '9', 'Sample Fresh', T('Order', 'w')], 0)],
  'Fridge temperatures logged twice a day · 1 check missed at Al Ain', 'Review 4 orders')
S['restaurant-ph'] = phone('Manager app', 'Today', 'Sales · 4 branches', 'AED 36,480', 'Open sales report',
  [('Corniche', 'AED 12,940 · 486 orders', T('+6%', 'ok')), ('Al Reem', 'AED 9,870 · 402 orders', T('+2%', 'ok')), ('Al Ain', 'AED 6,210 · 251 orders', T('−5%', 'w'))], ['Home', 'Stock', 'Staff', 'Me'], 'Home')
# ---- schools & training centres
S['school'] = lap('Sample Training Institute', ['Dashboard', 'Courses & batches', 'Students', 'Attendance', 'Fees & invoices', 'Certificates', 'Reports'], 'Courses & batches',
  'Courses & batches', '+ New batch', [('Active students', '684', ''), ('Batches running', '31', ''), ('Fees overdue', 'AED 18,250', 'a'), ('Certificates this month', '146', 'g')],
  'Starting in the next 30 days', 'Enrolments from the website and WhatsApp', ['Batch', 'Course', 'Starts', 'Trainer', 'Seats', 'Mode', 'Status'],
  [(['B-2101', '<b>IELTS preparation</b>', '03 Jan', 'Ms. Grant', '18 / 20', 'Evening', T('Almost full', 'w')], 1),
   (['B-2102', '<b>Microsoft Excel advanced</b>', '04 Jan', 'Mr. Thomas', '12 / 16', 'Weekend', T('Open')], 0),
   (['B-2103', '<b>Basic fire safety</b>', '05 Jan', 'Mr. Okoro', '25 / 25', 'Day', T('Full', 'ok')], 0),
   (['B-2104', '<b>Arabic for beginners</b>', '06 Jan', 'Ms. Saeed', '9 / 15', 'Evening', T('Open')], 0),
   (['B-2105', '<b>Project management</b>', '10 Jan', 'Mr. Reyes', '14 / 20', 'Online', T('Open')], 0),
   (['B-2106', '<b>Accounting with VAT</b>', '12 Jan', 'Ms. Pillai', '7 / 18', 'Weekend', T('Promote', 'w')], 0)],
  'Fee reminders and class notices sent automatically', 'Issue certificates')
S['school-ph'] = phone('Student app', 'IELTS preparation', 'Next class · Mon 18:30', 'Room 3 · Ms. Grant', 'Mark my attendance',
  [('Attendance', '92% this course', T('Good', 'ok')), ('Mock test 2', 'Result: band 6.5', T('View')), ('Fee instalment', 'Due 05 Jan', T('Pay', 'w'))], ['Home', 'Classes', 'Fees', 'Me'], 'Classes')
# ---- trading
S['trading'] = lap('Sample Trading LLC', ['Dashboard', 'Quotations', 'Sales orders', 'Stock', 'Purchases', 'Invoices & VAT', 'Customers'], 'Quotations',
  'Quotations', '+ New quotation', [('Quotes this month', '214', ''), ('Won', '38%', 'g'), ('Awaiting reply', '41', 'a'), ('Receivables over 60 days', 'AED 96,300', 'r')],
  'Open quotations', 'From quote to delivery note to tax invoice', ['Quote', 'Customer', 'Items', 'Value (AED)', 'Sales rep', 'Sent', 'Status'],
  [(['Q-8831', '<b>Sample Contracting</b>', 'PVC pipes, fittings', '48,600', 'Anil', 'Today', T('Sent')], 0),
   (['Q-8829', '<b>Sample Facilities</b>', 'Safety shoes x120', '15,960', 'Fatima', 'Yesterday', T('Follow up', 'w')], 1),
   (['Q-8826', '<b>Sample Marine</b>', 'Electrical cable 4 mm', '22,410', 'Anil', '15 Dec', T('Won', 'ok')], 0),
   (['Q-8824', '<b>Sample Hotel</b>', 'Sanitary ware', '31,250', 'Omar', '15 Dec', T('Revised')], 0),
   (['Q-8820', '<b>Sample Clinic</b>', 'LED panels x60', '9,780', 'Fatima', '14 Dec', T('Won', 'ok')], 0),
   (['Q-8817', '<b>Sample Builders</b>', 'Rebar 12 mm', '64,900', 'Omar', '13 Dec', T('Lost', 'x')], 0)],
  'Stock reserved when a quote is won · tax invoice in EN + AR with VAT', 'Convert to order')
S['trading-ph'] = phone('Sales rep app', 'Q-8829', 'Sample Facilities · safety shoes', 'AED 15,960', 'Send quote by WhatsApp',
  [('Stock', '134 pairs · Mussafah', T('Available', 'ok')), ('Customer balance', 'AED 12,400 · 45 days', T('Check', 'w')), ('Delivery', 'Next day from warehouse', T('Plan'))], ['Quotes', 'Stock', 'Customers', 'Me'], 'Quotes')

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
