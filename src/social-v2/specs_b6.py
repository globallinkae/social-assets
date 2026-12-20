"""Item 20az (19 Dec 2026): TikTok drafts for the gap 25 Dec 2026 - 3 Jan 2027 (part 1: x01-x05, 25-29 Dec).
SAMPLE screens only (invented companies / people; copied from src/industry-lp, -3, -4, -6 into img/).
No prices, no real figures, no client names. Own music (style + seed + key) and own voice per video.
DRAFTS ONLY - not in plan.json / Buffer."""
from specs_b3 import END_TT, NAVY, TEAL, BLUE, PLUM, AMBER
from specs_b4 import SLATE, OCEAN
VIDEOS = {
 # ---- x01 crane & equipment rental (TT Fri 25 Dec) ----
 'x01-crane-rental-tt': dict(music='electro', seed=201, shift=-2, voice='am_adam', ac='#FBBF24', ink='#2A1A00', bg=SLATE,
   blobs=[(520, 40, 700, '#B45309'), (-220, 1150, 620, '#0EA5E9')], scenes=[
   dict(type='hook', tag='Crane &amp; equipment rental', text='Who checks the crane timesheets?', hl=['crane', 'timesheets?'], vo='Who checks the crane timesheets?', capHl=['crane', 'timesheets?']),
   dict(type='screen', img='crane-ts.jpg', focus=[.18, .21, .8, .36], pill='Read by AI from the signed sheet', vo='AI reads the signed site timesheet, day by day.', capHl=['AI', 'reads']),
   dict(type='screen', dev='phone', img='custody-ph.jpg', focus=[0, .15, 1, .45], noring=True, pill='Handover on the phone', vo='Handover photos, hour meter and signatures, on the phone.', capHl=['photos,', 'signatures,']),
   dict(type='screen', img='rental-inv.jpg', focus=[.18, .40, .8, .19], pill='Breakdown days not charged', vo='Overtime, Fridays and breakdown days go straight onto the invoice.', capHl=['straight', 'invoice.']),
   END_TT('Equipment rental systems across the UAE')]),
 # ---- x02 HR document expiry (TT Sat 26 Dec) ----
 'x02-hr-documents-tt': dict(music='piano', seed=202, shift=3, voice='af_nova', ac='#F472B6', ink='#2A0A1A', bg=PLUM,
   blobs=[(450, 0, 650, '#BE185D'), (-250, 1150, 650, '#6366F1')], scenes=[
   dict(type='hook', tag='HR · UAE', text='A visa expired. Nobody noticed.', hl=['expired.', 'noticed.'], vo='A visa expired, and nobody noticed.', cap='A visa expired. Nobody noticed.', capHl=['expired.', 'noticed.']),
   dict(type='screen', img='hr-overview.jpg', focus=[.58, .09, .21, .11], pill='Expiring in 30 days', vo='See every visa, Emirates ID and labour card before it expires.', capHl=['before', 'expires.']),
   dict(type='screen', img='hr-overview.jpg', focus=[.18, .22, .8, .40], pill='An owner for every alert', vo='Reminders go out at sixty, thirty and seven days, each with an owner.', cap='Reminders at 60, 30 and 7 days, each with an owner.', capHl=['owner.']),
   dict(type='screen', dev='phone', img='mp-ph.jpg', focus=[0, .56, 1, .13], pill='Staff see it too', vo='Staff get the reminder on their own phone.', capHl=['own', 'phone.']),
   END_TT('HR &amp; payroll systems trusted across the UAE')]),
 # ---- x03 clinics (TT Sun 27 Dec) ----
 'x03-clinics-tt': dict(music='lofi', seed=203, shift=1, voice='bm_fable', ac='#5EEAD4', ink='#032A24', bg=TEAL,
   blobs=[(500, 50, 700, '#0D9488'), (-200, 1150, 600, '#38BDF8')], scenes=[
   dict(type='hook', tag='Clinics · UAE', text='Empty chairs from no-shows?', hl=['no-shows?'], vo='Losing appointments to no-shows?', capHl=['no-shows?']),
   dict(type='screen', dev='phone', img='clinic-ph.jpg', focus=[0, .42, 1, .13], pill='WhatsApp reminders', vo='Patients get a WhatsApp reminder, and confirm or reschedule.', capHl=['WhatsApp', 'reminder,']),
   dict(type='screen', img='clinic.jpg', focus=[.18, .22, .8, .46], pill="Today's appointments", vo='Every appointment, doctor and clinic, on one screen.', capHl=['one', 'screen.']),
   dict(type='list', title='Front desk to billing', items=['Appointments &amp; reminders', 'Patient files', 'Insurance &amp; invoices'], vo='Appointments, patient files, insurance and invoices, in one system.', cap='Appointments · patient files · insurance · invoices'),
   END_TT('Clinic systems for UAE medical centres')]),
 # ---- x04 auto garages (TT Mon 28 Dec) ----
 'x04-garages-tt': dict(music='pop', seed=204, shift=-1, voice='af_alloy', ac='#60A5FA', ink='#04142A', bg=BLUE,
   blobs=[(500, 50, 700, '#2563EB'), (-200, 1150, 600, '#F97316')], scenes=[
   dict(type='hook', tag='Auto garages', text='Extra work, approved by a phone call?', hl=['phone', 'call?'], vo='Still getting extra work approved by a phone call?', cap='Extra work, approved by a phone call?', capHl=['phone', 'call?']),
   dict(type='screen', dev='phone', img='garage-ph.jpg', focus=[0, .15, 1, .22], pill='Photos + quote on WhatsApp', vo='The customer sees photos and a quote, and approves on WhatsApp.', capHl=['approves', 'WhatsApp.']),
   dict(type='screen', img='garage.jpg', focus=[.18, .21, .8, .32], pill='Every bay, live', vo='Every car, job card and technician, bay by bay.', capHl=['bay', 'bay.']),
   dict(type='list', title='Workshop to invoice', items=['Job cards with photos', 'Parts &amp; stock', 'VAT invoices &amp; service reminders'], vo='Job cards, parts, VAT invoices and service reminders, in one system.', cap='Job cards · parts · VAT invoices · reminders'),
   END_TT('Garage systems built for the UAE')]),
 # ---- x05 AC & MEP maintenance (TT Tue 29 Dec) ----
 'x05-maintenance-tt': dict(music='marimba', seed=205, shift=4, voice='bm_lewis', ac='#A3E635', ink='#142300', bg=OCEAN,
   blobs=[(500, 50, 650, '#0369A1'), (-250, 1150, 650, '#65A30D')], scenes=[
   dict(type='hook', tag='AC &amp; MEP maintenance', text='Planned visits on a spreadsheet?', hl=['spreadsheet?'], vo='Still planning maintenance visits on a spreadsheet?', cap='Planned visits on a spreadsheet?', capHl=['spreadsheet?']),
   dict(type='screen', img='acmep.jpg', focus=[.18, .21, .8, .50], pill='Work orders, all teams', vo='Every work order and technician, on one screen.', capHl=['one', 'screen.']),
   dict(type='screen', img='acmep.jpg', focus=[.18, .64, .62, .09], pill='Visits from every AMC', vo='Planned maintenance visits are created from every AMC contract.', cap='PPM visits are created from every AMC contract.', capHl=['created', 'AMC']),
   dict(type='screen', dev='phone', img='acmep-ph.jpg', focus=[0, .15, 1, .22], pill='Signed on site', vo='The technician adds photos, and the customer signs on the phone.', capHl=['signs']),
   END_TT('Maintenance systems for UAE service companies')]),
}

