"""P6 Online demo kit builder.
python3 build.py  → out/ (html + assets) and dist/ (md, csv; PDFs and PNGs via render.js)
Fonts from ../website-demos/fonts (OFL). Sample screens from ../industry-lp/img and ../website-demos/shots."""
import os, shutil, html, csv
from content import *

# 20cw: Arabic voice guard — stop the build if a client message mixes plural and singular, or drops the plural (src/ar-voice/check_msgs.py)
import sys as _sys; _sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ar-voice')); from check_msgs import guard as _ar_guard; _ar_guard('online-demo-kit')

D = os.path.dirname(os.path.abspath(__file__))
OUT, DIST = D + '/out', D + '/dist'
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT + '/fonts'); os.makedirs(OUT + '/img'); os.makedirs(DIST, exist_ok=True)
FONTS = ['manrope-latin-400-normal', 'manrope-latin-600-normal', 'manrope-latin-800-normal',
         'ibm-plex-sans-arabic-arabic-400-normal', 'ibm-plex-sans-arabic-arabic-600-normal', 'ibm-plex-sans-arabic-arabic-700-normal',
         'ibm-plex-sans-arabic-latin-400-normal', 'ibm-plex-sans-arabic-latin-600-normal']
for f in FONTS: shutil.copy(f'{D}/../website-demos/fonts/{f}.woff2', OUT + '/fonts/')
IMG = {'logo.png': '../industry-lp/img/logo.png', 'nursery-ph.jpg': '../industry-lp/img/nursery-ph.jpg', 'nursery.jpg': '../industry-lp/img/nursery.jpg',
       'ts-filled.jpg': '../industry-lp/img/ts-filled.jpg', 'payslip-ph.jpg': '../industry-lp/img/mp-payslip-ph.jpg',
       'web-en.jpg': '../website-demos/shots/little-lanterns-nursery.jpg', 'web-ar.jpg': '../website-demos/shots/little-lanterns-nursery-ar.jpg'}
for k, v in IMG.items(): shutil.copy(f'{D}/{v}', f'{OUT}/img/{k}')

E = lambda t: html.escape(t).replace('\n', '<br>')
def ff(fam, f, w, rng=''):
    return f"@font-face{{font-family:'{fam}';src:url(fonts/{f}.woff2) format('woff2');font-weight:{w};{rng}}}"
AR_RANGE = 'unicode-range:U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F;'
FACES = ''.join([ff('Man', 'manrope-latin-400-normal', 400), ff('Man', 'manrope-latin-600-normal', 600), ff('Man', 'manrope-latin-800-normal', 800),
                 ff('Plex', 'ibm-plex-sans-arabic-arabic-400-normal', 400, AR_RANGE), ff('Plex', 'ibm-plex-sans-arabic-arabic-600-normal', 600, AR_RANGE),
                 ff('Plex', 'ibm-plex-sans-arabic-arabic-700-normal', 700, AR_RANGE), ff('Plex', 'ibm-plex-sans-arabic-latin-400-normal', 400),
                 ff('Plex', 'ibm-plex-sans-arabic-latin-600-normal', 600)])

# ================================================================ markdown
md = [f'# Global Link · Online demo kit ({V} · 19 Dec 2026)', '',
      'Drafts only. **Nothing has been sent and nothing is live.** Abrar runs every call. Before the call the Global Link support team sends the scheduling messages (P8 SOP); after the call Abrar sends the recap and follow-ups himself.',
      f'Every call to action: **"{CTA_EN}"** No public booking page; `{LINK}` only in the support team\'s reply to a confirmed enquiry.', '',
      'Sources: GitHub `src/online-demo-kit/` (content.py, build.py). PDF + intro screens: OneDrive "Global Link/Work 2026-12 phase 2/P6 Online demo kit/".', '',
      '## Ground rules', ''] + [f'- {r}' for r in RULES] + ['', '## Pre-demo checklist (one page)', '']
for g, items in CHECKLIST:
    md += [f'**{g}**', ''] + [f'- [ ] {x}' for x in items] + ['']
