# Sales follow-up kit (phase 2 item 16)

Internal sales kit for Global Link: follow-up sequences, objection answers, demo-call script, discovery questions and a quote-to-close checklist, in English and Arabic. **Drafts only — nothing has been sent to anyone.** No prospect data and no prices in this folder (only "one-page website from AED 2,500").

- `content.py` — all copy (EN + AR): ground rules, status flow, sequence A (no reply; day 2/5/10 × 28 segments), sequence B (after demo; day 0/2/5/10), sequence C (inbound website enquiries), 10 objection answers, 12 discovery questions, 20-minute demo script + what to show per segment, quote-to-close checklist, review notes.
- `build.py` — builds `dist/`: `Global-Link-Sales-Follow-up-Kit-v1.4.pdf` (20 A4 pages), `sales-follow-up-kit.md` (every message written out), `Global-Link-Follow-up-Messages-v1.4.xlsx` (Messages sheet, 270 rows, filterable + Objections / Discovery / Demo script / Close checklist / Check before use), `follow-up-messages.csv`.
- `render.js` — Playwright A4 PDF with page numbers; fails on broken images or script errors.

Rebuild: `pip install openpyxl && python3 build.py` (fonts from ../website-demos/fonts, logo from ../sales-flyers/img).
Day-0 messages live in ../target-lists, -2, -3, -4 and -5 (messages.md). Proposal template codes refer to ../proposal-templates/.

- `qa.py` — QA after build: placeholders (allowed set, EN = AR), prices (only AED 2,500), Rs, Al Falaj, Arabic brand spelling, client names in cold messages, Urdu/Persian letters, Latin punctuation / words in Arabic, WhatsApp length, segment fields, proposal template codes, day-0 sources, csv row count → `dist/QA-REPORT.md` (exit 1 on problems).

## v1.1 (14 Dec 2026, phase 2 item 20t)
- Sequence A extended from 10 to **22 segments**: + set 3 (auto garages, interior fit-out, events & exhibitions, security services, laundry & dry cleaning, car rental) and set 4 (AC & MEP maintenance, pest control, travel agencies, pharmacies, printing & signage, accounting & audit firms) — topic, day-5 offer (EN + AR, email subject), demo path and proposal template per segment, matching the first messages in ../target-lists-3 and ../target-lists-4 and the set-3/4 landing pages.
- Arabic review pass: 9 wording fixes (e.g. «وتلخيصاً لما اتفقنا عليه», «في موعد أقصاه {date}», «يستغرق معظم وقت فريقكم», «كشف دوام» used consistently).
- Fixed template code SYS-CARE → CARE; day-0 note now points to the right target-list folder for every set; file names follow VERSION.
- Rebuild: `python3 build.py && python3 qa.py` (QA: 0 problems, 0 warnings).

## v1.2 (16 Dec 2026, phase 2 item 20ah)
- Sequence A extended from 22 to **28 segments**: + set 5 (engineering & design consultancies, law firms, catering companies & central kitchens, recruitment agencies, furniture & joinery workshops, veterinary clinics) — topic, day-5 offer (two sample screens from the set-5 landing pages, EN + AR, email subject), demo path and proposal template per segment, matching the new first messages in ../target-lists-5/messages.md.
- Law firms = practice management only (no legal advice, no court-system link); catering = no certification promised; recruitment = candidate consent recorded. Review note added.
- qa.py: 0 problems, 0 warnings. PDF 20 A4 pages, render 0 errors / broken images. v1.1 PDF / xlsx removed from dist/.

## v1.3 (18 Dec 2026, item 20ao)
- Manpower demo path no longer quotes the UEC figure (650 staff in under 2 hours) — rule 17 Dec: no real client figures; UEC only as "in daily use". qa.py now flags the figure.

