#!/usr/bin/env python3
"""Build the Global Link sales follow-up kit into dist/:
  Global-Link-Sales-Follow-up-Kit-<V>.pdf  (A4 review / desk copy, EN + AR)
  sales-follow-up-kit.md                     (every message written out, paste-ready)
  Global-Link-Follow-up-Messages-<V>.xlsx   (message library + checklists, filterable)
  follow-up-messages.csv                     (one row per message)
Needs: pip install openpyxl; Node + Playwright (render.js). Fonts from ../website-demos/fonts (OFL)."""
import os, shutil, subprocess, csv, html
from content import *

# 20cw: Arabic voice guard — stop the build if a client message mixes plural and singular, or drops the plural (src/ar-voice/check_msgs.py)
import sys as _sys; _sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ar-voice')); from check_msgs import guard as _ar_guard; _ar_guard('sales-kit')
V = VERSION.split(' ')[0]  # e.g. v1.1

D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/out'; DIST = D + '/dist'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/fonts'); os.makedirs(DIST, exist_ok=True)
FONTS = ['manrope-latin-400-normal', 'manrope-latin-600-normal', 'manrope-latin-800-normal',
         'ibm-plex-sans-arabic-arabic-400-normal', 'ibm-plex-sans-arabic-arabic-600-normal', 'ibm-plex-sans-arabic-arabic-700-normal',
         'ibm-plex-sans-arabic-latin-400-normal', 'ibm-plex-sans-arabic-latin-600-normal']
for f in FONTS: shutil.copy(f'{D}/../website-demos/fonts/{f}.woff2', OUT + '/fonts/')
shutil.copy(D + '/../sales-flyers/img/logo.png', OUT + '/logo.png')

# ------------------------------------------------------------ expand every message
def segfill(t, s, lang):
    return t.replace('{topic}', s['topic_' + lang])

ROWS = []  # sequence, segment, day, channel, language, subject, text
for s in SEG:
    ROWS.append(('A', s['en'], 'Day 0', 'WhatsApp / email', 'EN+AR', '', f"First message: see {s['src']}/messages.md, section {s['en']}."))
    ROWS.append(('A', s['en'], 'Day 2', 'WhatsApp', 'EN', '', segfill(SEQ_A['d2_en'], s, 'en')))
    ROWS.append(('A', s['en'], 'Day 2', 'WhatsApp', 'AR', '', segfill(SEQ_A['d2_ar'], s, 'ar')))
    ROWS.append(('A', s['en'], 'Day 5', 'WhatsApp', 'EN', '', SEQ_A['d5_en_wrap'].replace('{d5}', s['d5_en'])))
    ROWS.append(('A', s['en'], 'Day 5', 'WhatsApp', 'AR', '', SEQ_A['d5_ar_wrap'].replace('{d5}', s['d5_ar'])))
    m = SEQ_A['d5_mail'].replace('{subj}', s['mail_subj']).replace('{d5}', s['d5_en'])
    ROWS.append(('A', s['en'], 'Day 5', 'Email', 'EN', m.split('\n')[0][9:], m.split('\n', 2)[2]))
    ROWS.append(('A', s['en'], 'Day 10', 'WhatsApp', 'EN', '', segfill(SEQ_A['d10_en'], s, 'en')))
    ROWS.append(('A', s['en'], 'Day 10', 'WhatsApp', 'AR', '', segfill(SEQ_A['d10_ar'], s, 'ar')))
    m = segfill(SEQ_A['d10_mail'], s, 'en')
    ROWS.append(('A', s['en'], 'Day 10', 'Email', 'EN', m.split('\n')[0][9:], m.split('\n', 2)[2]))
for b in SEQ_B:
    ROWS.append(('B', 'All (after demo)', b['day'], 'WhatsApp', 'EN', '', b['en']))
    ROWS.append(('B', 'All (after demo)', b['day'], 'WhatsApp', 'AR', '', b['ar']))
    if b['mail']:
        ROWS.append(('B', 'All (after demo)', b['day'], 'Email', 'EN', b['mail'].split('\n')[0][9:], b['mail'].split('\n', 2)[2]))
