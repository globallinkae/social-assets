# P6 · Online demo kit (v1.1 · 19 Dec 2026)

v1.1 (P6b, Abrar 22:06 / 22:09 / 22:12): no public booking link. Every call to action: "Request a free 20-minute online demo (Microsoft Teams) — our team will confirm a time with you, Monday to Thursday." Before the call the Global Link support team sends the scheduling messages, imported from ../enquiry-sop/content.py (P8 SOP): enquiry reply with the private Bookings link `{PRIVATE_BOOKING_LINK}` (Route A) or 2 slots (Route B), confirmation with the Teams link, reminder, no-show, Sat/Sun WhatsApp reply. After the call Abrar sends the recap and the day-2 / day-5 follow-ups (no booking link). `{BOOKING_URL}` is gone.

## What is in dist/
- `Global-Link-Online-Demo-Kit-v1.1.pdf` (A4, 15 pages): ground rules, demo flow, one-page pre-demo checklist, three 20-minute scripts (nursery & school platform, AI document reading & payroll, business website: pain questions EN + AR, tabs to open, what to show in order, proof line, objections EN + AR, close), messages, check-before-use list.
- `online-demo-kit.md`: the same content as Markdown. `demo-messages.csv`: all messages (WhatsApp + email, EN + AR).
- Messages: support team — enquiry reply (Bookings link / 2 slots), confirmation, reminder, no-show, weekend reply; Abrar — same-day thank-you + recap + next step, proposal follow-up day 2 and day 5.
- 5-screen intro to share at the start of the call: `Global-Link-Intro-EN.pdf` / `-AR.pdf` (16:9) and `intro-en-1..5.png` / `intro-ar-1..5.png` (1920 × 1080): who we are, what we offer (sample screens), trusted by (approved client names, no figures), how a project works, next step.

## Build
`sh make.sh` (Python 3 + Pillow, Node + Playwright). Fonts from ../website-demos/fonts (OFL); sample screens from ../industry-lp/img and ../website-demos/shots (invented data only).

## Rules followed
No prices except "one-page websites from AED 2,500"; no client figures; sample screens only; approved client names only (17 Dec list); legal name Global Link International LLC; Arabic checked by Claude (MSA). Nothing sent, nothing uploaded to any server.

