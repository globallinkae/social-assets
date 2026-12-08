"""Batch 3 rebuild in style v2 (TikTok 11-24 Dec + separate Instagram versions). Copy, voices, music, focus boxes.
Every video: own music (style + seed + key shift unique), own voice vs. its pair, different hook/order/ending TT vs IG."""
WA = 'WhatsApp +971 50 524 2292'
END_TT = lambda line: dict(type='end', name='Global Link', line=line, cta=[WA, 'global-link.ae', '@globallink.ae'], wa=True,
                           vo='Global Link. Message us on WhatsApp.', cap='Message us on WhatsApp')
END_IG = lambda line, vo='Book a free demo. Link in bio.': dict(type='end', name='Global Link', line=line, cta=['Link in bio', 'global-link.ae'], wa=False, vo=vo, cap='Link in bio')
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
   dict(type='screen', dev='phone', img='cka-staff-phone.jpg', focus=[0, 0, 1, .24], pill='Clock in on arrival', vo='Staff clock in on their own phone when they arrive.', capHl=['own', 'phone']),
   dict(type='screen', img='cka-dashboard.jpg', focus=[.2, .2, .14, .1], pill='Who is in, live', vo='The office sees who is in, room by room.', capHl=['room', 'room.']),
   dict(type='list', title='One staff record', items=['Rota &amp; leave', 'Payslips on the phone', 'Payroll from real hours'], vo='Rota, leave and payslips, with payroll from the real hours.', cap='Rota · leave · payslips · payroll from real hours'),
   END_TT('Nursery systems trusted across the UAE')]),
 'r02-nursery-staff-ig': dict(music='lofi', seed=112, shift=-2, voice='bm_lewis', ac='#F9A8D4', ink='#2A0A1A', bg=PLUM,
   blobs=[(450, 0, 650, '#EC4899'), (-250, 1150, 650, '#6366F1')], scenes=[
   dict(type='hook', tag='Nursery staff, sorted', text='Know your ratios before 8 am.', hl=['8', 'am.'], vo='Know your staff ratios before eight a.m.', cap='Know your staff ratios before 8 am.', capHl=['8', 'am.']),
   dict(type='screen', img='cka-dashboard.jpg', focus=[.2, .4, .75, .22], noring=True, pill="Today's tasks", vo='Approvals and staff tasks, on one dashboard.'),
   dict(type='screen', dev='phone', img='cka-staff-phone.jpg', focus=[0, .36, 1, .36], pill='The staff app', vo='Every teacher has rota, leave and payslips on their phone.', capHl=['rota,', 'leave', 'payslips']),
   dict(type='stat', num='1 app', label='for every member of your team', vo='One app, for every member of your team.', capHl=['One', 'app,']),
   END_IG('Nursery systems with staff and parent apps', 'See it live. Link in bio.')]),
 # ---- r05 audit documents (TT 15 Dec) ----
 'r05-audit-docs-tt': dict(music='piano', seed=105, shift=1, voice='bm_daniel', ac='#22D3EE', ink='#03222A', bg=BLUE,
   blobs=[(500, 50, 700, '#2563EB'), (-200, 1150, 600, '#22D3EE')], scenes=[
   dict(type='hook', tag='ISO 9001 · Quality', text='The auditor asks for revision 3.', hl=['revision', '3.'], vo='The auditor asks for revision three.', cap='The auditor asks for revision 3.', capHl=['revision', '3.']),
   dict(type='screen', img='qms-release-log.jpg', focus=[0, .15, .46, .44], pill='Every release, logged', vo='Every report is numbered, reviewed and released, with a full trail.', capHl=['numbered,', 'reviewed', 'released,']),
   dict(type='screen', img='qms-compliance.jpg', focus=[.5, .33, .47, .32], pill='Objectives, live', vo='Objectives and compliance update on their own.', capHl=['update']),
   dict(type='list', title='Audit day, ready', items=['Document control', 'Internal audits', 'NCRs &amp; corrective actions'], vo='Document control, internal audits and corrective actions, in one quality portal.', cap='Document control · internal audits · corrective actions'),
   END_TT('ISO 9001 quality systems across the UAE and Saudi Arabia')]),
 'r05-audit-docs-ig': dict(music='pop', seed=115, shift=3, voice='af_nicole', ac='#A3E635', ink='#142300', bg=GREEN,
   blobs=[(500, 50, 650, '#15803D'), (-250, 1150, 650, '#A3E635')], scenes=[
   dict(type='hook', tag='Inside a quality portal', text='Audit day, without the panic.', hl=['without', 'panic.'], vo='Audit day, without the panic.'),
   dict(type='screen', img='qms-compliance.jpg', focus=[0, .15, 1, .15], noring=True, pill='Compliance at a glance', vo='Open NCRs and actions, at a glance.', capHl=['glance.']),
   dict(type='screen', img='qms-compliance.jpg', focus=[0, .74, .5, .26], pill='Status by area', vo='Training and drills, tracked by area.', capHl=['tracked']),
   dict(type='screen', img='qms-release-log.jpg', focus=[0, .15, .32, .44], noring=True, pill='Numbered records', vo='Every record, peer reviewed before release.', capHl=['peer', 'reviewed']),
   END_IG('Quality systems for ISO 9001 and ISO 14001')]),
 # ---- r06 payslips (TT 16 Dec) ----
 'r06-payslips-tt': dict(music='electro', seed=106, shift=-3, voice='am_puck', ac='#F5B82E', bg=NAVY,
   blobs=[(600, 100, 700, '#5B2EE0'), (-200, 1200, 600, '#F5B82E')], scenes=[
   dict(type='hook', tag='HR &amp; payroll', text='Payday queue at the HR window?', hl=['queue'], vo='Is there a payday queue at the HR window?'),
   dict(type='screen', dev='phone', img='uec-staff-phone.jpg', focus=[0, .18, 1, .22], pill='Salaries released', vo='Every worker gets the news, and the payslip, right on their phone.', capHl=['payslip,', 'phone.']),
   dict(type='screen', img='uec-payslip.jpg', focus=[0, .54, 1, .46], pill='Payslip, explained', vo='Hours, overtime and allowances, explained on the payslip.', capHl=['explained']),
   dict(type='screen', img='uec-pay.jpg', focus=[.755, .42, .14, .055], pill='WPS file for the bank', vo='And the WPS file is ready for the bank.', capHl=['WPS']),
   END_TT('HR and payroll systems trusted across the UAE and Saudi Arabia')]),
 'r06-payslips-ig': dict(music='piano', seed=116, shift=3, voice='bf_isabella', ac='#5EEAD4', bg=TEAL,
   blobs=[(500, 0, 700, '#14B8A6'), (-250, 1100, 650, '#5B2EE0')], scenes=[
   dict(type='hook', tag='Payroll, without the questions', text='No more “how was this calculated?”', hl=['calculated?”'], vo='No more, how was my salary calculated?', cap='No more “how was my salary calculated?”', capHl=['calculated?”']),
   dict(type='screen', img='uec-payslip.jpg', focus=[0, .62, .5, .26], pill='Every line shown', vo='Each payslip shows the hours and the rate behind every line.', capHl=['hours', 'rate']),
   dict(type='screen', img='uec-overview.jpg', focus=[.2, .1, .8, .22], noring=True, pill='The HR overview', vo='HR sees payroll, staff and approvals on one screen.', capHl=['one', 'screen.']),
   dict(type='list', title='Built for Gulf payroll', items=['WPS bank file', 'Payslips in Arabic &amp; English', 'Overtime from real hours'], vo='The WPS file, payslips in Arabic and English, and overtime from the real hours.', cap='WPS file · Arabic & English payslips · overtime from real hours'),
   END_IG('HR and payroll systems for companies across the Gulf')]),
}