for c in SEQ_C:
    ROWS.append(('C', 'Website enquiries (inbound)', c['day'], 'WhatsApp', 'EN', '', c['en']))
    ROWS.append(('C', 'Website enquiries (inbound)', c['day'], 'WhatsApp', 'AR', '', c['ar']))

# guard: no prices except the one-page line
import re
for r in ROWS:
    for mt in re.finditer(r'AED\s?[\d,]+|[\d,]+ درهم', r[6]):
        assert '2,500' in mt.group(0), (r[:3], mt.group(0))
    assert 'Falaj' not in r[6] and 'فلج' not in r[6]

# ------------------------------------------------------------ markdown
md = [f"# Global Link · sales follow-up kit ({VERSION})", "",
      "Drafts only. **Nothing has been sent.** Abrar sends every message himself. Sources: GitHub `src/sales-kit/` (content.py).", "",
      "Placeholders: `{company}` `{name}` `{service}` `{date}` `{valid_until}` `{goal}` `{what}` `{concern}` `{answer}` `{links}` `{point1-3}`.", "",
      "## Ground rules", ""] + [f"- {x}" for x in RULES] + ["", "## Status flow (target-list xlsx drop-down)", "", "| Status | Meaning |", "|---|---|"] + \
     [f"| {a} | {b} |" for a, b in STATUS_FLOW] + ["", "---", "", "## " + SEQ_A['title_en'], "", SEQ_A['when'], "", SEQ_A['d0_en'], ""]
for s in SEG:
    md += [f"### A · {s['en']} · {s['ar']}", "", f"*What to show in the demo:* {s['demo']}  ", f"*Proposal template:* {s['tpl']}", ""]
    for r in [r for r in ROWS if r[0] == 'A' and r[1] == s['en'] and r[2] != 'Day 0']:
        md += [f"**{r[2]} · {r[3]} · {r[4]}**" + (f" — Subject: {r[5]}" if r[5] else ""), "", "```", r[6].strip(), "```", ""]
md += ["---", "", "## Sequence B · after the demo / proposal (all segments)", ""]
for b in SEQ_B:
    md += [f"### B · {b['day']}", "", f"*Goal:* {b['goal']}", "", "**WhatsApp EN**", "", "```", b['en'].strip(), "```", "", "**WhatsApp AR**", "", "```", b['ar'].strip(), "```", ""]
    if b['mail']: md += ["**Email EN**", "", "```", b['mail'].strip(), "```", ""]
md += ["---", "", "## Sequence C · inbound website enquiries (forms, ads, WhatsApp)", ""]
for c in SEQ_C:
    md += [f"### C · {c['day']}", "", f"*Goal:* {c['goal']}", "", "```", c['en'].strip(), "```", "", "```", c['ar'].strip(), "```", ""]
md += ["Links for `{links}`: the website demo set (item 8/14) once it is online; until then send 2–3 screenshots from the demo gallery for their industry.", "", "---", "", "## Objection answers", ""]
for o in OBJ:
    md += [f"### {o['q_en']} · {o['q_ar']}", "", o['a_en'], "", o['a_ar'], "", f"→ {o['next_en']}", ""]
md += ["---", "", "## Discovery questions", ""]
for g, qs in DISC:
    md += [f"### {g}", ""] + [f"- {e}  \n  {a}" for e, a in qs] + [""]
md += ["---", "", "## Demo-call script (20 minutes)", "", "Before the call:", ""] + [f"- {x}" for x in SCRIPT_PREP] + ["", "| Time | Step | What to do |", "|---|---|---|"]
md += [f"| {t} | {st} | {w}" + (f"<br>AR: {a}" if a else "") + " |" for t, st, w, a in SCRIPT]
md += ["", "### What to show, per segment", "", "| Segment | Demo path | Proposal template | Attach (day 5 / recap) |", "|---|---|---|---|"] + [f"| {s['en']} | {s['demo']} | {s['tpl']} | {'; '.join(s['attach']) or 'service flyer (item 12)'} |" for s in SEG]
md += ["", "---", "", "## Quote-to-close checklist", ""]
for g, items in CLOSE:
    md += [f"### {g}", ""] + [f"- [ ] {x}" for x in items] + [""]
