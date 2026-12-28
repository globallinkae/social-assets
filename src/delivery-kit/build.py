#!/usr/bin/env python3
"""Build the Global Link delivery & hand-over kit into dist/:
  Global-Link-Delivery-Handover-Kit-<V>.pdf   (A4 desk copy, EN + AR side by side)
  delivery-handover-kit.md                     (every message written out, paste-ready)
  Global-Link-Delivery-Messages-<V>.xlsx       (message library + checklists + training agendas)
  delivery-messages.csv                        (one row per message)
Needs: pip install openpyxl; Node + Playwright (render.js). Fonts from ../website-demos/fonts (OFL), logo from ../sales-flyers/img."""
import os, shutil, subprocess, csv, html
from content import *

# 20cw: Arabic voice guard — stop the build if a client message mixes plural and singular, or drops the plural (src/ar-voice/check_msgs.py)
import sys as _sys; _sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ar-voice')); from check_msgs import guard as _ar_guard; _ar_guard('delivery-kit')
V = VERSION.split(' ')[0]
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; DIST = D + '/dist'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/fonts'); os.makedirs(DIST, exist_ok=True)
FONTS = ['manrope-latin-400-normal', 'manrope-latin-600-normal', 'manrope-latin-800-normal',
         'ibm-plex-sans-arabic-arabic-400-normal', 'ibm-plex-sans-arabic-arabic-600-normal', 'ibm-plex-sans-arabic-arabic-700-normal',
         'ibm-plex-sans-arabic-latin-400-normal', 'ibm-plex-sans-arabic-latin-600-normal']
for f in FONTS: shutil.copy(f'{D}/../website-demos/fonts/{f}.woff2', OUT + '/fonts/')
shutil.copy(D + '/../sales-flyers/img/logo.png', OUT + '/logo.png')

# ------------------------------------------------------------ expand messages
ROWS = []  # product, id, day, goal, who sends, language, text
for m in KICK_MSG:
    for L in ('en', 'ar'): ROWS.append(('Website / system (kick-off)', m['id'], m['day'], m['goal'], 'Global Link → client', L.upper(), m[L]))
for m in WEB_MSG:
    for L in ('en', 'ar'): ROWS.append(('Business website', m['id'], m['day'], m['goal'], 'Global Link → client', L.upper(), m[L]))
for s in SYS:
    name = next(p['en'] for p in PRODUCTS if p['key'] == s['key'])
    for m in SYS_MSG:
        for L in ('en', 'ar'):
            ROWS.append((name, m['id'], m['day'], m['goal'], 'Global Link → client', L.upper(), m[L].replace('{system}', s['system_' + L])))
    for L in ('en', 'ar'):
        ROWS.append((name, s['key'] + '-welcome', 'Go-live day', 'Welcome text for ' + s['users_en'], 'Client admin → own staff / parents', L.upper(), s['welcome_' + L]))
# guards
import re
for r in ROWS:
    assert not re.search(r'AED|درهم|Rs\b', r[6]), r[:3]
    assert 'Falaj' not in r[6] and 'فلج' not in r[6]
    assert '{system}' not in r[6]

# ------------------------------------------------------------ markdown
md = [f"# Global Link · delivery & hand-over kit ({VERSION})", "",
      "Internal drafts for the step after the sale: test version → go-live → first 60 days. **Nothing has been sent.** Sources: GitHub `src/delivery-kit/` (content.py).", "",
      "## Ground rules", ""] + [f"- {x}" for x in RULES] + ["", "## Placeholders", "", "| Placeholder | Fill with |", "|---|---|"] + \
     [f"| `{{{k}}}` | {v} |" for k, v in PLACEHOLDERS.items()] + ["", "## Which proposal template each part goes with", "", "| Product | Arabic | Proposal template |", "|---|---|---|"] + \
     [f"| {p['en']} | {p['ar']} | {p['tpl']} |" for p in PRODUCTS] + ["", "---", "", "## 0 · Kick-off call (company websites and systems)", "",
      "After the written yes and the first payment; before the build. Sent with the Project start checklist (src/project-intake) already in the client's hands.", "",
      "**Before the call**", ""] + [f"- [ ] {x}" for x in KICK_PREP] + [""]
