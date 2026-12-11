# Sales follow-up kit (phase 2 item 16)

Internal sales kit for Global Link: follow-up sequences, objection answers, demo-call script, discovery questions and a quote-to-close checklist, in English and Arabic. **Drafts only — nothing has been sent to anyone.** No prospect data and no prices in this folder (only "one-page website from AED 2,500").

- `content.py` — all copy (EN + AR): ground rules, status flow, sequence A (no reply; day 2/5/10 × 10 segments), sequence B (after demo; day 0/2/5/10), sequence C (inbound website enquiries), 10 objection answers, 12 discovery questions, 20-minute demo script + what to show per segment, quote-to-close checklist, review notes.
- `build.py` — builds `dist/`: `Global-Link-Sales-Follow-up-Kit-v1.0.pdf` (14 A4 pages), `sales-follow-up-kit.md` (every message written out), `Global-Link-Follow-up-Messages-v1.0.xlsx` (Messages sheet, 108 rows, filterable + Objections / Discovery / Demo script / Close checklist / Check before use), `follow-up-messages.csv`.
- `render.js` — Playwright A4 PDF with page numbers; fails on broken images or script errors.

Rebuild: `pip install openpyxl && python3 build.py` (fonts from ../website-demos/fonts, logo from ../sales-flyers/img).
Day-0 messages live in ../target-lists/messages.md and ../target-lists-2/messages.md. Proposal template codes refer to ../proposal-templates/.
