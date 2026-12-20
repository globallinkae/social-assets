WA = 'WhatsApp +971 50 524 2292'
BG_NAVY = 'radial-gradient(1200px 1400px at 50% 40%,#1B1F4A 0%,#0A0D1C 70%)'
END_TT = lambda line: dict(type='end', name='Global Link', line=line, cta=[WA, 'global-link.ae', '@globallink.ae'], wa=True,
                           vo='Global Link. Message us on WhatsApp.', cap='Message us on WhatsApp')
END_IG = lambda line, vo='Request a free 20-minute online demo. Link in bio.': dict(type='end', name='Global Link', line=line, cta=['Link in bio', 'global-link.ae'], wa=False, vo=vo, cap='Link in bio')
VIDEOS = {
 's1-payroll-tt': dict(music='pop', seed=11, voice='am_michael', ac='#F5B82E', bg=BG_NAVY,
   blobs=[(600, 100, 700, '#5B2EE0'), (-200, 1200, 600, '#F5B82E')], scenes=[
   dict(type='hook', tag='HR &amp; payroll · UAE', text='Payroll still takes a whole week?', hl=['whole', 'week?'], vo='Does payroll still take your team a whole week?'),
   dict(type='screen', dev='phone', img='site-checkin-ph.jpg', focus=[.04, .16, .92, .25], pill='Check in at the site', vo='Staff check in on their phones, right at the site.', capHl=['phones,']),
   dict(type='screen', img='mp-pay.jpg', focus=[.865, .025, .11, .05], pill='WPS file in 1 click', vo='Hours go straight into payroll, and the WPS file is one click.', capHl=['WPS', 'one', 'click.']),
   dict(type='stat', num='1 click', label='from approved hours to the WPS file', was='was <s>about a week of typing</s>', vo='Approved hours go to payroll and the WPS file in one click.', cap='Approved hours to WPS file: 1 click', capHl=['one', 'click.']),
   END_TT('Business systems trusted across the UAE and Saudi Arabia')]),
 's1-payroll-ig': dict(music='piano', seed=21, voice='af_heart', ac='#5EEAD4', bg='radial-gradient(1200px 1400px at 50% 40%,#0F3B44 0%,#071318 72%)',
   blobs=[(500, 0, 700, '#14B8A6'), (-250, 1100, 650, '#5B2EE0')], scenes=[
   dict(type='hook', tag='Inside a payroll system', text='From site check-in to payslip. One system.', hl=['One', 'system.'], vo='From site check-in to payslip, in one system.'),
   dict(type='screen', img='mp-pay.jpg', focus=[.18, .21, .8, .41], pill='Hours from approved timesheets', vo='Every hour comes from timesheets your clients approved.', capHl=['approved.']),
   dict(type='screen', dev='phone', img='mp-ph.jpg', focus=[.03, .16, .94, .2], pill='The staff app', vo='Your team sees their hours and pay on their phones.', capHl=['phones.']),
   dict(type='list', title='Built for UAE payroll', items=['WPS bank file', 'Payslips in English &amp; Arabic', 'PIN approval before release'], vo='WPS file, bilingual payslips, and pin approval before salaries go out.', cap='WPS file · bilingual payslips · PIN approval'),
   END_IG('HR and payroll systems for companies across the UAE')]),
 's2-nursery-tt': dict(music='marimba', seed=31, voice='af_bella', ac='#FFB547', ink='#2A1600', bg='radial-gradient(1200px 1400px at 50% 40%,#3B1D5C 0%,#140A22 72%)',
   blobs=[(550, 80, 700, '#9C4DCC'), (-200, 1150, 600, '#FFB547')], scenes=[
   dict(type='hook', tag='Nurseries · UAE', text='Still chasing parents on WhatsApp?', hl=['WhatsApp?'], vo='Still chasing parents on WhatsApp every morning?'),
   dict(type='screen', dev='tablet', img='nursery-tab.jpg', focus=[.345, .11, .15, .37], pill='Check in on the class tablet', vo='Children check in on the class tablet, in one tap.', capHl=['one', 'tap.']),
   dict(type='screen', img='nursery.jpg', focus=[.184, .094, .19, .095], pill='Who is in, live', vo='The office sees who is in, live.', capHl=['live.']),
   dict(type='stat', num='1 platform', label='office · class tablets · teachers · parents', vo='One platform for the office, teachers and parents.', cap='One platform for office, teachers and parents', capHl=['One', 'platform']),
   END_TT('Nursery systems with a parent app')]),
 's2-nursery-ig': dict(music='lofi', seed=41, voice='am_adam', ac='#F9A8D4', ink='#2A0A1A', bg='radial-gradient(1200px 1400px at 50% 40%,#2B2350 0%,#0D0B1C 72%)',
   blobs=[(450, 0, 650, '#EC4899'), (-250, 1150, 650, '#6366F1')], scenes=[
   dict(type='hook', tag='Nurseries · UAE', text='A nursery day, on one tablet.', hl=['one', 'tablet.'], vo="Here's a nursery day, on one tablet."),
   dict(type='screen', img='nursery.jpg', focus=[.18, .21, .8, .46], pill='Every class at a glance', vo='Every class, every daily report, all in one place.'),
   dict(type='screen', dev='phone', img='nursery-ph.jpg', focus=[.03, .16, .94, .2], pill='The parent app', vo='Parents see the daily report on their phone.', capHl=['daily', 'report']),
   dict(type='list', title='Parents love it', items=['Daily updates &amp; photos', 'Policies signed in the app', 'Arabic &amp; English'], vo='Parents get daily updates, and sign policies in the app, in Arabic or English.', cap='Daily updates · policies signed in the app · Arabic & English'),
   END_IG('Nursery systems with a parent app', 'See it live. Link in bio.')]),
 's3-website-tt': dict(music='electro', seed=51, voice='bm_george', ac='#22D3EE', ink='#03222A', bg='radial-gradient(1200px 1400px at 50% 40%,#0B2A4A 0%,#050B16 72%)',
   blobs=[(500, 50, 700, '#2563EB'), (-200, 1150, 600, '#22D3EE')], scenes=[
   dict(type='hook', tag='Global Link · Websites', text='Does your website look old on a phone?', hl=['old', 'phone?'], vo='Does your website look old on a phone?'),
   dict(type='screen', img='web-contracting.jpg', focus=[.03, .1, .52, .5], noring=True, pill='Demo site · Contracting', vo='We build modern websites for contractors,', capHl=['modern', 'websites']),
   dict(type='screen', dev='phone', img='web-nursery-ph.jpg', focus=[.04, .12, .7, .3], noring=True, pill='Demo site · Nursery', vo='nurseries,'),
   dict(type='screen', dev='phone', img='web-clinic-ar-ph.jpg', focus=[.26, .12, .7, .3], noring=True, pill='English + Arabic', vo='and clinics, in English and Arabic.', capHl=['English', 'Arabic.']),
   dict(type='list', title='Built for UAE businesses', items=['Phone-first design', 'English &amp; Arabic', 'Enquiries on WhatsApp'], vo='Phone-first, in both languages, with enquiries straight to WhatsApp.', cap='Phone-first · English & Arabic · enquiries on WhatsApp'),
   END_TT('Websites and business systems across the UAE')]),
 's3-website-ig': dict(music='oud', seed=61, voice='af_sarah', ac='#FBBF24', ink='#2A1A00', bg='radial-gradient(1200px 1400px at 50% 40%,#3A2A12 0%,#120C05 72%)',
   blobs=[(500, 50, 650, '#B45309'), (-250, 1150, 650, '#7C3AED')], scenes=[
   dict(type='hook', tag='Global Link · Websites', text='Websites that make your business look established.', hl=['established.'], vo='Websites that make your business look established.'),
   dict(type='screen', dev='phone', img='web-salon-ph.jpg', focus=[.04, .12, .7, .3], noring=True, pill='Demo site · Salon &amp; spa', vo='Salons and spas,'),
   dict(type='screen', img='web-marine.jpg', focus=[.03, .1, .52, .5], noring=True, pill='Demo site · Marine services', vo='marine services,'),
   dict(type='screen', dev='phone', img='web-restaurant-ar-ph.jpg', focus=[.26, .2, .7, .3], noring=True, pill='Demo site · Arabic', vo='and restaurants, in English or Arabic.', capHl=['English', 'Arabic.']),
   dict(type='list', title='Every site includes', items=['English &amp; Arabic', 'Fast on any phone', 'Enquiries to your inbox'], vo='Both languages, fast on any phone, and enquiries straight to your inbox.', cap='Both languages · fast on phones · enquiries to your inbox'),
   END_IG('Websites and business systems across the UAE and the Gulf', 'Want yours next? Link in bio.')]),
}
VIDEOS['ad-ai-timesheets'] = dict(music='electro', seed=71, voice='am_michael', ac='#22D3EE', ink='#03222A',
   bg='radial-gradient(1200px 1400px at 50% 40%,#0B2A4A 0%,#050B16 72%)', blobs=[(550, 60, 700, '#2563EB'), (-200, 1150, 600, '#22D3EE')], scenes=[
   dict(type='hook', tag='Contracting · Manpower · UAE', text='Still typing handwritten timesheets?', hl=['handwritten', 'timesheets?'], vo='Still typing handwritten timesheets?'),
   dict(type='screen', dev='phone', img='ts-camera.jpg', focus=[.08, .14, .84, .62], noring=True, pill='Snap the sheet', vo='Snap the sheet on your phone.', capHl=['Snap']),
   dict(type='screen', img='ts-filled.jpg', focus=[.17, .25, .82, .46], pill='AI fills the timesheet', vo='AI reads the handwriting and fills the timesheet.', capHl=['AI', 'reads']),
   dict(type='screen', img='ts-filled.jpg', focus=[.17, .5, .82, .29], pill='Unclear entries flagged', vo='Anything unclear is flagged. Hours go straight to payroll.', capHl=['flagged.', 'payroll.']),
   END_TT('AI document reading for HR and payroll')])
