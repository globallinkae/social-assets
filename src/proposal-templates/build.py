#!/usr/bin/env python3
"""Build Global Link proposal templates.

python3 build.py            -> templates/*.md, dist/price-list.csv, dist/price-list.json, out/book.html
node pdf.js                 -> dist/Global-Link-Proposal-Templates-v1.2.pdf
"""
import csv, json, html, os, base64, pathlib
from services import T, PRICE_LINES, COMMON_EXCLUDED, PROOF, COMPANY, LICENCE

HERE = pathlib.Path(__file__).parent
(HERE / "templates").mkdir(exist_ok=True)
(HERE / "dist").mkdir(exist_ok=True)
(HERE / "out").mkdir(exist_ok=True)

LINES = {l[0]: dict(zip(["code", "group", "portal_section", "name", "unit", "list_price_aed", "floor_price_aed",
                          "price_status", "suggested", "note"], l)) for l in PRICE_LINES}
for t in T:
    for c in t["lines"]:
        assert c in LINES, (t["code"], c)

AR = {"summary": "ملخص", "scope": "نطاق العمل", "price": "الأسعار", "timeline": "الجدول الزمني",
      "payment": "شروط الدفع", "after": "الدعم بعد التسليم", "excluded": "خارج نطاق العمل",
      "why": "لماذا جلوبال لينك", "next": "الخطوات التالية"}

TERMS = [
    "Prices are in UAE dirhams (AED). {{vat_line}}",
    "This proposal is valid until {{valid_until}}.",
    "Work starts when the first payment is received and we have your content and access.",
    "You own your content, data and domain. Global Link keeps the rights to its own software framework; you receive a licence to use the system for your business.",
    "Changes outside the scope above are quoted in writing before any work starts.",
    "Full terms are in the service agreement that accompanies this proposal.",
]
NEXT = ["Reply to confirm the option you prefer (WhatsApp or email).",
        "We send the service agreement and the first invoice.",
        "Kick-off call within 2 working days of payment."]

def excluded(t):
    return t["excluded"] + ([] if t["no_common"] else COMMON_EXCLUDED)

# ------------------------------------------------------------------ markdown templates
def md(t):
    o = [f"# {t['title']}", "",
         "Proposal {{proposal_no}} · {{date}} · prepared for {{client_company}} ({{client_contact}})", "",
         f"## Summary · {AR['summary']}", t["intro"], "",
         f"## Scope of work · {AR['scope']}"] + [f"- {s}" for s in t["scope"]] + ["",
         f"## Options and price · {AR['price']}", "| Option | What is included | Price |", "|---|---|---|"]
    o += [f"| {a} | {b} | {c} |" for a, b, c in t["options"]]
    o += ["", f"## Timeline · {AR['timeline']}", t["timeline"], "",
          f"## Payment · {AR['payment']}", t["payment"], ""]
    if t["after"]:
        o += [f"## After delivery · {AR['after']}"] + [f"- {s}" for s in t["after"]] + [""]
    ex = excluded(t)
    if ex:
        o += [f"## Not included · {AR['excluded']}"] + [f"- {s}" for s in ex] + [""]
    o += [f"## Why Global Link · {AR['why']}", PROOF[t["proof"]], "",
          f"## Next steps · {AR['next']}"] + [f"{i}. {s}" for i, s in enumerate(NEXT, 1)] + ["",
          "## Terms"] + [f"- {s}" for s in TERMS] + ["",
          "---", "Price-list lines: " + ", ".join(t["lines"]), ""]
    return "\n".join(o)

for t in T:
    (HERE / "templates" / f"{t['code']}.md").write_text(md(t), encoding="utf-8")

# ------------------------------------------------------------------ price list
cols = ["code", "group", "portal_section", "name", "unit", "list_price_aed", "floor_price_aed",
        "price_status", "suggested", "note", "template"]
tmpl_of = {}
for t in T:
    for c in t["lines"]:
        tmpl_of.setdefault(c, t["code"])
