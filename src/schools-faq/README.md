# Schools & training centres — buyer questions answered (item 20bz, 25 Dec 2026)

Client-facing 2-page A4 sheet, EN + AR, with 13 straight answers that managers of training centres, institutes,
language / test-prep centres and private schools ask before they move enrolment, attendance, fees and certificates
off spreadsheets, phone calls and WhatsApp. Same pattern and look as the AI timesheet reading (20bi), nursery (20bk)
and websites & portals (20bo) sheets. Use it:
- as the leave-behind after an online demo for a training centre or school (attach with the same-day recap),
- as the reply to "send me the details" before a demo,
- as the "something useful" on day 5 of the sales follow-up kit for "Schools & training centres" (set 2).
Nurseries keep the nursery platform sheet (src/nursery-faq).

Files: `dist/Global-Link-Schools-and-Training-Centres-QA-EN.pdf` / `-AR.pdf` (+ `.md` text for email or WhatsApp).
Build: `pip install qrcode`, then `python3 build.py && node ../sales-flyers/render.js $PWD/out $PWD/dist`.

Rules kept:
- Every product statement comes from already-checked wording: schools & training centres landing page
  (src/industry-lp-2/content.py P['schools-training']: hero, pains, 6 modules, regulator FAQ), the websites & portals
  sheet (Arabic, data safety, Excel / existing system, price fixed in writing and paid in stages, quote within
  24 hours, approved proof names) and the online demo kit ("short online sessions for each team").
- No prices, no paying online (the landing page says "enrol and pay"; the sheet says "enrol" only until payment
  links go live), no set-up time, no hosting location, no backup schedule, no named regulator, no product name.
- Proof: UEC, Eastwinds, CKA Connect only (approved), no figures. Screens = landing-page SAMPLE screens
  (industry-lp-2/img/school.jpg "Sample Training Institute", school-ph.jpg student app; invented people), in English
  on the Arabic sheet too.
- CTA = request flow (19 Dec): "Request a free 20-minute online demo (Microsoft Teams)" + "Our team will confirm a time
  with you, Monday to Thursday."; WhatsApp QR with a pre-filled request. No booking link, no person named, brand only.

Check before use: Q2 says enquiries from the website, calls and WhatsApp are kept in one place "from the first enquiry
to the certificate" (landing-page hero + "Enquiries lost" pain) — confirm the enquiry list is part of the build you
offer; Q11 "connect to what you already use" and Q12 "quote within 24 hours" as in the websites & portals sheet.

QA (25 Dec): render 0 problems (no overflow, 2 A4 pages each, fonts embedded), cta-lint 0, name-sweep 0;
all 4 pages reviewed visually.
