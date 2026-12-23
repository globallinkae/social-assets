# AI timesheet reading & payroll — buyer questions answered (item 20bi, 23 Dec 2026)

Client-facing 2-page A4 sheet, EN + AR, with 13 straight answers buyers ask about AI reading of handwritten
timesheet packs and the payroll flow behind it. Use it:
- as the "something useful" in the sales follow-up kit (day 5) for contracting / manpower / cleaning segments,
- as the leave-behind after the AI reading + payroll online demo (attach with the same-day recap),
- as the reply to "send me the details" before a demo.

Files: `dist/Global-Link-AI-Timesheet-Reading-QA-EN.pdf` / `-AR.pdf` (+ `.md` text for email or WhatsApp).
Build: `pip install qrcode`, then `python3 build.py && node ../sales-flyers/render.js $PWD/out $PWD/dist`.

Rules kept:
- Every product statement comes from the verified ai-payroll landing page wording (src/ads-month1/lp.py, portal v2.16.0)
  and the 17 Dec cost-model decision (own Claude API account, or AI usage billed monthly). No prices, no accuracy %,
  no set-up time, no real figures. UEC only as "in daily use at UEC". Screens are SAMPLE screens (invented workers),
  taken from src/sales-flyers/img (ai-pack.jpg, pack-flow.jpg); they are in English on the Arabic sheet too.
- CTA = request flow (19 Dec): "Request a free 20-minute online demo (Microsoft Teams)" + "Our team will confirm a time
  with you, Monday to Thursday."; WhatsApp QR with a pre-filled request. No booking link, no person named, brand only
  (no legal name).
- New sentence not on the landing page (check before use): Q10 "To read a page, its image is sent to the Claude API and
  the result comes back into your portal" — an honest data-flow line; Q13 "You can cover names and ID numbers first".

QA (23 Dec): render 0 problems (no overflow, 2 A4 pages each, no Type 3 fonts), cta-lint 0, name-sweep 0;
all 4 pages reviewed visually.
