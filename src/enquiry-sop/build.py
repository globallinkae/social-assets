"""P8 Enquiry-to-meeting SOP builder.
python3 build.py → dist/enquiry-to-meeting-sop.md, dist/sop-messages.csv, dist/Global-Link-Enquiry-Log-v1.1.xlsx, out/sop.html
then node render.js → dist/Global-Link-Enquiry-to-Meeting-SOP-<V>.pdf (V from content.py, passed in out/version.txt)"""
import os, shutil, html, csv
from content import *

# 20cw: Arabic voice guard — stop the build if a client message mixes plural and singular, or drops the plural (src/ar-voice/check_msgs.py)
import sys as _sys; _sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ar-voice')); from check_msgs import guard as _ar_guard; _ar_guard('enquiry-sop')

D = os.path.dirname(os.path.abspath(__file__))
OUT, DIST = D + '/out', D + '/dist'
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT + '/fonts'); os.makedirs(OUT + '/img'); os.makedirs(DIST, exist_ok=True)
FONTS = ['manrope-latin-400-normal', 'manrope-latin-600-normal', 'manrope-latin-800-normal',
         'ibm-plex-sans-arabic-arabic-400-normal', 'ibm-plex-sans-arabic-arabic-600-normal', 'ibm-plex-sans-arabic-arabic-700-normal']
for f in FONTS: shutil.copy(f'{D}/../website-demos/fonts/{f}.woff2', OUT + '/fonts/')
shutil.copy(f'{D}/../industry-lp/img/logo.png', OUT + '/img/logo.png')

E = lambda t: html.escape(t).replace('\n', '<br>')
B = lambda t: t.replace('{', '<code>{').replace('}', '}</code>')  # highlight placeholders (after escaping)
import re
EB = lambda t: re.sub(r'([A-Za-z0-9@.\-]+\.ae)', r'<span dir=ltr style="white-space:nowrap;unicode-bidi:isolate">\1</span>', B(E(t)))

# ================================================================ markdown
md = [f'# Global Link · Enquiry-to-meeting procedure (SOP) · {V} · {DATE}', '',
      '**For the Global Link support team member** (info@global-link.ae, Abrar\'s meetings). Procedure in English; client messages in English and Arabic.', '',
      'Sources: GitHub `src/enquiry-sop/` (content.py, build.py). PDF + enquiry log: OneDrive "Global Link/Work 2026-12 phase 2/P8 Enquiry SOP/". Internal draft — check the list at the end before use.', '',
      '## Purpose', '', PURPOSE, '', '## Where enquiries arrive', '', '| Channel | Where | Note |', '|---|---|---|']
md += [f'| {a} | {b} | {c} |' for a, b, c in SOURCES]
md += ['', '## Targets', ''] + [f'- **{a}:** {b}' for a, b in TARGETS]
md += ['', '## Step by step', '', '| # | Step | What to do |', '|---|---|---|'] + [f'| {n} | {s} | {w} |' for n, s, w in STEPS]
md += ['', '## Calendar rules', ''] + [f'- {r}' for r in CAL_RULES]
md += ['', '**Slot grid (Mon–Thu, UAE time):** ' + ' · '.join(SLOT_GRID), '', '## Sending the Teams invitation from Abrar\'s calendar (Outlook)', '']
md += [f'{i}. {s}' for i, s in enumerate(OUTLOOK_STEPS, 1)]
md += ['', '## Office visits', ''] + [f'- {r}' for r in VISIT_RULES]
md += ['', '## When to pass it to Abrar', '', '| Situation | What to do |', '|---|---|'] + [f'| {a} | {b} |' for a, b in ESCALATE]
md += ['', '## Daily routine', ''] + [f'- **{a}:** {b}' for a, b in DAILY]
md += ['', '## Privacy', ''] + [f'- {r}' for r in PRIVACY]
md += ['', '## Enquiry log', '', 'File: `Global-Link-Enquiry-Log-v1.1.xlsx` (OneDrive, shared only with Abrar; move to Sheets later). Columns: Ref, Date, Time, Source, Name, Company, Industry, Emirate, Language, Need, Size, Meeting type, Status, First reply, Call date, Call time, Next step, Next step date, Notes.', '',
       '| Status | Meaning |', '|---|---|'] + [f'| {a} | {b} |' for a, b in STATUSES]
md += ['', '## Client messages (WhatsApp + email, EN + AR)', '',
       'Same text for WhatsApp and email. For email, start with "Dear {name}," and end with the email signature. Reply in the language the client wrote in.', '',
       'Placeholders: `{name}` `{need}` `{PRIVATE_BOOKING_LINK}` `{size_question}` `{slot_1}` `{slot_2}` `{day}` `{date}` `{time}` `{teams_link}` `{qa_topic}`. Write slots like "Tuesday 23 December, 11:30".', '',
       '**`{size_question}` by need**', '', '| Need | EN | AR |', '|---|---|---|'] + [f'| {a} | {b} | {c} |' for a, b, c in SIZE_Q] + ['']
