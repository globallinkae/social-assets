# Sales follow-up kit (phase 2 item 16)

Internal sales kit for Global Link: follow-up sequences, objection answers, demo-call script, discovery questions and a quote-to-close checklist, in English and Arabic. **Drafts only — nothing has been sent to anyone.** No prospect data and no prices in this folder (only "one-page website from AED 2,500").

- `content.py` — all copy (EN + AR): ground rules, status flow, sequence A (no reply; day 2/5/10 × 22 segments), sequence B (after demo; day 0/2/5/10), sequence C (inbound website enquiries), 10 objection answers, 12 discovery questions, 20-minute demo script + what to show per segment, quote-to-close checklist, review notes.
- `build.py` — builds `dist/`: `Global-Link-Sales-Follow-up-Kit-v1.1.pdf` (17 A4 pages), `sales-follow-up-kit.md` (every message written out), `Global-Link-Follow-up-Messages-v1.1.xlsx` (Messages sheet, 216 rows, filterable + Objections / Discovery / Demo script / Close checklist / Check before use), `follow-up-messages.csv`.
- `render.js` — Playwright A4 PDF with page numbers; fails on broken images or script errors.

Rebuild: `pip install openpyxl && python3 build.py` (fonts from ../website-demos/fonts, logo from ../sales-flyers/img).
Day-0 messages live in ../target-lists/messages.md and ../target-lists-2/messages.md. Proposal template codes refer to ../proposal-templates/.

- `qa.py` — QA after build: placeholders (allowed set, EN = AR), prices (only AED 2,500), Rs, Al Falaj, Arabic brand spelling, client names in cold messages, Urdu/Persian letters, Latin punctuation / words in Arabic, WhatsApp length, segment fields, proposal template codes, day-0 sources, csv row count → `dist/QA-REPORT.md` (exit 1 on problems).

## v1.1 (14 Dec 2026, phase 2 item 20t)
- Sequence A extended from 10 to **22 segments**: + set 3 (auto garages, interior fit-out, events & exhibitions, security services, laundry & dry cleaning, car rental) and set 4 (AC & MEP maintenance, pest control, travel agencies, pharmacies, printing & signage, accounting & audit firms) — topic, day-5 offer (EN + AR, email subject), demo path and proposal template per segment, matching the first messages in ../target-lists-3 and ../target-lists-4 and the set-3/4 landing pages.
- Arabic review pass: 9 wording fixes (e.g. «وتلخيصاً لما اتفقنا عليه», «في موعد أقصاه {date}», «يستغرق معظم وقت فريقكم», «كشف دوام» used consistently).
- Fixed template code SYS-CARE → CARE; day-0 note now points to the right target-list folder for every set; file names follow VERSION.
- Rebuild: `python3 build.py && python3 qa.py` (QA: 0 problems, 0 warnings).
