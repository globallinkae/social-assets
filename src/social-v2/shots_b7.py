#!/usr/bin/env python3
"""Item 20av part 2 (19 Dec 2026): SAMPLE screens for the batch-3 draft videos r05 audit docs, r07 quiz and
r10 daily PDF (17 Dec rule: screens use sample data only). They replace the blurred REAL client screens
qms-release-log, qms-compliance, quiz-ask, quiz-phone, dsr-laptop, dsr-phone and ew-invoice.
Every company, school, person and figure is INVENTED. Figures add up.
Makes img/qms-release-sample.jpg, img/qms-objectives-sample.jpg, img/quiz-ask-sample.jpg, img/quiz-phone-sample.jpg,
img/invoice-sample.jpg and copies the marine sample DSR screens (src/industry-lp-2: marine-dsr, marine-dsr-ph).
Run: python3 shots_b7.py   (needs Playwright)"""
import os, shutil, subprocess
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); S_ = os.path.abspath(D + '/..')
src = open(S_ + '/industry-lp/shots.py', encoding='utf-8').read()
exec(src[:src.index('S = {}')])      # BASE, LAP, PH, lap(), phone(), T
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/img'
NOTE = '<div style="position:absolute;right:18px;bottom:10px;font-size:12px;color:#8A93AB">Sample screen · invented data</div>'
NOTE_PH = '<div style="position:absolute;left:0;right:0;bottom:160px;text-align:center;font-size:20px;color:#8A93AB">Sample screen · invented data</div>'
def lapn(*a): return lap(*a).replace('</body>', NOTE + '</body>').replace('<body>', '<body style="position:relative">')
BRAND = 'Sample Marine Consultancy'
MENU = ['Dashboard', 'Projects', 'Daily reports', 'Release log', 'NCRs &amp; actions', 'Objectives', 'Training &amp; drills', 'Documents', 'Invoices']
S = {}

# r05: release log (every report peer reviewed before release; one report at revision 3)
S['qms-release-sample'] = lapn(BRAND, MENU, 'Release log',
  'Report release log', 'Export as PDF', [('Released this month', '64', ''), ('Peer reviewed', '100%', 'g'), ('Waiting for review', '3', 'a'), ('Revisions issued', '7', '')],
  'Every report: who wrote it, who reviewed it, who released it', 'ISO 9001 · clause 8.6', ['Report', 'Project', 'Rev', 'Author', 'Peer reviewer', 'Released by', 'Released'],
  [(['<b>DSR-0418</b> Daily supervision', 'Hull 512 · OSV', '0', 'Site surveyor', 'Senior surveyor', 'Technical manager', '18 Dec 17:40'], 0),
   (['<b>QCR-0096</b> QC inspection', 'Hull 512 · OSV', '1', 'QC inspector', 'Senior surveyor', 'Technical manager', '18 Dec 15:05'], 0),
   (['<b>WPR-0051</b> Weekly progress', 'Tug Sample Falcon', '3', 'Project engineer', 'Quality manager', 'Technical manager', '17 Dec 12:20'], 1),
   (['<b>NCR-0058</b> NCR to yard', 'Tug Sample Falcon', '0', 'Site surveyor', 'Senior surveyor', 'Technical manager', '17 Dec 09:45'], 0),
   (['<b>SVR-0022</b> Condition survey', 'Sample Pearl', '2', 'Marine surveyor', 'Quality manager', 'Technical manager', '16 Dec 16:30'], 0),
   (['<b>DSR-0412</b> Daily supervision', 'Barge SB-21', '0', 'Site surveyor', '—', '—', T('Peer review', 'w')], 0)],
  'Earlier revisions stay on file · the auditor sees every version', 'Open WPR-0051 · rev 3')

