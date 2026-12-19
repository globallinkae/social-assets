# P8 · Enquiry-to-meeting SOP (v1.0 · 19 Dec 2026)

Abrar's decision 19 Dec 22:06: no client self-booking. Enquiries arrive at info@global-link.ae (forms, landing pages, WhatsApp, email); the Global Link support team member replies, offers 2 slots, sends the Teams invitation from Abrar's Outlook calendar, updates Abrar and logs it. Online demos Mon–Thu 10:00–15:00; Friday none; Sat/Sun WhatsApp and calls only.

- `content.py` — all text: procedure, calendar rules, slot grid, escalation, privacy, client messages T1–T8 (EN + AR), messages to Abrar U1–U4, Appendix A (calendar/Teams setup checklist = P9). `MESSAGES` and `SLOT_GRID` are reused by the demo kit v1.1.
- `build.py` → dist/enquiry-to-meeting-sop.md, sop-messages.csv, Global-Link-Enquiry-Log-v1.0.xlsx (empty log template: drop-downs, status colours, overdue in red, Summary), out/sop.html
- `render.js` → dist/Global-Link-Enquiry-to-Meeting-SOP-v1.0.pdf (A4, 10 pages)

Build: `python3 build.py && node render.js`. No client data, no prices except "one-page websites from AED 2,500". Nothing sent, nothing live.
