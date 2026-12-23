# Nursery & school platform — buyer questions answered (item 20bk, 23 Dec 2026)

Client-facing 2-page A4 sheet, EN + AR, with 13 straight answers nursery owners and managers ask before they move
off paper registers, WhatsApp groups and fee spreadsheets. Same pattern and look as the AI timesheet reading sheet
(src/ai-reading-faq, item 20bi). Use it:
- as the leave-behind after the nursery & school platform online demo (attach with the same-day recap),
- as the reply to "send me the details" before a demo,
- as the "something useful" on day 5 of the sales follow-up kit for nurseries.

Files: `dist/Global-Link-Nursery-Platform-QA-EN.pdf` / `-AR.pdf` (+ `.md` text for email or WhatsApp).
Build: `pip install qrcode`, then `python3 build.py && node ../sales-flyers/render.js $PWD/out $PWD/dist`.

Rules kept:
- Every product statement comes from already-checked wording: nurseries landing page (src/industry-lp/content.py),
  flyer 05 (src/sales-flyers/content.py), nursery admin time calculator feature lines (src/nursery-calc, 20bf) and the
  online demo kit nursery script answers (WhatsApp, data safety, ADEK / KHDA / EYFS, teachers and technology, price model).
- No prices, no online-payment claim (payment links wait for go-live), no trial offer (Stage 1 waits for a Go Ahead),
  no hosting location, no backup schedule ("confirmed in writing in your proposal"), no product name (trademark not filed).
- CKA Connect only as on the landing page ("powers CKA Connect, the parent and staff platform of a UAE nursery");
  no CKA screen, no CKA figures. Screens are SAMPLE screens (invented nursery and children):
  sales-flyers/img/nursery-sample.jpg (manager dashboard) and industry-lp/img/nursery-tab.jpg (class tablet sign-in);
  they are in English on the Arabic sheet too.
- CTA = request flow (19 Dec): "Request a free 20-minute online demo (Microsoft Teams)" + "Our team will confirm a time
  with you, Monday to Thursday."; WhatsApp QR with a pre-filled request. No booking link, no person named, brand only
  (no legal name).
- Check before use: Q10 "Training takes about 45 minutes per group, and we stay with you in the first week" (from the
  demo kit objection answer — confirm it still holds); Q11 "written proposal within 24 hours" (demo kit promise).

QA (23 Dec): render 0 problems (no overflow, 2 A4 pages each, fonts embedded), cta-lint 0, name-sweep 0;
all 4 pages reviewed visually.