md += ['**Buyer Q&A sheets (v1.2; websites & portals v1.3; schools & training centres v1.6)** — two-page sheets, EN + AR, no prices', '', '| Need | Also for | File EN | File AR | `{qa_topic}` EN | `{qa_topic}` AR |', '|---|---|---|---|---|---|']
md += [f"| {q['need']} | {q['also']} | {q['file_en']} | {q['file_ar']} | {q['topic_en']} | {q['topic_ar']} |" for q in QA_SHEETS]
md += [''] + [f'- {r}' for r in QA_RULES] + ['']
md += [f'### {QA_ADD["code"]} · {QA_ADD["en"]} · {QA_ADD["ar"]}', '', f'*When:* {QA_ADD["when"]}', '', '**EN**', '', '```', QA_ADD['en_text'], '```', '', '**AR**', '', '```', QA_ADD['ar_text'], '```', '']
md += ['**Business-portal flyers by industry (v1.4; P14 v1.7; P15 v1.13; P16 v1.14; P17 v1.15)** — one A4 page each, English front + Arabic back; other industries: the overview sheet (`' + PORTAL_OVERVIEW_EN + '` / `' + PORTAL_OVERVIEW_AR + '`)', '', '| No. | Industry | القطاع | File |', '|---|---|---|---|']
md += [f'| {n} | {e} | {a} | {f} |' for n, e, a, f in PORTAL_FLYERS] + [''] + [f'- {r}' for r in FLYER_RULES] + ['']
for X in (FLYER_ADD, FLYER_ADD_O, WEB_FLYER_ADD, WEB_FLYER_ADD_O, HOW_ADD, START_ADD):
    if X is WEB_FLYER_ADD:
        md += ['**Company-website flyers by industry (v1.5)** — one A4 page each, English front + Arabic back, sample sites of fictional companies; other industries: the overview sheet (`' + WEBSITE_OVERVIEW_EN + '` / `' + WEBSITE_OVERVIEW_AR + '`)', '', '| No. | Industry | القطاع | File |', '|---|---|---|---|']
        md += [f'| {n} | {e} | {a} | {f} |' for n, e, a, f in WEBSITE_FLYERS] + [''] + [f'- {r}' for r in WEB_FLYER_RULES] + ['']
    if X is START_ADD:
        md += ['**Project start checklist (v1.9)** — two A4 pages, tick boxes, for website / portal clients who accepted the quote; no prices, no passwords: `' + START_SHEET['file_en'] + '` / `' + START_SHEET['file_ar'] + '`', ''] + [f'- {r}' for r in START_RULES] + ['']
    if X is HOW_ADD:
        md += ['**How a project works sheet (v1.8)** — two A4 pages, company websites & business portals, no prices: `' + HOW_SHEET['file_en'] + '` / `' + HOW_SHEET['file_ar'] + '`', ''] + [f'- {r}' for r in HOW_RULES] + ['']
    md += [f'### {X["code"]} · {X["en"]} · {X["ar"]}', '', f'*When:* {X["when"]}', '', '**EN**', '', '```', X['en_text'], '```', '', '**AR**', '', '```', X['ar_text'], '```', '']
K = KICK_INVITE
md += ['**Kick-off call (v1.10)** — after the first payment, company websites & business portals; agenda in the delivery & hand-over kit v1.2 (OneDrive `' + KICK_FILE + '`)', ''] + [f'- {r}' for r in KICK_RULES] + ['']
md += [f'### {K["code"]} · {K["en"]} · {K["ar"]}', '', f'*When:* {K["when"]}', '', f'**EN** · Subject: {K["subj_en"]}', '', '```', K['en_text'], '```', '',
       f'**AR** · الموضوع: {K["subj_ar"]}', '', '```', K['ar_text'], '```', '']
for m in MESSAGES:
    md += [f'### {m["code"]} · {m["en"]} · {m["ar"]}', '', f'*When:* {m["when"]}', '', f'**EN** · Subject: {m["subj_en"]}', '', '```', m['en_text'], '```', '',
           f'**AR** · الموضوع: {m["subj_ar"]}', '', '```', m['ar_text'], '```', '']
md += ['## Messages to Abrar (direct WhatsApp chat only, EN)', '', 'Booked demos need no message: the meeting appears in Abrar\'s Outlook calendar and his phone notifies him. Message him only for these:', '']
for c, n, t in ABRAR_MSGS:
    md += [f'### {c} · {n}', '', '```', t, '```', '']
md += ['## Appendix A · Calendar and Teams setup checklist (for Abrar)', '', f'**{SETUP_NOTE}**', '',
       'Account settings — done by Abrar, or by Claude in his browser only with his OK.', '']