## v1.4 (18 Dec 2026, item 20ap)
- Demo paths for nurseries and contracting no longer say "use the CKA Connect / UEC screens (names hidden)" → show the SAMPLE screens (landing pages 20am, AI timesheet-pack drafts P3); CKA Connect / UEC may be named, no real client screen and no client figures (rule 17 Dec).
- Objection "Can we see it working at a real company?" (EN + AR): the demo shows the same systems with sample data, no client's real information on screen; reference calls only where a client agreed.
- Demo-call prep line: sample screens with invented data only, never a live client screen.
- qa.py flags a demo path that points to real client screens ("names hidden", "UEC … screens", "CKA … screens"). 0 problems, 0 warnings. v1.3 PDF / xlsx removed from dist/.

## v1.6 (20 Dec 2026, P7 rework)
- Abrar 19 Dec 22:06: no public booking link. Every `{BOOKING_URL}` removed; demo asks read "a free 20-minute online demo on Microsoft Teams — reply with a day that suits you (Monday to Thursday) and our team will send the invite". Status "Demo booked" = scheduled by the Global Link support team (enquiry-to-meeting SOP, src/enquiry-sop). Sequence C first reply comes from the support team within 2 working hours and skips the question when the enquiry form already carried it.
- Rule 20 Dec: Abrar is never named in Global Link material → SIGN_EN / SIGN_AR / EMAIL_SIGN read "Global Link team" (email adds info@global-link.ae and "Online demos Monday to Thursday").
- qa.py now fails on `{BOOKING_URL}` / self-booking asks and on "Muhammad Abrar" / "founder". Script: ../demo-cta/p7_rework.py. QA 0 / 0.

## v1.7 (21 Dec 2026, item 20be)
Demo paths for contracting, manpower and cleaning start with the payroll time calculator (../payroll-calc); call prep line added for timesheet / payroll segments. Messages unchanged (270 rows). qa.py 0 problems / 0 warnings. v1.6 PDF / xlsx removed from dist/.

## v1.8 (23 Dec 2026, item 20bg)
Nurseries demo path starts with the nursery admin time calculator (../nursery-calc, item 20bf); call prep line added for nurseries. Messages unchanged (270 rows). qa.py: the legal-name check is now the right way round — it fails on the OLD name "Global Link International" / «إنترناشيونال» (legal name Global Link Technology Solutions L.L.C – S.P.C since 22 Dec 2026); before this fix the v1.7 rebuild of 22 Dec reported 58 false "new legal name" problems. Now 0 problems / 0 warnings. v1.7 PDF / xlsx removed from dist/.

## v1.9 (23 Dec 2026, item 20bj)
Day 5 of sequence A for contracting, manpower, cleaning and security (timesheet offers) now also attaches the AI timesheet reading buyer Q&A sheet (../ai-reading-faq, item 20bi, EN / AR PDF). The "Just send me the details" next step and the timesheet / payroll call-prep line use it too. 270 rows; qa.py 0 problems / 0 warnings. v1.8 PDF / xlsx removed from dist/.

## v1.10 (23 Dec 2026, item 20bl)
Day 5 of sequence A for nurseries now also attaches the nursery & school platform buyer Q&A sheet (../nursery-faq, item 20bk, EN / AR PDF). The "Just send me the details" next step and the nurseries call-prep line use it too. 270 rows; qa.py 0 problems / 0 warnings. v1.9 PDF / xlsx removed from dist/.

## v1.11 (24 Dec 2026, item 20bp)
Services first (Abrar, 23 Dec 21:34). Day 5 of sequence A for the 18 segments whose offer is a custom business portal or a website (clinics, real estate, garages, fit-out, events, laundry, car rental, AC & MEP, pest control, pharmacies, printing, accounting, engineering, law, catering, recruitment, joinery, vet) now also attaches the company websites & business portals buyer Q&A sheet (../services-faq, item 20bo, EN / AR PDF). Sequence C day 2, the "Just send me the details" next step and the call prep use it too. 270 rows; qa.py 0 problems / 0 warnings. v1.10 PDF / xlsx removed from dist/.