md += ['## Opening line (all three scripts, 0–1 min)', '', f'EN: {SCRIPT_OPEN_EN}', '', f'AR: {SCRIPT_OPEN_AR}', '',
       'Then share the 5-screen intro (1 minute) and stop sharing before the questions.', '']
for s in SCRIPTS:
    md += [f'## 20-minute script · {s["en"]} · {s["ar"]}', '', f'*Who books:* {s["who"]}', '', '**Tabs to open before the call**', '']
    md += [f'- {t}' for t in s['tabs']] + ['', '**0–2 min · their pain (ask before showing anything)**', '']
    md += [f'- {e}  \n  {a}' for e, a in zip(s['pain_en'], s['pain_ar'])] + ['', '**What to show, in this order**', '', '| Min | Step | What to do and say |', '|---|---|---|']
    md += [f'| {t} | {st} | {w} |' for t, st, w in s['show']] + ['', f'*Proof:* {s["proof"]}', '', '**Objections**', '']
    for qe, qa, ae, aa in s['objections']:
        md += [f'- **{qe}** · {qa}  \n  {ae}  \n  {aa}']
    md += ['', '**Close (trial or proposal within 24 hours)**', '', f'EN: {s["close_en"]}', '', f'AR: {s["close_ar"]}', '', f'> Note: {s["note"]}', '']
md += ['## Messages (WhatsApp + email, EN + AR)', '',
       'Placeholders: `{name}` `{company}` `{service}` `{day}` `{date}` `{time}` `{goal}` `{what}` `{next_step}` `{proposal_date}` `{concern}` `{answer}` `{valid_until}` `{need}` `{slot_1}` `{slot_2}` `{teams_link}` `' + LINK + '`', '']
for m in MESSAGES:
    if m['by'] == 'staff':
        md += [f'### {m["en"]} · {m["ar"]}', '', f'*When:* {m["when"]}', '', '*WhatsApp and email (email: "Dear {name}," / «السادة {name} المحترمون،»)*', '',
               f'**EN** · Subject: {m["mail_subj_en"]}', '', '```', m['wa_en'], '```', '', f'**AR** · الموضوع: {m["mail_subj_ar"]}', '', '```', m['wa_ar'], '```', '']
        continue
    md += [f'### {m["en"]} · {m["ar"]} · Abrar', '', f'*When:* {m["when"]}', '',
           '**WhatsApp · EN**', '', '```', m['wa_en'], '```', '', '**WhatsApp · AR**', '', '```', m['wa_ar'], '```', '',
           f'**Email · EN** · Subject: {m["mail_subj_en"]}', '', '```', m['mail_en'], '```', '',
           f'**Email · AR** · الموضوع: {m["mail_subj_ar"]}', '', '```', m['mail_ar'], '```', '']
md += ['## 5-screen intro (shared at the start of the call)', '',
       'Files: `Global-Link-Intro-EN.pdf` / `-AR.pdf` (16:9, 5 pages) and `intro-en-1..5.png` / `intro-ar-1..5.png` (1920 × 1080).', '']
for i, k in enumerate(['s1', 's2', 's3', 's4', 's5'], 1):
    md.append(f'{i}. {INTRO["en"][k]["k"]}: {INTRO["en"][k]["h"].replace("<em>", "").replace("</em>", "")} · {INTRO["ar"][k]["h"].replace("<em>", "").replace("</em>", "")}')
md += ['', '## For Abrar to check before use', ''] + [f'- {r}' for r in REVIEW] + ['']
open(DIST + '/online-demo-kit.md', 'w').write('\n'.join(md))

