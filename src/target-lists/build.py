"""Build dist/ from data/*.csv + messages.md.
Outputs: dist/target-clients-all.csv (with draft WhatsApp EN per row) and
dist/Global-Link-Target-Clients-v1.3.xlsx (one sheet per segment + Messages + About).
"""
import csv, os, re, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = pathlib.Path(__file__).parent
DATA = pathlib.Path(os.environ.get("DATA", ROOT / "data"))
DIST = pathlib.Path(os.environ.get("OUT", ROOT / "dist")); DIST.mkdir(parents=True, exist_ok=True)
SEGS = [("nursery", "Nurseries"), ("contracting", "Contracting"), ("manpower", "Manpower"), ("it", "IT companies")]
MSG = (ROOT / "messages.md").read_text(encoding="utf-8")

def block(seg_no, kind):
    sec = re.split(r"\n## ", MSG)[seg_no]
    m = re.search(r"### " + re.escape(kind) + r"\n(.*?)(?=\n### |\n---|\Z)", sec, re.S)
    return m.group(1).strip()

rows_all = []
wb = Workbook(); wb.remove(wb.active)
HDR = ["#", "company", "area", "emirate", "website", "phone", "email", "branches", "notes",
       "source_url", "status", "date_contacted", "reply / next step", "draft_whatsapp_en"]
fill = PatternFill("solid", fgColor="1B3F7A"); white = Font(color="FFFFFF", bold=True)
for i, (seg, title) in enumerate(SEGS, start=1):
    rows = list(csv.DictReader(open(DATA / f"{seg}.csv", encoding="utf-8")))
    wa = block(i, "WhatsApp (EN)")
    ws = wb.create_sheet(title)
    ws.append(HDR)
    for c in ws[1]: c.fill = fill; c.font = white
    for n, r in enumerate(rows, 1):
        draft = wa.replace("{company}", r["company"])
        ws.append([n, r["company"], r["area"], r["emirate"], r["website"], r["phone"], r["email"],
                   r["branches"], r["notes"], r["source_url"], "Not contacted", "", "", draft])
        rows_all.append({**r, "status": "Not contacted", "draft_whatsapp_en": draft})
    widths = [4, 34, 30, 16, 30, 26, 30, 12, 50, 40, 16, 14, 30, 60]
    for col, w in zip("ABCDEFGHIJKLMN", widths): ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(vertical="top", wrap_text=c.column in (9, 14))
    dv = DataValidation(type="list", formula1='"Not contacted,Contacted,Replied,Demo booked,Proposal,Won,Not interested,Do not contact"')
    ws.add_data_validation(dv); dv.add(f"K2:K{len(rows)+1}")
    ws.freeze_panes = "C2"; ws.auto_filter.ref = ws.dimensions

wm = wb.create_sheet("Messages")
wm.append(["segment", "type", "text"])
for c in wm[1]: c.fill = fill; c.font = white
for i, (seg, title) in enumerate(SEGS, start=1):
    for kind in ("WhatsApp (EN)", "WhatsApp (AR)", "Email (EN)"):
        wm.append([title, kind, block(i, kind)])
wm.column_dimensions["A"].width = 14; wm.column_dimensions["B"].width = 16; wm.column_dimensions["C"].width = 110
for row in wm.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(vertical="top", wrap_text=True)
    if row[1].value.endswith("(AR)"): row[2].alignment = Alignment(vertical="top", wrap_text=True, horizontal="right", readingOrder=2)

wa_ = wb.create_sheet("About", 0)
for line in [
    "Global Link · Target client lists v1.1 (9 Dec 2026; message drafts v1.3 20 Dec) — DRAFT, NOT CONTACTED",
    "80 UAE companies: 20 nurseries, 20 contractors, 20 manpower suppliers, 20 IT/security integrators. Abu Dhabi + Al Ain first, then Dubai/Sharjah.",
    "Public business information only (company name, website, published phone/email, area). No named individuals.",
    "Contractor and manpower contacts were checked on the companies' own websites. Most nursery and IT contacts come from directories (see source_url) — confirm on the company site before contacting.",
    "Blank = not found (never guessed). Rows marked 'check' in notes had conflicting sources.",
    "Excluded on purpose: existing clients (CKA, UEC, Eastwinds), Al Falaj, very large chains/groups, web/software agencies (competitors).",
    "Message drafts v1.3 (20 Dec: free 20-minute online demo on Microsoft Teams — reply with a day Monday to Thursday and our team sends the invite; signed 'Global Link team', no booking link; v1.2 18 Dec: UEC figure removed; v1.1 14 Dec: Arabic review): Messages sheet and per-row drafts (EN + AR WhatsApp, EN email per segment). Before 12:00 'Good morning', after 12:00 'Good afternoon' / مساء الخير. Drafts only, nothing sent; honour any 'stop' reply. Older versions of this file (v1.0–v1.2) carry the old first message — DO NOT USE.",
    "Status column has a drop-down: Not contacted / Contacted / Replied / Demo booked / Proposal / Won / Not interested / Do not contact.",
]:
    wa_.append([line])
wa_["A1"].font = Font(bold=True, size=13); wa_.column_dimensions["A"].width = 140

wb.save(DIST / "Global-Link-Target-Clients-v1.3.xlsx")
keys = ["segment", "company", "area", "emirate", "website", "phone", "email", "branches", "source_url", "notes", "status", "draft_whatsapp_en"]
with open(DIST / "target-clients-all.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows_all)
print(len(rows_all), "rows")
