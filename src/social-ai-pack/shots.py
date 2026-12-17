#!/usr/bin/env python3
"""SAMPLE screens for the AI timesheet-pack social drafts (priority P3, 17 Dec 2026).
Invented company, sites and workers only - no UEC / client data, headcount or volumes.
Reuses the laptop / phone layout of src/social-v2/shots_b4.py.
Output (img/): paper-stack.png (transparent), pack-upload.jpg, pack-review.jpg, pack-flow.jpg (1440x900),
pack-phone.jpg (780x1688).  Run: python3 shots.py"""
import os, subprocess, random
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/img'; os.makedirs(OUT, exist_ok=True)
src = open(D + '/../social-v2/shots_b4.py', encoding='utf-8').read()
g = {'__file__': D + '/../social-v2/shots_b4.py', '__name__': 'b4'}
exec(compile(src.split('S = {}')[0], 'shots_b4.py', 'exec'), g)
lap, phone, T, SMP, LAP, css = g['lap'], g['phone'], g['T'], g['SMP'], g['LAP'], g['css']
TH = ('#0B1330', '#5B2EE0')
CAV = f"@font-face{{font-family:Cav;src:url(file://{D}/fonts/caveat-latin-500-normal.woff2)}}"
MENU = ['Dashboard', 'Timesheet packs', 'Client sheets', 'Payroll', 'WPS &amp; payslips', 'Workers', 'QuickBooks']
S = {}

# ---------- 1. paper stack (a monthly pack of handwritten sheets) ----------
NAMES = [['R. Kumar', 'A. Hassan', 'J. Fernandes', 'M. Iqbal', 'S. Thapa', 'P. Reddy', 'K. Mensah'],
         ['T. Okafor', 'L. Chen', 'V. Nair', 'D. Silva', 'B. Gurung', 'F. Ali', 'G. Pinto'],
         ['H. Rana', 'C. Mwangi', 'E. Santos', 'N. Das', 'O. Bello', 'Y. Wei', 'I. Khan']]
def sheet(k, rot, dx, dy, top=False):
    rnd = random.Random(k); names = NAMES[k % 3]
    rows = ''
    for n in names:
        i = rnd.choice(['06:45', '07:00', '07:00', '07:30']); o = rnd.choice(['16:30', '17:00', '17:30', '19:00'])
        h = (int(o[:2]) * 60 + int(o[3:]) - int(i[:2]) * 60 - int(i[3:]) - 60) / 60
        rows += f'<tr><td>{n}</td><td>{1000 + rnd.randint(20, 280)}</td><td>{i}</td><td>{o}</td><td>{h:g}</td></tr>'
    shade = '' if top else 'filter:brightness(.97)'
    return (f'<div class=sh style="transform:translate({dx}px,{dy}px) rotate({rot}deg);{shade}">'
            f'<h3>DAILY TIMESHEET</h3><div class=s>Site / Project ______ Date ______</div>'
            f'<div class=hw>Site {14 + k} · {3 + k} Nov</div>'
            f'<table><tr><th>Name</th><th>ID</th><th>In</th><th>Out</th><th>Hrs</th></tr>{rows}</table></div>')
