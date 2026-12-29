# P8 · Enquiry-to-meeting SOP (v1.2 · 23 Dec 2026; v1.0 · 19 Dec 2026)

Abrar 19 Dec 22:06 / 22:09 / 22:12: no public self-booking. Enquiries arrive at info@global-link.ae; the website/landing-page form already asks the qualifying questions; the Global Link support team (unnamed) confirms and schedules — Route A: a PRIVATE Microsoft Bookings link ({PRIVATE_BOOKING_LINK}, staff messages to confirmed enquiries only) that shows Abrar's free slots and puts the Teams meeting in his calendar; Route B: 2 slots + Teams invitation from his shared calendar. Online demos Mon–Thu 10:00–15:00; Friday none; Sat/Sun WhatsApp replies only (calls are Abrar's own). Microsoft 365 setup on hold until after Tue 22 Dec.

- `content.py` — all text: procedure, calendar rules, slot grid, escalation, privacy, client messages T1, T1b, T1c, T2–T8 (EN + AR), messages to Abrar U1–U2, Appendix A (calendar/Teams setup checklist = P9). `MESSAGES` and `SLOT_GRID` are reused by the demo kit v1.1.
- `build.py` → dist/enquiry-to-meeting-sop.md, sop-messages.csv, Global-Link-Enquiry-Log-v1.0.xlsx (empty log template: drop-downs, status colours, overdue in red, Summary), out/sop.html
- `render.js` → dist/Global-Link-Enquiry-to-Meeting-SOP-v1.0.pdf (A4, 10 pages)

Build: `python3 build.py && node render.js`. No client data, no prices except "one-page websites from AED 2,500". Nothing sent, nothing live.


v1.2 (23 Dec 2026, item 20bn): buyer Q&A sheets (20bi AI timesheet reading, 20bk nursery platform) in the staff replies — QA_SHEETS table + QA_RULES, add-on line QA-ADD for T1 / T1b / T1c, new T9 "send me the details first" (sheet + demo offer, no prices). PDF name and footer now follow V in content.py (out/version.txt). The enquiry log is unchanged (v1.1).

v1.3 (24 Dec 2026, item 20bp): services first (Abrar, 23 Dec 21:34) — the company websites & business portals buyer Q&A sheet (../services-faq, item 20bo) joins QA_SHEETS; QA-ADD and T9 now also apply to website and business-portal enquiries. Same files and topic wording as the online demo kit v1.8 recap and the sales follow-up kit v1.11. PDF dist/Global-Link-Enquiry-to-Meeting-SOP-v1.3.pdf (12 pages); v1.2 PDF removed from dist/ (v1.0/v1.1 kept for history = DO NOT USE). Enquiry log unchanged (v1.1).

## v1.4 (24 Dec 2026, item 20bv)
Business-portal flyers in the staff replies: table of the 13 industry flyers (P1–P13, EN + AR industry names, file) + the overview sheet for other industries (`PORTAL_FLYERS`, `PORTAL_OVERVIEW_EN/AR`, `FLYER_RULES`), add-on lines FLYER-ADD (industry flyer) and FLYER-ADD-O (overview) after QA-ADD or in T9, step 3 and the attachment rule updated. Shared with the online demo kit v1.9 (`qa_flyers.py` there checks both). PDF `Global-Link-Enquiry-to-Meeting-SOP-v1.4.pdf` (13 pages). v1.3 = OLD.

## v1.5 (25 Dec 2026, item 20by)
Company-website flyers in the staff replies: table of the 12 website flyers (W1–W12, ../website-flyers/dist, EN + AR industry names, file) + the website overview sheet for other industries (`WEBSITE_FLYERS`, `WEBSITE_OVERVIEW_EN/AR`, `WEB_FLYER_RULES`), add-on lines WEB-FLYER-ADD and WEB-FLYER-ADD-O after QA-ADD or in T9, step 3, T9 and the attachment rule updated (one flyer per reply). Shared with the online demo kit v1.10 (`qa_flyers.py` there checks both). PDF `Global-Link-Enquiry-to-Meeting-SOP-v1.5.pdf` (13 pages). v1.4 = OLD.