md += ["---", "", "## For Abrar to check before use", ""] + [f"- {x}" for x in REVIEW] + [""]
open(DIST + '/sales-follow-up-kit.md', 'w', encoding='utf-8').write('\n'.join(md))

# ------------------------------------------------------------ csv
with open(DIST + '/follow-up-messages.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f); w.writerow(['sequence', 'segment', 'day', 'channel', 'language', 'email_subject', 'text'])
    for r in ROWS: w.writerow([x.strip() if isinstance(x, str) else x for x in r])

# ------------------------------------------------------------ xlsx
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
wb = Workbook(); ws = wb.active; ws.title = 'About'
NAVY = '0B1330'; HF = Font(bold=True, color='FFFFFF'); HFILL = PatternFill('solid', fgColor=NAVY); WR = Alignment(wrap_text=True, vertical='top')
about = [("Global Link · sales follow-up kit", VERSION), ("", ""), ("Drafts only", "Nothing has been sent. Abrar sends every message himself from his own WhatsApp / email."),
         ("Sheets", "Messages (every follow-up message, filter by sequence / segment / day / language) · Objections · Discovery · Demo script · Close checklist · Check before use"),
         ("Sequence A", SEQ_A['when']), ("Sequence B", "After the demo: day 0 recap + proposal, day 2 walk-through offer, day 5 concern + proof, day 10 decision."),
         ("Sequence C", "Inbound website enquiries: reply within 1 working hour, then day 2 / 5 / 10."), ("", "")] + [("Rule", r) for r in RULES] + [("", "")] + [("Status: " + a, b) for a, b in STATUS_FLOW]
for r in about: ws.append(r)
ws['A1'].font = Font(bold=True, size=14, color=NAVY); ws.column_dimensions['A'].width = 24; ws.column_dimensions['B'].width = 110
for row in ws.iter_rows(min_row=3):
    for c in row: c.alignment = WR
    row[0].font = Font(bold=True)

def sheet(name, head, rows, widths, rtl_cols=()):
    s = wb.create_sheet(name); s.append(head)
    for c in s[1]: c.font = HF; c.fill = HFILL; c.alignment = WR
    for r in rows: s.append(list(r))
    for i, wd in enumerate(widths): s.column_dimensions[chr(65 + i)].width = wd
    for row in s.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical='top', horizontal='right' if (c.column - 1) in rtl_cols else None,
                                    readingOrder=2 if (c.column - 1) in rtl_cols else 0)
    s.freeze_panes = 'A2'; s.auto_filter.ref = s.dimensions
    return s
ms = sheet('Messages', ['Sequence', 'Segment', 'Day', 'Channel', 'Language', 'Email subject', 'Text'], [[x.strip() for x in r] for r in ROWS], [10, 26, 16, 14, 10, 36, 90])
for row in ms.iter_rows(min_row=2):
    if row[4].value == 'AR': row[6].alignment = Alignment(wrap_text=True, vertical='top', horizontal='right', readingOrder=2)
sheet('Objections', ['Objection (EN)', 'Objection (AR)', 'Answer (EN)', 'Answer (AR)', 'Next move'], [(o['q_en'], o['q_ar'], o['a_en'], o['a_ar'], o['next_en']) for o in OBJ], [26, 24, 60, 60, 34], rtl_cols=(1, 3))
sheet('Discovery', ['Group', 'Question (EN)', 'Question (AR)'], [(g, e, a) for g, qs in DISC for e, a in qs], [20, 60, 60], rtl_cols=(2,))
sheet('Demo script', ['Time', 'Step', 'What to do', 'Arabic line'], [('Before', 'Prepare', '\n'.join('• ' + x for x in SCRIPT_PREP), '')] + list(SCRIPT) +
      [('', 'Show: ' + s['en'], s['demo'] + '\nTemplate: ' + s['tpl'], '') for s in SEG], [12, 30, 80, 50], rtl_cols=(3,))
