#!/usr/bin/env python3
"""Render two screens for the AI-reading video: ts-camera.jpg (phone, 780x1688) and ts-filled.jpg (laptop, 1440x900).
All names invented."""
import os, subprocess
D = os.path.dirname(os.path.abspath(__file__))
FS = D + '/node_modules/@fontsource'
OUT = os.path.abspath(D + '/../../prof/img')
ROWS = [('Mon 7', 'R. Kumar', '1043', '07:00', '17:30', '9.5'),
        ('Mon 7', 'A. Hassan', '1187', '07:00', '17:00', '9.0'),
        ('Mon 7', 'J. Fernandes', '1022', '06:45', '17:30', '9.75'),
        ('Mon 7', 'M. Iqbal', '1201', '07:15', '17:30', '9.25'),
        ('Mon 7', 'S. Thapa', '1099', '07:00', '19:00', '11.0'),
        ('Mon 7', 'P. Reddy', '1156', '07:00', '17:00', '9.0'),
        ('Mon 7', 'K. Mensah', '1230', '07:30', '17:30', '9.0'),
        ('Mon 7', 'D. Silva', '1077', '07:00', '16:30', '8.5')]
FONTS = f"""
@font-face{{font-family:Caveat;src:url(file://{FS}/caveat/files/caveat-latin-500-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:400;src:url(file://{FS}/inter/files/inter-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:600;src:url(file://{FS}/inter/files/inter-latin-600-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:700;src:url(file://{FS}/inter/files/inter-latin-700-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:Inter,sans-serif}}"""

rows_hand = ''.join(f"<tr><td>{d}</td><td>{n}</td><td>{i}</td><td>{a}</td><td>{b}</td><td>{h}</td><td class=sg>{n.split()[1][:3]}~</td></tr>" for d, n, i, a, b, h in ROWS)
camera = f"""<html><head><style>{FONTS}
body{{width:780px;height:1688px;background:#111;color:#fff;position:relative;overflow:hidden}}
.top{{position:absolute;top:0;left:0;right:0;height:190px;background:#000;display:flex;align-items:flex-end;justify-content:center;padding-bottom:28px;font-weight:600;font-size:34px;letter-spacing:.5px}}
.view{{position:absolute;top:190px;left:0;right:0;height:1180px;background:radial-gradient(circle at 50% 40%,#6b5a45,#2b241c);overflow:hidden}}
.paper{{position:absolute;left:70px;top:90px;width:640px;height:960px;background:#f6f3ea;transform:rotate(-2.2deg);box-shadow:0 30px 60px rgba(0,0,0,.6);padding:42px 30px;color:#1b1b1b}}
.paper h1{{font-size:30px;font-weight:700;letter-spacing:2px;text-align:center;margin-bottom:6px}}
.paper .sub{{text-align:center;font-size:18px;color:#555;margin-bottom:22px}}
.paper .site{{font-family:Caveat;font-size:34px;color:#1d3c9e;margin:0 0 14px 6px}}
table{{width:100%;border-collapse:collapse;font-size:15px}}th{{border:1.5px solid #333;padding:8px 4px;background:#e9e4d6;font-weight:600}}
td{{border:1.5px solid #333;height:74px;text-align:center;font-family:Caveat;font-size:31px;color:#1d3c9e}}td.sg{{font-size:34px;font-style:italic}}
.cnr{{position:absolute;width:90px;height:90px;border:8px solid #22D3EE}}
.c1{{left:44px;top:62px;border-right:0;border-bottom:0;border-radius:18px 0 0 0}}.c2{{right:44px;top:62px;border-left:0;border-bottom:0;border-radius:0 18px 0 0}}
.c3{{left:44px;bottom:90px;border-right:0;border-top:0;border-radius:0 0 0 18px}}.c4{{right:44px;bottom:90px;border-left:0;border-top:0;border-radius:0 0 18px 0}}
.scan{{position:absolute;left:52px;right:52px;top:560px;height:6px;background:#22D3EE;box-shadow:0 0 40px 12px rgba(34,211,238,.6)}}
.bot{{position:absolute;bottom:0;left:0;right:0;height:318px;background:#000;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px}}
.btn{{background:#22D3EE;color:#03222A;font-weight:700;font-size:36px;border-radius:60px;padding:28px 70px}}
.hint{{font-size:26px;color:#aab}}
</style></head><body><div class=top>Upload timesheet</div><div class=view><div class=paper><h1>DAILY TIMESHEET</h1><div class=sub>Site / Project ____________ Week ______</div>
<div class=site>Site 14 – Mussafah · Week 49</div><table><tr><th>Date</th><th>Name</th><th>ID</th><th>In</th><th>Out</th><th>Hrs</th><th>Sign</th></tr>{rows_hand}</table></div>
<div class="cnr c1"></div><div class="cnr c2"></div><div class="cnr c3"></div><div class="cnr c4"></div><div class=scan></div></div>
<div class=bot><div class=btn>Read with AI</div><div class=hint>Photo, scan or PDF</div></div></body></html>"""