# r05: objectives & compliance (training and drills by area)
S['qms-objectives-sample'] = lapn(BRAND, MENU, 'Objectives',
  'Quality objectives &amp; compliance', 'Monthly review', [('Open NCRs', '5', 'a'), ('Actions overdue', '1', 'r'), ('Objectives on track', '5 of 6', 'g'), ('Drills done this quarter', '9 of 10', 'g')],
  'Objectives, training and drills by area', 'Updates itself from reports, audits and records', ['Objective', 'Area', 'Target', 'This month', 'Status'],
  [(['<b>Reports peer reviewed before release</b>', 'All projects', '100%', '100%', T('On track', 'ok')], 0),
   (['<b>Reports released within 24 h</b>', 'Site supervision', '95%', '97%', T('On track', 'ok')], 0),
   (['<b>NCRs closed within 14 days</b>', 'Yards', '90%', '82%', T('Below target', 'x')], 1),
   (['<b>Safety induction before site entry</b>', 'Training · all staff', '100%', '100%', T('On track', 'ok')], 0),
   (['<b>Fire drill each quarter</b>', 'Drills · office + stores', '4 of 4', '4 of 4', T('Done', 'ok')], 0),
   (['<b>Gauges in calibration</b>', 'QA equipment', '100%', '100%', T('On track', 'ok')], 0)],
  'Management review pack builds itself from these figures', 'Open review pack')

# r10: invoice from the same project data (all figures invented; 18 + 6 + 3 lines add up; VAT 5 %)
S['invoice-sample'] = lapn(BRAND, MENU, 'Invoices',
  'Invoice INV-0233 · November', 'Send PDF to client', [('Client', 'Sample Shipping Co.', ''), ('Project', 'Hull 512 · OSV', ''), ('Days from released DSRs', '24', 'g'), ('Total (AED, incl. VAT)', '61,267.50', '')],
  'Invoice lines · taken from the released daily reports', 'No retyping', ['Line', 'From', 'Qty', 'Rate (AED)', 'Amount (AED)'],
  [(['<b>Site supervision · surveyor days</b>', '18 released DSRs', '18', '2,200.00', '39,600.00'], 0),
   (['<b>Weekend supervision days</b>', '6 released DSRs', '6', '2,650.00', '15,900.00'], 0),
   (['<b>QC inspections attended</b>', '3 QC reports', '3', '950.00', '2,850.00'], 0),
   (['Subtotal', '', '', '', '58,350.00'], 0),
   (['VAT 5%', '', '', '', '2,917.50'], 0),
   (['<b>Total</b>', '', '', '', '<b>61,267.50</b>'], 1)],
  'QR code on the PDF · client can verify the invoice online', 'Download PDF')

# r07: quiz on the phone (student app) — custom phone layout
QPH = PH + """
.q{margin:-40px 36px 30px;background:#fff;border-radius:28px;padding:40px;box-shadow:0 10px 30px rgba(20,26,51,.10)}
.q .k{font-size:24px;color:#6B7590}.q .t{font-size:36px;font-weight:700;margin:14px 0 6px;line-height:1.3}
.op{margin:0 36px 20px;background:#fff;border:3px solid #E6E9F0;border-radius:22px;padding:30px 34px;font-size:30px;display:flex;align-items:center;gap:22px}
.op i{width:36px;height:36px;border-radius:50%;border:4px solid #B8C0D6;flex:none}.op.on{border-color:#22D3EE;background:#ECFEFF}.op.on i{border-color:#0E7490;background:#22D3EE}
.cta{margin:30px 36px 0;background:#22D3EE;color:#03222A;text-align:center;font-weight:800;font-size:34px;border-radius:22px;padding:30px}
.ref{margin:22px 36px 0;text-align:center;font-size:24px;color:#6B7590}"""
S['quiz-phone-sample'] = f"""<html><head><style>{QPH}</style></head><body><div class=st></div>
<div class=ah><small>Sample Academy · Grade 8 Science</small><h1>Unit 4 quiz · Forces</h1></div>
<div class=q><div class=k>Question 3 of 10</div><div class=t>A box is pushed with 20 N to the right and 12 N to the left. What is the net force?</div></div>
<div class=op><i></i>32 N to the right</div><div class="op on"><i></i>8 N to the right</div><div class=op><i></i>8 N to the left</div><div class=op><i></i>12 N to the left</div>
<div class=cta>Check answer</div><div class=ref>Textbook p. 84 · Balanced and unbalanced forces</div>
<div class=nav><div>Home</div><div class=on>Practice</div><div>Ask</div><div>Me</div></div>{NOTE_PH}</body></html>"""

