# 20cp · Website flyer W13 (training centres) in the kits — sales follow-up kit v1.20, enquiry SOP v1.11, online demo kit v1.16

27 Dec 2026, services first. Drafts only — nothing sent, nothing printed, nothing live, no account changed. No message text changed.

## What changed
Website flyer **W13 "Websites for training centres"** (item 20co, A4, English front + Arabic back, sample site of the fictional Talewood Training Institute) and the website flyers overview with 13 industries now appear wherever the kits list the website flyers:
- **Sales follow-up kit v1.20:** schools & training centres — W13 "on request, when they ask about a website" in the Attach column / Attachments sheet and the call prep. Their day 5 is unchanged (it already carries the walk-through offer, the Q&A sheet and portal flyer P14). Sequence C day 2, the "Just send me the details" next move and the call prep now say W1–W13 / 13 industries.
- **Enquiry SOP v1.11:** W13 row in the website-flyer table; new rule — a training centre / institute / private school asking for a WEBSITE gets W13 with the websites & portals Q&A sheet, one asking for a SYSTEM gets portal flyer P14 with the schools & training centres Q&A sheet, never both flyers; WEB-FLYER-ADD covers 13 industries; file rule: W1–W12 from folder 20bw, W13 and the 13-industry overview from folder 20co (the overview in 20bw is old).
- **Online demo kit v1.16:** pre-demo checklist (still one page) and recap thanks-web-w name W1–W13 and the SOP v1.11 table.

## Files in this folder
- Global-Link-Sales-Follow-up-Kit-v1.20.pdf (A4, 30 pages), Global-Link-Follow-up-Messages-v1.20.xlsx, sales-follow-up-kit.md
- Global-Link-Enquiry-to-Meeting-SOP-v1.11.pdf (A4, 17 pages), enquiry-to-meeting-sop.md, sop-messages.csv (also in "P8 Enquiry SOP/")
- Global-Link-Online-Demo-Kit-v1.16.pdf (A4, 26 pages), online-demo-kit.md
- QA-REPORT.md

## QA
Sales kit qa.py 0 problems / 0 warnings (273 rows; new check: the W range in sequence C day 2, send-details and call prep matches the flyers in website-flyers/dist; schools W13 on request, never on day 5 — fault test W1–W12 left → caught). qa_flyers.py 0 problems, selftest 24/24 (new: SOP table must list every W flyer, W13/P14 rule, 13 industries, no old W range in the demo kit). cta-lint 0, name-sweep 0. SOP flyer-table page and demo-kit checklist page reviewed visually.

## Old
Sales kit v1.19 (folder 20cm), enquiry SOP v1.10 (folders 20cl / P8), online demo kit v1.15 (folder 20cm) = OLD, do not use.

Sources: GitHub src/sales-kit, src/enquiry-sop, src/online-demo-kit (content.py, qa.py, qa_flyers.py).