sheet('Attachments', ['Segment', 'Attach on day 5 and with the recap', 'Portal flyer file (../portal-flyers/dist)', 'Website flyer file (../website-flyers/dist)'], [(s['en'], '\n'.join(s['attach']) or 'service flyer (item 12)', s.get('flyer', 'overview: ' + PORTAL_OVERVIEW_EN + ' / ' + PORTAL_OVERVIEW_AR), s.get('web_flyer', 'overview: ' + WEBSITE_OVERVIEW_EN + ' / ' + WEBSITE_OVERVIEW_AR)) for s in SEG], [30, 70, 50, 50])
sheet('Close checklist', ['Stage', 'Check', 'Done'], [(g, x, '') for g, items in CLOSE for x in items], [22, 90, 8])
sheet('Check before use', ['For Abrar to check'], [(x,) for x in REVIEW], [120])
wb.save(DIST + f'/Global-Link-Follow-up-Messages-{V}.xlsx')

# ------------------------------------------------------------ PDF html
E = lambda t: html.escape(t).replace('\n', '<br>')
def ff(fam, f, w, rng=''):
    return f"@font-face{{font-family:'{fam}';src:url(fonts/{f}.woff2) format('woff2');font-weight:{w};{rng}}}"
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
h2{font-size:17px;font-weight:800;color:#0B1330;margin:0 0 8px;padding-top:2px;display:flex;align-items:center;gap:8px}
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
.seg .hd{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px}.seg .hd b{font-size:12.4px;color:#0B1330}.seg .hd span{font-family:'Plex';font-weight:700;color:#5B6478}
.meta{font-size:9.3px;color:#5B6478;margin-top:4px}.meta b{color:#1B2333}
.obj{border-left:4px solid #F5B82E;padding:6px 10px;margin-bottom:9px;break-inside:avoid;background:#FFFBF0;border-radius:0 9px 9px 0}
.obj .q{display:flex;justify-content:space-between;font-weight:800;color:#0B1330;font-size:11px;margin-bottom:4px}.obj .q span{font-family:'Plex';font-weight:700}
.obj .nx{font-size:9.3px;color:#5B2EE0;font-weight:600;margin-top:4px}
.chk li{list-style:none;padding-left:18px;position:relative;margin-bottom:3px}.chk li:before{content:"";position:absolute;left:0;top:3px;width:10px;height:10px;border:1.5px solid #5B2EE0;border-radius:3px}
.cols{columns:2;column-gap:12px}.cols>div{break-inside:avoid;margin-bottom:8px}
.review{break-inside:avoid;background:#FFF7D6;border:1px solid #F5D56E;border-radius:10px;padding:9px 12px}
"""
h = [f"<!doctype html><html lang=en><head><meta charset=utf-8><title>Global Link sales follow-up kit</title><style>{CSS}</style></head><body>"]
h.append(f"""<div class=cover><div><div class=b><img src=logo.png>Global Link</div></div>
<div><div style="font-size:11px;letter-spacing:1px;text-transform:uppercase;color:#F5B82E;font-weight:800">Internal · sales team</div>
<h1>Sales follow-up kit<br><em>from first message to signed project</em></h1><div class=arh>دليل المتابعة البيعية · من الرسالة الأولى إلى توقيع المشروع</div>
<ul><li><b>Sequence A</b>No reply to the first message · day 2 / 5 / 10 · {len(SEG)} segments</li><li><b>Sequence B</b>After the demo and proposal · day 0 / 2 / 5 / 10</li>
<li><b>Sequence C</b>Inbound website enquiries · reply within 1 hour</li><li><b>Objections</b>10 answers in English and Arabic</li>
<li><b>Demo call</b>20-minute script + what to show per segment</li><li><b>Discovery &amp; close</b>12 questions + quote-to-close checklist</li></ul></div>
<div class=note>{VERSION} · Drafts only — nothing in this kit has been sent to anyone. Every message is written out in full in sales-follow-up-kit.md and the xlsx message library.<br>Global Link team · +971 50 524 2292 · info@global-link.ae · global-link.ae</div></div>""")
# rules + status
h.append("<h2>Ground rules <span class=a>قواعد أساسية</span></h2><ul class=rules>" + ''.join(f"<li>{E(r)}</li>" for r in RULES) + "</ul>")
h.append("<h3>Status flow (the drop-down in the target-list xlsx)</h3><table><tr><th style='width:22%'>Status</th><th>Meaning</th></tr>" + ''.join(f"<tr><td><b>{E(a)}</b></td><td>{E(b)}</td></tr>" for a, b in STATUS_FLOW) + "</table>")
h.append("<h3>The three sequences at a glance</h3><table><tr><th>Sequence</th><th>Starts when</th><th>Day 0</th><th>Day 2</th><th>Day 5</th><th>Day 10</th></tr>"
         "<tr><td><b>A</b> no reply</td><td>first message sent</td><td>first message</td><td>short nudge + demo</td><td>something useful (segment offer)</td><td>close the loop</td></tr>"
         "<tr><td><b>B</b> after demo</td><td>demo held</td><td>recap + proposal</td><td>15-min walk-through</td><td>main concern + proof</td><td>decision + start slot</td></tr>"
         "<tr><td><b>C</b> website enquiry</td><td>form / ad / WhatsApp</td><td>reply within 1 hour</td><td>examples</td><td>what we need</td><td>close the loop</td></tr></table>")
# sequence A
def pair(k1, t1, k2, t2):
    return f"<div class=pair><div class=msg><div class=k>{k1}</div>{E(t1.strip())}</div><div class='msg ar'><div class=k>{k2}</div><div class=ar>{E(t2.strip())}</div></div></div>"
h.append(f"<div class=sec><h2>{E(SEQ_A['title_en'])} <span class=a>{E(SEQ_A['title_ar'])}</span></h2><p class=lead>{E(SEQ_A['when'])} {E(SEQ_A['d0_en'])} {{topic}} is filled per segment (next pages).</p>")
h.append("<h3>Day 2 · WhatsApp — short nudge</h3>" + pair('EN', SEQ_A['d2_en'], 'AR', SEQ_A['d2_ar']))
h.append("<h3>Day 10 · WhatsApp — close the loop</h3>" + pair('EN', SEQ_A['d10_en'], 'AR', SEQ_A['d10_ar']))
h.append("<h3>Day 10 · Email</h3><div class=msg>" + E(SEQ_A['d10_mail']) + "</div>")
h.append("<h3>Day 5 · Email wrapper</h3><div class=msg>" + E(SEQ_A['d5_mail']) + "</div></div>")
h.append("<div class=sec><h2>Sequence A · per segment <span class=a>حسب القطاع</span></h2><p class=lead>Day-5 message (gives something useful and asks one easy question), the {topic} used on days 2 and 10, what to show in the demo, and the proposal template.</p>")
for s in SEG:
    h.append(f"<div class=seg><div class=hd><b>{E(s['en'])}</b><span>{E(s['ar'])}</span></div>" + pair('Day 5 · EN', s['d5_en'], 'Day 5 · AR', s['d5_ar']) +
             f"<div class=meta><b>{{topic}}:</b> {E(s['topic_en'])} · <span class=ar style='display:inline'>{E(s['topic_ar'])}</span></div>"
             f"<div class=meta><b>Email subject:</b> {E(s['mail_subj'])} · <b>Show:</b> {E(s['demo'])} · <b>Template:</b> {E(s['tpl'])}</div></div>")
h.append("</div>")
# sequence B
h.append("<div class=sec><h2>Sequence B · after the demo <span class=a>المتابعة (ب) · بعد العرض</span></h2><p class=lead>Use for every segment once the demo is held. Status → Proposal.</p>")
for b in SEQ_B:
    h.append(f"<h3>{E(b['day'])} — {E(b['goal'])}</h3>" + pair('WhatsApp EN', b['en'], 'WhatsApp AR', b['ar']) + (f"<div class=msg style='margin-bottom:8px'><div class=k>Email EN</div>{E(b['mail'])}</div>" if b['mail'] else ''))
h.append("</div><div class=sec><h2>Sequence C · website enquiries <span class=a>المتابعة (ج) · استفسارات المواقع</span></h2><p class=lead>For enquiries from the website form, the landing pages and ads, and WhatsApp. The only price we quote in writing: one-page website from AED 2,500.</p>")
for c in SEQ_C:
    h.append(f"<h3>{E(c['day'])} — {E(c['goal'])}</h3>" + pair('EN', c['en'], 'AR', c['ar']))
h.append("<p class=lead>{links}: the website demo set (items 8 and 14) once it is online; until then send 2–3 screenshots from the demo gallery for their industry.</p></div>")
# objections
h.append("<div class=sec><h2>Objection answers <span class=a>الرد على الاعتراضات</span></h2><p class=lead>Agree first, answer short, then ask a question back. Never argue.</p>")
for o in OBJ:
    h.append(f"<div class=obj><div class=q>{E(o['q_en'])}<span>{E(o['q_ar'])}</span></div><div class=pair style='margin-bottom:0'><div>{E(o['a_en'])}</div><div class=ar>{E(o['a_ar'])}</div></div><div class=nx>→ {E(o['next_en'])}</div></div>")
h.append("</div>")
# discovery + script
h.append("<div class=sec><h2>Demo-call script · 20 minutes <span class=a>نص مكالمة العرض</span></h2><h3>Before the call</h3><ul class='rules chk'>" + ''.join(f"<li>{E(x)}</li>" for x in SCRIPT_PREP) + "</ul>")
h.append("<table><tr><th style='width:11%'>Time</th><th style='width:13%'>Step</th><th>What to do</th></tr>" + ''.join(
    f"<tr><td><b>{E(t)}</b></td><td>{E(st)}</td><td>{E(w)}" + (f"<div class=ar style='margin-top:3px;color:#5B6478'>{E(a)}</div>" if a else '') + "</td></tr>" for t, st, w, a in SCRIPT) + "</table>")
h.append("<h3>Discovery questions <span style='font-family:Plex;color:#5B6478'>· أسئلة الاستكشاف</span></h3>")
for g, qs in DISC:
    h.append(f"<table><tr><th colspan=2>{E(g)}</th></tr>" + ''.join(f"<tr><td style='width:50%'>{E(e)}</td><td class=ar>{E(a)}</td></tr>" for e, a in qs) + "</table>")
h.append("</div>")
h.append("<div class=sec><h2>What to show, per segment <span class=a>ما نعرضه لكل قطاع</span></h2><table><tr><th style='width:20%'>Segment</th><th>Demo path (3 screens, result first)</th><th style='width:16%'>Proposal template</th><th style='width:22%'>Attach (day 5 / recap)</th></tr>" +
         ''.join(f"<tr><td><b>{E(s['en'])}</b></td><td>{E(s['demo'])}</td><td>{E(s['tpl'])}</td><td>{'<br>'.join(E(a) for a in s['attach']) or 'service flyer (item 12)'}</td></tr>" for s in SEG) + "</table>")
h.append("<h2 style='margin-top:14px'>Quote-to-close checklist <span class=a>من العرض إلى التوقيع</span></h2><div class=cols>")
for g, items in CLOSE:
    h.append(f"<div><h3>{E(g)}</h3><ul class='rules chk'>" + ''.join(f"<li>{E(x)}</li>" for x in items) + "</ul></div>")
h.append("</div><div class=review><h3 style='margin-top:0'>For Abrar to check before use</h3><ul class=rules>" + ''.join(f"<li>{E(x)}</li>" for x in REVIEW) + "</ul></div></div>")
h.append("</body></html>")
open(OUT + '/kit.html', 'w', encoding='utf-8').write(''.join(h))
subprocess.run(['node', D + '/render.js', OUT + '/kit.html', DIST + f'/Global-Link-Sales-Follow-up-Kit-{V}.pdf', V], check=True)
print('rows', len(ROWS))