with open(DIST + '/demo-messages.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f); w.writerow(['Message', 'Channel', 'Language', 'Subject', 'Text'])
    for m in MESSAGES:
        w.writerow([m['en'], 'WhatsApp', 'EN', '', m['wa_en']]); w.writerow([m['en'], 'WhatsApp', 'AR', '', m['wa_ar']])
        w.writerow([m['en'], 'Email', 'EN', m['mail_subj_en'], m['mail_en']]); w.writerow([m['en'], 'Email', 'AR', m['mail_subj_ar'], m['mail_ar']])

# ================================================================ kit PDF (A4)
CSS = FACES + """
@page{size:A4;margin:13mm 13mm 15mm}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Man','Plex',sans-serif;color:#1B2333;font-size:10.2px;line-height:1.5;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.ar{font-family:'Plex','Man',sans-serif;direction:rtl;text-align:right;font-size:10.8px;line-height:1.75}
.cover{height:268mm;display:flex;flex-direction:column;justify-content:space-between;background:#0B1330;color:#fff;border-radius:14px;padding:16mm 14mm;page-break-after:always}
.cover .b{display:flex;align-items:center;gap:10px;font-weight:800;font-size:17px}.cover .b img{width:38px;height:38px;background:#fff;border-radius:8px;padding:3px}
.cover h1{font-size:38px;line-height:1.08;font-weight:800;letter-spacing:-.6px;margin:8px 0 12px}.cover h1 em{font-style:normal;color:#22D3EE}
.cover .arh{font-family:'Plex','Man';font-size:24px;direction:rtl;text-align:right;font-weight:700;opacity:.9}
.cover ul{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:16px}.cover li{background:rgba(255,255,255,.08);border-radius:10px;padding:9px 12px;font-size:11.5px}
.cover li b{color:#F5B82E;display:block;font-size:10px;letter-spacing:.6px;text-transform:uppercase}
.cover .cta{margin-top:14px;background:#5B2EE0;border-radius:10px;padding:10px 14px;font-weight:800;font-size:13px}
.cover .cnote{font-size:10.5px;opacity:.75}
h2{font-size:17px;font-weight:800;color:#0B1330;margin:0 0 8px;display:flex;align-items:center;gap:8px}
h2:before{content:"";width:18px;height:5px;border-radius:3px;background:#5B2EE0}
h2 .a{font-family:'Plex','Man';font-weight:700;font-size:14px;color:#5B6478;margin-left:auto}
h3{font-size:12.2px;font-weight:800;color:#0B1330;margin:10px 0 5px}
.sec{page-break-before:always}
p.lead{color:#5B6478;margin-bottom:8px}
ul.rules{margin:0 0 10px 16px}ul.rules li{margin-bottom:3px}
table{width:100%;border-collapse:collapse;margin:4px 0 8px}th,td{border:1px solid #E5E8F0;padding:5px 7px;vertical-align:top;text-align:left}
th{background:#0B1330;color:#fff;font-weight:600;font-size:9.6px}td{font-size:9.6px}td.t{white-space:nowrap;font-weight:800;color:#5B2EE0}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:8px;break-inside:avoid}
.msg{background:#F6F7FB;border:1px solid #E5E8F0;border-radius:9px;padding:8px 10px;break-inside:avoid}
.msg .k{font-size:8.8px;font-weight:800;letter-spacing:.5px;text-transform:uppercase;color:#5B2EE0;margin-bottom:3px;font-family:'Man'}
.msg.ar .k{text-align:right}
.mhd{display:flex;justify-content:space-between;align-items:baseline;margin:8px 0 4px}.mhd b{font-size:12.4px;color:#0B1330}.mhd span{font-family:'Plex','Man';font-weight:700;color:#5B6478;font-size:12px}
.when{font-size:9.3px;color:#5B6478;margin-bottom:6px}
.obj{border-left:4px solid #F5B82E;padding:6px 10px;margin-bottom:7px;break-inside:avoid;background:#FFFBF0;border-radius:0 9px 9px 0}
.obj .q{display:flex;justify-content:space-between;gap:10px;font-weight:800;color:#0B1330;font-size:10.6px;margin-bottom:3px}.obj .q span{font-family:'Plex','Man';font-weight:700}
.chk{display:grid;grid-template-columns:1fr 1fr;gap:10px}.chk>div{border:1px solid #E5E8F0;border-radius:12px;padding:10px 12px}
.chk h3{margin-top:0}.chk ul{list-style:none}.chk li{padding-left:18px;position:relative;margin-bottom:4px}
.chk li:before{content:"";position:absolute;left:0;top:3px;width:10px;height:10px;border:1.5px solid #5B2EE0;border-radius:3px}
.box{background:#EEF1F7;border-radius:10px;padding:8px 12px;margin:6px 0 8px;break-inside:avoid}.box b{color:#0B1330}
.close{background:#0B1330;color:#fff;border-radius:10px;padding:9px 12px;margin:6px 0;break-inside:avoid}.close .ar{margin-top:5px;opacity:.92}
.note{font-size:9.3px;background:#FFF7D6;border:1px solid #F5D56E;border-radius:8px;padding:6px 10px;margin-top:6px}
.tabs{columns:2;column-gap:14px;margin:0 0 6px 16px}.tabs li{margin-bottom:2px}
.review{background:#FFF7D6;border:1px solid #F5D56E;border-radius:10px;padding:9px 12px}.review li{margin:0 0 4px 14px}
code{font-family:'Man';background:#EEF1F7;padding:0 4px;border-radius:4px;font-weight:700;color:#5B2EE0}
"""
h = [f"<!doctype html><html lang=en><head><meta charset=utf-8><title>Global Link online demo kit</title><style>{CSS}</style></head><body>"]
h.append(f"""<div class=cover><div><div class=b><img src=img/logo.png>Global Link</div></div>
<div><div style="font-size:11px;letter-spacing:1px;text-transform:uppercase;color:#F5B82E;font-weight:800">Internal · sales · {V}</div>
<h1>Online demo kit<br><em>20 minutes on Microsoft Teams</em></h1><div class=arh>دليل العرض التوضيحي عبر الإنترنت · 20 دقيقة على Teams</div>
<ul><li><b>Scripts</b>Nursery &amp; school platform · AI document reading &amp; payroll · Business website</li>
<li><b>Checklist</b>One page: Teams, screen share, demo tabs, sample logins, notifications off</li>
<li><b>Messages</b>Support team: enquiry reply · confirmation · reminder · no-show · weekend. Abrar: same-day recap · proposal day 2 and day 5 (EN + AR)</li>
<li><b>Intro screens</b>Who we are · what we offer · trusted by · how a project works · next step</li></ul>
<div class=cta>Every call to action: {E(CTA_EN)}</div></div>
<div class=cnote>Drafts only. Nothing is live and nothing has been sent. Sample data only on every screen. Global Link Technology Solutions L.L.C – S.P.C · Abu Dhabi.</div></div>""")

h.append("<h2>Ground rules <span class=a>القواعد الأساسية</span></h2><ul class=rules>" + ''.join(f'<li>{E(r)}</li>' for r in RULES) + "</ul>")
h.append("<h3>How a demo flows</h3><table><tr><th>Min</th><th>Step</th><th>What happens</th></tr>" + ''.join(
    f'<tr><td class=t>{a}</td><td><b>{b}</b></td><td>{E(c)}</td></tr>' for a, b, c in [
        ('0–1', 'Open', 'Thank them, confirm 20 minutes, set the agenda, say "sample data only".'),
        ('1–2', 'Intro', 'Share the 5-screen intro for one minute, then stop sharing.'),
        ('2–5', 'Their pain', 'Ask the pain and discovery questions of the script. Write down their words.'),
        ('5–14', 'Show', 'Result first, then how it gets there. 3–4 screens only, in the script\'s order.'),
        ('14–17', 'Questions', '"What would stop this from working for you?" Answer with the objection lines.'),
        ('17–20', 'Close', 'Trial or written proposal within 24 hours, a date for the next call, and who joins.')]) + "</table>")
h.append(f"<div class=box><b>Opening line</b><div style='margin-top:3px'>{E(SCRIPT_OPEN_EN)}</div><div class=ar style='margin-top:4px'>{E(SCRIPT_OPEN_AR)}</div></div>")

h.append("<div class=sec><h2>Pre-demo checklist <span class=a>قائمة التحقق قبل العرض</span></h2><p class=lead>Print it or keep it next to the screen. Tick every line before each call.</p><div class=chk>")
for g, items in CHECKLIST:
    h.append(f"<div><h3>{E(g)}</h3><ul>" + ''.join(f'<li>{E(x)}</li>' for x in items) + "</ul></div>")
h.append("</div><div class=note style='margin-top:10px'><b>Never on screen:</b> a live client system, real names, salaries or figures, your inbox, WhatsApp, price lists or other prospects. Share the browser window, not the whole screen.</div></div>")

for s in SCRIPTS:
    h.append(f"<div class=sec><h2>{E(s['en'])} · 20-minute script <span class=a>{E(s['ar'])}</span></h2><p class=lead>{E(s['who'])}</p>")
    h.append("<h3>Tabs to open before the call</h3><ul class=tabs>" + ''.join(f'<li>{E(t)}</li>' for t in s['tabs']) + "</ul>")
    h.append("<h3>0–2 min · their pain (ask before showing anything)</h3>" + ''.join(
        f"<div class=pair><div class=msg>{E(e)}</div><div class='msg ar'>{E(a)}</div></div>" for e, a in zip(s['pain_en'], s['pain_ar'])))
    h.append("<h3>What to show, in this order</h3><table><tr><th>Min</th><th>Step</th><th>What to do and say</th></tr>" +
             ''.join(f'<tr><td class=t>{a}</td><td><b>{E(b)}</b></td><td>{E(c)}</td></tr>' for a, b, c in s['show']) + "</table>")
    h.append(f"<div class=box><b>Proof:</b> {E(s['proof'])}</div><h3>Objections</h3>")
    for qe, qa, ae, aa in s['objections']:
        h.append(f"<div class=obj><div class=q>{E(qe)}<span>{E(qa)}</span></div><div>{E(ae)}</div><div class=ar>{E(aa)}</div></div>")
    h.append(f"<h3>Close · trial or proposal within 24 hours</h3><div class=close>{E(s['close_en'])}<div class=ar>{E(s['close_ar'])}</div></div><div class=note>{E(s['note'])}</div></div>")

h.append(f"<div class=sec><h2>Messages <span class=a>الرسائل</span></h2><p class=lead>Before the call the <b>Global Link support team</b> sends the scheduling messages (same text on WhatsApp and email; full procedure in the P8 enquiry-to-meeting SOP). After the call <b>Abrar</b> sends the recap and follow-ups. Placeholders in braces; <code>{E(LINK)}</code> only in the support team's reply to a confirmed enquiry — never on the website, flyers or first messages.</p>")
for i, m in enumerate(MESSAGES):
    if i == 6: h.append("<div class=sec><h2>After the call · sent by Abrar <span class=a>بعد الاجتماع</span></h2></div>")
    who = 'Support team' if m['by'] == 'staff' else 'Abrar'
    h.append(f"<div class=mhd><b>{E(m['en'].replace(' · support team', ''))} <span style='font-family:Man;font-size:9px;color:#5B2EE0;font-weight:800'>· {who}</span></b><span>{E(m['ar'])}</span></div><div class=when>{E(m['when'])}</div>")
    if m['by'] == 'staff':
        h.append(f"<div class=pair><div class=msg><div class=k>WhatsApp + email · EN · {E(m['mail_subj_en'])}</div>{E(m['wa_en'])}</div><div class='msg ar'><div class=k>واتساب + بريد · {E(m['mail_subj_ar'])}</div>{E(m['wa_ar'])}</div></div>")
        continue
    h.append(f"<div class=pair><div class=msg><div class=k>WhatsApp · EN</div>{E(m['wa_en'])}</div><div class='msg ar'><div class=k>WhatsApp · AR</div>{E(m['wa_ar'])}</div></div>")
    h.append(f"<div class=pair><div class=msg><div class=k>Email · EN · {E(m['mail_subj_en'])}</div>{E(m['mail_en'])}</div><div class='msg ar'><div class=k>Email · AR · {E(m['mail_subj_ar'])}</div>{E(m['mail_ar'])}</div></div>")
h.append("</div>")
h.append("<div class=sec><h2>For Abrar to check before use <span class=a>للمراجعة قبل الاستخدام</span></h2><div class=review><ul>" + ''.join(f'<li>{E(r)}</li>' for r in REVIEW) + "</ul></div>")
h.append("<h3 style='margin-top:14px'>Intro screens (shared at the start of every call)</h3><p class=lead>Global-Link-Intro-EN.pdf / -AR.pdf and intro-en-1…5.png / intro-ar-1…5.png (1920 × 1080).</p><img src=intro-en-contact.png style='width:100%;border-radius:10px;border:1px solid #E5E8F0'></div>")
h.append("</body></html>")
open(OUT + '/kit.html', 'w').write(''.join(h))

# ================================================================ intro deck (16:9)
ICSS = FACES + """
@page{size:1920px 1080px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Man','Plex',sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#0B1330}
[dir=rtl] body,[dir=rtl] .s{font-family:'Plex','Man',sans-serif}
.s{width:1920px;height:1080px;position:relative;overflow:hidden;background:#0B1330;color:#fff;padding:110px 130px 120px;page-break-after:always;display:flex;flex-direction:column}
.s:before{content:"";position:absolute;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(91,46,224,.55),rgba(91,46,224,0) 70%);top:-380px;inset-inline-end:-260px}
.s:after{content:"";position:absolute;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle,rgba(34,211,238,.18),rgba(34,211,238,0) 70%);bottom:-420px;inset-inline-start:-200px}
.s>*{position:relative;z-index:1}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:56px}
.brand{display:flex;align-items:center;gap:18px;font-weight:800;font-size:34px}.brand img{width:60px;height:60px;background:#fff;border-radius:14px;padding:6px}
.pg{font-size:24px;opacity:.55;font-weight:600}
.k{font-size:26px;letter-spacing:3px;text-transform:uppercase;color:#F5B82E;font-weight:800;margin-bottom:18px}
[dir=rtl] .k{letter-spacing:0;font-size:30px}
h1{font-size:84px;line-height:1.06;font-weight:800;letter-spacing:-1.5px;max-width:1500px}h1 em{font-style:normal;color:#22D3EE}
[dir=rtl] h1{letter-spacing:0;line-height:1.3;font-weight:700;font-size:78px}
p.l{font-size:34px;line-height:1.45;opacity:.85;max-width:1400px;margin-top:28px}
[dir=rtl] p.l{line-height:1.7}
.pts{display:grid;grid-template-columns:repeat(3,1fr);gap:32px;margin-top:auto}
.pt{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);border-radius:26px;padding:34px 36px}
.pt b{display:block;font-size:32px;margin-bottom:12px;color:#22D3EE}.pt span{font-size:25px;line-height:1.45;opacity:.85}
[dir=rtl] .pt span{line-height:1.75}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:34px;margin-top:44px;flex:1}
.card{background:#fff;color:#0B1330;border-radius:28px;overflow:hidden;display:flex;flex-direction:column}
.card .im{height:380px;background:#EEF1F7;display:flex;align-items:center;justify-content:center;overflow:hidden}
.card .im img{max-width:100%;max-height:100%}.card .im.ph img{height:360px;margin-top:20px;border-radius:20px;box-shadow:0 10px 30px rgba(11,19,48,.25)}
.card .im.wide img{width:100%;height:100%;object-fit:cover;object-position:top}
.card .tx{padding:30px 34px}.card b{font-size:34px;display:block;margin-bottom:10px;line-height:1.2}.card span{font-size:24px;line-height:1.45;color:#5B6478}
[dir=rtl] .card span{line-height:1.75}
.card .tag{font-size:17px;color:#8A93AB;margin-top:10px;display:block}
.cl{display:grid;grid-template-columns:repeat(4,1fr);gap:26px;margin-top:56px}
.c{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:24px;padding:34px 30px;min-height:190px}
.c b{display:block;font-size:36px;font-weight:800;margin-bottom:12px}.c span{font-size:23px;opacity:.8;line-height:1.4}
.foot{margin-top:auto;font-size:24px;opacity:.7;display:flex;align-items:center;gap:14px}.foot:before{content:"";width:14px;height:14px;border-radius:50%;background:#3CC6A0}
.steps{display:grid;grid-template-columns:repeat(5,1fr);gap:24px;margin-top:auto;margin-bottom:auto}
.st{position:relative;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:36px 30px 40px;min-height:330px}
.st .n{width:74px;height:74px;border-radius:50%;background:#5B2EE0;display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:800;margin-bottom:28px}
.st:first-child .n{background:#22D3EE;color:#0B1330}
.st b{display:block;font-size:31px;margin-bottom:12px;line-height:1.2}.st span{font-size:23px;opacity:.82;line-height:1.45}
[dir=rtl] .st span{line-height:1.75}
.nx{display:grid;grid-template-columns:1.2fr 1fr;gap:60px;margin-top:auto;align-items:end}
.nx ul{list-style:none}.nx li{font-size:32px;padding:20px 0 20px 56px;position:relative;border-top:1px solid rgba(255,255,255,.14)}
[dir=rtl] .nx li{padding:20px 56px 20px 0}
.nx li:before{content:"✓";position:absolute;inset-inline-start:0;top:18px;color:#3CC6A0;font-weight:800;font-size:34px}
.ct{background:#5B2EE0;border-radius:28px;padding:42px 46px}.ct .m{font-size:24px;opacity:.85;margin-bottom:12px}.ct .v{font-size:36px;font-weight:800;line-height:1.35}
.sample{position:absolute;bottom:44px;inset-inline-end:130px;font-size:18px;opacity:.45}
"""
def deck(lang):
    t = INTRO[lang]; rtl = lang == 'ar'
    pg = lambda n: f"<div class=top><div class=brand><img src=img/logo.png>{'جلوبال لينك' if rtl else 'Global Link'}</div><div class=pg dir=ltr>{n} / 5</div></div>"
    s = []
    a = t['s1']; s.append(f"<section class=s>{pg(1)}<div class=k>{a['k']}</div><h1>{a['h']}</h1><p class=l>{E(a['p'])}</p><div class=pts>" +
                          ''.join(f'<div class=pt><b>{E(x)}</b><span>{E(y)}</span></div>' for x, y in a['pts']) + "</div></section>")
    a = t['s2']; ims = {'nursery': ('ph', 'nursery-ph.jpg'), 'ai': ('wide', 'ts-filled.jpg'), 'web': ('wide', f'web-{lang}.jpg')}
    lab = 'شاشات نموذجية · بيانات وهمية' if rtl else 'Sample screens · invented data'
    s.append(f"<section class=s>{pg(2)}<div class=k>{a['k']}</div><h1>{a['h']}</h1><div class=cards>" + ''.join(
        f"<div class=card><div class='im {ims[c][0]}'><img src=img/{ims[c][1]}></div><div class=tx><b>{E(x)}</b><span>{E(y)}</span></div></div>" for x, y, c in a['cards']) +
        f"</div><div class=sample>{lab}</div></section>")
    a = t['s3']; s.append(f"<section class=s>{pg(3)}<div class=k>{a['k']}</div><h1>{a['h']}</h1><div class=cl>" +
                          ''.join(f'<div class=c><b>{E(x)}</b><span>{E(y)}</span></div>' for x, y in a['clients']) + f"</div><div class=foot>{E(a['foot'])}</div></section>")
    a = t['s4']; s.append(f"<section class=s>{pg(4)}<div class=k>{a['k']}</div><h1>{a['h']}</h1><div class=steps>" +
                          ''.join(f'<div class=st><div class=n>{n}</div><b>{E(x)}</b><span>{E(y)}</span></div>' for n, x, y in a['steps']) + "</div></section>")
    a = t['s5']; s.append(f"<section class=s>{pg(5)}<div class=k>{a['k']}</div><h1>{a['h']}</h1><p class=l>{E(a['p'])}</p><div class=nx><ul>" +
                          ''.join(f'<li>{E(x)}</li>' for x in a['items']) + f"</ul><div class=ct><div class=m>{'تواصلوا معنا' if rtl else 'Talk to us'}</div><div class=v>{'<br>'.join(('<span dir=ltr>'+E(x)+'</span>') if i else E(x) for i,x in enumerate(a['contact'].split(' · ')))}</div></div></div></section>")
    d = 'rtl' if rtl else 'ltr'
    open(f'{OUT}/intro-{lang}.html', 'w').write(f"<!doctype html><html lang={lang} dir={d}><head><meta charset=utf-8><title>Global Link intro</title><style>{ICSS}</style></head><body>{''.join(s)}</body></html>")
deck('en'); deck('ar')
print('built', OUT)
