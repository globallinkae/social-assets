"""Priority P3 (17 Dec 2026): reel draft about AI reading of a paper timesheet pack, TikTok + separate Instagram version.
SAMPLE screens only (src/social-ai-pack/shots.py: invented company, sites and workers; copied into img/).
New scene type 'photo' in engine.html (an image without a device frame, slow zoom). DRAFTS ONLY - not in plan.json / Buffer."""
from specs_b3 import END_TT, END_IG, NAVY, PLUM
CARDS = [.18, .097, .81, .095]
VIDEOS = {
 'ai-pack-tt': dict(music='marimba', seed=141, shift=1, voice='bm_george', ac='#34D399', ink='#022A1C', bg=NAVY,
   blobs=[(520, 40, 700, '#4F46E5'), (-220, 1150, 620, '#10B981')], scenes=[
   dict(type='hook', tag='AI document reading', text='A month of timesheets. On paper.', hl=['On', 'paper.'], vo='A month of timesheets. On paper.', capHl=['paper.']),
   dict(type='photo', img='paper-stack.png', pill='Handwritten · hundreds of pages', vo='Upload the whole pack.', capHl=['whole', 'pack.']),
   dict(type='screen', img='pack-upload.jpg', focus=[.58, .097, .4, .095], pill='Read in the background', vo='AI reads every page in the background.', capHl=['every', 'page']),
   dict(type='screen', img='pack-review.jpg', focus=[.415, .445, .55, .2], pill='Checked against the total', vo="Hours don't match the written total? It reads the page again.", capHl=['reads', 'again.']),
   dict(type='screen', img='pack-flow.jpg', focus=CARDS, noring=True, pill='Approved → payroll → WPS', vo='Then client approval, payroll and the WPS file.', capHl=['approval,', 'WPS']),
   END_TT('AI document reading for payroll across the UAE')]),
 'ai-pack-ig': dict(music='piano', seed=142, shift=-2, voice='af_bella', ac='#F9A8D4', ink='#2A0A1A', bg=PLUM,
   blobs=[(450, 0, 650, '#BE185D'), (-250, 1150, 650, '#6366F1')], scenes=[
   dict(type='hook', tag='For HR &amp; payroll teams', text='Stop typing timesheets.', hl=['Stop', 'typing'], vo='Stop typing timesheets by hand.', capHl=['Stop', 'typing']),
   dict(type='screen', dev='phone', img='pack-phone.jpg', focus=[0, .17, 1, .2], noring=True, pill='Only the flagged cells', vo='Your team only reviews what the AI flags.', capHl=['only', 'flags.']),
   dict(type='screen', img='pack-review.jpg', focus=[.72, .27, .2, .1], pill='It checks its own work', vo='Every page is checked against the total written on the sheet.', capHl=['checked', 'total']),
   dict(type='list', title='Paper to payslips', items=['Upload the monthly pack', 'AI reads &amp; checks', 'Client approves → payroll &amp; WPS'], vo='Upload the pack. The AI reads and checks it. The client approves, and payroll follows.', cap='Upload → AI reads & checks → client approves → payroll'),
   END_IG('AI document reading for UAE payroll teams', 'Request a free 20-minute online demo. Link in bio.')]),
}
