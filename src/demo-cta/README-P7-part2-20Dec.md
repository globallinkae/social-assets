# P7 part 2 — rework done 20 Dec 2026 (early morning, Dubai)

USE THESE (built only — nothing uploaded, printed or sent):
- **Landing pages v2.1/** — global-link-landing-pages-all-v2.1.zip (74 pages + img/ + contact-php-v2/), README-UPLOAD.txt, QA-REPORT.md.
  Main button "Request a free 20-minute online demo (Microsoft Teams)" → the page's form; WhatsApp second;
  "Our team will confirm a time with you, Monday to Thursday." Form asks industry, staff/children, need,
  meeting type (online demo default / office visit), preferred day (Mon–Thu) and time (10–12 / 12–15).
  No booking link anywhere.
- **Landing pages v2.1/contact.php email layout/** — CONTACT-EMAIL-LAYOUT.md, contact_mail_v2.php (drop-in code),
  contact-email-preview.html (sample email to info@global-link.ae). Installing it = server change → Abrar's OK.
- **Flyers v1.4/** — 8 flyers + services overview EN/AR: CTA band "Request a free 20-minute online demo (Microsoft Teams)",
  "Our team will confirm a time with you, Monday to Thursday.", WhatsApp QR, website and info@global-link.ae.

DO NOT USE (built 19 Dec 22:18 with the retired public booking link {BOOKING_URL}):
- Landing pages v2.0/ · Flyers v1.3/

QA: request-flow check 74 pages 0 problems (self-test catches the old v2.0 pages + 3 injected faults); layout/form
test 74 pages 0; static lint 0; contact_mail_v2.php self-test OK; flyers render 0, Arabic QA 0 (selftest 9/9),
print-qa 0 problems / 9 known warnings. Sources: GitHub globallinkae/social-assets src/lp-qa, src/sales-flyers.