def row(r, flag=False):
    d, n, i, a, b, h = r
    tag = '<span class="tg w">Check</span>' if flag else '<span class=tg>AI read</span>'
    return f"<tr class={'fl' if flag else ''}><td>07 Dec</td><td><b>{n.replace('. ', '. ')}</b></td><td>{i}</td><td>Site 14 · Mussafah</td><td>{a}</td><td>{b}</td><td><b>{h}</b></td><td>{tag}</td></tr>"
rows_portal = ''.join(row(r, flag=(k == 4)) for k, r in enumerate(ROWS))
portal = f"""<html><head><style>{FONTS}
body{{width:1440px;height:900px;background:#F4F6FA;color:#1B2333;display:flex}}
.side{{width:230px;background:#141A33;color:#C9D0E6;padding:26px 18px;font-size:15px}}.side .lg{{color:#fff;font-weight:700;font-size:19px;margin-bottom:30px}}
.side div.i{{padding:11px 12px;border-radius:8px;margin-bottom:4px}}.side div.on{{background:#2B3463;color:#fff;font-weight:600}}
.main{{flex:1;padding:28px 34px}}.hd{{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}}
.hd h1{{font-size:26px}}.hd .b{{background:#22D3EE;color:#03222A;font-weight:700;padding:11px 20px;border-radius:9px;font-size:15px}}
.cards{{display:flex;gap:16px;margin-bottom:18px}}.card{{flex:1;background:#fff;border-radius:12px;padding:16px 18px;box-shadow:0 1px 3px rgba(0,0,0,.06)}}
.card .k{{font-size:13px;color:#6B7590}}.card .v{{font-size:27px;font-weight:700;margin-top:4px}}.card .v.g{{color:#0E9F6E}}.card .v.a{{color:#D97706}}
.box{{background:#fff;border-radius:12px;box-shadow:0 1px 3px rgba(0,0,0,.06);overflow:hidden}}
.bh{{display:flex;justify-content:space-between;padding:14px 18px;border-bottom:1px solid #E6E9F0;font-size:15px}}.bh b{{font-size:16px}}
table{{width:100%;border-collapse:collapse;font-size:15px}}th{{text-align:left;color:#6B7590;font-weight:600;padding:11px 18px;background:#FAFBFD;font-size:13px}}
td{{padding:12px 18px;border-top:1px solid #EEF0F5}}tr.fl td{{background:#FFF7E6}}
.tg{{background:#E0F7FB;color:#0E7490;font-weight:600;font-size:12px;padding:4px 10px;border-radius:20px}}.tg.w{{background:#FDE7C2;color:#92400E}}
.ft{{display:flex;justify-content:space-between;padding:14px 18px;border-top:1px solid #E6E9F0;font-size:15px}}.ft .p{{background:#141A33;color:#fff;padding:9px 18px;border-radius:8px;font-weight:600}}
</style></head><body><div class=side><div class=lg>Sample Contracting</div><div class=i>Dashboard</div><div class="i on">Timesheets</div><div class=i>Attendance</div><div class=i>Payroll</div><div class=i>Client sheets</div><div class=i>Invoices</div><div class=i>Reports</div></div>
<div class=main><div class=hd><h1>Timesheets · Week 49</h1><div class=b>+ Upload handwritten sheets</div></div>
<div class=cards><div class=card><div class=k>Sheets uploaded</div><div class=v>412</div></div><div class=card><div class=k>Read by AI</div><div class="v g">409</div></div><div class=card><div class=k>To check</div><div class="v a">3</div></div><div class=card><div class=k>Hours to payroll</div><div class=v>38,640</div></div></div>
<div class=box><div class=bh><b>Site 14 · Mussafah — sheet #W49-0114</b><span>Read in 6 s</span></div><table><tr><th>Date</th><th>Employee</th><th>ID</th><th>Site</th><th>In</th><th>Out</th><th>Hours</th><th>Status</th></tr>{rows_portal}</table>
<div class=ft><span>1 entry over 10 hours flagged for a supervisor to confirm</span><span class=p>Approve → payroll &amp; client sheet</span></div></div></div></body></html>"""

for name, html, w, h in [('ts-camera', camera, 780, 1688), ('ts-filled', portal, 1440, 900)]:
    p = f"{D}/{name}.html"; open(p, 'w').write(html)
    subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{OUT}/{name}.jpg',type:'jpeg',quality:90}});await b.close();}})();"""], check=True)
    print('ok', name)
