# Company websites & business portals — buyer questions answered (item 20bo, 24 Dec 2026)

Client-facing 2-page A4 sheet, EN + AR, with 14 straight answers company owners and managers ask before they replace
an old website, start their first one, or move daily work off spreadsheets and paper into a business portal.
Made for Abrar's 23 Dec direction: marketing starts with the services business first (company websites, business
portals and similar custom systems). Same pattern and look as src/ai-reading-faq (20bi) and src/nursery-faq (20bk).

Use it:
- as the leave-behind after a website / portal online demo (attach with the same-day recap),
- as the reply to "send me the details" before a demo (website and portal enquiries),
- as the day-5 "something useful" in the sales follow-up kit for website / systems prospects.

Files: `dist/Global-Link-Websites-and-Portals-QA-EN.pdf` / `-AR.pdf` (+ `.md` text for email or WhatsApp).
Build: `pip install qrcode`, then `python3 build.py && node ../sales-flyers/render.js $PWD/out $PWD/dist`.

Rules kept:
- Every statement comes from already-checked wording: flyers 01 / 02 / 07 (src/sales-flyers/content.py), the online
  demo kit website script + objections (src/online-demo-kit/content.py) and the sales follow-up kit objection answers
  (src/sales-kit/content.py). Nothing new is claimed.
- No prices or AED amounts (public repo; the figure goes in the written quote). No backup schedule, no hosting
  location ("confirmed in writing in your proposal"), no daily-backup promise.
- Approved client names only: websites Al Ain Community Center (Arabic مركز العين المجتمعي) and LumiTech (flyer 02),
  business systems UEC, Eastwinds, CKA Connect. No real figures. Page-1 image = the public AACC home page built by
  Global Link (flyer 02 image); page-2 image = operations portal SAMPLE screen (invented company, flyer 07 image).
- CTA = request flow (19 Dec): "Request a free 20-minute online demo (Microsoft Teams)" + "Our team will confirm a
  time with you, Monday to Thursday."; WhatsApp QR with a pre-filled request. No booking link, no person named,
  brand only (no legal name).
- Check before use: Q3 timings (one-page review within a week, larger sites 2–4 weeks, portals a few weeks) and
  Q8 (first year of updates free; portal bug fixes free after go-live) — from flyers 01/02 and the sales kit; confirm
  they still hold with the current workload and the proposal templates.

QA (24 Dec): render 0 problems (no overflow, 2 A4 pages each, fonts embedded), cta-lint 0, name-sweep 0;
all 4 pages reviewed visually (AR: AACC written in Arabic to avoid mixed-direction word order).
