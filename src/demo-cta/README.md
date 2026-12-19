> **SUPERSEDED 19 Dec 22:06 (Abrar): no public booking link. CTA = "Request a free 20-minute online demo (Microsoft Teams) — our team will confirm a time with you, Monday to Thursday"; `{BOOKING_URL}` is retired. Landing pages v2.0 and flyers v1.3 below were built with the old wording — DO NOT USE; they will be redone (P7 rework, claude/priority-queue-19dec.md).**

# P7 · every call to action → "Book a free 20-minute online demo (Microsoft Teams)"

Abrar 19 Dec: sales by online meetings first; booking through Microsoft Bookings + Teams. The real link does not exist yet, so every file uses the placeholder `{BOOKING_URL}`.

## Part 1 (19 Dec, done)
- `p7_messages.py` (run once, idempotent): target-list first-message drafts sets 1–5 (`src/target-lists*/messages.md`) — every demo / call ask now reads "a 20-minute online demo on Microsoft Teams" + a line "Book a time that suits you: {BOOKING_URL}" (AR: «احجزوا الوقت المناسب لكم من هنا: {BOOKING_URL}»); "next week, online or at your office/nursery/…" removed. Sales follow-up kit → **v1.5** (`src/sales-kit`): sequence A day 2 (all 27 segments, EN + AR), day-5 email closing line, sequence B day 2, objection "Just send me the details", status "Demo booked", demo-call prep line.
- `signature.py` → `dist/email-signature-{en,ar}.{html,txt}` + `email-signature-preview.html` (EN, AR, bilingual; legal name stays Global Link International LLC).
- QA: `src/sales-kit/qa.py` 0 problems / 0 warnings (allows {BOOKING_URL}, "Microsoft", "Teams"); `src/target-msg-qa/qa.py` 0 / 0, selftest OK.
- Not rebuilt: the target-list xlsx files in OneDrive (their per-row WhatsApp drafts still say "at a time that suits you"); they hold prospect data, so they are rebuilt outside this public repo. Until then, use messages.md.

## Part 2 (19 Dec, done)
- Landing pages bundle **v2.0** (`src/lp-qa/cta_v2.py`, run after bundle.py): 74 pages — main button "Book a free 20-minute online demo (Microsoft Teams)", enquiry form second, header "Book a free demo", form-section booking button, WhatsApp pre-filled text asks for the online demo, floating WhatsApp kept. While the link is the placeholder the buttons scroll to the form. QA: lint 0, check.js 0, check_book.js 0 (placeholder mode and test-link mode). dist/global-link-landing-pages-all-v2.0.zip.
- Flyers **v1.3** (`src/sales-flyers`): CTA band → online demo on Teams; QR stays WhatsApp until the link exists (constant BOOKING switches it). render 0, print-qa 0 problems.

## Files carrying {BOOKING_URL} (fill in one pass)
- src/online-demo-kit/content.py (constant BOOKING) → its dist PDF / md / csv
- src/sales-kit/content.py → dist v1.5 PDF / xlsx / md / csv
- src/target-lists, -2, -3, -4, -5 / messages.md
- src/demo-cta/signature.py (constant B) → dist/email-signature-*
- src/lp-qa/cta_v2.py (constant BOOKING / env BOOKING_URL) → all 74 landing pages (var B in the booking script at the end of <body>) → dist v2.0 zip
- src/sales-flyers/content.py (constant BOOKING) → QR codes on the 8 flyers + overview (switch from WhatsApp when the link is https)