for k, t, rows in KICK_AGENDA:
    md += [f"**Agenda · {t}**", "", "| Minutes | Topic | What to cover |", "|---|---|---|"] + [f"| {a} | {b} | {c} |" for a, b, c in rows] + [""]
md += ["**After the call**", ""] + [f"- [ ] {x}" for x in KICK_AFTER] + [""]
for m in KICK_MSG:
    md += [f"### {m['id']} · {m['day']}", "", f"*Goal:* {m['goal']}", "", "**EN**", "", "```", m['en'].strip(), "```", "", "**AR**", "", "```", m['ar'].strip(), "```", ""]
md += ["---", "", "## 1 · Business website", ""]
for m in WEB_MSG:
    md += [f"### {m['id']} · {m['day']}", "", f"*Goal:* {m['goal']}", "", "**EN**", "", "```", m['en'].strip(), "```", "", "**AR**", "", "```", m['ar'].strip(), "```", ""]
md += ["### Website checklist", ""]
for g, items in WEB_CHECK: md += [f"**{g}**", ""] + [f"- [ ] {x}" for x in items] + [""]
md += ["---", "", "## 2 · Systems — messages for every system", "", "`{system}` is filled per system:", "", "| Product | {system} EN | {system} AR |", "|---|---|---|"] + \
      [f"| {next(p['en'] for p in PRODUCTS if p['key'] == s['key'])} | {s['system_en']} | {s['system_ar']} |" for s in SYS] + [""]
for m in SYS_MSG:
    md += [f"### {m['id']} · {m['day']}", "", f"*Goal:* {m['goal']}", "", "**EN**", "", "```", m['en'].strip(), "```", "", "**AR**", "", "```", m['ar'].strip(), "```", ""]
md += ["### System checklist (all systems)", ""]
for g, items in SYS_CHECK_COMMON: md += [f"**{g}**", ""] + [f"- [ ] {x}" for x in items] + [""]
md += ["---", "", "## 3 · Per system: welcome text, training, extra checks", ""]
for s in SYS:
    p = next(p for p in PRODUCTS if p['key'] == s['key'])
    md += [f"### {p['en']} · {p['ar']}", "", f"*Template:* {p['tpl']} · *Welcome text for:* {s['users_en']} (sent by the client's administrator)", "",
           "**Welcome EN**", "", "```", s['welcome_en'].strip(), "```", "", "**Welcome AR**", "", "```", s['welcome_ar'].strip(), "```", "", "**Training**", ""]
    for t, items in s['train']: md += [f"- {t}: " + "; ".join(items)]
    md += ["", "**Extra go-live checks**", ""] + [f"- [ ] {x}" for x in s['check']] + [""]
md += ["---", "", "## For Abrar to check before use", ""] + [f"- {x}" for x in REVIEW] + [""]
open(DIST + '/delivery-handover-kit.md', 'w', encoding='utf-8').write('\n'.join(md))

