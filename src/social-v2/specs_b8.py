"""Item 20bc (20 Dec 2026): Instagram reel versions of the TikTok drafts x01-x10 (item 20az, 25 Dec 2026 - 3 Jan 2027).
Same rule as every -ig pair: different hook, screen order, voice, music (style + seed + key) and ending vs. the -tt video.
SAMPLE screens only (the same invented-data files as the -tt versions; website demos of fictional companies with ribbon).
Ending = END_IG ("Request a free 20-minute online demo. Link in bio.", 19 Dec request flow) except x08 (New Year, no offer).
No prices, no real figures, no client names, no person named. DRAFTS ONLY - not in plan.json / Buffer."""
from specs_b3 import END_IG, NAVY, TEAL, BLUE, GREEN, PLUM, PURPLE
from specs_b4 import SLATE, WINE, OCEAN
END_NY_IG = dict(type='end', name='Global Link', line='Wishing you a great 2027', cta=['global-link.ae', '@globallink.ae'], wa=False,
                 vo='Happy New Year. Wishing you a great twenty twenty-seven.', cap='Happy New Year')
VIDEOS = {
 # ---- x01 crane & equipment rental (IG; TT Fri 25 Dec) ----
 'x01-crane-rental-ig': dict(music='lofi', seed=211, shift=3, voice='bm_george', ac='#FDBA74', ink='#2A1200', bg=NAVY,
   blobs=[(480, 30, 680, '#C2410C'), (-230, 1150, 640, '#1D4ED8')], scenes=[
   dict(type='hook', tag='For equipment rental companies', text='Invoice the hours the crane really worked.', hl=['really', 'worked.'], vo='Invoice the hours your crane really worked.', cap='Invoice the hours your crane really worked.', capHl=['really', 'worked.']),
   dict(type='screen', img='rental-inv.jpg', focus=[.18, .40, .8, .19], pill='Breakdown days not charged', vo='Overtime and Fridays are added. Breakdown days are not charged.', capHl=['Overtime', 'not', 'charged.']),
   dict(type='screen', img='crane-ts.jpg', focus=[.18, .21, .8, .36], pill='From the signed site sheet', vo='Every hour comes from the signed site timesheet, read by AI.', capHl=['signed', 'AI.']),
   dict(type='list', title='Yard to invoice', items=['AI-read site timesheets', 'Handover photos &amp; hour meter', 'Invoices that match the hours'], vo='Timesheets, handovers and invoices, in one system.', cap='Timesheets · handovers · invoices'),
   END_IG('Equipment rental systems across the UAE')]),
 # ---- x02 HR document expiry (IG; TT Sat 26 Dec) ----
 'x02-hr-documents-ig': dict(music='marimba', seed=212, shift=-2, voice='am_eric', ac='#93C5FD', ink='#04142A', bg=BLUE,
   blobs=[(500, 40, 680, '#1D4ED8'), (-220, 1150, 620, '#DB2777')], scenes=[
   dict(type='hook', tag='HR teams · UAE', text='Never miss a visa renewal again.', hl=['Never', 'renewal'], vo='Never miss a visa renewal again.', capHl=['Never', 'renewal']),
   dict(type='screen', dev='phone', img='mp-ph.jpg', focus=[0, .56, 1, .13], pill='On every phone', vo='Each employee sees their own documents and reminders on the phone.', capHl=['own', 'phone.']),
   dict(type='screen', img='hr-overview.jpg', focus=[.58, .09, .21, .11], pill='Expiring in 30 days', vo='HR sees every visa, Emirates ID and labour card due soon.', capHl=['due', 'soon.']),
   dict(type='list', title='Reminders that get done', items=['60 · 30 · 7 days ahead', 'An owner for every alert', 'Payroll on the same system'], vo='Reminders at sixty, thirty and seven days, with an owner, next to payroll.', cap='Reminders at 60 · 30 · 7 days, each with an owner'),
   END_IG('HR &amp; payroll systems for companies across the UAE')]),
 # ---- x03 clinics (IG; TT Sun 27 Dec) ----
 'x03-clinics-ig': dict(music='piano', seed=213, shift=-4, voice='af_river', ac='#F9A8D4', ink='#2A0A1A', bg=WINE,
   blobs=[(450, 0, 650, '#BE185D'), (-250, 1150, 650, '#0D9488')], scenes=[
   dict(type='hook', tag='Clinics &amp; medical centres', text='A calmer front desk.', hl=['calmer'], vo='A calmer front desk, every morning.', cap='A calmer front desk, every morning.', capHl=['calmer']),
   dict(type='screen', img='clinic.jpg', focus=[.18, .22, .8, .46], pill="Today's appointments", vo="Today's appointments for every doctor, on one screen.", capHl=['every', 'doctor,']),
   dict(type='screen', dev='phone', img='clinic-ph.jpg', focus=[0, .42, 1, .13], pill='Confirm on WhatsApp', vo='Patients confirm or reschedule from a WhatsApp reminder.', capHl=['confirm', 'WhatsApp']),
   dict(type='stat', num='One', label='system, from booking to billing', vo='One system, from booking to insurance and billing.', capHl=['One', 'system,']),
   END_IG('Clinic systems for UAE medical centres')]),
 # ---- x04 auto garages (IG; TT Mon 28 Dec) ----
 'x04-garages-ig': dict(music='electro', seed=214, shift=2, voice='am_liam', ac='#FDBA74', ink='#2A1200', bg=SLATE,
   blobs=[(500, 50, 700, '#EA580C'), (-200, 1150, 600, '#2563EB')], scenes=[
   dict(type='hook', tag='For auto garages', text='Every bay. Every car. One screen.', hl=['One', 'screen.'], vo='Every bay. Every car. One screen.', capHl=['One', 'screen.']),
   dict(type='screen', img='garage.jpg', focus=[.18, .21, .8, .32], pill='Job cards, bay by bay', vo='Job cards and technicians, bay by bay, all day.', capHl=['bay', 'bay,']),
   dict(type='screen', dev='phone', img='garage-ph.jpg', focus=[0, .15, 1, .22], pill='Approved on WhatsApp', vo='Extra work? The customer sees the photos and approves on WhatsApp.', capHl=['photos', 'WhatsApp.']),
   dict(type='list', title='Built for workshops', items=['Job cards with photos', 'Parts &amp; stock', 'VAT invoices &amp; service reminders'], vo='Parts, VAT invoices and the next service reminder, done.', cap='Parts · VAT invoices · service reminders'),
   END_IG('Garage systems built for the UAE')]),
 # ---- x05 AC & MEP maintenance (IG; TT Tue 29 Dec) ----
 'x05-maintenance-ig': dict(music='pop', seed=215, shift=-1, voice='af_kore', ac='#67E8F9', ink='#03222A', bg=TEAL,
   blobs=[(500, 50, 650, '#0E7490'), (-250, 1150, 650, '#84CC16')], scenes=[
   dict(type='hook', tag='AC &amp; MEP maintenance', text='Every AMC visit, on time.', hl=['on', 'time.'], vo='Every AMC visit, done on time.', cap='Every AMC visit, done on time.', capHl=['on', 'time.']),
   dict(type='screen', dev='phone', img='acmep-ph.jpg', focus=[0, .15, 1, .22], pill='Signed on site', vo='Technicians add photos on site, and the customer signs on the phone.', capHl=['photos', 'signs']),
   dict(type='screen', img='acmep.jpg', focus=[.18, .64, .62, .09], pill='Visits from every AMC', vo='Planned visits are created from every contract, automatically.', capHl=['every', 'contract,']),
   dict(type='screen', img='acmep.jpg', focus=[.18, .21, .8, .50], noring=True, pill='All teams, one screen', vo='And the office sees every work order and team, live.', capHl=['live.']),
   END_IG('Maintenance systems for UAE service companies')]),
 # ---- x06 logistics (IG; TT Wed 30 Dec) ----
 'x06-logistics-ig': dict(music='marimba', seed=216, shift=4, voice='bf_lily', ac='#86EFAC', ink='#052A12', bg=GREEN,
   blobs=[(480, 30, 680, '#15803D'), (-230, 1150, 640, '#EA580C')], scenes=[
   dict(type='hook', tag='Logistics &amp; delivery', text='Proof of delivery, before the driver leaves.', hl=['Proof', 'delivery,'], vo='Proof of delivery, before the driver even leaves.', cap='Proof of delivery, before the driver leaves.', capHl=['Proof', 'delivery,']),
   dict(type='screen', dev='phone', img='logistics-ph.jpg', focus=[0, .15, 1, .22], pill='Photo + signature', vo='A photo and a signature, sent to the customer on WhatsApp.', capHl=['WhatsApp.']),
   dict(type='screen', img='logistics.jpg', focus=[.18, .29, .8, .055], pill='Late jobs flagged', vo='Late deliveries are flagged before anyone calls.', capHl=['flagged']),
   dict(type='list', title='Dispatch to delivery', items=["Today's jobs &amp; routes", 'Delay alerts', 'Proof of delivery on WhatsApp'], vo='Jobs, routes, delays and proof of delivery, in one system.', cap='Jobs · routes · delays · proof of delivery'),
   END_IG('Logistics systems built for the UAE')]),
 # ---- x07 property management (IG; TT Thu 31 Dec) ----
 'x07-property-ig': dict(music='oud', seed=217, shift=-3, voice='am_onyx', ac='#FCD34D', ink='#2A2000', bg=OCEAN,
   blobs=[(500, 40, 680, '#0369A1'), (-220, 1150, 620, '#A16207')], scenes=[
   dict(type='hook', tag='For landlords &amp; property managers', text='Every building. Every tenant. On time.', hl=['On', 'time.'], vo='Every building, every tenant, on time.', cap='Every building. Every tenant. On time.', capHl=['On', 'time.']),
   dict(type='screen', img='realestate.jpg', focus=[.18, .43, .8, .07], pill='Cheques &amp; renewals', vo='Rent cheques and renewals, tracked for every unit.', capHl=['every', 'unit.']),
   dict(type='screen', dev='phone', img='realestate-ph.jpg', focus=[0, .15, 1, .24], pill='The tenant app', vo='Tenants raise requests in the app, and see who is coming.', capHl=['app,']),
   dict(type='screen', img='realestate.jpg', focus=[.18, .21, .8, .30], noring=True, pill='Owner statements, ready', vo='And owners get clear statements, every month.', capHl=['every', 'month.']),
   END_IG('Property management systems for the UAE')]),
 # ---- x08 New Year greeting (IG; TT Fri 1 Jan) - no offer ----
 'x08-new-year-ig': dict(music='piano', seed=218, shift=2, voice='bf_alice', ac='#C4B5FD', ink='#1A0B3A', bg=PURPLE,
   blobs=[(460, 20, 700, '#6D28D9'), (-240, 1150, 650, '#0EA5E9')], scenes=[
   dict(type='hook', tag='Happy New Year', text='Here is to 2027.', hl=['2027.'], vo='Here is to twenty twenty-seven.', cap='Here is to 2027.', capHl=['2027.']),
   dict(type='list', title='Thank you', items=['For trusting us', 'For building with us', 'For a great 2026'], vo='Thank you for trusting us, and for building with us.', cap='Thank you for trusting us and building with us'),
   dict(type='stat', num='2027', label='More building, together', vo='More to build, together, this year.'),
   END_NY_IG]),
 # ---- x09 websites in English + Arabic (IG; TT Sat 2 Jan) ----
 'x09-websites-ar-ig': dict(music='lofi', seed=219, shift=-1, voice='af_sky', ac='#FDA4AF', ink='#2A0A10', bg=PLUM,
   blobs=[(500, 50, 700, '#BE123C'), (-200, 1150, 600, '#0F766E')], scenes=[
   dict(type='hook', tag='Websites for UAE businesses', text='Many of your clients read Arabic first.', hl=['Arabic', 'first.'], vo='Many of your clients read Arabic first.', cap='Many of your clients read Arabic first.', capHl=['Arabic', 'first.']),
   dict(type='screen', img='web-marine.jpg', focus=[0, 0, 1, 1], noring=True, pill='Demo website · fictional company', vo='One website, in English,', capHl=['English,']),
   dict(type='screen', dev='phone', img='web-restaurant-ar-ph.jpg', focus=[0, .40, 1, .40], noring=True, pill='Arabic, right to left', vo='and in Arabic, laid out right to left.', capHl=['Arabic,']),
   dict(type='screen', dev='phone', img='web-clinic-ar-ph.jpg', focus=[0, .25, 1, .38], noring=True, pill='WhatsApp, one tap away', vo='With WhatsApp one tap away, on every page.', capHl=['WhatsApp']),
   END_IG('Business websites in English &amp; Arabic')]),
 # ---- x10 live demo (IG; TT Sun 3 Jan) ----
 'x10-live-demo-ig': dict(music='pop', seed=220, shift=5, voice='am_puck', ac='#5EEAD4', ink='#032A24', bg=TEAL,
   blobs=[(500, 40, 700, '#0F766E'), (-220, 1150, 620, '#6366F1')], scenes=[
   dict(type='hook', tag='Choosing a system in 2027?', text='Try it before you buy it.', hl=['Try', 'buy'], vo='Choosing a new system this year? Try it before you buy it.', cap='Try it before you buy it.', capHl=['Try', 'buy']),
   dict(type='list', title='Your free online demo', items=['20 minutes on Microsoft Teams', 'Sample data from your industry', 'English &amp; Arabic'], vo='Twenty minutes on Microsoft Teams, with sample data from your industry.', cap='20 minutes on Teams · sample data from your industry'),
   dict(type='screen', img='pharmacy.jpg', focus=[.18, .26, .8, .36], pill='Sample: pharmacy group', vo='See your own kind of work, already set up.', capHl=['already', 'set', 'up.']),
   dict(type='screen', img='school.jpg', focus=[.18, .26, .8, .36], pill='Sample: training institute', vo='Ask anything, in English or Arabic.', capHl=['English', 'Arabic.']),
   END_IG('Business systems built in the UAE')]),
}