# r07: ask the teacher from the lesson (laptop) — custom layout
QAL = LAP + """
.cols{display:flex;gap:18px}.les{flex:1.1;background:#fff;border-radius:12px;padding:22px 24px;box-shadow:0 1px 3px rgba(0,0,0,.06);font-size:15px;line-height:1.55}
.les h2{font-size:19px;margin-bottom:8px}.les .bk{display:inline-block;background:#EEF2FF;color:#3730A3;font-weight:600;font-size:13px;padding:5px 11px;border-radius:20px;margin:4px 0 12px}
.les .fig{height:150px;border-radius:10px;background:linear-gradient(90deg,#E0F7FB,#F4F6FA);display:flex;align-items:center;justify-content:center;gap:26px;font-weight:700;color:#0E7490;font-size:20px;margin:12px 0}
.les .fig b{background:#141A33;color:#fff;padding:24px 30px;border-radius:8px;font-size:16px}
.qa{flex:1;display:flex;flex-direction:column;gap:12px}.m{background:#fff;border-radius:12px;padding:15px 18px;box-shadow:0 1px 3px rgba(0,0,0,.06);font-size:15px;line-height:1.45}
.m .w{font-size:12.5px;color:#6B7590;margin-bottom:5px}.m.t{background:#ECFEFF;border:1px solid #A5F3FC}.m .bk{display:inline-block;margin-top:8px;background:#EEF2FF;color:#3730A3;font-weight:600;font-size:12.5px;padding:4px 10px;border-radius:20px}
.box2{background:#fff;border-radius:12px;padding:13px 18px;box-shadow:0 1px 3px rgba(0,0,0,.06);font-size:14.5px;color:#6B7590;display:flex;justify-content:space-between}"""
S['quiz-ask-sample'] = f"""<html><head><style>{QAL}</style></head><body style="position:relative"><div class=side><div class=lg>Sample Academy</div>
<div class=i>My classes</div><div class="i on">Lessons</div><div class=i>Practice &amp; quizzes</div><div class=i>Ask the teacher</div><div class=i>Weak topics</div><div class=i>Reports</div></div>
<div class=main><div class=hd><h1>Grade 8 Science · Forces</h1><div class=b>Ask the teacher</div></div>
<div class=cols><div class=les><h2>Lesson 4.2 · Balanced and unbalanced forces</h2><span class=bk>Textbook p. 84–86</span>
<div>When two forces act on an object in opposite directions, the net force is the difference between them, in the direction of the larger force.</div>
<div class=fig><span>12 N ←</span><b>Box</b><span>→ 20 N</span></div>
<div>If the forces are equal, the net force is zero and the object does not change its motion.</div></div>
<div class=qa><div class=m><div class=w>Question from a student · 7:42 pm</div>Why is the answer 8 N and not 32 N? Don't we add the forces?</div>
<div class="m t"><div class=w>Science teacher · 7:55 pm</div>Only when they push the same way. Here they push in opposite directions, so we subtract: 20 − 12 = 8 N to the right.<br><span class=bk>See textbook p. 85 · worked example 2</span></div>
<div class=m><div class=w>Question from a student · 8:10 pm</div>Is friction a force in the opposite direction too?</div>
<div class=box2><span>Answers link back to the textbook page</span><b style="color:#0E7490">2 answered · 1 waiting</b></div></div></div></div>{NOTE}</body></html>"""

if __name__ == '__main__':
    for name, html in S.items():
        ph = name.endswith('phone-sample'); w, h = (780, 1688) if ph else (1440, 900)
        p = f"{D}/.{name}.html"; open(p, 'w', encoding='utf-8').write(html)
        subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{OUT}/{name}.png'}});await b.close();}})();"""], check=True)
        os.remove(p)
        im = Image.open(f"{OUT}/{name}.png").convert('RGB'); im.thumbnail((600, 1300) if ph else (1400, 875))
        im.save(f"{OUT}/{name}.jpg", quality=84, optimize=True, progressive=True); os.remove(f"{OUT}/{name}.png")
        print('ok', name)
    for f in ['marine-dsr', 'marine-dsr-ph']:
        shutil.copy(f'{S_}/industry-lp-2/img/{f}.jpg', f'{OUT}/{f}.jpg')
    print('copied marine-dsr, marine-dsr-ph')