## v1.12 (24 Dec 2026, item 20bu)
- Day 5 for the 12 segments that have their own business-portal flyer (../portal-flyers, items 20bq / 20br / 20bt: clinics P1, real estate P2, AC & MEP P3, fit-out P4, car rental P5, garages P6, laundry P7, pest control P8, events P9, engineering P10, trading P12, security P13) also attaches that flyer (A4, English front + Arabic back), EN + AR line. Call prep and the "Just send me the details" next move use the flyer, or the portal flyers overview sheet for other industries.
- New **Attach** column in "What to show, per segment" (PDF + md) and an **Attachments** sheet in the xlsx: every Q&A sheet and flyer per segment.
- qa.py: flyer files must exist in ../portal-flyers/dist, flyer line present in EN and AR exactly for the flyer segments (fault tests: AR line removed → 12 problems; P7 file missing → caught). 0 problems / 0 warnings, 270 rows.

## v1.13 (25 Dec 2026, item 20bx)
- Company-website flyers per industry (../website-flyers, item 20bw: W1–W12, A4 English front + Arabic back, plus an overview sheet per language).
- Day 5: restaurants & cafés also attach website flyer W5; IT companies attach the website flyers overview (for their own clients, partner angle). EN + AR line.
- Sequence C day 2 (inbound website enquiries) sends the website flyer for their industry, or the overview for other industries; call prep and the "Just send me the details" next move use them too.
- Nurseries W1, contracting W2, clinics W3, real estate W4, cleaning W6 and trading W10 have the flyer "on request" in the Attach column (day 5 stays on the main offer). Attachments sheet: new "Website flyer file" column.
- qa.py: website flyer files must exist; the day-5 line is present in EN and AR exactly for the day-5 segments; sequence C day 2 carries the flyer line (fault tests: AR line removed and W2 file missing → both caught). 0 problems / 0 warnings, 270 rows. v1.12 PDF / xlsx removed from dist/.

## v1.14 (25 Dec 2026, item 20ca)
- Day 5 of sequence A for "Schools & training centres" (set 2) now also attaches the schools & training centres buyer Q&A sheet (../schools-faq, item 20bz, 2 A4 pages, EN / AR PDF), EN + AR line. The "Just send me the details" next step and a new schools call-prep line (sample training-institute screens only) use it too; Attach column / Attachments sheet list it. Nurseries keep the nursery sheet.
- qa.py: the sheet files must exist in ../schools-faq/dist; the day-5 line must be in EN and AR exactly for schools; send-details and call prep must name it (fault tests: AR line changed → caught; AR PDF missing → caught). 0 problems / 0 warnings, 270 rows. v1.13 PDF / xlsx removed from dist/.

## v1.15 (26 Dec 2026, item 20cd)
- Day 5 of sequence A for "Schools & training centres" now also attaches the business-portal flyer P14 for schools & training centres (../portal-flyers, item 20cc, A4 English front + Arabic back), EN + AR line — `PORTAL_FLYERS["schools"]`. Call prep and the "Just send me the details" next move name it; Attach column / Attachments sheet list it. Day 5 for schools now carries three items (walk-through, Q&A sheet, flyer), like trading and security.
- qa.py (existing flyer checks): 0 problems / 0 warnings, 270 rows, longest schools day-5 WhatsApp 651 chars; fault test: P14 file missing → caught. v1.14 PDF / xlsx removed from dist/.

## v1.16 (26 Dec 2026, item 20cf)
- "How a project works" sheet (../project-steps, item 20ce, 2 A4 pages EN / AR) for company-website and business-portal prospects — `HOW_EN` / `HOW_AR`, `HOW_LINE_EN` / `HOW_LINE_AR`, `HOW_SEGS` (the 18 websites & portals segments + restaurants + IT).
- New objection "How does it work, and how long does it take?" (EN + AR; steps, written quote within 24 hours, timings exactly as in the sheet; next move: send the sheet). Sequence C day 5 attaches it (EN + AR line). Sequence B day 0 goal: attach it to the proposal email for websites / portals with a ready EN line. "Just send me the details" next move, call prep, close checklist ("Sending the proposal") and the Attach column / Attachments sheet (20 segments) name it.
- qa.py: sheet files must exist in ../project-steps/dist; sequence C day 5 line in EN and AR; objection, send-details, sequence B goal, call prep, close checklist and Attach column must name it (fault tests: AR line removed → caught; AR PDF missing → caught). 0 problems / 0 warnings, 270 rows. PDF 28 A4 pages (pages 19–20 reviewed visually). v1.15 PDF / xlsx removed from dist/.

