# How a project works — from first enquiry to support (item 20ce, 26 Dec 2026)

Client-facing 2-page A4 sheet, EN + AR, for company-website and business-portal enquiries (services first, Abrar 23 Dec).
Page 1: six steps — enquiry → free 20-minute online demo (Teams) → written quote within 24 hours → set-up and build →
review, training and go-live → support. Page 2: how long it takes (one-page website / company website / business portal),
what we need from you, always in writing, your data stays yours, two screens (public AACC website built by Global Link +
operations portal SAMPLE screen), approved proof names, request-demo CTA + WhatsApp QR.

Use it:
- as the reply to "how does it work?" / "how long does it take?" before a demo (with the websites & portals Q&A sheet),
- after the demo, next to the written quote (what happens once they say yes),
- as a leave-behind for website and portal prospects.

Files: `dist/Global-Link-How-a-Project-Works-EN.pdf` / `-AR.pdf` (+ `.md` text for email or WhatsApp).
Build: `pip install qrcode`, then `python3 build.py && node ../sales-flyers/render.js $PWD/out $PWD/dist`.

Rules kept (details in `content.py`):
- Every statement comes from already-checked wording: online demo kit intro screen 4 "How a project works", the
  websites & portals Q&A sheet (src/services-faq), the enquiry SOP request flow, "built in stages, you test each stage"
  (src/social-jan2027 p05). Nothing new is claimed.
- No prices, AED amounts or payment percentages; no "6–12 weeks" for systems (Q&A wording "a few weeks, scheduled in
  the proposal"); no 60-day bug-fix number (client wording "free after go-live"); no hosting location or backup
  schedule (in writing in the proposal); no trial; no product name; no person named; brand only (no legal name).
- Approved names only (AACC, LumiTech, UEC, Eastwinds, CKA Connect), no figures; no photos of people.
- CTA = request flow (19 Dec): "Request a free 20-minute online demo (Microsoft Teams)" + "Our team will confirm a
  time with you, Monday to Thursday."; no booking link.

Check before use: the timings (same as the websites & portals Q&A: one-page review within a week, larger sites
2–4 weeks, portals a few weeks), "first year of website updates free" and "portal bug fixes free after go-live" —
confirm they match the proposal you send.

QA (26 Dec): render 0 problems (2 A4 pages each, free 47 / 121 px EN, 29 / 87 px AR), cta-lint 0, name-sweep 0;
QR on page 2 decodes (print-qa; its per-page legal-line / QR checks are for flyers and fail on every Q&A sheet the
same way); all 4 pages reviewed visually.