S['paper-stack'] = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CAV}
*{{box-sizing:border-box;margin:0;padding:0}}body{{width:1000px;height:1000px;background:transparent;font-family:Inter,sans-serif;position:relative;overflow:hidden}}
.sh{{position:absolute;left:190px;top:120px;width:600px;height:780px;background:#F7F3E8;border-radius:4px;padding:34px 34px;
box-shadow:0 2px 0 #e2dccb,0 18px 40px rgba(0,0,0,.35);transform-origin:50% 50%}}
h3{{text-align:center;font-size:27px;letter-spacing:2px;color:#222}}.s{{text-align:center;font-size:15px;color:#666;margin:4px 0 16px}}
.hw{{font-family:Cav;font-size:32px;color:#1d3c9e;margin:0 0 10px 6px}}
table{{width:100%;border-collapse:collapse}}th{{border:1.5px solid #444;background:#e9e4d6;font-size:14px;padding:7px 2px;color:#333}}
td{{border:1.5px solid #444;height:66px;text-align:center;font-family:Cav;font-size:29px;color:#1d3c9e}}
.tag{{position:absolute;right:70px;top:70px;background:#FDE68A;color:#3b2f00;font-family:Cav;font-size:38px;padding:14px 26px;transform:rotate(6deg);box-shadow:0 8px 18px rgba(0,0,0,.3)}}
.clip{{position:absolute;left:440px;top:92px;width:120px;height:56px;border-radius:10px 10px 6px 6px;background:linear-gradient(#cfd5df,#8d96a6);box-shadow:0 6px 14px rgba(0,0,0,.35)}}
</style></head><body>
{sheet(5, -9, -40, 40)}{sheet(4, 7, 46, 30)}{sheet(3, -4, -24, 12)}{sheet(2, 4, 22, 8)}{sheet(1, -1.5, -6, 2)}{sheet(0, 1, 0, 0, True)}
<div class=clip></div><div class=tag>November · 186 pages</div></body></html>"""

# ---------- 2. upload + background reading ----------
S['pack-upload'] = lap(TH, 'Sample Manpower Services', MENU, 'Timesheet packs', 'Timesheet pack · November 2026', 'Read with AI',
  [('File', 'november.pdf', ''), ('Pages', '186', ''), ('Read so far', '112 of 186', 'g'), ('You can leave this screen', 'Reading…', 'a')],
  'Reading page by page in the background', 'We will notify you when the pack is done',
  ['Page', 'Worker', 'Sheet', 'Hours read', 'Written total', 'Status'],
  [(['p. 108', '<b>Ravi K.</b> · W-1042', 'Handwritten', '248', '248', T('Matches', 'ok')], 0),
   (['p. 109', '<b>Li C.</b> · W-1103', 'EN / Chinese form', '230 + 12 OT', '242', T('Matches', 'ok')], 0),
   (['p. 110', '<b>Ahmed S.</b> · W-1077', 'One row per date', '236', '236', T('Read again · matches', 'ok')], 0),
   (['p. 111', '<b>Joseph M.</b> · W-1120', 'Rotated page', '22 Nov unclear', '244', T('1 cell to confirm', 'w')], 1),
   (['p. 112', '—', '—', '—', '—', T('Reading…')], 0),
   (['p. 113 – 186', '—', '—', '—', '—', T('In the queue')], 0)],
  'Supported: PDF scans · photos · one page or hundreds', 'Leave it running', num=(3, 4))

# ---------- 3. review a flagged cell (self-check against the written total) ----------
S['pack-review'] = f"""<!doctype html><html><head><meta charset="utf-8"><style>{css(LAP, *TH)}{CAV}
.rv{{display:flex;gap:18px}}.lst{{width:300px}}.lst .q{{background:#fff;border-radius:12px;padding:14px 16px;margin-bottom:10px;font-size:14px;box-shadow:0 1px 3px rgba(0,0,0,.06);border-left:4px solid #E6E9F0}}
.lst .q b{{display:block;font-size:15px;margin-bottom:3px}}.lst .q.on{{border-left-color:#D97706;background:#FFFBF0}}.lst .q span{{color:#6B7590}}
.pane{{flex:1;background:#fff;border-radius:12px;box-shadow:0 1px 3px rgba(0,0,0,.06);padding:20px 22px}}
.pane h2{{font-size:18px;margin-bottom:4px}}.pane .m{{color:#6B7590;font-size:14px;margin-bottom:16px}}
.scan{{background:#F7F3E8;border:1px solid #ddd6c3;border-radius:8px;padding:14px;transform:rotate(-.6deg)}}
.scan table{{font-size:14px}}.scan th{{border:1.5px solid #555;background:#e9e4d6;padding:6px;color:#333;font-weight:600;text-align:center}}
.scan td{{border:1.5px solid #555;height:54px;text-align:center;font-family:Cav;font-size:27px;color:#1d3c9e;padding:0}}
.scan td.x{{outline:4px solid #F59E0B;outline-offset:-3px;background:rgba(245,158,11,.12);color:#3954a8;filter:blur(.6px)}}
.ai{{display:flex;gap:14px;margin-top:18px;align-items:stretch}}.opt{{flex:1;border:2px solid #E6E9F0;border-radius:12px;padding:14px 16px;font-size:14px;color:#6B7590}}
.opt b{{display:block;font-size:24px;color:#1B2333;margin-top:2px}}.opt.ok{{border-color:#0E9F6E;background:#F0FDF7}}.opt.ok i{{color:#0E9F6E;font-style:normal;font-weight:700}}
.chk{{margin-top:14px;font-size:15px;background:#F4F6FA;border-radius:10px;padding:12px 14px}}.chk b{{color:#0E9F6E}}
.act{{display:flex;justify-content:flex-end;gap:10px;margin-top:16px}}.act span{{padding:10px 18px;border-radius:8px;font-weight:700;font-size:15px;border:1px solid #CBD2E0}}.act span.p{{background:#5B2EE0;color:#fff;border-color:#5B2EE0}}
</style></head><body><div class=side><div class=lg>Sample Manpower Services</div>{''.join(f'<div class="i{" on" if m == "Timesheet packs" else ""}">{m}</div>' for m in MENU)}</div>
<div class=main><div class=hd><h1>Cells to confirm · November pack</h1><div class=b>6 to confirm</div></div>
<div class=rv><div class=lst>
<div class="q on"><b>p. 111 · Joseph M.</b><span>22 Nov · hours unclear</span></div>
<div class=q><b>Close name match</b><span>“Mohd Rafiq” → W-1088 Mohammed Rafiq?</span></div>
<div class=q><b>p. 119 · new worker</b><span>Sunil P. added · billing rate not set</span></div>
<div class=q><b>p. 124 · Sheet dated October</b><span>Other month · not counted</span></div>
<div class=q><b>p. 131 · Overtime form</b><span>Counted once as overtime</span></div>
<div class=q><b>p. 140 · Priya N.</b><span>Out time smudged · 15 Nov</span></div></div>
<div class=pane><h2>p. 111 · Joseph M. · W-1120 · rotated page</h2><div class=m>The page was read twice. One cell is still not certain — please confirm.</div>
<div class=scan><table><tr><th>Date</th><th>In</th><th>Out</th><th>Hrs</th><th>Sign</th></tr>
<tr><td>21 Nov</td><td>07:00</td><td>17:00</td><td>9</td><td>J.M.</td></tr>
<tr><td>22 Nov</td><td>07:00</td><td>17:30</td><td class=x>9.5</td><td>J.M.</td></tr>
<tr><td>23 Nov</td><td>07:00</td><td>16:00</td><td>8</td><td>J.M.</td></tr></table></div>
<div class=ai><div class="opt ok">AI read<b>9.5</b><i>✓ matches in / out and the written total</i></div><div class=opt>Other possible read<b>7.5</b>Total would be 242 — sheet says 244</div><div class=opt>Type a value<b>—</b>Your entry is logged</div></div>
<div class=chk>Written total on the sheet: <b>244 h</b> · hours read with 9.5: <b>244 h</b></div>
<div class=act><span>Skip</span><span class=p>Confirm 9.5</span></div></div></div></div>{SMP}</body></html>"""

# ---------- 4. client sheets -> approval -> payroll -> WPS / payslips / QuickBooks ----------
S['pack-flow'] = lap(TH, 'Sample Manpower Services', MENU, 'Client sheets', 'Client sheets · November 2026', 'Run payroll',
  [('Draft (from AI reading)', '2', ''), ('Sent to client', '1', 'a'), ('Client approved', '5', 'g'), ('WPS file &amp; payslips', 'Ready', 'g')],
  'One sheet per client site', 'Hours come from the AI-read pack',
  ['Client site', 'Workers', 'Hours', 'Overtime', 'Status'],
  [(['Tower project · Site 14', '38', '9,104', '412', T('Client approved', 'ok')], 0),
   (['Hotel contract · Site 22', '26', '6,240', '198', T('Client approved', 'ok')], 0),
   (['Warehouse · Site 9', '17', '4,013', '96', T('Sent to client', 'w')], 1),
   (['Mall cleaning · Site 31', '44', '10,362', '520', T('Client approved', 'ok')], 0),
   (['School campus · Site 6', '12', '2,880', '0', T('Draft')], 0),
   (['Clinic fit-out · Site 18', '9', '2,106', '64', T('Draft')], 0)],
  'Approved sheets → payroll → WPS file &amp; payslips · invoices sent to QuickBooks Online', 'Run payroll', num=(1, 2, 3))

# ---------- 5. phone: review on the go ----------
S['pack-phone'] = phone(TH, 'Timesheet pack · November', 'Ready to review', 'Cells to confirm', '6', 'Review now',
  [('Joseph M. · p. 111', '22 Nov hours unclear', T('Confirm', 'w')), ('Mohd Rafiq', 'Close name match', T('Confirm', 'w')),
   ('Sunil P. · new worker', 'Billing rate not set', T('Set rate', 'w')), ('Sheet dated October', 'Other month', T('Check')),
   ('All other pages', 'Matched the written total', T('Done', 'ok'))], ['Packs', 'Review', 'Sheets', 'Payroll'], 'Review')

SIZES = {'paper-stack': (1000, 1000), 'pack-phone': (780, 1688)}
if __name__ == '__main__':
    for name, h in S.items():
        w, hh = SIZES.get(name, (1440, 900)); p = f"{OUT}/.{name}.html"; open(p, 'w', encoding='utf-8').write(h)
        png = f"{OUT}/{name}.png" if name == 'paper-stack' else f"{OUT}/.{name}.png"
        subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const pg=await b.newPage({{viewport:{{width:{w},height:{hh}}}}});await pg.goto('file://{p}');await pg.evaluate(()=>document.fonts.ready);await pg.screenshot({{path:'{png}',omitBackground:true}});await b.close();}})();"""], check=True)
        os.remove(p)
        if name != 'paper-stack':
            Image.open(png).convert('RGB').save(f"{OUT}/{name}.jpg", quality=88, optimize=True); os.remove(png)
        print('ok', name)