## v1.17 (26 Dec 2026, item 20ci)
- Project start checklist "what we need from you" (../project-intake, item 20ch, 2 A4 pages EN / AR, tick boxes) for company-website and business-portal clients who said yes — `START_EN` / `START_AR`, `START_LINE_EN` / `START_LINE_AR`, `START_SEGS` (= `HOW_SEGS`, 20 segments).
- New sequence B step **"On the written yes"** (WhatsApp EN + AR, email EN "Welcome to Global Link — {service} for {company}"): thanks, service agreement + first invoice the same day (payment stages as in the quote), the checklist line, never send passwords (we set hosting up or you add us as a user); status → Won only when the first payment is received. Other offers: leave the checklist sentence out.
- Close checklist: Closing names the "On the written yes" message and the checklist; After the win: kick-off goes through the checklist (what arrived, what is missing). Attach column / Attachments sheet: "Project start checklist (item 20ch, EN / AR) — after the yes" for the 20 website / portal segments.
- qa.py: checklist files must exist in ../project-intake/dist; the B step carries the line in EN, AR and the email, the no-passwords line and item 20ch; Closing / After the win / Attach column name it (fault tests: AR no-passwords line removed → caught; After-the-win line removed → caught; AR PDF missing → caught). 0 problems / 0 warnings, 273 rows (+3). PDF 30 A4 pages (pages 16 and 29 reviewed visually). v1.16 PDF / xlsx removed from dist/.

## v1.19 (27 Dec 2026, item 20cm)
- Sequence B "On the written yes" now names the kick-off call: WhatsApp EN + AR `KICK_WA_EN` / `KICK_WA_AR`, email `KICK_MAIL_EN` (30 minutes for a website, 45 for a business portal, Monday to Thursday; test-version date and the one approver agreed on the call). Goal line: support team books it per enquiry SOP v1.10 step 9. Text identical to the online demo kit v1.15 `accept-web`.
- qa.py: kick-off line exactly once in EN, AR and the email; goal names step 9 (fault test: AR line removed → caught). 0 problems / 0 warnings, 273 rows. PDF 30 A4 pages (page 17 reviewed visually). v1.18 PDF / xlsx removed from dist/.

## v1.20 (27 Dec 2026, item 20cp)
- Website flyer W13 training centres (../website-flyers, item 20co) in `WEBSITE_FLYERS` for "schools" — on request, when they ask about a website (Attach column / Attachments sheet, call prep); day 5 unchanged. Sequence C day 2, "Just send me the details" and the call prep say W1–W13 / 13 industries.
- qa.py: the W range in those three places must match the flyers in ../website-flyers/dist; schools W13 on request, never in day 5 (fault test W1–W12 → caught). 0 problems / 0 warnings, 273 rows. v1.19 PDF / xlsx removed from dist/.

## v1.21 (29 Dec 2026, item 20db)
Website flyer W14 accounting & tax firms (item 20da) added to the W range (W1–W14, 14-industry overview); see src/onedrive-index/20db/README.md. No message text changed.

## v1.22 (29 Dec 2026, item 20dd)
Business-portal flyer P15 accounting, audit & tax firms (item 20dc) added (P1–P15, 15-industry table); see src/onedrive-index/20dd/README.md.

## v1.23 (29 Dec 2026, item 20df)
Business-portal flyer P16 law firms & legal consultants (item 20de) added: law-firm day 5 attaches it, new call-prep line, send-details P1–P16; see src/onedrive-index/20df/README.md.

## v1.24 (29 Dec 2026, item 20dh)
Business-portal flyer P17 recruitment agencies (item 20dg) added: recruitment day 5 attaches it, new call-prep line, send-details P1–P17; see src/onedrive-index/20dh/README.md.