with open(HERE / "dist" / "price-list.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for l in PRICE_LINES:
        d = LINES[l[0]]
        w.writerow([d["code"], d["group"], d["portal_section"], d["name"], d["unit"],
                    "" if d["list_price_aed"] is None else d["list_price_aed"],
                    "" if d["floor_price_aed"] is None else d["floor_price_aed"],
                    d["price_status"], d["suggested"], d["note"], tmpl_of.get(d["code"], "")])
json.dump({"version": "1.0", "date": "2026-12-09", "currency": "AED",
           "lines": [dict(LINES[l[0]], template=tmpl_of.get(l[0], "")) for l in PRICE_LINES],
           "templates": [{k: t[k] for k in ("code", "title", "group", "intro", "scope", "options", "timeline", "payment", "after", "proof", "lines")}
                         | {"excluded": excluded(t)} for t in T]},
          open(HERE / "dist" / "price-list.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ------------------------------------------------------------------ review book (HTML -> PDF)
e = html.escape
FONT = os.environ.get("ARFONT", "")
LATFONT = os.environ.get("LATFONT", "")  # @fontsource/inter files dir (v1.1): embedded so the PDF gets TrueType fonts, not Type 3 from the system's CFF Inter
def font_face():
    out = ""
    for wgt in (400, 600, 700, 800):
        p = pathlib.Path(LATFONT) / f"inter-latin-{wgt}-normal.woff2"
        if p.exists():
            b64 = base64.b64encode(p.read_bytes()).decode()
            out += "@font-face{font-family:'Inter';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2');}" % (wgt, b64)
            if wgt == 700:
                out += "@font-face{font-family:'Inter Display';font-weight:700;src:url(data:font/woff2;base64,%s) format('woff2');}" % b64
    for wgt in (400, 600):
        p = pathlib.Path(FONT) / f"ibm-plex-sans-arabic-arabic-{wgt}-normal.woff2"
        if p.exists():
            out += ("@font-face{font-family:'Plex Arabic';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2');}"
                    % (wgt, base64.b64encode(p.read_bytes()).decode()))
    return out
logo = base64.b64encode((HERE.parent / "ads-month1/lp/img/logo.png").read_bytes()).decode()

STATUS = {"agreed": ("Agreed 8 Dec", "ok"), "sales-plan": ("Sales Plan - confirm", "sp"),
          "guidance": ("5 Nov guidance - confirm", "gd"), "suggested": ("Suggestion - set price", "sg")}

def money(v):
    return "—" if v is None else ("Free" if v == 0 else f"{v:,}")

def price_cell(p):
    if "[" in p:
        return f'<span class="ph">{e(p)}</span>'
    return e(p)

CSS = """
@page{size:A4;margin:14mm 16mm 16mm}
*{box-sizing:border-box}
body{margin:0;font-family:Inter,'Plex Arabic',sans-serif;color:#1B2333;font-size:10.5pt;line-height:1.45}
.ar{font-family:'Plex Arabic',sans-serif;direction:rtl;font-weight:600;color:#5B2EE0;font-size:10pt}
.page{page-break-after:always;background:#fff}
h2{break-after:avoid}tr,li,.note,.intro,.two{break-inside:avoid}
.page:last-child{page-break-after:auto}
.hd{display:flex;align-items:center;gap:10px;border-bottom:2px solid #0B1330;padding-bottom:8px;margin-bottom:14px}
.hd img{width:30px;height:30px;border-radius:6px}
.hd .co{font-weight:700;color:#0B1330;font-size:11pt}
.hd .meta{margin-left:auto;text-align:right;font-size:8.5pt;color:#5B6478}
.grp{font-size:8.5pt;letter-spacing:.08em;text-transform:uppercase;color:#5B2EE0;font-weight:700}
h1{font-family:'Inter Display',Inter,sans-serif;font-size:21pt;margin:2px 0 4px;color:#0B1330;line-height:1.15}
.for{color:#5B6478;font-size:9.5pt;margin-bottom:10px}
.intro{background:#F6F7FB;border-left:4px solid #22D3EE;padding:9px 12px;margin:0 0 10px;font-size:11pt}
h2{font-size:11.5pt;margin:12px 0 4px;color:#0B1330;display:flex;justify-content:space-between;align-items:baseline;border-bottom:1px solid #E5E8F0;padding-bottom:2px}
ul,ol{margin:2px 0 0;padding-left:18px}li{margin:1px 0}
table{width:100%;border-collapse:collapse;margin-top:4px;font-size:9.8pt}
th{background:#0B1330;color:#fff;text-align:left;padding:5px 8px;font-weight:600}
td{padding:5px 8px;border-bottom:1px solid #E5E8F0;vertical-align:top}
td.pr{white-space:nowrap;font-weight:700;text-align:right}
.ph{background:#FFF7E6;border:1px dashed #F5B82E;padding:0 4px;border-radius:3px;color:#8a5a00}
.two{display:grid;grid-template-columns:1fr 1fr;gap:0 18px}
.terms{font-size:8.6pt;color:#5B6478}
.note{margin-top:12px;border:1.5px solid #F5B82E;background:#FFF7E6;border-radius:6px;padding:7px 10px;font-size:8.6pt}
.note b{color:#8a5a00}
.ft{display:none;font-size:7.8pt;color:#8A93A6;display:flex;justify-content:space-between;border-top:1px solid #E5E8F0;padding-top:4px}
.tag{display:inline-block;font-size:7.6pt;padding:1px 6px;border-radius:10px;font-weight:600;white-space:nowrap}
.ok{background:#DDF7E8;color:#0E6B3A}.sp{background:#E6F0FF;color:#1D4ED8}.gd{background:#EFE9FF;color:#5B2EE0}.sg{background:#FFF1D6;color:#8a5a00}
.cover{background:#0B1330;color:#fff;display:flex;flex-direction:column;justify-content:center;height:265mm;padding:0 14mm;border-radius:8px}
.cover h1{color:#fff;font-size:34pt}.cover .sub{color:#C9D0E6;font-size:13pt;max-width:140mm}
.cover .bar{width:60px;height:5px;background:#22D3EE;margin:18px 0}
.small td,.small th{font-size:8.4pt;padding:3px 6px}
"""

def header(t=None):
    meta = "Proposal {{proposal_no}}<br>{{date}}" if t else "Internal · for Abrar"
    return (f'<div class="hd"><img src="data:image/png;base64,{logo}"><div class="co">Global Link</div>'
            f'<div class="meta">{meta}</div></div>')

def footer(n, label):
    return f'<div class="ft"><span>{e(COMPANY)} · {e(LICENCE)} · Abu Dhabi, UAE · global-link.ae</span><span>{e(label)} · {n}</span></div>'

def h2(en, key):
    return f'<h2><span>{e(en)}</span><span class="ar">{AR[key]}</span></h2>'

pages = []
pages.append(f"""<div class="page cover"><img src="data:image/png;base64,{logo}" style="width:64px;border-radius:12px">
<div class="bar"></div><h1>Proposal templates</h1>
<div class="sub">One template per service in the Sales Plan service list ({len(T)} templates, {len(PRICE_LINES)} price-list lines), with the prices agreed on 8 Dec 2026. Draft v1.2 · 22 Dec 2026 (v1.0 9 Dec; v1.1 print fonts; v1.2 legal name and licence) · for review, not sent to anyone.</div>
<div style="margin-top:40mm;font-size:9pt;color:#8A93A6">Legal name on templates: {e(COMPANY)}, Abu Dhabi {e(LICENCE)} (updated 22 Dec 2026).</div></div>""")

# how-to + price list page(s)
rows = "".join(
    f"<tr><td><b>{e(d['code'])}</b></td><td>{e(d['name'])}</td><td>{e(d['portal_section'])}</td><td>{e(d['unit'])}</td>"
    f"<td class='pr'>{money(d['list_price_aed'])}</td><td class='pr'>{money(d['floor_price_aed'])}</td>"
    f"<td><span class='tag {STATUS[d['price_status']][1]}'>{STATUS[d['price_status']][0]}</span>"
    f"{'<br>' + e(d['suggested']) if d['suggested'] else ''}</td></tr>"
    for d in (LINES[l[0]] for l in PRICE_LINES))
pages.append(f"""<div class="page">{header()}<div class="grp">For Abrar</div><h1>Price list and how to use it</h1>
<ul>
<li><b>Green</b> = agreed by you on 8 Dec (websites, one-page, hosting, free first-year updates, optional AED 500/month plan).</li>
<li><b>Blue</b> = written in the Sales Plan but not confirmed yet. <b>Purple</b> = rough floor discussed 5 Nov. <b>Amber</b> = my suggestion only: list price left empty for you to set.</li>
<li>In the templates, <span class="ph">[price]</span> marks a price you still need to set; <code>{{{{…}}}}</code> fields are filled by the proposal builder.</li>
<li>Payment: websites 50/50; systems 40/40/20; discount at most 10%, only for full upfront or a 12-month plan (cut scope, not price).</li>
<li>Files: <code>dist/price-list.csv</code> (opens in Excel; one row per portal price-list item), <code>dist/price-list.json</code>, <code>templates/*.md</code> (text to paste into the proposal builder).</li>
</ul>
<table class="small"><tr><th>Code</th><th>Item</th><th>Portal section</th><th>Unit</th><th>List AED</th><th>Lowest AED</th><th>Status</th></tr>{rows}</table>
{footer(2, 'Price list')}</div>""")

for i, t in enumerate(T, 3):
    opts = "".join(f"<tr><td><b>{e(a)}</b></td><td>{e(b)}</td><td class='pr'>{price_cell(c)}</td></tr>" for a, b, c in t["options"])
    after = (h2("After delivery", "after") + "<ul>" + "".join(f"<li>{e(s)}</li>" for s in t["after"]) + "</ul>") if t["after"] else ""
    ex = excluded(t)
    exh = (h2("Not included", "excluded") + "<ul>" + "".join(f"<li>{e(s)}</li>" for s in ex) + "</ul>") if ex else ""
    note = "".join(
        f"<div>{e(c)} · {e(LINES[c]['name'])}: list {money(LINES[c]['list_price_aed'])} / lowest {money(LINES[c]['floor_price_aed'])} "
        f"<span class='tag {STATUS[LINES[c]['price_status']][1]}'>{STATUS[LINES[c]['price_status']][0]}</span>"
        f"{' · suggested ' + e(LINES[c]['suggested']) if LINES[c]['suggested'] else ''}</div>" for c in t["lines"])
    pages.append(f"""<div class="page">{header(t)}<div class="grp">{e(t['group'])}</div><h1>{e(t['title'])}</h1>
<div class="for">Prepared for {{{{client_company}}}} · {{{{client_contact}}}} · valid until {{{{valid_until}}}}</div>
<div class="intro">{e(t['intro'])}</div>
{h2('Scope of work', 'scope')}<ul>{''.join(f'<li>{e(s)}</li>' for s in t['scope'])}</ul>
{h2('Options and price', 'price')}<table><tr><th>Option</th><th>What is included</th><th style="text-align:right">Price</th></tr>{opts}</table>
<div class="two"><div>{h2('Timeline', 'timeline')}<div>{e(t['timeline'])}</div></div><div>{h2('Payment', 'payment')}<div>{e(t['payment'])}</div></div></div>
{after}{exh}
{h2('Why Global Link', 'why')}<div>{e(PROOF[t['proof']])}</div>
<div class="two"><div>{h2('Next steps', 'next')}<ol>{''.join(f'<li>{e(s)}</li>' for s in NEXT)}</ol></div>
<div class="terms">{h2('Terms', 'summary').replace(AR['summary'], 'الشروط')}<ul>{''.join(f'<li>{e(s)}</li>' for s in TERMS)}</ul></div></div>
<div class="note"><b>Review note (not part of the proposal):</b>{note}</div>
{footer(i, t['code'])}</div>""")

doc = f"<!doctype html><html><head><meta charset='utf-8'><style>{font_face()}{CSS}</style></head><body>{''.join(pages)}</body></html>"
(HERE / "out" / "book.html").write_text(doc, encoding="utf-8")
print(f"{len(T)} templates, {len(PRICE_LINES)} price lines -> templates/, dist/, out/book.html")
