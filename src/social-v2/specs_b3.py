"""Batch 3 rebuild in style v2 (TikTok 11-24 Dec + separate Instagram versions). Copy, voices, music, focus boxes.
Every video: own music (style + seed + key shift unique), own voice vs. its pair, different hook/order/ending TT vs IG."""
WA = 'WhatsApp +971 50 524 2292'
END_TT = lambda line: dict(type='end', name='Global Link', line=line, cta=[WA, 'global-link.ae', '@globallink.ae'], wa=True,
                           vo='Global Link. Message us on WhatsApp.', cap='Message us on WhatsApp')
END_IG = lambda line, vo='Request a free 20-minute online demo. Link in bio.': dict(type='end', name='Global Link', line=line, cta=['Link in bio', 'global-link.ae'], wa=False, vo=vo, cap='Link in bio')
NAVY = 'radial-gradient(1200px 1400px at 50% 40%,#1B1F4A 0%,#0A0D1C 70%)'
PURPLE = 'radial-gradient(1200px 1400px at 50% 40%,#3B1D5C 0%,#140A22 72%)'
TEAL = 'radial-gradient(1200px 1400px at 50% 40%,#0F3B44 0%,#071318 72%)'
BLUE = 'radial-gradient(1200px 1400px at 50% 40%,#0B2A4A 0%,#050B16 72%)'
GREEN = 'radial-gradient(1200px 1400px at 50% 40%,#16341F 0%,#07130B 72%)'
PLUM = 'radial-gradient(1200px 1400px at 50% 40%,#2B2350 0%,#0D0B1C 72%)'
VIDEOS = {
 # ---- r02 nursery staff (TT 12 Dec) ----
 'r02-nursery-staff-tt': dict(music='marimba', seed=102, shift=2, voice='bf_emma', ac='#FFB547', ink='#2A1600', bg=PURPLE,
   blobs=[(550, 80, 700, '#9C4DCC'), (-200, 1150, 600, '#FFB547')], scenes=[
   dict(type='hook', tag='Nurseries · UAE', text='Staff rota still on paper?', hl=['paper?'], vo='Is your staff rota still on paper?'),
   dict(type='screen', dev='phone', img='nursery-staff-ph.jpg', focus=[0, .15, 1, .22], pill='Clock in on arrival', vo='Staff clock in on their own phone when they arrive.', capHl=['own', 'phone']),
   dict(type='screen', img='nursery.jpg', focus=[.3, .27, .42, .34], pill='Who is in, live', vo='The office sees who is in, room by room.', capHl=['room', 'room.']),
   dict(type='list', title='One staff record', items=['Rota &amp; leave', 'Payslips on the phone', 'Payroll from real hours'], vo='Rota, leave and payslips, with payroll from the real hours.', cap='Rota · leave · payslips · payroll from real hours'),
   END_TT('Nursery systems trusted across the UAE')]),
 'r02-nursery-staff-ig': dict(music='lofi', seed=112, shift=-2, voice='bm_lewis', ac='#F9A8D4', ink='#2A0A1A', bg=PLUM,
   blobs=[(450, 0, 650, '#EC4899'), (-250, 1150, 650, '#6366F1')], scenes=[
   dict(type='hook', tag='Nursery staff, sorted', text='Know your ratios before 8 am.', hl=['8', 'am.'], vo='Know your staff ratios before eight a.m.', cap='Know your staff ratios before 8 am.', capHl=['8', 'am.']),
   dict(type='screen', img='nursery.jpg', focus=[.17, .08, .8, .14], noring=True, pill='Today at a glance', vo='Classes, staff and daily reports, on one dashboard.'),
   dict(type='screen', dev='phone', img='nursery-staff-ph.jpg', focus=[0, .37, 1, .32], pill='The staff app', vo='Every teacher has rota, leave and payslips on their phone.', capHl=['rota,', 'leave', 'payslips']),
   dict(type='stat', num='1 app', label='for every member of your team', vo='One app, for every member of your team.', capHl=['One', 'app,']),
   END_IG('Nursery systems with staff and parent apps', 'See it live. Link in bio.')]),
 # ---- r05 audit documents (TT 15 Dec) ----
 'r05-audit-docs-tt': dict(music='piano', seed=105, shift=1, voice='bm_daniel', ac='#22D3EE', ink='#03222A', bg=BLUE,
   blobs=[(500, 50, 700, '#2563EB'), (-200, 1150, 600, '#22D3EE')], scenes=[
   dict(type='hook', tag='ISO 9001 · Quality', text='The auditor asks for revision 3.', hl=['revision', '3.'], vo='The auditor asks for revision three.', cap='The auditor asks for revision 3.', capHl=['revision', '3.']),
   dict(type='screen', img='qms-release-sample.jpg', focus=[.18, .30, .58, .30], pill='Every release, logged', vo='Every report is numbered, reviewed and released, with a full trail.', capHl=['numbered,', 'reviewed', 'released,']),
   dict(type='screen', img='qms-objectives-sample.jpg', focus=[.18, .30, .80, .30], pill='Objectives, live', vo='Objectives and compliance update on their own.', capHl=['update']),
   dict(type='list', title='Audit day, ready', items=['Document control', 'Internal audits', 'NCRs &amp; corrective actions'], vo='Document control, internal audits and corrective actions, in one quality portal.', cap='Document control · internal audits · corrective actions'),
   END_TT('ISO 9001 quality systems across the UAE and Saudi Arabia')]),
 'r05-audit-docs-ig': dict(music='pop', seed=115, shift=3, voice='af_nicole', ac='#A3E635', ink='#142300', bg=GREEN,
   blobs=[(500, 50, 650, '#15803D'), (-250, 1150, 650, '#A3E635')], scenes=[
   dict(type='hook', tag='Inside a quality portal', text='Audit day, without the panic.', hl=['without', 'panic.'], vo='Audit day, without the panic.'),
   dict(type='screen', img='qms-objectives-sample.jpg', focus=[.18, .09, .80, .11], noring=True, pill='Compliance at a glance', vo='Open NCRs and actions, at a glance.', capHl=['glance.']),
   dict(type='screen', img='qms-objectives-sample.jpg', focus=[.18, .455, .80, .10], pill='Status by area', vo='Training and drills, tracked by area.', capHl=['tracked']),
   dict(type='screen', img='qms-release-sample.jpg', focus=[.18, .30, .32, .30], noring=True, pill='Numbered records', vo='Every record, peer reviewed before release.', capHl=['peer', 'reviewed']),
   END_IG('Quality systems for ISO 9001 and ISO 14001')]),
 # ---- r06 payslips (TT 16 Dec) ----
 'r06-payslips-tt': dict(music='electro', seed=106, shift=-3, voice='am_puck', ac='#F5B82E', bg=NAVY,
   blobs=[(600, 100, 700, '#5B2EE0'), (-200, 1200, 600, '#F5B82E')], scenes=[
   dict(type='hook', tag='HR &amp; payroll', text='Payday queue at the HR window?', hl=['queue'], vo='Is there a payday queue at the HR window?'),
   dict(type='screen', dev='phone', img='mp-ph.jpg', focus=[0, .15, 1, .22], pill='Salaries released', vo='Every worker gets the news, and the payslip, right on their phone.', capHl=['payslip,', 'phone.']),
   dict(type='screen', dev='phone', img='mp-payslip-ph.jpg', focus=[0, .18, 1, .38], pill='Payslip, explained', vo='Hours, overtime and allowances, explained on the payslip.', capHl=['explained']),
   dict(type='screen', img='mp-pay.jpg', focus=[.86, .03, .135, .055], pill='WPS file for the bank', vo='And the WPS file is ready for the bank.', capHl=['WPS']),
   END_TT('HR and payroll systems trusted across the UAE and Saudi Arabia')]),
 'r06-payslips-ig': dict(music='piano', seed=116, shift=3, voice='bf_isabella', ac='#5EEAD4', bg=TEAL,
   blobs=[(500, 0, 700, '#14B8A6'), (-250, 1100, 650, '#5B2EE0')], scenes=[
   dict(type='hook', tag='Payroll, without the questions', text='No more “how was this calculated?”', hl=['calculated?”'], vo='No more, how was my salary calculated?', cap='No more “how was my salary calculated?”', capHl=['calculated?”']),
   dict(type='screen', dev='phone', img='mp-payslip-ph.jpg', focus=[0, .27, 1, .13], pill='Every line shown', vo='Each payslip shows the hours and the rate behind every line.', capHl=['hours', 'rate']),
   dict(type='screen', img='hr-overview.jpg', focus=[.17, .08, .8, .14], noring=True, pill='The HR overview', vo='HR sees staff, documents and payroll on one screen.', capHl=['one', 'screen.']),
   dict(type='list', title='Built for Gulf payroll', items=['WPS bank file', 'Payslips in Arabic &amp; English', 'Overtime from real hours'], vo='The WPS file, payslips in Arabic and English, and overtime from the real hours.', cap='WPS file · Arabic & English payslips · overtime from real hours'),
   END_IG('HR and payroll systems for companies across the Gulf')]),
}
SKY = 'radial-gradient(1200px 1400px at 50% 40%,#0E2F5A 0%,#060E1C 72%)'
AMBER = 'radial-gradient(1200px 1400px at 50% 40%,#3A2A12 0%,#120C05 72%)'
ROSE = 'radial-gradient(1200px 1400px at 50% 40%,#4A1530 0%,#16060E 72%)'
VIDEOS.update({
 # ---- r07 learning app (TT 17 Dec) ----
 'r07-quiz-tt': dict(music='pop', seed=107, shift=-1, voice='af_jessica', ac='#60A5FA', ink='#04142A', bg=SKY,
   blobs=[(550, 60, 700, '#2563EB'), (-200, 1150, 600, '#F472B6')], scenes=[
   dict(type='hook', tag='Schools · Learning apps', text='Thirty students. One teacher.', hl=['One', 'teacher.'], vo='Thirty students, and one teacher.'),
   dict(type='screen', dev='phone', img='quiz-phone-sample.jpg', focus=[0, .16, 1, .46], pill='Quizzes that mark themselves', vo='Students practise on their phones, and quizzes mark themselves.', capHl=['mark', 'themselves.']),
   dict(type='screen', img='quiz-ask-sample.jpg', focus=[.62, .10, .355, .345], pill='Ask the teacher', vo='Stuck? They ask the teacher, right from the lesson.', capHl=['ask', 'teacher,']),
   dict(type='stat', num='Next morning', label='teachers see the weak topics', vo='And teachers see the weak topics the next morning.', capHl=['weak', 'topics']),
   END_TT("Your school's own learning app")]),
 'r07-quiz-ig': dict(music='marimba', seed=117, shift=3, voice='am_eric', ac='#FDE047', ink='#2A2200', bg=ROSE,
   blobs=[(450, 0, 650, '#DB2777'), (-250, 1150, 650, '#F59E0B')], scenes=[
   dict(type='hook', tag="Your school's own app", text='Homework that marks itself.', hl=['marks', 'itself.'], vo='Homework that marks itself.'),
   dict(type='screen', img='quiz-ask-sample.jpg', focus=[.62, .19, .355, .155], noring=True, pill='Answers from the book', vo='Every answer links back to the textbook page.', capHl=['textbook']),
   dict(type='screen', dev='phone', img='quiz-phone-sample.jpg', focus=[0, .62, 1, .10], pill='Check answer', vo='One tap to check, with instant feedback.', capHl=['instant']),
   dict(type='list', title='Built for schools', items=['Practice &amp; quizzes', 'Ask the teacher', 'Weak topics, by class'], vo='Practice, questions to the teacher, and weak topics by class.', cap='Practice · ask the teacher · weak topics by class'),
   END_IG('Learning apps for schools and training centres', "Let's build yours. Link in bio.")]),
 # ---- r09 marine website (TT 19 Dec) ----
 'r09-marine-web-tt': dict(music='electro', seed=109, shift=2, voice='bm_fable', ac='#38BDF8', ink='#03222A', bg=BLUE,
   blobs=[(500, 50, 700, '#1D4ED8'), (-200, 1150, 600, '#38BDF8')], scenes=[
   dict(type='hook', tag='Marine · Engineering', text='World-class vessels. Your website?', hl=['Your', 'website?'], vo='Your vessels are world-class. Is your website?'),
   dict(type='screen', img='ew-web.jpg', focus=[.05, .15, .5, .45], noring=True, pill='Eastwinds Marine', vo='Clients compare you online before they ever call.', capHl=['online']),
   dict(type='screen', img='ew-web-hero.jpg', focus=[.05, .7, .85, .3], pill='Projects that prove it', vo='Completed projects, vessels and services, clearly shown.', capHl=['Completed', 'projects,']),
   dict(type='screen', dev='phone', img='ew-phone.jpg', focus=[0, .08, 1, .4], noring=True, pill='English + Arabic', vo='Fast on every phone, in English and Arabic.', capHl=['English', 'Arabic.']),
   END_TT('Websites and business systems across the UAE')]),
 'r09-marine-web-ig': dict(music='oud', seed=119, shift=-2, voice='af_kore', ac='#FBBF24', ink='#2A1A00', bg=AMBER,
   blobs=[(500, 50, 650, '#B45309'), (-250, 1150, 650, '#0EA5E9')], scenes=[
   dict(type='hook', tag='Websites for industry', text='Your next client reads your website first.', hl=['website', 'first.'], vo='Your next client reads your website before your proposal.'),
   dict(type='screen', dev='phone', img='ew-phone.jpg', focus=[0, .3, 1, .4], noring=True, pill='Built for phones', vo='Clear service pages that work on every phone.'),
   dict(type='screen', img='ew-web-hero.jpg', focus=[.0, .0, .9, .3], noring=True, pill='Vessel concepts', vo='Vessels and projects, presented like a global firm.', capHl=['global', 'firm.']),
   dict(type='list', title='Every site includes', items=['English &amp; Arabic', 'Your own hosting', 'Enquiries to your inbox'], vo='Both languages, your own hosting, and enquiries straight to your inbox.', cap='English & Arabic · your own hosting · enquiries to your inbox'),
   END_IG('Websites for marine, engineering and industrial firms', 'See our work. Link in bio.')]),
 # ---- r10 daily report PDF (TT 20 Dec) ----
 'r10-daily-pdf-tt': dict(music='pop', seed=110, shift=4, voice='am_liam', ac='#F97316', ink='#2A1000', bg=NAVY,
   blobs=[(600, 100, 700, '#4338CA'), (-200, 1200, 600, '#F97316')], scenes=[
   dict(type='hook', tag='Projects · Site reporting', text='Daily reports typed at 9 pm?', hl=['9', 'pm?'], vo='Daily reports, retyped at nine p.m.?', cap='Daily reports, retyped at 9 pm?', capHl=['9', 'pm?']),
   dict(type='screen', dev='phone', img='marine-dsr-ph.jpg', focus=[0, .16, 1, .20], pill='Filed from site', vo='The supervisor files it once, from the site.', capHl=['once,']),
   dict(type='screen', img='qms-release-sample.jpg', focus=[.64, .30, .34, .30], pill='Written · reviewed · released', vo='It is reviewed and released, with a full audit trail.', capHl=['reviewed', 'released,']),
   dict(type='list', title='One report, every output', items=['Clean PDF for the client', 'QR code to verify', 'Invoices the same way'], vo='A clean PDF, a QR code the client can verify, and invoices the same way.', cap='Clean PDF · QR to verify · invoices the same way'),
   END_TT('Project and quality systems for marine and construction')]),
 'r10-daily-pdf-ig': dict(music='lofi', seed=120, shift=1, voice='bf_lily', ac='#34D399', ink='#022A1A', bg=GREEN,
   blobs=[(500, 50, 650, '#047857'), (-250, 1150, 650, '#6366F1')], scenes=[
   dict(type='hook', tag='Inside a project portal', text='A daily report your client can verify.', hl=['verify.'], vo='A daily report your client can verify.'),
   dict(type='screen', img='marine-dsr.jpg', focus=[.18, .22, .80, .38], noring=True, pill='Manpower · progress · issues', vo='Manpower, progress, inspections and issues, in one report.', capHl=['one', 'report.']),
   dict(type='screen', img='invoice-sample.jpg', focus=[.18, .33, .80, .32], pill='Invoices from the same data', vo='And the invoice comes from the same project data.', capHl=['same']),
   dict(type='stat', num='Zero', label='retyping, from site to client PDF', vo='No retyping, from site to client.', capHl=['No', 'retyping,']),
   END_IG('Project reporting systems across the UAE and Saudi Arabia')]),
 # ---- r12 LED website (TT 22 Dec) ----
 'r12-led-web-tt': dict(music='electro', seed=112, shift=-4, voice='af_aoede', ac='#C084FC', ink='#1E0A2A', bg=PLUM,
   blobs=[(450, 0, 650, '#7C3AED'), (-250, 1150, 650, '#06B6D4')], scenes=[
   dict(type='hook', tag='Websites · LED &amp; signage', text='You light up the city. Does your website?', hl=['light', 'website?'], vo='You light up the city. Does your website?'),
   dict(type='screen', img='lt-web.jpg', focus=[.05, .5, .9, .5], noring=True, pill='LumiTech LED', vo='A project-led website, built around your best work.', capHl=['best', 'work.']),
   dict(type='screen', img='lt-landmarks.jpg', focus=[.02, .2, .96, .55], noring=True, pill='Landmark projects', vo='Landmarks, day and night views, all in one place.', capHl=['Landmarks,']),
   dict(type='screen', dev='phone', img='lt-phone2.jpg', focus=[0, .12, 1, .45], noring=True, pill='Beautiful on phones', vo='Beautiful on every phone, with enquiries straight to your inbox.', capHl=['every', 'phone,', 'inbox.']),
   END_TT('Websites and business systems across the UAE')]),
 'r12-led-web-ig': dict(music='pop', seed=122, shift=5, voice='am_onyx', ac='#22D3EE', ink='#03222A', bg=SKY,
   blobs=[(550, 60, 700, '#0EA5E9'), (-200, 1150, 600, '#A855F7')], scenes=[
   dict(type='hook', tag='Project-led websites', text='Your best projects, in their pocket.', hl=['pocket.'], vo='Your best projects, in every client’s pocket.', cap='Your best projects, in every client’s pocket.'),
   dict(type='screen', dev='phone', img='lt-phone.jpg', focus=[0, .05, 1, .55], noring=True, pill='Fast on every phone', vo='Fast and clear on any phone.'),
   dict(type='screen', img='lt-landmarks.jpg', focus=[.35, .2, .32, .55], pill='Every job, on show', vo='Every installation you are proud of, on show.', capHl=['proud']),
   dict(type='list', title='Built to win enquiries', items=['Project gallery', 'Simple enquiry form', 'English &amp; Arabic'], vo='A project gallery, a simple enquiry form, and both languages.', cap='Project gallery · enquiry form · English & Arabic'),
   END_IG('Websites for LED, signage and technology brands', 'See our work. Link in bio.')]),
 # ---- r13 year end (TT 23 Dec) ----
 'r13-year-end-tt': dict(music='marimba', seed=113, shift=-3, voice='am_onyx', ac='#FACC15', ink='#2A2200', bg=NAVY,
   blobs=[(600, 100, 700, '#5B2EE0'), (-200, 1200, 600, '#FACC15')], scenes=[
   dict(type='hook', tag='Plan 2027', text='New year. Same spreadsheets?', hl=['Same', 'spreadsheets?'], vo='New year. Same spreadsheets?'),
   dict(type='screen', img='clean-profit.jpg', focus=[.18, .09, .8, .11], pill='Profit, live', vo='Start twenty twenty-seven with sales, costs and profit, live.', cap='Start 2027 with sales, costs and profit, live.', capHl=['2027', 'live.']),
   dict(type='screen', img='hr-overview.jpg', focus=[.17, .08, .8, .14], noring=True, pill='HR &amp; payroll', vo='HR and payroll on the same system.'),
   dict(type='stat', num='2–3 weeks', label='to go live, for most portals', vo='Most portals go live in two to three weeks.', cap='Most portals go live in 2–3 weeks', capHl=['2–3', 'weeks']),
   END_TT('Business systems trusted across the UAE and Saudi Arabia')]),
 'r13-year-end-ig': dict(music='piano', seed=123, shift=-1, voice='af_river', ac='#FB7185', ink='#2A0610', bg=ROSE,
   blobs=[(450, 0, 650, '#E11D48'), (-250, 1150, 650, '#F59E0B')], scenes=[
   dict(type='hook', tag='Book in December', text='Start January on one system.', hl=['one', 'system.'], vo='Book in December, and start January on one single system.'),
   dict(type='screen', img='mp-pay.jpg', focus=[.17, .27, .8, .32], noring=True, pill='Operations', vo='Your operations and approvals,'),
   dict(type='screen', img='qms-sample.jpg', focus=[.17, .08, .8, .14], noring=True, pill='Quality', vo='your quality and compliance,'),
   dict(type='screen', dev='phone', img='mp-payslip-ph.jpg', focus=[0, .18, 1, .38], noring=True, pill='Your team, on their phones', vo='and your team on their phones, in Arabic and English.', capHl=['Arabic', 'English.']),
   END_IG('Business systems for companies across the Gulf', 'Plan your 2027. Link in bio.')]),
 # ---- r14 tablet sign-in (TT 24 Dec) ----
 'r14-tablet-signin-tt': dict(music='lofi', seed=114, shift=4, voice='af_sky', ac='#FDBA74', ink='#2A1200', bg=PURPLE,
   blobs=[(550, 80, 700, '#9C4DCC'), (-200, 1150, 600, '#FDBA74')], scenes=[
   dict(type='hook', tag='Nurseries · Safeguarding', text='Morning drop-off. Who signed in?', hl=['Who', 'signed', 'in?'], vo='Morning drop-off. Who signed in?'),
   dict(type='screen', dev='tablet', img='nursery-tab.jpg', focus=[.01, .1, .98, .78], pill='A tablet in every room', vo='Each room has its own tablet, with a pin and photo.', capHl=['pin', 'photo.']),
   dict(type='screen', img='nursery.jpg', focus=[.18, .09, .2, .11], pill='Live register', vo='The office sees a live register of every child.', capHl=['live', 'register']),
   dict(type='stat', num='Instant', label='parents notified at check-in and pick-up', vo='And parents are notified straight away, at drop-off and pick-up.', capHl=['notified']),
   END_TT('Nursery systems with a parent app')]),
 'r14-tablet-signin-ig': dict(music='marimba', seed=124, shift=-5, voice='bm_george', ac='#86EFAC', ink='#062A12', bg=TEAL,
   blobs=[(500, 0, 700, '#14B8A6'), (-250, 1100, 650, '#A855F7')], scenes=[
   dict(type='hook', tag='Nursery systems', text='The register is on the tablet.', hl=['tablet.'], vo='The register is on the tablet now.'),
   dict(type='screen', dev='tablet', img='nursery-tab.jpg', focus=[.34, .11, .16, .37], pill='Tap your photo, then your pin', vo='Staff tap their photo, then their pin.', capHl=['photo,', 'pin.']),
   dict(type='screen', dev='phone', img='nursery-policy-ph.jpg', focus=[0, .37, 1, .32], pill='Policies signed in the app', vo='Staff read and sign nursery policies right in the app.', capHl=['sign']),
   dict(type='list', title='Safeguarding, built in', items=['Room-by-room register', 'Authorised pick-ups', 'Parents notified'], vo='A room by room register, authorised pick-ups, and parents notified.', cap='Room register · authorised pick-ups · parents notified'),
   END_IG('Nursery systems with staff and parent apps', 'See it live. Link in bio.')]),
})