## v1.6 (25 Dec 2026, item 20cb)
Fourth buyer Q&A sheet in the staff replies: schools & training centres (../schools-faq, item 20bz) — row in `QA_SHEETS`, `QA_RULES` (four sheets, OneDrive folder 20bz), step 3, QA-ADD and T9 "when"; the nursery sheet is for nurseries only. Same topic wording as the sales kit v1.14 and the demo kit v1.11 (`thanks-school`). PDF `Global-Link-Enquiry-to-Meeting-SOP-v1.6.pdf`; v1.5 = DO NOT USE.

## v1.7 (26 Dec 2026, item 20cd)
Business-portal flyer table: P14 schools & training centres (../portal-flyers, item 20cc) — 14 industries. New `FLYER_RULES` line: training centres / institutes / private schools asking for a system get flyer P14 with the schools & training centres Q&A sheet (not the websites & portals sheet); nurseries: nursery sheet only, no portal flyer. FLYER-ADD "when" and the OneDrive file rule (20bq for P1–P13, 20cc for P14 + overview v3) updated. PDF `Global-Link-Enquiry-to-Meeting-SOP-v1.7.pdf` (14 pages); v1.6 = DO NOT USE.

## v1.8 (26 Dec 2026, item 20cg)
How a project works sheet (../project-steps, item 20ce) in the staff replies: `HOW_SHEET`, `HOW_RULES`, add-on line `HOW-ADD` (EN + AR) — only for website / portal enquiries that ask how it works, how long it takes or what happens after the demo; step 3, step 7 (Abrar attaches it to the proposal email), T9 "when" and the attachment rule updated. Step 3 now says 14 portal-flyer industries. Same file and line as the sales kit v1.16 and the online demo kit v1.13.

## v1.9 (26 Dec 2026, item 20cj)
Project start checklist (../project-intake, item 20ch) after a written yes: new step 8 "After a written yes" (staff thank in one line, forward the yes to Abrar with new message `U3`, never send the agreement, invoice or prices; Won only when Abrar confirms the first payment), `START_SHEET`, `START_RULES` (incoming material into the client's project folder, log received / missing, passwords or ID / bank details sent by mistake → ask to delete, tell Abrar) and add-on line `START-ADD` (EN + AR) when an accepted website / portal client asks what we need. Same file and line as the sales kit v1.17 and the online demo kit v1.14 (`accept-web`). PDF `Global-Link-Enquiry-to-Meeting-SOP-v1.9.pdf` (16 pages); v1.8 = DO NOT USE.

## v1.10 (27 Dec 2026, item 20cl)
Kick-off call (delivery & hand-over kit v1.2, item 20ck) in the procedure: new step 9, `KICK_RULES`, message `KICK_INVITE` (imported unchanged from ../delivery-kit/content.py `KICK_MSG` kick-invite, EN + AR, own subject lines) in the md / csv / PDF; status "Won" = signed + first payment confirmed. Website 30 min = one grid slot, portal / system 45 min = two neighbouring slots, never via Bookings, within 2 working days of the payment (same as sales kit v1.18 close checklist). PDF `Global-Link-Enquiry-to-Meeting-SOP-v1.10.pdf` (17 pages); v1.9 removed from dist = OLD.

## v1.11 (27 Dec 2026, item 20cp)
Website-flyer table + W13 training centres (item 20co); rule: training centre / institute / school WEBSITE enquiry → W13 + websites & portals Q&A sheet, SYSTEM enquiry → P14 + schools & training centres sheet, never both; WEB-FLYER-ADD = 13 industries; OneDrive file rule names folder 20co (W13 + 13-industry overview). No message text changed. PDF 17 pages.

## v1.12 (29 Dec 2026, item 20db)
Website flyer W14 accounting & tax firms (item 20da) added to the W range (W1–W14, 14-industry overview); see src/onedrive-index/20db/README.md. No message text changed.

## v1.13 (29 Dec 2026, item 20dd)
Business-portal flyer P15 accounting, audit & tax firms (item 20dc) added (P1–P15, 15-industry table); see src/onedrive-index/20dd/README.md.

## v1.14 (29 Dec 2026, item 20df)
Business-portal flyer P16 law firms & legal consultants (item 20de) added (P1–P16, 16-industry table, law-firm system vs website rule); see src/onedrive-index/20df/README.md.

## v1.15 (29 Dec 2026, item 20dh)
Business-portal flyer P17 recruitment agencies (item 20dg) added (P1–P17, 17-industry table, recruitment system vs website rule, manpower supply keeps the timesheet route); see src/onedrive-index/20dh/README.md.