## v1.3 (21 Dec 2026, item 20be)
The AI document reading & payroll script now uses the payroll time calculator (../payroll-calc, item 20bd): tab list, minutes 2–5 "Discover + their numbers" (type the client's own numbers in with them; estimate, not a quote; no AED value unless they give an office-hour cost), close step (reload the calculator before you stop sharing), pre-demo checklist line (calculator open and reloaded), same-day recap note (hours-saved estimate in {what}). PDF `Global-Link-Online-Demo-Kit-v1.3.pdf` (15 pages; checklist still one page). v1.2 and older PDFs = DO NOT USE.

## v1.4 (23 Dec 2026, item 20bg)
The nursery & school platform script now uses the nursery admin time calculator (../nursery-calc, item 20bf): tab list, minutes 2–5 "Discover + their numbers" (type the nursery's own children, days, minutes per report / notice / invoice / observation and staff-payroll hours in with them; estimate, not a quote; no AED value unless they give a staff-hour cost), close step (reload the calculator before you stop sharing), pre-demo checklist line (calculator open and reloaded), same-day recap note (staff hours saved in {what}). Legal name Global Link Technology Solutions L.L.C – S.P.C (22 Dec). PDF `Global-Link-Online-Demo-Kit-v1.4.pdf` (15 pages; checklist still one page). v1.3 and older PDFs = DO NOT USE.

## v1.5 (23 Dec 2026, item 20bj)
The AI document reading & payroll script uses the buyer Q&A sheet (../ai-reading-faq, item 20bi, 2 A4 pages EN / AR): pre-demo checklist line (PDF ready to attach), close step (promise it with the recap so others at the company can read the answers), same-day recap note (attach it in their language). PDF `Global-Link-Online-Demo-Kit-v1.5.pdf` (15 pages; checklist still one page). v1.4 and older PDFs = DO NOT USE.

## v1.6 (23 Dec 2026, item 20bl)
The nursery & school platform script uses the nursery buyer Q&A sheet (../nursery-faq, item 20bk, 2 A4 pages EN / AR): pre-demo checklist line (PDF ready to attach), close step (promise it with the recap so the owner and other managers can read the answers), same-day recap note (attach it in their language). PDF footer now shows the right version. PDF `Global-Link-Online-Demo-Kit-v1.6.pdf` (15 pages; checklist still one page). v1.5 and older PDFs = DO NOT USE.

## v1.7 (23 Dec 2026, item 20bm)
Two same-day recap versions (WhatsApp + email, EN + AR) that carry one line about the attached buyer Q&A sheet: AI reading + payroll (../ai-reading-faq, 20bi) and nursery & school platform (../nursery-faq, 20bk); built from the general recap in content.py (`QA_SHEETS`, `_with_sheet`). Email: attach the PDF in their language; WhatsApp: send the PDF as a document straight after the recap. The general recap stays for websites. PDF `Global-Link-Online-Demo-Kit-v1.7.pdf` (17 pages; checklist still one page). v1.6 and older PDFs = DO NOT USE.

## v1.8 (24 Dec 2026, item 20bp)
Services first (Abrar, 23 Dec 21:34). The website script now also covers business-portal enquiries and uses the company websites & business portals buyer Q&A sheet (../services-faq, item 20bo, 2 A4 pages EN / AR): pre-demo checklist line (PDF ready to attach), close step (promise it with the recap), and a third same-day recap version "thanks-web" (WhatsApp + email, EN + AR) that carries the sheet line. Script note and audience line updated from "side service" to the 23 Dec direction. PDF `Global-Link-Online-Demo-Kit-v1.8.pdf` (18 pages; checklist still one page). v1.7 and older PDFs = DO NOT USE.

## v1.9 (24 Dec 2026, item 20bv)
Services first: business-portal demos also send the industry's one-page portal flyer (../portal-flyers, items 20bq / 20br / 20bt: P1–P13, A4, English front + Arabic back) or, for any other industry, the portal flyers overview sheet (EN or AR). Pre-demo checklist line (still one page), website & portal script close, and two new same-day recap versions (WhatsApp + email, EN + AR): `thanks-portal` (Q&A sheet + industry flyer) and `thanks-portal-o` (Q&A sheet + overview), built from the websites & portals recap (`PORTAL_RECAPS`, `_with_flyer` in content.py). Industry table and files come from ../enquiry-sop/content.py `PORTAL_FLYERS` (SOP v1.4), same files as the sales kit v1.12. Check: `python3 qa_flyers.py` (0 problems; `--selftest` 4/4 faults caught). PDF `Global-Link-Online-Demo-Kit-v1.9.pdf` (21 pages). v1.8 and older PDFs = DO NOT USE.

## v1.10 (25 Dec 2026, item 20by)
Services first: company-website demos also send the industry's one-page website flyer (../website-flyers, item 20bw: W1–W12, A4, English front + Arabic back, fictional sample sites) or, for any other industry, the website flyers overview sheet (EN or AR). Pre-demo checklist line (still one page), website script close, two new same-day recap versions (WhatsApp + email, EN + AR): `thanks-web-w` and `thanks-web-o` (`WEB_RECAPS`, `_with_web_flyer`). Table and files from ../enquiry-sop/content.py `WEBSITE_FLYERS` (SOP v1.5), same files as the sales kit v1.13. Check: `python3 qa_flyers.py` (0 problems; `--selftest` 7/7). PDF `Global-Link-Online-Demo-Kit-v1.10.pdf`. v1.9 and older PDFs = DO NOT USE.

## v1.11 (25 Dec 2026, item 20cb)
Training centres, institutes and schools get the schools & training centres buyer Q&A sheet (../schools-faq, item 20bz, 2 A4 pages EN / AR) instead of the nursery sheet: pre-demo checklist (nursery & school line, still one page), nursery & school script close, general recap note, new same-day recap version `thanks-school` in `QA_SHEETS` (no calculator). Topic wording identical to the sales kit v1.14 day 5 and the SOP v1.6 row. Check: `python3 qa_flyers.py` (0 problems; `--selftest` 9/9). PDF `Global-Link-Online-Demo-Kit-v1.11.pdf`. v1.10 and older PDFs = DO NOT USE.

## v1.12 (26 Dec 2026, item 20cd)
Schools & training centres demos also send portal flyer P14 (../portal-flyers, item 20cc): pre-demo checklist nursery & school line (still one page), nursery & school script close, recap `thanks-school` gets one more line (WhatsApp + email, EN + AR; `SCHOOL_FLYER`, file taken from the SOP v1.7 table) and the flyer goes after the Q&A sheet. Portal flyer range P1–P14. `python3 qa_flyers.py` 0 problems; `--selftest` 11/11 (new: AR flyer line removed from thanks-school, P14 row removed from the SOP table). PDF `Global-Link-Online-Demo-Kit-v1.12.pdf` (24 pages); v1.11 = DO NOT USE.

## v1.13 (26 Dec 2026, item 20cg)
How a project works sheet (../project-steps, item 20ce, 2 A4 pages EN / AR) for company websites and business portals: pre-demo checklist website line (still one page), website & portal script ("How it works" step, close, "How long does it take?" answer with the sheet's timings), and a new Abrar message `proposal-web` (WhatsApp + email, EN + AR, straight before `fu2`) that sends the sheet with the proposal. `HOW_EN` / `HOW_AR` / `HOW_LINE_EN` / `HOW_LINE_AR` identical to the sales kit v1.16; SOP v1.8 `HOW_SHEET` / HOW-ADD. qa_flyers.py: 0 problems, selftest 14/14.

## v1.14 (26 Dec 2026, item 20cj)
Project start checklist (../project-intake, item 20ch, 2 A4 pages EN / AR, tick boxes) for company websites and business portals on the written yes: new Abrar message `accept-web` (WhatsApp + email, EN + AR, straight after `fu5`) with the service agreement, first invoice, checklist line and no-passwords line; website & portal script close says what happens on a yes. `START_EN` / `START_AR` / `START_LINE_EN` / `START_LINE_AR` identical to the sales kit v1.17; SOP v1.9 step 8 / `U3` / START-ADD. qa_flyers.py: 0 problems, selftest 19/19. PDF `Global-Link-Online-Demo-Kit-v1.14.pdf` (26 pages); v1.13 = DO NOT USE.

## v1.15 (27 Dec 2026, item 20cm)
Kick-off call (../delivery-kit v1.2 part 0, item 20ck; enquiry SOP v1.10 step 9, item 20cl) named in the written-yes message `accept-web`: WhatsApp EN + AR one sentence (`KICK_WA_EN` / `KICK_WA_AR`: after the first payment our team books a short kick-off call on Microsoft Teams), email EN + AR (`KICK_MAIL_EN` / `KICK_MAIL_AR`: 30 minutes for a website, 45 for a business portal, Monday to Thursday, test-version date and the one approver agreed on the call — replaces "we will confirm the kick-off date"). When line names SOP step 9 / kick-invite; website & portal script close says who books it. Lines identical to the sales kit v1.19. qa_flyers.py: 0 problems, selftest 22/22. PDF `Global-Link-Online-Demo-Kit-v1.15.pdf` (26 pages); v1.14 = DO NOT USE.

## v1.16 (27 Dec 2026, item 20cp)
Pre-demo checklist and recap thanks-web-w name website flyers W1–W13 (W13 training centres, item 20co) and the enquiry SOP v1.11 table. qa_flyers.py: SOP table must list every W flyer in ../website-flyers/dist, the W13 / P14 rule and 13 industries; no older W range left in content.py (selftest 24/24). No message text changed. PDF 26 pages.

## v1.17 (29 Dec 2026, item 20db)
Website flyer W14 accounting & tax firms (item 20da) added to the W range (W1–W14, 14-industry overview); see src/onedrive-index/20db/README.md. No message text changed.

## v1.18 (29 Dec 2026, item 20dd)
Business-portal flyer P15 accounting, audit & tax firms (item 20dc) added (P1–P15, 15-industry table); see src/onedrive-index/20dd/README.md.

## v1.19 (29 Dec 2026, item 20df)
Business-portal flyer P16 law firms & legal consultants (item 20de) added (P1–P16, 16-industry table); see src/onedrive-index/20df/README.md.

## v1.20 (29 Dec 2026, item 20dh)
Business-portal flyer P17 recruitment agencies (item 20dg) added (P1–P17, 17-industry table); see src/onedrive-index/20dh/README.md.
