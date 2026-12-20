"""Batch 3 videos that were blocked (r03 install, r04 cleaning, r11 private office), rebuilt with fresh SAMPLE screens
from shots_b4.py (invented companies/people, AED). Same engine/style as specs_b3. Own voice + music per video."""
from specs_b3 import END_TT, END_IG, NAVY, TEAL, BLUE, GREEN, PLUM, PURPLE
SLATE = 'radial-gradient(1200px 1400px at 50% 40%,#1E293B 0%,#070A12 72%)'
WINE = 'radial-gradient(1200px 1400px at 50% 40%,#3F1430 0%,#13060E 72%)'
OCEAN = 'radial-gradient(1200px 1400px at 50% 40%,#0C3A4F 0%,#04121A 72%)'
CARDS = [.18, .097, .81, .095]           # KPI card row on a 1440x900 sample screen
ROW = lambda i, x=.18, w=.81: [x, (278 + 44 * i) / 900, w, .049]   # table row i (x/w = part of the row to zoom into)
VIDEOS = {
 # ---- r03 install / after-sales (TT 13 Dec) ----
 'r03-install-tt': dict(music='electro', seed=131, shift=1, voice='am_fenrir', ac='#60A5FA', ink='#04142A', bg=SLATE,
   blobs=[(550, 60, 700, '#1D4ED8'), (-200, 1150, 600, '#F59E0B')], scenes=[
   dict(type='hook', tag='Trading · Supply &amp; install', text='Sold on Monday. Installed when?', hl=['Installed', 'when?'], vo='Sold on Monday. Installed when?'),
   dict(type='screen', img='inst-orders.jpg', focus=ROW(0, .25, .5), pill='Signed → booked → installed', vo='Every signed order goes straight onto one installation timeline.', capHl=['one', 'installation', 'timeline.']),
   dict(type='screen', dev='phone', img='inst-tech-ph.jpg', focus=[0, .37, 1, .3], pill='Photos · tests · signature', vo="The technician checks in, tests, and gets the client's signature on the phone.", capHl=['signature']),
   dict(type='screen', img='inst-service.jpg', focus=ROW(1, .18, .6), pill='Renewals never slip', vo='Then warranty, service visits and renewals follow on their own.', capHl=['warranty,', 'renewals']),
   END_TT('Sales, installation and service systems across the UAE')]),
 'r03-install-ig': dict(music='piano', seed=132, shift=-2, voice='bf_alice', ac='#FBBF24', ink='#2A1A00', bg=NAVY,
   blobs=[(500, 40, 650, '#4338CA'), (-250, 1150, 650, '#FBBF24')], scenes=[
   dict(type='hook', tag='After the sale', text='The sale is only the start.', hl=['only', 'start.'], vo='For an installation company, the sale is only the start.', cap='For installation companies, the sale is only the start.', capHl=['only', 'start.']),
   dict(type='screen', img='inst-orders.jpg', focus=CARDS, noring=True, pill='Every install, one timeline', vo='Orders, install dates and hand-overs, all on one timeline.', capHl=['one', 'timeline.']),
   dict(type='screen', dev='phone', img='inst-tech-ph.jpg', focus=[0, .16, 1, .2], noring=True, pill='The technician app', vo='Technicians check in on site, with photos and a test checklist.', capHl=['photos', 'checklist.']),
   dict(type='list', title='From quote to service', items=['Signed quote → install date', 'Hand-over with photos &amp; signature', 'Warranty &amp; AMC reminders'], vo='From the signed quote, to hand-over, to warranty and service reminders.', cap='Quote → hand-over → warranty & service reminders'),
   END_IG('Systems for trading, supply and installation companies')]),
 # ---- r04 cleaning profit (TT 14 Dec) ----
 'r04-cleaning-tt': dict(music='pop', seed=133, shift=3, voice='af_heart', ac='#2DD4BF', ink='#032A24', bg=TEAL,
   blobs=[(500, 0, 700, '#0D9488'), (-250, 1100, 650, '#F472B6')], scenes=[
   dict(type='hook', tag='Cleaning · Facility services', text='Busy every day. Profit?', hl=['Profit?'], vo='Busy every day. But are you making a profit?'),
   dict(type='screen', img='clean-profit.jpg', focus=[.787, .097, .19, .095], pill='Profit, every day', vo="See today's profit, after crew cost and supplies.", capHl=['profit,']),
   dict(type='screen', img='clean-profit.jpg', focus=ROW(2, .25, .74), pill='This job lost money', vo='And spot the job that lost money, before you repeat it.', capHl=['lost', 'money,']),
   dict(type='screen', dev='phone', img='clean-crew-ph.jpg', focus=[0, .16, 1, .2], pill='Hours from the phone', vo='Crew hours come from phone check-in, not paper.', capHl=['phone', 'check-in,']),
   END_TT('Operations systems for cleaning and facility companies')]),
 'r04-cleaning-ig': dict(music='marimba', seed=134, shift=-1, voice='am_echo', ac='#F9A8D4', ink='#2A0A1A', bg=WINE,
   blobs=[(450, 0, 650, '#BE185D'), (-250, 1150, 650, '#14B8A6')], scenes=[
   dict(type='hook', tag='Crew payroll', text='Payroll that counts the jobs.', hl=['counts', 'jobs.'], vo='Payroll that counts the jobs for you.'),
   dict(type='screen', img='clean-payroll.jpg', focus=CARDS, noring=True, pill='Crew payroll, ready', vo='Crew pay is counted straight from the completed jobs.', capHl=['completed', 'jobs.']),
   dict(type='screen', img='clean-payroll.jpg', focus=ROW(4, .18, .62), pill='Long shifts flagged', vo='Long shifts are flagged before payday.', capHl=['flagged']),
   dict(type='screen', img='clean-profit.jpg', focus=[.885, .265, .1, .335], pill='Profit per job', vo='And every job shows what it really earned.', capHl=['really', 'earned.']),
   END_IG('Systems for cleaning and facility management companies')]),
 # ---- r11 private office (TT 21 Dec) ----
 'r11-office-tt': dict(music='lofi', seed=135, shift=2, voice='am_michael', ac='#C4B5FD', ink='#1A0B3A', bg=PURPLE,
   blobs=[(550, 80, 700, '#7C3AED'), (-200, 1150, 600, '#F59E0B')], scenes=[
   dict(type='hook', tag='Private offices · Holding groups', text='Every company. One payroll day.', hl=['One', 'payroll', 'day.'], vo='Every company. One payroll day.'),
   dict(type='screen', img='po-payroll.jpg', focus=CARDS, noring=True, pill='Payroll by company', vo='Payroll for the whole group, in a single run.', capHl=['single', 'run.']),
   dict(type='screen', img='po-payroll.jpg', focus=ROW(2, .45, .53), pill='Approve with your pin', vo='Approve each company with your pin. Each gets its own WPS file.', capHl=['pin.', 'WPS']),
   dict(type='screen', img='po-entities.jpg', focus=ROW(0, .18, .58), pill='Licences tracked', vo='Licences and renewals, tracked for every company.', capHl=['Licences', 'renewals,']),
   dict(type='stat', num='Private', label='on your own server · nothing shared', vo='All private, on your own server.', capHl=['private,', 'own', 'server.']),
   END_TT('Private systems for family offices and holding groups')]),
 'r11-office-ig': dict(music='oud', seed=136, shift=-3, voice='af_sarah', ac='#FCD34D', ink='#2A2000', bg=OCEAN,
   blobs=[(500, 50, 650, '#0369A1'), (-250, 1150, 650, '#A16207')], scenes=[
   dict(type='hook', tag='For private offices', text='One private view of every company.', hl=['private', 'every'], vo='One private view of every company you own.', cap='One private view of every company you own.', capHl=['private', 'every']),
   dict(type='screen', dev='phone', img='po-approve-ph.jpg', focus=[0, .16, 1, .2], pill='Approvals on your phone', vo='Approvals come to your phone, ready to sign with a pin.', capHl=['phone,', 'pin.']),
   dict(type='screen', img='po-entities.jpg', focus=CARDS, noring=True, pill='Every company, one view', vo='Licences, staff and documents for every company, in one view.', capHl=['one', 'view.']),
   dict(type='list', title='Built for private offices', items=['Payroll by company', 'Licence &amp; lease reminders', 'Your own private server'], vo='Payroll by company, licence and lease reminders, on your own private server.', cap='Payroll by company · licence & lease reminders · your own server'),
   END_IG('Private office systems across the UAE', 'Request a private online demo. Link in bio.')]),
}
