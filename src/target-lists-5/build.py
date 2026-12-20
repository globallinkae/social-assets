"""Target client lists, set 5 (phase-2 item 20ah).
Prospect data is NOT kept in this public repo: it lives on OneDrive
"Global Link/Work 2026-12 phase 2/20ah Target client lists set 5/data/<segment>.csv".
Usage: DATA=<folder with segment csvs> OUT=<out folder> python3 build.py
Builds Global-Link-Target-Clients-set5-v1.3.xlsx + target-clients-set5-all.csv
from whichever segment CSVs exist (header: segment,company,area,emirate,website,phone,email,branches,source_url,notes).
"""
import csv, os, re, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = pathlib.Path(__file__).parent
DATA = pathlib.Path(os.environ.get("DATA", ROOT / "data"))
OUT = pathlib.Path(os.environ.get("OUT", ROOT / "dist")); OUT.mkdir(parents=True, exist_ok=True)
SEGS = [("engineering", "Engineering consultancies"), ("law", "Law firms"), ("catering", "Catering & kitchens"),
        ("recruitment", "Recruitment agencies"), ("joinery", "Furniture & joinery"), ("vet", "Veterinary clinics")]
MSG = (ROOT / "messages.md").read_text(encoding="utf-8")

def block(seg_no, kind):
    sec = re.split(r"\n## ", MSG)[seg_no]
    m = re.search(r"### " + re.escape(kind) + r"\n(.*?)(?=\n### |\n---|\Z)", sec, re.S)
    return m.group(1).strip()

present = [(i, s, t) for i, (s, t) in enumerate(SEGS, 1) if (DATA / f"{s}.csv").exists()]
rows_all = []
wb = Workbook(); wb.remove(wb.active)
HDR = ["#", "company", "area", "emirate", "website", "phone", "email", "branches", "notes",
       "source_url", "status", "date_contacted", "reply / next step", "draft_whatsapp_en"]
fill = PatternFill("solid", fgColor="1B3F7A"); white = Font(color="FFFFFF", bold=True)
counts = []
for i, seg, title in present:
    rows = list(csv.DictReader(open(DATA / f"{seg}.csv", encoding="utf-8")))
    counts.append(f"{len(rows)} {title.lower()}")
    wa = block(i, "WhatsApp (EN)")
    ws = wb.create_sheet(title); ws.append(HDR)
    for c in ws[1]: c.fill = fill; c.font = white
    for n, r in enumerate(rows, 1):
        draft = wa.replace("{company}", r["company"])
        ws.append([n, r["company"], r["area"], r["emirate"], r["website"], r["phone"], r["email"],
                   r["branches"], r["notes"], r["source_url"], "Not contacted", "", "", draft])
        rows_all.append({**r, "status": "Not contacted", "draft_whatsapp_en": draft})
    for col, w in zip("ABCDEFGHIJKLMN", [4, 34, 30, 16, 30, 26, 30, 12, 50, 40, 16, 14, 30, 60]):
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(vertical="top", wrap_text=c.column in (9, 14))
    dv = DataValidation(type="list", formula1='"Not contacted,Contacted,Replied,Demo booked,Proposal,Won,Not interested,Do not contact"')
    ws.add_data_validation(dv); dv.add(f"K2:K{len(rows)+1}")
    ws.freeze_panes = "C2"; ws.auto_filter.ref = ws.dimensions

wm = wb.create_sheet("Messages"); wm.append(["segment", "type", "text"])
for c in wm[1]: c.fill = fill; c.font = white
for i, (seg, title) in enumerate(SEGS, 1):
    for kind in ("WhatsApp (EN)", "WhatsApp (AR)", "Email (EN)"):
        wm.append([title, kind, block(i, kind)])
wm.column_dimensions["A"].width = 18; wm.column_dimensions["B"].width = 16; wm.column_dimensions["C"].width = 110
for row in wm.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(vertical="top", wrap_text=True)
    if row[1].value.endswith("(AR)"): row[2].alignment = Alignment(vertical="top", wrap_text=True, horizontal="right", readingOrder=2)

ab = wb.create_sheet("About", 0)
missing = [t for s, t in SEGS if not (DATA / f"{s}.csv").exists()]
for line in [
    "Global Link · Target client lists, set 5 — DRAFT, NOT CONTACTED",
    f"{len(rows_all)} UAE companies so far: " + ", ".join(counts) + ". Abu Dhabi + Al Ain first, then Dubai/Sharjah.",
    ("Segments still being researched: " + ", ".join(missing)) if missing else "All 6 segments complete.",
    "Public business information only (company name, website, published phone/email, area). No named individuals.",
    "Most contacts come from directories (see source_url and 'directory — confirm' in notes) — confirm on the company's own site before contacting.",
    "Blank = not found (never guessed). Rows marked 'check' had conflicting sources.",
    "Excluded on purpose: existing clients (CKA, UEC, Eastwinds, LumiTech, Al Ain Community Center), Al Falaj, large chains/groups, government entities, international chains and franchises, international law firms, hospital-run vet groups, large hotel caterers, online marketplaces, web/software agencies.",
    "Message drafts v1.3 (20 Dec: free 20-minute online demo on Microsoft Teams — reply with a day Monday to Thursday and our team sends the invite; signed 'Global Link team', no booking link; v1.2 18 Dec: UEC figure removed; v1.1 14 Dec: Arabic review): Messages sheet and per-row drafts (EN + AR WhatsApp, EN email per segment). Before 12:00 'Good morning', after 12:00 'Good afternoon' / مساء الخير. Drafts only, nothing sent; honour any 'stop' reply. Older versions of this file (v1.0–v1.2) carry the old first message — DO NOT USE.",
    "Status column has a drop-down: Not contacted / Contacted / Replied / Demo booked / Proposal / Won / Not interested / Do not contact.",
]:
    ab.append([line])
ab["A1"].font = Font(bold=True, size=13); ab.column_dimensions["A"].width = 140

wb.save(OUT / "Global-Link-Target-Clients-set5-v1.3.xlsx")
keys = ["segment", "company", "area", "emirate", "website", "phone", "email", "branches", "source_url", "notes", "status", "draft_whatsapp_en"]
with open(OUT / "target-clients-set5-all.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows_all)
print(len(rows_all), "rows;", counts, "missing:", missing)
