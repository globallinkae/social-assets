# Project start checklist — what we need from you (item 20ch, 26 Dec 2026)

Client-facing 2-page A4 tick-box checklist, EN + AR, for company-website and business-portal clients who have said yes
(services first, Abrar 23 Dec). Companion to the "How a project works" sheet (src/project-steps, 20ce).
Page 1: website items (13: five "Needed to start", eight "Can follow") + notes. Page 2: portal items (8: four "Needed to
start", four "Can follow"), sending files safely (no passwords, lists by email in our Excel template), what happens
next (confirm what arrived → test link / first stage → approve and go live), notes, "Send everything to" box with
email / WhatsApp / website and a WhatsApp QR with a ready line.

Use it: attach it to the acceptance reply once the client accepts the quote (or with the proposal for websites / portals),
so the build starts without a long back-and-forth.

Files: `dist/Global-Link-Project-Start-Checklist-EN.pdf` / `-AR.pdf` (+ `.md` text with `- [ ]` boxes for email or WhatsApp).
Build: `pip install qrcode`, then `python3 build.py && node ../sales-flyers/render.js $PWD/out $PWD/dist`.

Rules kept (details in `content.py`):
- Website items = the starter one-page kit client intake (src/starter-onepage/INTAKE.md 1–13, same "needed to start"
  set). Portal items = wording already checked in the 20ce sheet, the websites & portals Q&A (src/services-faq) and
  the delivery & hand-over kit ground rules (src/delivery-kit: one named person signs off each stage; lists imported
  from our Excel template and checked with the client). Nothing new is claimed.
- No passwords asked for (we set hosting up, or the client adds us as a user); no ID numbers, bank details or salaries.
- No prices, payment stages, timings, trial, product or client names; no person named, no "founder"; brand only.
- Not a demo CTA (the client already had the demo): contact box "Send everything to".

QA (26 Dec): render 0 problems (2 A4 pages each, notes box fills the page), no Type 3 fonts; both QR codes decode
(AR at 300 dpi); cta-lint 0, name-sweep 0; all 4 pages reviewed visually.