# ---- part 2 (item 20az, 19 Dec 2026): x06-x10 for 30 Dec 2026 - 3 Jan 2027 ----
# SAMPLE screens copied from src/industry-lp-2 (logistics, realestate, school), -4 (pharmacy) and website DEMO pages
# (fictional companies, ribbon on every page) from src/ads-month1/vid/img. 1 Jan = New Year greeting, no offer.
from specs_b3 import GREEN, PURPLE
END_NY = dict(type='end', name='Global Link', line='Happy New Year from all of us', cta=['global-link.ae', '@globallink.ae'], wa=False,
              vo='Happy New Year, from all of us at Global Link.', cap='Happy New Year from all of us')
VIDEOS.update({
 # ---- x06 logistics (TT Wed 30 Dec) ----
 'x06-logistics-tt': dict(music='pop', seed=206, shift=2, voice='am_michael', ac='#FB923C', ink='#2A1200', bg=NAVY,
   blobs=[(480, 30, 680, '#C2410C'), (-230, 1150, 640, '#2563EB')], scenes=[
   dict(type='hook', tag='Logistics · UAE', text='Where is the truck right now?', hl=['truck', 'now?'], vo='Where is the truck, right now?', cap='Where is the truck right now?', capHl=['truck', 'now?']),
   dict(type='screen', img='logistics.jpg', focus=[.18, .21, .8, .30], pill='Every job, every route', vo="Every job, driver and route for today, on one screen.", capHl=['one', 'screen.']),
   dict(type='screen', img='logistics.jpg', focus=[.18, .29, .8, .055], pill='Delays show up first', vo='Late deliveries show up before the customer calls.', capHl=['before', 'calls.']),
   dict(type='screen', dev='phone', img='logistics-ph.jpg', focus=[0, .15, 1, .22], pill='Proof of delivery', vo='Drivers capture photos and a signature, and the customer gets it on WhatsApp.', capHl=['signature,', 'WhatsApp.']),
   END_TT('Logistics systems built for the UAE')]),
 # ---- x07 property management (TT Thu 31 Dec) ----
 'x07-property-tt': dict(music='piano', seed=207, shift=-3, voice='bf_emma', ac='#34D399', ink='#022A1C', bg=GREEN,
   blobs=[(500, 40, 680, '#047857'), (-220, 1150, 620, '#0EA5E9')], scenes=[
   dict(type='hook', tag='Property management', text='Tenant requests lost in WhatsApp?', hl=['lost', 'WhatsApp?'], vo='Are tenant requests getting lost in WhatsApp?', cap='Tenant requests lost in WhatsApp?', capHl=['lost', 'WhatsApp?']),
   dict(type='screen', dev='phone', img='realestate-ph.jpg', focus=[0, .15, 1, .24], pill='Raised from the tenant app', vo='Tenants raise a request from their phone, and track the technician.', capHl=['phone,', 'technician.']),
   dict(type='screen', img='realestate.jpg', focus=[.18, .21, .8, .30], pill='Every building, one list', vo='Every request, unit and contractor, in one list.', capHl=['one', 'list.']),
   dict(type='screen', img='realestate.jpg', focus=[.18, .43, .8, .07], pill='Cheques & statements', vo='Rent cheques, renewals and owner statements, all on time.', capHl=['on', 'time.']),
   END_TT('Property systems for UAE landlords')]),
 # ---- x08 New Year greeting (TT Fri 1 Jan) - no offer ----
 'x08-new-year-tt': dict(music='marimba', seed=208, shift=5, voice='af_heart', ac='#FCD34D', ink='#2A1E00', bg=PURPLE,
   blobs=[(460, 20, 700, '#7C3AED'), (-240, 1150, 650, '#D97706')], scenes=[
   dict(type='hook', tag='Happy New Year', text='Hello, 2027.', hl=['2027.'], vo='Hello, twenty twenty-seven.', cap='Hello, 2027.', capHl=['2027.']),
   dict(type='stat', num='2027', label='A new year of building, together', vo='A new year of building, together.'),
   dict(type='list', title='Thank you', items=['To our clients', 'To our partners', 'To our team'], vo='Thank you to our clients, our partners, and our team.', cap='Thank you · clients · partners · team'),
   END_NY]),
 # ---- x09 websites in English + Arabic (TT Sat 2 Jan, Arabic day) ----
 'x09-websites-ar-tt': dict(music='oud', seed=209, shift=0, voice='am_echo', ac='#2DD4BF', ink='#032A26', bg=TEAL,
   blobs=[(500, 50, 700, '#0F766E'), (-200, 1150, 600, '#E11D48')], scenes=[
   dict(type='hook', tag='Websites · English + Arabic', text='Is your website in Arabic too?', hl=['Arabic', 'too?'], vo='Is your website in Arabic too?', capHl=['Arabic', 'too?']),
   dict(type='screen', dev='phone', img='web-clinic-ar-ph.jpg', focus=[0, .25, 1, .38], noring=True, pill='Arabic, right to left', vo='Every page in Arabic, written properly and laid out right to left.', capHl=['right', 'left.']),
   dict(type='screen', dev='phone', img='web-restaurant-ar-ph.jpg', focus=[0, .40, 1, .40], noring=True, pill='WhatsApp on every page', vo='Bookings and WhatsApp, one tap away.', capHl=['one', 'tap']),
   dict(type='screen', img='web-marine.jpg', focus=[0, 0, 1, 1], noring=True, pill='Demo website · fictional company', vo='And the same site in English, on every screen.', capHl=['English,']),
   END_TT('Business websites in English &amp; Arabic')]),
 # ---- x10 live demo (TT Sun 3 Jan) ----
 'x10-live-demo-tt': dict(music='electro', seed=210, shift=1, voice='bf_isabella', ac='#818CF8', ink='#0B0A2A', bg=BLUE,
   blobs=[(500, 40, 700, '#4338CA'), (-220, 1150, 620, '#06B6D4')], scenes=[
   dict(type='hook', tag='New year, new system?', text='See it working before you decide.', hl=['working', 'decide.'], vo='Thinking about a new system this year? See it working before you decide.', cap='See it working before you decide.', capHl=['working', 'decide.']),
   dict(type='screen', img='school.jpg', focus=[.18, .26, .8, .36], pill='Sample: training institute', vo='A live demo with sample data from your own industry.', capHl=['your', 'own', 'industry.']),
   dict(type='screen', img='pharmacy.jpg', focus=[.18, .26, .8, .36], pill='Sample: pharmacy group', vo='Click through it yourself, and ask anything.', capHl=['yourself,']),
   dict(type='list', title='Your free live demo', items=['Sample data from your industry', 'English &amp; Arabic', 'Questions answered live'], vo='Request a free online demo, in English or Arabic.', cap='Request a free online demo · English or Arabic'),
   END_TT('Business systems built in the UAE')]),
})