for g, items in SETUP:
    md += [f'**{g}**', ''] + [f'- [ ] {x}' for x in items] + ['']
md += ['## For Abrar to check before use', ''] + [f'- {r}' for r in REVIEW] + ['']
open(DIST + '/enquiry-to-meeting-sop.md', 'w').write('\n'.join(md))

with open(DIST + '/sop-messages.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f); w.writerow(['Code', 'Message', 'When', 'Language', 'Subject', 'Text'])
    for m in MESSAGES:
        w.writerow([m['code'], m['en'], m['when'], 'EN', m['subj_en'], m['en_text']]); w.writerow([m['code'], m['en'], m['when'], 'AR', m['subj_ar'], m['ar_text']])
    w.writerow([QA_ADD['code'], QA_ADD['en'], QA_ADD['when'], 'EN', '', QA_ADD['en_text']]); w.writerow([QA_ADD['code'], QA_ADD['en'], QA_ADD['when'], 'AR', '', QA_ADD['ar_text']])
    for X in (FLYER_ADD, FLYER_ADD_O, WEB_FLYER_ADD, WEB_FLYER_ADD_O, HOW_ADD, START_ADD):
        w.writerow([X['code'], X['en'], X['when'], 'EN', '', X['en_text']]); w.writerow([X['code'], X['en'], X['when'], 'AR', '', X['ar_text']])
    K = KICK_INVITE
    w.writerow([K['code'], K['en'], K['when'], 'EN', K['subj_en'], K['en_text']]); w.writerow([K['code'], K['en'], K['when'], 'AR', K['subj_ar'], K['ar_text']])
    for c, n, t in ABRAR_MSGS: w.writerow([c, n, 'To Abrar, direct chat only', 'EN', '', t])

# ================================================================ xlsx log
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
NAVY, PURP = '0B1330', '5B2EE0'
wb = Workbook(); ws = wb.active; ws.title = 'Enquiry log'
cols = [('Ref', 15), ('Date', 12), ('Time', 8), ('Source', 17), ('Name', 20), ('Company', 24), ('Industry', 16), ('Emirate', 13), ('Language', 10),
        ('Need', 26), ('Size (children / staff)', 14), ('Meeting type', 21), ('Status', 13), ('First reply (date time)', 16), ('Call date', 12), ('Call time', 9),
        ('Next step', 30), ('Next step date', 13), ('Notes', 40)]
thin = Side(style='thin', color='D9DEE8')
for i, (c, wdt) in enumerate(cols, 1):
    cell = ws.cell(1, i, c); cell.font = Font(bold=True, color='FFFFFF'); cell.fill = PatternFill('solid', fgColor=NAVY)
    cell.alignment = Alignment(wrap_text=True, vertical='center'); ws.column_dimensions[cell.column_letter].width = wdt
ws.row_dimensions[1].height = 32; ws.freeze_panes = 'C2'
N = 500
ex = ['ENQ-261221-01', '21/12/2026', '10:15', 'Landing page form', 'Sample: Sara Example', 'Sample Nursery LLC', 'Nursery', 'Abu Dhabi', 'EN',
      'Nursery platform', '60 children, 1 branch', 'Online demo (Teams)', 'Call booked', '21/12/2026 11:02', '23/12/2026', '11:30', 'Demo on Teams', '23/12/2026', 'EXAMPLE ROW — delete before use']
for i, v in enumerate(ex, 1): ws.cell(2, i, v).font = Font(italic=True, color='8A93AB')
for r in range(2, N + 2):
    for i in range(1, len(cols) + 1):
        c = ws.cell(r, i); c.border = Border(bottom=thin); c.alignment = Alignment(vertical='top', wrap_text=i in (17, 19))
for k in (2, 15, 18):
    for r in range(2, N + 2): ws.cell(r, k).number_format = 'DD/MM/YYYY'
L = wb.create_sheet('Lists')
lists = {'A': ('Source', SOURCE_LIST), 'B': ('Need', NEED_LIST), 'C': ('Status', [s for s, _ in STATUSES]), 'D': ('Meeting type', MEETING_LIST),
         'E': ('Emirate', EMIRATES), 'F': ('Language', ['EN', 'AR'])}
for col, (h, vals) in lists.items():
    L[f'{col}1'] = h; L[f'{col}1'].font = Font(bold=True)
    for j, v in enumerate(vals, 2): L[f'{col}{j}'] = v
    L.column_dimensions[col].width = 26
for col_letter, lcol, n in [('D', 'A', len(SOURCE_LIST)), ('J', 'B', len(NEED_LIST)), ('M', 'C', len(STATUSES)), ('L', 'D', len(MEETING_LIST)), ('H', 'E', len(EMIRATES)), ('I', 'F', 2)]:
    dv = DataValidation(type='list', formula1=f'=Lists!${lcol}$2:${lcol}${n + 1}', allow_blank=True); ws.add_data_validation(dv); dv.add(f'{col_letter}2:{col_letter}{N + 1}')
colors = {'New': 'FFF4CC', 'Replied': 'E6EEFF', 'Call booked': 'E9E2FF', 'Demo done': 'D9F5EE', 'Proposal': 'D6F0FA', 'Won': 'C8F0C8', 'Lost': 'EEEEEE'}
for s, colr in colors.items():
    ws.conditional_formatting.add(f'A2:S{N + 1}', FormulaRule(formula=[f'$M2="{s}"'], fill=PatternFill('solid', fgColor=colr)))
ws.conditional_formatting.add(f'R2:R{N + 1}', FormulaRule(formula=[f'AND($R2<>"",$R2<TODAY(),$M2<>"Won",$M2<>"Lost")'], font=Font(bold=True, color='C0262D')))
ws.auto_filter.ref = f'A1:S{N + 1}'
S = wb.create_sheet('Summary', 0)
S['A1'] = 'Global Link · enquiry log summary'; S['A1'].font = Font(bold=True, size=14, color=NAVY)
S['A2'] = 'Counts update automatically from the "Enquiry log" sheet (the grey example row is counted until you delete it).'; S['A2'].font = Font(italic=True, color='5B6478')
S['A4'] = 'Status'; S['B4'] = 'Enquiries'; S['D4'] = 'Source'; S['E4'] = 'Enquiries'; S['G4'] = 'Need'; S['H4'] = 'Enquiries'
for c in ('A4', 'B4', 'D4', 'E4', 'G4', 'H4'): S[c].font = Font(bold=True, color='FFFFFF'); S[c].fill = PatternFill('solid', fgColor=PURP)
for j, (s, _) in enumerate(STATUSES, 5): S[f'A{j}'] = s; S[f'B{j}'] = f"=COUNTIF('Enquiry log'!$M:$M,A{j})"
for j, s in enumerate(SOURCE_LIST, 5): S[f'D{j}'] = s; S[f'E{j}'] = f"=COUNTIF('Enquiry log'!$D:$D,D{j})"
for j, s in enumerate(NEED_LIST, 5): S[f'G{j}'] = s; S[f'H{j}'] = f"=COUNTIF('Enquiry log'!$J:$J,G{j})"
S['A14'] = 'Total'; S['A14'].font = Font(bold=True); S['B14'] = "=COUNTA('Enquiry log'!$A$2:$A$501)"
S['A15'] = 'Calls booked or later'; S['B15'] = '=B7+B8+B9+B10'
S['A16'] = 'Next steps overdue'; S['B16'] = f"=SUMPRODUCT(('Enquiry log'!$R$2:$R$501<>\"\")*('Enquiry log'!$R$2:$R$501<TODAY())*('Enquiry log'!$M$2:$M$501<>\"Won\")*('Enquiry log'!$M$2:$M$501<>\"Lost\"))"
for c, wdt in zip('ABCDEFGH', (24, 11, 3, 20, 11, 3, 30, 11)): S.column_dimensions[c].width = wdt
H = wb.create_sheet('How to use', 1)
rows = [('Global Link · enquiry log · how to use', True), ('', False),
        ('One row per real enquiry (not spam, suppliers or job seekers). Add it the same day it arrives.', False),
        ('Ref: ENQ-YYMMDD-NN, e.g. ENQ-261221-01 = first enquiry on 21 Dec 2026.', False),
        ('Source, Emirate, Language, Need, Meeting type and Status are drop-downs.', False),
        ('Rows change colour with the status. A next-step date in the past turns red until the row is Won or Lost.', False),
        ('Delete the grey example row before the first real entry.', False), ('', False), ('Status meanings', True)] + \
       [(f'{s}: {m}', False) for s, m in STATUSES] + [('', False), ('Privacy', True)] + [(p, False) for p in PRIVACY]
for i, (t, b) in enumerate(rows, 1):
    H.cell(i, 1, t).font = Font(bold=b, size=13 if i == 1 else 11, color=NAVY if b else '1B2333'); H.cell(i, 1).alignment = Alignment(wrap_text=True)
H.column_dimensions['A'].width = 110
wb.save(DIST + '/Global-Link-Enquiry-Log-v1.1.xlsx')

# ================================================================ SOP PDF (A4)
AR_RANGE = 'unicode-range:U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F;'
ff = lambda fam, f, w, rng='': f"@font-face{{font-family:'{fam}';src:url(fonts/{f}.woff2) format('woff2');font-weight:{w};{rng}}}"
FACES = ''.join([ff('Man', 'manrope-latin-400-normal', 400), ff('Man', 'manrope-latin-600-normal', 600), ff('Man', 'manrope-latin-800-normal', 800),
                 ff('Plex', 'ibm-plex-sans-arabic-arabic-400-normal', 400, AR_RANGE), ff('Plex', 'ibm-plex-sans-arabic-arabic-600-normal', 600, AR_RANGE),
                 ff('Plex', 'ibm-plex-sans-arabic-arabic-700-normal', 700, AR_RANGE)])
CSS = FACES + """
@page{size:A4;margin:13mm 13mm 15mm}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Man','Plex',sans-serif;color:#1B2333;font-size:10.3px;line-height:1.5;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.ar{font-family:'Plex','Man',sans-serif;direction:rtl;text-align:right;font-size:10.8px;line-height:1.75}
.cover{height:268mm;display:flex;flex-direction:column;justify-content:space-between;background:#0B1330;color:#fff;border-radius:14px;padding:16mm 14mm;page-break-after:always}
.cover .b{display:flex;align-items:center;gap:10px;font-weight:800;font-size:17px}.cover .b img{width:38px;height:38px;background:#fff;border-radius:8px;padding:3px}
.cover h1{font-size:36px;line-height:1.1;font-weight:800;letter-spacing:-.5px;margin:8px 0 12px}.cover h1 em{font-style:normal;color:#22D3EE}
.flow{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:16px}.flow div{background:rgba(255,255,255,.08);border-radius:10px;padding:10px 11px;font-size:11px}
.flow b{display:block;color:#F5B82E;font-size:20px;font-weight:800;margin-bottom:2px}
.hours{margin-top:12px;display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.hours div{border:1px solid rgba(255,255,255,.2);border-radius:10px;padding:9px 11px;font-size:11px}
.hours b{display:block;font-size:12.5px;color:#22D3EE}
.cnote{font-size:10.5px;opacity:.75}
h2{font-size:16.5px;font-weight:800;color:#0B1330;margin:0 0 8px;display:flex;align-items:center;gap:8px}
h2:before{content:"";width:18px;height:5px;border-radius:3px;background:#5B2EE0}
h3{font-size:12.2px;font-weight:800;color:#0B1330;margin:11px 0 5px}
.sec{page-break-before:always}
p.lead{color:#5B6478;margin-bottom:8px}
ul.r{margin:0 0 8px 16px}ul.r li{margin-bottom:3px}
table{width:100%;border-collapse:collapse;margin:4px 0 8px}th,td{border:1px solid #E5E8F0;padding:5px 7px;vertical-align:top;text-align:left}
th{background:#0B1330;color:#fff;font-weight:600;font-size:9.6px}td{font-size:9.7px}td.n{font-weight:800;color:#5B2EE0;width:22px;text-align:center}td.s{font-weight:800;white-space:nowrap}
tr{break-inside:avoid}
.grid{display:flex;gap:6px;margin:6px 0 10px}.grid span{flex:1;text-align:center;background:#E9E2FF;color:#3B1BA8;font-weight:800;border-radius:8px;padding:7px 0;font-size:12px}
.week{display:grid;grid-template-columns:repeat(7,1fr);gap:5px;margin:4px 0 10px}.week div{border-radius:8px;padding:6px 7px;font-size:9.4px;text-align:center}
.week b{display:block;font-size:10.5px}.on{background:#D9F5EE;color:#0B5B45}.off{background:#F1F2F6;color:#8A93AB}.wa{background:#FFF4CC;color:#7A5A00}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:6px;break-inside:avoid}
.msg{background:#F6F7FB;border:1px solid #E5E8F0;border-radius:9px;padding:8px 10px;break-inside:avoid}
.msg .k{font-size:8.6px;font-weight:800;letter-spacing:.4px;text-transform:uppercase;color:#5B2EE0;margin-bottom:3px;font-family:'Man'}
.msg.ar .k{text-align:right;text-transform:none;letter-spacing:0;font-family:'Plex','Man'}
.mhd{display:flex;justify-content:space-between;align-items:baseline;margin:10px 0 2px;break-after:avoid}.mhd b{font-size:12.2px;color:#0B1330}.mhd span{font-family:'Plex','Man';font-weight:700;color:#5B6478;font-size:11.5px}
.mhd i{font-style:normal;background:#5B2EE0;color:#fff;border-radius:5px;padding:1px 6px;margin-right:6px;font-size:10.5px}
.when{font-size:9.3px;color:#5B6478;margin-bottom:5px;break-after:avoid}
.u{background:#0B1330;color:#E8ECF5;border-radius:9px;padding:8px 11px;font-family:'Man';font-size:9.6px;break-inside:avoid;margin-bottom:6px}
.u b{color:#F5B82E}
.box{background:#EEF1F7;border-radius:10px;padding:8px 12px;margin:6px 0 8px;break-inside:avoid}
.warn{background:#FFF1F1;border:1px solid #F3C2C2;border-radius:10px;padding:8px 12px;margin:6px 0 8px;break-inside:avoid}
.chk{display:grid;grid-template-columns:1fr 1fr;gap:9px}.chk>div{border:1px solid #E5E8F0;border-radius:12px;padding:9px 11px;break-inside:avoid}
.chk h3{margin-top:0}.chk ul{list-style:none}.chk li{padding-left:18px;position:relative;margin-bottom:4px}
.chk li:before{content:"";position:absolute;left:0;top:3px;width:10px;height:10px;border:1.5px solid #5B2EE0;border-radius:3px}
.review{background:#FFF7D6;border:1px solid #F5D56E;border-radius:10px;padding:9px 12px}.review li{margin:0 0 4px 14px}
code{font-family:inherit;background:#E9E2FF;padding:0 3px;border-radius:4px;font-weight:700;color:#3B1BA8;unicode-bidi:isolate}
"""
h = [f"<!doctype html><html lang=en><head><meta charset=utf-8><title>Global Link enquiry-to-meeting SOP</title><style>{CSS}</style></head><body>"]
h.append(f"""<div class=cover><div class=b><img src=img/logo.png>Global Link</div>
<div><div style="font-size:11px;letter-spacing:1px;text-transform:uppercase;color:#F5B82E;font-weight:800">Internal · standard operating procedure · {V}</div>
<h1>From enquiry to<br><em>online demo</em></h1><div style="font-size:13px;opacity:.85;max-width:150mm">{E(PURPOSE)}</div>
<div class=flow><div><b>1</b>Enquiry arrives at info@, form or WhatsApp</div><div><b>2</b>Reply within 2 working hours and confirm (the form has the details)</div>
<div><b>3</b>Send the private Bookings link (or offer 2 slots and send the Teams invitation)</div><div><b>4</b>The meeting lands in Abrar's calendar; log it</div></div>
<div class=hours><div><b>Mon–Thu · 10:00–15:00</b>Online demos on Microsoft Teams</div><div><b>Friday</b>No meetings</div><div><b>Sat–Sun</b>WhatsApp replies only (calls are Abrar's own)</div></div></div>
<div class=cnote>Procedure in English · client messages in English and Arabic · internal draft, {DATE} · Global Link Technology Solutions L.L.C – S.P.C, Abu Dhabi.</div></div>""")

h.append("<h2>Where enquiries arrive and targets</h2><table><tr><th>Channel</th><th>Where</th><th>Note</th></tr>" +
         ''.join(f'<tr><td class=s>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>' for a, b, c in SOURCES) + "</table>")
h.append("<table><tr><th>Target</th><th>Time</th></tr>" + ''.join(f'<tr><td class=s>{E(a)}</td><td>{E(b)}</td></tr>' for a, b in TARGETS) + "</table>")
h.append("<h3>Step by step</h3><table><tr><th>#</th><th>Step</th><th>What to do</th></tr>" +
         ''.join(f'<tr><td class=n>{n}</td><td class=s>{E(s)}</td><td>{E(w)}</td></tr>' for n, s, w in STEPS) + "</table>")

h.append("<div class=sec><h2>Calendar rules</h2><div class=week>" + ''.join(
    f"<div class={c}><b>{d}</b>{t}</div>" for d, c, t in [('Mon', 'on', '10:00–15:00 online'), ('Tue', 'on', '10:00–15:00 online'), ('Wed', 'on', '10:00–15:00 online'),
                                                           ('Thu', 'on', '10:00–15:00 online'), ('Fri', 'off', 'no meetings'), ('Sat', 'wa', 'WhatsApp / calls'), ('Sun', 'wa', 'WhatsApp / calls')]) + "</div>")
h.append("<div style='font-weight:800;color:#0B1330;margin-top:4px'>Slot grid (30-minute blocks, UAE time)</div><div class=grid>" + ''.join(f'<span>{s}</span>' for s in SLOT_GRID) + "</div>")
h.append("<ul class=r>" + ''.join(f'<li>{E(r)}</li>' for r in CAL_RULES) + "</ul>")
h.append("<h3>Sending the Teams invitation from Abrar's calendar (Outlook)</h3><table>" + ''.join(f'<tr><td class=n>{i}</td><td>{EB(s)}</td></tr>' for i, s in enumerate(OUTLOOK_STEPS, 1)) + "</table>")
h.append("<div class=warn><b>Office visits:</b> " + ' '.join(E(r) for r in VISIT_RULES) + "</div></div>")

h.append("<div class=sec><h2>When to pass it to Abrar</h2><table><tr><th>Situation</th><th>What to do</th></tr>" +
         ''.join(f'<tr><td class=s>{E(a)}</td><td>{E(b)}</td></tr>' for a, b in ESCALATE) + "</table>")
h.append("<h3>Daily routine</h3><table>" + ''.join(f'<tr><td class=s>{E(a)}</td><td>{E(b)}</td></tr>' for a, b in DAILY) + "</table>")
h.append("<h3>Privacy</h3><div class=box><ul class=r style='margin-bottom:0'>" + ''.join(f'<li>{E(r)}</li>' for r in PRIVACY) + "</ul></div>")
h.append("<h3>Enquiry log (Global-Link-Enquiry-Log-v1.1.xlsx)</h3><p class=lead>One row per real enquiry. Columns: Ref · Date · Time · Source · Name · Company · Industry · Emirate · Language · Need · Size · Meeting type · Status · First reply · Call date · Call time · Next step · Next step date · Notes. Drop-downs, status colours, overdue next steps in red, and a Summary sheet.</p>"
         "<table><tr><th>Status</th><th>Meaning</th></tr>" + ''.join(f'<tr><td class=s>{E(a)}</td><td>{E(b)}</td></tr>' for a, b in STATUSES) + "</table></div>")

h.append("<div class=sec><h2>Client messages · WhatsApp and email · EN + AR</h2><p class=lead>Same text for WhatsApp and email. For email, start with \"Dear {name},\" and end with the email signature. Reply in the language the client wrote in. Write slots like \"Tuesday 23 December, 11:30\" / «الثلاثاء 23 ديسمبر، الساعة 11:30».</p>")
h.append("<table><tr><th>Need</th><th><code>{size_question}</code> · EN</th><th style='text-align:right'>AR</th></tr>" +
         ''.join(f"<tr><td class=s>{E(a)}</td><td>{E(b)}</td><td class=ar>{E(c)}</td></tr>" for a, b, c in SIZE_Q) + "</table>")
h.append("<h3>Buyer Q&amp;A sheets (v1.2; websites &amp; portals v1.3; schools &amp; training centres v1.6)</h3><table style='table-layout:fixed;width:100%'><colgroup><col style='width:27%'><col style='width:29%'><col style='width:22%'><col style='width:22%'></colgroup><tr><th>Need</th><th>Files (EN / AR)</th><th><code>{qa_topic}</code> · EN</th><th style='text-align:right'>AR</th></tr>" +
         ''.join(f"<tr><td class=s style='white-space:normal'>{E(q['need'])}<br><span style='font-weight:400;white-space:normal;display:block'>also: {E(q['also'])}</span></td><td style='font-size:8px;white-space:nowrap'>{E(q['file_en'])}<br>{E(q['file_ar'])}</td><td style='width:22%'>{E(q['topic_en'])}</td><td class=ar style='width:24%'>{E(q['topic_ar'])}</td></tr>" for q in QA_SHEETS) + "</table>")
h.append("<ul class=r>" + ''.join(f'<li>{E(r)}</li>' for r in QA_RULES) + "</ul>")
h.append(f"<div class=mhd><b><i>{QA_ADD['code']}</i>{E(QA_ADD['en'])}</b><span>{E(QA_ADD['ar'])}</span></div><div class=when>{E(QA_ADD['when'])}</div>")
h.append(f"<div class=pair><div class=msg><div class=k>EN · line to insert</div>{EB(QA_ADD['en_text'])}</div><div class='msg ar'><div class=k>عربي · السطر المضاف</div>{EB(QA_ADD['ar_text'])}</div></div>")
h.append("<h3>Business-portal flyers by industry (v1.4; P14 v1.7; P15 v1.13; P16 v1.14; P17 v1.15)</h3><p class=lead>One A4 page each, English front + Arabic back. Any other industry: the overview sheet " + E(PORTAL_OVERVIEW_EN) + " / " + E(PORTAL_OVERVIEW_AR) + " (their language).</p><table style='table-layout:fixed;width:100%'><colgroup><col style='width:7%'><col style='width:30%'><col style='width:25%'><col style='width:38%'></colgroup><tr><th>No.</th><th>Industry</th><th style='text-align:right'>القطاع</th><th>File</th></tr>" +
         ''.join(f"<tr><td class=s>{n}</td><td>{E(e)}</td><td class=ar>{E(a)}</td><td style='font-size:8px'>{E(f)}</td></tr>" for n, e, a, f in PORTAL_FLYERS) + "</table>")
h.append("<ul class=r>" + ''.join(f'<li>{E(r)}</li>' for r in FLYER_RULES) + "</ul>")
for X in (FLYER_ADD, FLYER_ADD_O, WEB_FLYER_ADD, WEB_FLYER_ADD_O, HOW_ADD, START_ADD):
    if X is WEB_FLYER_ADD:
        h.append("<h3>Company-website flyers by industry (v1.5)</h3><p class=lead>One A4 page each, English front + Arabic back, sample sites of fictional companies. Any other industry: the overview sheet " + E(WEBSITE_OVERVIEW_EN) + " / " + E(WEBSITE_OVERVIEW_AR) + " (their language).</p><table style='table-layout:fixed;width:100%'><colgroup><col style='width:7%'><col style='width:30%'><col style='width:25%'><col style='width:38%'></colgroup><tr><th>No.</th><th>Industry</th><th style='text-align:right'>القطاع</th><th>File</th></tr>" +
                 ''.join(f"<tr><td class=s>{n}</td><td>{E(e)}</td><td class=ar>{E(a)}</td><td style='font-size:8px'>{E(f)}</td></tr>" for n, e, a, f in WEBSITE_FLYERS) + "</table>")
        h.append("<ul class=r>" + ''.join(f'<li>{E(r)}</li>' for r in WEB_FLYER_RULES) + "</ul>")
    if X is START_ADD:
        h.append("<h3>Project start checklist (v1.9)</h3><p class=lead>Two A4 pages, tick boxes, for website / portal clients who accepted the quote in writing; no prices, no passwords: " + E(START_SHEET['file_en']) + " / " + E(START_SHEET['file_ar']) + " (their language).</p>")
        h.append("<ul class=r>" + ''.join(f'<li>{E(r)}</li>' for r in START_RULES) + "</ul>")
    if X is HOW_ADD:
        h.append("<h3>How a project works sheet (v1.8)</h3><p class=lead>Two A4 pages, company websites &amp; business portals, no prices: " + E(HOW_SHEET['file_en']) + " / " + E(HOW_SHEET['file_ar']) + " (their language).</p>")
        h.append("<ul class=r>" + ''.join(f'<li>{E(r)}</li>' for r in HOW_RULES) + "</ul>")
    h.append(f"<div class=mhd><b><i>{X['code']}</i>{E(X['en'])}</b><span>{E(X['ar'])}</span></div><div class=when>{E(X['when'])}</div>")
    h.append(f"<div class=pair><div class=msg><div class=k>EN · line to insert</div>{EB(X['en_text'])}</div><div class='msg ar'><div class=k>عربي · السطر المضاف</div>{EB(X['ar_text'])}</div></div>")
K = KICK_INVITE
h.append("<h3>Kick-off call (v1.10)</h3><p class=lead>Company websites &amp; business portals, only after Abrar confirms the first payment. Website 30 minutes (one slot), portal or system 45 minutes (two neighbouring slots). Agenda: delivery &amp; hand-over kit v1.2, part 0.</p>")
h.append("<ul class=r>" + ''.join(f'<li>{E(r)}</li>' for r in KICK_RULES) + "</ul>")
h.append(f"<div class=mhd><b><i>{K['code']}</i>{E(K['en'])}</b><span>{E(K['ar'])}</span></div><div class=when>{E(K['when'])}</div>")
h.append(f"<div class=pair><div class=msg><div class=k>EN · subject: {E(K['subj_en'])}</div>{EB(K['en_text'])}</div><div class='msg ar'><div class=k>عربي · الموضوع: {E(K['subj_ar'])}</div>{EB(K['ar_text'])}</div></div>")
for i, m in enumerate(MESSAGES):
    if i in (): h.append("<div class=sec></div>")
    h.append(f"<div class=mhd><b><i>{m['code']}</i>{E(m['en'])}</b><span>{E(m['ar'])}</span></div><div class=when>{E(m['when'])}</div>")
    h.append(f"<div class=pair><div class=msg><div class=k>EN · subject: {E(m['subj_en'])}</div>{EB(m['en_text'])}</div><div class='msg ar'><div class=k>عربي · الموضوع: {E(m['subj_ar'])}</div>{EB(m['ar_text'])}</div></div>")
h.append("</div>")
h.append("<div class=sec><h2>Messages to Abrar · direct WhatsApp chat only</h2><p class=lead>Booked demos need no message: the meeting lands in Abrar's Outlook calendar and his phone notifies him. Message him only for office visits, urgent or unusual enquiries, and a written yes that reached you instead of him (U3). Never in a group; only these fields.</p><div class=pair style='grid-template-columns:1fr 1fr'>" +
         ''.join(f"<div class=u><b>{c} · {E(n)}</b><br>{EB(t)}</div>" for c, n, t in ABRAR_MSGS) + "</div>")
h.append(f"<h2 style='margin-top:16px'>Appendix A · Calendar and Teams setup (for Abrar)</h2><div class=warn><b>{E(SETUP_NOTE)}</b></div><p class=lead>Account settings: done by Abrar, or by Claude in his browser only with his OK. Tick each line once.</p><div class=chk>")
for g, items in SETUP:
    h.append(f"<div><h3>{E(g)}</h3><ul>" + ''.join(f'<li>{E(x)}</li>' for x in items) + "</ul></div>")
h.append("</div></div>")
h.append("<div class=sec><h2>For Abrar to check before use</h2><div class=review><ul>" + ''.join(f'<li>{EB(r)}</li>' for r in REVIEW) + "</ul></div></div>")
h.append("</body></html>")
open(OUT + '/sop.html', 'w').write(''.join(h)); open(OUT + '/version.txt', 'w').write(V)
print('built', OUT, DIST)