# ------------------------------------------------------------ csv
with open(DIST + '/delivery-messages.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f); w.writerow(['product', 'message', 'day', 'goal', 'sent_by', 'language', 'text'])
    for r in ROWS: w.writerow([x.strip() for x in r])

# ------------------------------------------------------------ xlsx
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
wb = Workbook(); ws = wb.active; ws.title = 'About'
NAVY = '0B1330'; HF = Font(bold=True, color='FFFFFF'); HFILL = PatternFill('solid', fgColor=NAVY); WR = Alignment(wrap_text=True, vertical='top')
for r in [("Global Link · delivery & hand-over kit", VERSION), ("", ""), ("Drafts only", "Nothing has been sent. Each message is sent by Global Link (or, for welcome texts, by the client's own administrator) after the step is done."),
          ("Sheets", "Messages (filter by product / message / language) · Kick-off · Website checklist · System checklist · Per-system checks · Training · Placeholders · Check before use")] + [("Rule", x) for x in RULES]:
    ws.append(r)
ws['A1'].font = Font(bold=True, size=14, color=NAVY); ws.column_dimensions['A'].width = 22; ws.column_dimensions['B'].width = 110
for row in ws.iter_rows(min_row=3):
    for c in row: c.alignment = WR
    row[0].font = Font(bold=True)
def sheet(name, head, rows, widths):
    s = wb.create_sheet(name); s.append(head)
    for c in s[1]: c.font = HF; c.fill = HFILL; c.alignment = WR
    for r in rows: s.append(list(r))
    for i, wd in enumerate(widths): s.column_dimensions[chr(65 + i)].width = wd
    for row in s.iter_rows(min_row=2):
        for c in row: c.alignment = WR
    s.freeze_panes = 'A2'; s.auto_filter.ref = s.dimensions
    return s
ms = sheet('Messages', ['Product', 'Message', 'Day', 'Goal', 'Sent by', 'Language', 'Text'], [[x.strip() for x in r] for r in ROWS], [22, 14, 16, 34, 22, 9, 90])
for row in ms.iter_rows(min_row=2):
    if row[5].value == 'AR': row[6].alignment = Alignment(wrap_text=True, vertical='top', horizontal='right', readingOrder=2)
sheet('Kick-off', ['Part', 'Minutes', 'Topic', 'What to cover / check'], [('Before the call', '', '', x) for x in KICK_PREP] + [(t, a, b, c) for k, t, rows in KICK_AGENDA for a, b, c in rows] + [('After the call', '', '', x) for x in KICK_AFTER], [30, 9, 22, 90])
sheet('Website checklist', ['Stage', 'Check', 'Done', 'Date / by'], [(g, x, '', '') for g, items in WEB_CHECK for x in items], [26, 90, 8, 16])
sheet('System checklist', ['Stage', 'Check', 'Done', 'Date / by'], [(g, x, '', '') for g, items in SYS_CHECK_COMMON for x in items], [26, 90, 8, 16])
sheet('Per-system checks', ['Product', 'Check', 'Done', 'Date / by'], [(next(p['en'] for p in PRODUCTS if p['key'] == s['key']), x, '', '') for s in SYS for x in s['check']], [26, 90, 8, 16])
sheet('Training', ['Product', 'Session', 'Topics'], [(next(p['en'] for p in PRODUCTS if p['key'] == s['key']), t, '\n'.join('• ' + i for i in items)) for s in SYS for t, items in s['train']], [26, 28, 80])
sheet('Placeholders', ['Placeholder', 'Fill with'], [('{' + k + '}', v) for k, v in PLACEHOLDERS.items()], [22, 80])
sheet('Check before use', ['For Abrar to check'], [(x,) for x in REVIEW], [120])
wb.save(DIST + f'/Global-Link-Delivery-Messages-{V}.xlsx')

# ------------------------------------------------------------ PDF
E = lambda t: html.escape(t.strip()).replace('\n', '<br>').replace('\u2066', '<bdi dir=ltr>').replace('\u2069', '</bdi>')
def ff(fam, f, w, rng=''): return f"@font-face{{font-family:'{fam}';src:url(fonts/{f}.woff2) format('woff2');font-weight:{w};{rng}}}"
AR_RANGE = 'unicode-range:U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F;'
FACES = ''.join([ff('Man', 'manrope-latin-400-normal', 400), ff('Man', 'manrope-latin-600-normal', 600), ff('Man', 'manrope-latin-800-normal', 800),
                 ff('Plex', 'ibm-plex-sans-arabic-arabic-400-normal', 400, AR_RANGE), ff('Plex', 'ibm-plex-sans-arabic-arabic-600-normal', 600, AR_RANGE),
                 ff('Plex', 'ibm-plex-sans-arabic-arabic-700-normal', 700, AR_RANGE), ff('Plex', 'ibm-plex-sans-arabic-latin-400-normal', 400), ff('Plex', 'ibm-plex-sans-arabic-latin-600-normal', 600)])
CSS = FACES + """
@page{size:A4;margin:14mm 13mm 15mm}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Man','Plex',sans-serif;color:#1B2333;font-size:10.2px;line-height:1.5;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.ar{font-family:'Plex','Man',sans-serif;direction:rtl;text-align:right;font-size:10.8px;line-height:1.75}
.cover{height:268mm;display:flex;flex-direction:column;justify-content:space-between;background:#0B1330;color:#fff;border-radius:14px;padding:16mm 14mm;page-break-after:always}
.cover .b{display:flex;align-items:center;gap:10px;font-weight:800;font-size:17px}.cover .b img{width:38px;height:38px;background:#fff;border-radius:8px;padding:3px}
.cover h1{font-size:38px;line-height:1.08;font-weight:800;letter-spacing:-.6px;margin:8px 0 12px}.cover h1 em{font-style:normal;color:#22D3EE}
.cover .arh{font-family:'Plex';font-size:24px;direction:rtl;text-align:right;font-weight:700;opacity:.9}
.cover ul{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:16px}.cover li{background:rgba(255,255,255,.08);border-radius:10px;padding:9px 12px;font-size:11.5px}
.cover li b{color:#F5B82E;display:block;font-size:10px;letter-spacing:.6px;text-transform:uppercase}
.cover .note{font-size:10.5px;opacity:.75}
h2{font-size:17px;font-weight:800;color:#0B1330;margin:0 0 8px;display:flex;align-items:center;gap:8px}
h2:before{content:"";width:18px;height:5px;border-radius:3px;background:#5B2EE0}
h2 .a{font-family:'Plex';font-weight:700;font-size:14px;color:#5B6478;margin-left:auto}
h3{font-size:12.4px;font-weight:800;color:#0B1330;margin:10px 0 5px}
.sec{page-break-before:always}
p.lead{color:#5B6478;margin-bottom:8px}
ul.rules{margin:0 0 10px 16px}ul.rules li{margin-bottom:3px}
table{width:100%;border-collapse:collapse;margin:4px 0 10px}th,td{border:1px solid #E5E8F0;padding:5px 7px;vertical-align:top;text-align:left}
th{background:#0B1330;color:#fff;font-weight:600;font-size:9.6px}td{font-size:9.6px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:8px;break-inside:avoid}
.msg{background:#F6F7FB;border:1px solid #E5E8F0;border-radius:9px;padding:8px 10px;break-inside:avoid}
.msg .k{font-size:8.8px;font-weight:800;letter-spacing:.5px;text-transform:uppercase;color:#5B2EE0;margin-bottom:3px;font-family:'Man'}
.msg.ar .k{text-align:right;direction:ltr}
.seg{border:1px solid #E5E8F0;border-radius:12px;padding:10px 12px;margin-bottom:10px;break-inside:avoid}
.blk{break-inside:avoid}h3{break-after:avoid}
.seg .hd{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px}.seg .hd b{font-size:13px;color:#0B1330}.seg .hd span{font-family:'Plex';font-weight:700;color:#5B6478}
.meta{font-size:9.3px;color:#5B6478;margin:2px 0 6px}.meta b{color:#1B2333}
.chk li{list-style:none;padding-left:18px;position:relative;margin-bottom:3px}.chk li:before{content:"";position:absolute;left:0;top:3px;width:10px;height:10px;border:1.5px solid #5B2EE0;border-radius:3px}
.cols{columns:2;column-gap:12px}.cols>div{break-inside:avoid;margin-bottom:8px}
.train{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:6px;break-inside:avoid}.train>div{background:#EEF9FC;border-radius:9px;padding:7px 10px}
.review{break-inside:avoid;background:#FFF7D6;border:1px solid #F5D56E;border-radius:10px;padding:9px 12px}
"""
def pair(k1, t1, k2, t2):
    return f"<div class=pair><div class=msg><div class=k>{k1}</div>{E(t1)}</div><div class='msg ar'><div class=k>{k2}</div><div class=ar>{E(t2)}</div></div></div>"
def checklist(groups):
    return "<div class=cols>" + ''.join(f"<div><h3>{E(g)}</h3><ul class='rules chk'>" + ''.join(f"<li>{E(x)}</li>" for x in items) + "</ul></div>" for g, items in groups) + "</div>"
h = [f"<!doctype html><html lang=en><head><meta charset=utf-8><title>Global Link delivery and hand-over kit</title><style>{CSS}</style></head><body>"]
h.append(f"""<div class=cover><div><div class=b><img src=logo.png>Global Link</div></div>
<div><div style="font-size:11px;letter-spacing:1px;text-transform:uppercase;color:#F5B82E;font-weight:800">Internal · delivery team</div>
<h1>Delivery &amp; hand-over kit<br><em>from test version to a happy client</em></h1><div class=arh>دليل التسليم · من النسخة التجريبية إلى عميل راضٍ</div>
<ul><li><b>Business website</b>Final check · go-live hand-over · day 7 · day 30</li><li><b>Systems</b>Test version · go-live · day 7 · day 50 · how to report a problem</li>
<li><b>Welcome texts</b>For the client's staff or parents, per system, EN + AR</li><li><b>Training</b>Admin and user session agenda per system</li>
<li><b>Kick-off call</b>Agenda for websites (30 min) and systems (45 min) · invite · recap</li><li><b>Checklists</b>Before, on and after go-live</li><li><b>Five systems</b>HR &amp; payroll · operations · ISO 9001 · nursery · AI document reading</li></ul></div>
<div class=note>{VERSION} · Drafts only — nothing in this kit has been sent to anyone. No prices and no passwords in any message; scope and free periods come from each client's signed proposal.<br>Global Link · +971 50 524 2292 · global-link.ae</div></div>""")
h.append("<h2>Ground rules <span class=a>قواعد أساسية</span></h2><ul class=rules>" + ''.join(f"<li>{E(r)}</li>" for r in RULES) + "</ul>")
h.append("<h3>Placeholders</h3><table><tr><th style='width:26%'>Placeholder</th><th>Fill with</th></tr>" + ''.join(f"<tr><td><b>{{{E(k)}}}</b></td><td>{E(v)}</td></tr>" for k, v in PLACEHOLDERS.items()) + "</table>")
h.append("<h3>Timeline at a glance</h3><table><tr><th>Product</th><th>Before go-live</th><th>Go-live day</th><th>Follow-up</th></tr>"
         "<tr><td><b>Start (both)</b></td><td>kick-invite → kick-off call</td><td colspan=2>kick-recap the same day; then the build</td></tr>"
         "<tr><td><b>Business website</b></td><td>web-review (final check)</td><td>web-live</td><td>web-d7 · web-d30</td></tr>"
         "<tr><td><b>Systems</b></td><td>sys-test (test version / parallel month)</td><td>sys-golive + welcome text + sys-report</td><td>sys-d7 · sys-d50</td></tr></table>")
h.append("<div class=sec><h2>0 · Kick-off call <span class=a>مكالمة الانطلاق</span></h2><p class=lead>After the written yes and the first payment, before the build. The client already has the Project start checklist (sent with the acceptance). One call, one recap, then we build.</p>"
         "<div class=cols><div><h3>Before the call</h3><ul class='rules chk'>" + ''.join(f"<li>{E(x)}</li>" for x in KICK_PREP) + "</ul></div><div><h3>After the call</h3><ul class='rules chk'>" + ''.join(f"<li>{E(x)}</li>" for x in KICK_AFTER) + "</ul></div></div>")
for k, t, rows in KICK_AGENDA:
    h.append(f"<div class=blk><h3>Agenda · {E(t)}</h3><table><tr><th style='width:9%'>Min</th><th style='width:20%'>Topic</th><th>What to cover</th></tr>" + ''.join(f"<tr><td>{E(a)}</td><td><b>{E(b)}</b></td><td>{E(c)}</td></tr>" for a, b, c in rows) + "</table></div>")
for m in KICK_MSG: h.append(f"<div class=blk><h3>{E(m['id'])} · {E(m['day'])} — {E(m['goal'])}</h3>" + pair('EN', m['en'], 'AR', m['ar']) + "</div>")
h.append("</div>")
h.append("<div class=sec><h2>1 · Business website <span class=a>موقع الشركة الإلكتروني</span></h2><p class=lead>Templates WEB-BUSINESS, WEB-ARABIC, WEB-REDESIGN, WEB-SHOP. For one-page websites use HANDOVER.md in the starter kit.</p>")
for m in WEB_MSG: h.append(f"<div class=blk><h3>{E(m['id'])} · {E(m['day'])} — {E(m['goal'])}</h3>" + pair('EN', m['en'], 'AR', m['ar']) + "</div>")
h.append("</div><div class=sec><h2>Website checklist <span class=a>قائمة التحقق للموقع</span></h2>" + checklist(WEB_CHECK) + "</div>")
h.append("<div class=sec><h2>2 · Systems — messages <span class=a>الأنظمة · الرسائل</span></h2><p class=lead>The same five messages for every system; {system} is filled per system:</p><table><tr><th>Product</th><th>{system} EN</th><th>{system} AR</th></tr>" +
         ''.join(f"<tr><td><b>{E(next(p['en'] for p in PRODUCTS if p['key'] == s['key']))}</b></td><td>{E(s['system_en'])}</td><td class=ar>{E(s['system_ar'])}</td></tr>" for s in SYS) + "</table>")
for m in SYS_MSG: h.append(f"<div class=blk><h3>{E(m['id'])} · {E(m['day'])} — {E(m['goal'])}</h3>" + pair('EN', m['en'], 'AR', m['ar']) + "</div>")
h.append("</div><div class=sec><h2>System checklist <span class=a>قائمة التحقق للأنظمة</span></h2><p class=lead>For every system; the extra checks per system follow on the next pages.</p>" + checklist(SYS_CHECK_COMMON) + "</div>")
h.append("<div class=sec><h2>3 · Per system <span class=a>حسب النظام</span></h2><p class=lead>Welcome text for the client's own staff or parents (the client's administrator sends it), training agenda, extra go-live checks.</p>")
for s in SYS:
    p = next(p for p in PRODUCTS if p['key'] == s['key'])
    h.append(f"<div class=seg><div class=hd><b>{E(p['en'])}</b><span>{E(p['ar'])}</span></div><div class=meta><b>Template:</b> {E(p['tpl'])} · <b>Welcome text for:</b> {E(s['users_en'])} · <span class=ar style='display:inline'>{E(s['users_ar'])}</span></div>"
             + pair('Welcome · EN', s['welcome_en'], 'Welcome · AR', s['welcome_ar'])
             + "<div class=train>" + ''.join(f"<div><b>Training · {E(t)}</b><ul class=rules style='margin:3px 0 0 14px'>" + ''.join(f"<li>{E(i)}</li>" for i in items) + "</ul></div>" for t, items in s['train']) + "</div>"
             + "<h3 style='margin-top:4px'>Extra go-live checks</h3><ul class='rules chk'>" + ''.join(f"<li>{E(x)}</li>" for x in s['check']) + "</ul></div>")
h.append("<div class=review><h3 style='margin-top:0'>For Abrar to check before use</h3><ul class=rules>" + ''.join(f"<li>{E(x)}</li>" for x in REVIEW) + "</ul></div></div></body></html>")
open(OUT + '/kit.html', 'w', encoding='utf-8').write(''.join(h))
subprocess.run(['node', D + '/render.js', OUT + '/kit.html', DIST + f'/Global-Link-Delivery-Handover-Kit-{V}.pdf', V], check=True)
print('rows', len(ROWS))
