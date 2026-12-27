# Global Link landing pages — QA report (20 Dec 2026, bundle v2.1)

Pages tested: **74** (37 English + 37 Arabic), served over http as /lp/, Chromium (Playwright).

## Result

- Layout + form test: **0 pages with problems**.
- Static checks: **pages 74 problems 0**.

## What was tested on every page

- Width 1440 px and 390 px (phone): no sideways scrolling, every image loads (after scrolling down for lazy images), every image has alt text, no script errors.
- WhatsApp buttons all go to wa.me/971505242292 with a pre-filled message.
- Form, empty: pressing the button sends **nothing** and shows a red message (fixed in v1.1 — before, a blank enquiry was sent and counted as a lead in GA4).
- Form, filled, contact.php OK: POST to /contact.php with type, page, source, channel, campaign (UTM test values passed through), thank-you message shown.
- Form, filled, contact.php failing (HTTP 500): WhatsApp opens with the name and details filled in.
- Static: lang/dir (Arabic = rtl), title, meta description 50–200 characters, canonical, hreflang EN↔AR pair (self + other), the other-language page exists, all local links and images exist, form type value, GA4 id + generate_lead, one WhatsApp number only, no banned words (Al Falaj, Rs/INR, Urdu, Darsgah, Mr Cleaner, "Civic Center", national-dress words, legal name, lorem/TODO/{placeholders}, $/USD), no AED amount except 2,500, no long English text on Arabic pages (brand names allowed), no duplicate titles/descriptions, no unused images.

## v2.3 (28 Dec 2026) — Arabic in one voice (singular)

Fresh rebuild (ads-month1 lp.py, industry sets 1–6 build.py, bundle.py, cta_v2.py) diffed against all-v2.2 page by
page: **36 Arabic pages changed, only in the meeting option «مكتبكم» → «مكتبك» (label + value), clinics-ar also
«تستخدمونه» → «تستخدمه»; 36 English pages, pages.csv and 87 images byte-identical** (make_v23.py stops on any other change).
New check `python3 ../ar-voice/check_lp.py out/lp` (plural "you" in the visible Arabic text; FAQ questions in the client's
voice skipped): v2.2 = 36 pages with plural words, **v2.3 = 0**. lint.py 72 pages **0 problems**; check_request.js 72 pages
**0 problems**; check.js (1440 + 390 px, WhatsApp, form empty / OK / failing): **72 pages, 0 problems**; `php contact_mail_v2.php --preview`
self-test OK (the new visit value is still recognised as an office visit).

## v2.1 (20 Dec, early morning) — online demo by request (replaces v2.0)

All 74 pages: main button "Request a free 20-minute online demo (Microsoft Teams)" (AR «اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة (Microsoft Teams)») opens the form; WhatsApp second; note "Our team will confirm a time with you, Monday to Thursday."; header "Request a free demo". No booking link, no booking script, no {BOOKING_URL}. Form asks: industry (pre-filled), staff/children (where the need list does not already), meeting type (online default / office visit), preferred day (Mon–Thu) and time (10–12 / 12–15). Extra test `node check_request.js out/lp`: 2 request buttons pointing to the form, hero button fully visible at 1440 + 390 with Microsoft Teams text, Mon–Thu note, no overflow, floating WhatsApp, form questions present with online demo checked, hero click scrolls to the form, submit with office visit + day + time → POST carries industry, meeting, day, time; no booking link / Abrar's name / founder: **0 problems** (self-test: old v2.0 pages and 3 injected faults all caught). Email layout for contact.php: CONTACT-EMAIL-LAYOUT.md + contact_mail_v2.php (build only; `php contact_mail_v2.php --preview` self-test OK).

## v2.0 (19 Dec, night) — SUPERSEDED (public booking link retired 22:06)

All 74 pages: main button "Book a free 20-minute online demo (Microsoft Teams)" (AR «احجز عرضاً توضيحياً مجانياً لمدة 20 دقيقة عبر الإنترنت (Microsoft Teams)»), enquiry form second, header button "Book a free demo", form section heading + booking button, WhatsApp pre-filled text asks for the online demo; WhatsApp floating button kept. Booking link = placeholder {BOOKING_URL}, once per page (script var B); while it is the placeholder the buttons scroll to the form. Extra test `node check_book.js out/lp placeholder` (3 booking buttons, hero button fully visible at 1440 + 390, no overflow, fallback anchors exist, hero click scrolls to the form) and the same pages rebuilt with a test link (`BOOKING_URL=https://… cta_v2.py --dir`, `node check_book.js <dir> <link>`: every button opens the link in a new tab): **0 problems in both modes**.

## v1.12 (18 Dec, afternoon)

marine EN + AR: real (blurred) Eastwinds screens (daily report laptop + phone, NCR phone, quality compliance) replaced by SAMPLE screens (invented consultancy, vessels, yards). Eastwinds still named; its public website shot unchanged. Other 72 pages unchanged.

## v1.11 (18 Dec)


## v1.10 (17 Dec, night)

nurseries / contracting / manpower EN + AR: real client screens replaced by SAMPLE screens (invented data); UEC figures removed from the proof bands. Other 68 pages unchanged.

## v1.9 (17 Dec, later)

- Industry set 6 added (equipment-rental EN + AR, 3 sample screens). Arabic checked with src/lp-ar-qa/qa_ar.py (now sets 1–6): 0 problems. Other 72 pages unchanged.

## v1.8 (17 Dec, afternoon)

- ai-payroll EN + AR: AI-reading points from portal v2.16.0 (monthly packs, self-check, flagged cells, overtime forms, matching, client approval → payroll / WPS / QuickBooks Online), cost-model line, UEC figures removed, sample screen img/ai-pack.jpg instead of the real UEC payroll screen. AACC name fix on retail + websites (EN + AR) and real AACC screenshot. src/ads-month1/qa_ar.py and src/lp-ar-qa/qa_ar.py: 0 problems; layout re-tested below.

## v1.7 (17 Dec)

- Arabic copy review of the 12 set-5 pages (22 fixes, English unchanged; src/lp-ar-qa/ar_fixes_set5.py). qa_ar.py sets 1–5: 0 problems; layout re-tested below.

## v1.6 (16 Dec, later run)

- Industry set 5 added (12 pages: engineering-consultancies, law-firms, catering, recruitment-agencies, furniture-joinery, veterinary-clinics). Arabic checked with src/lp-ar-qa/qa_ar.py (now sets 1–5). Other 60 pages unchanged.

## v1.5 (16 Dec)

- Upload dry run (src/upload-dryrun, PHP built-in server + test contact.php): all 60 pages opened from /lp/ with UTM + gclid; POST fields = README list, type = README list, attribution kept across pages. Fix in the shared script: a contact.php answer of HTTP 200 with JSON ok:false / success:false / status:error / error now opens the WhatsApp fallback instead of a false thank-you.

## v1.4 (15 Dec, later run)

- Arabic copy review of the 2 month-1 ad pages (websites-ar, ai-payroll-ar) + new src/ads-month1/qa_ar.py (pages + ad copy, 189 EN/AR pairs: 0 problems). English unchanged; layout re-tested below.

## v1.3 (15 Dec)

- Arabic copy review of the 28 industry pages (sets 1–4) + new src/lp-ar-qa/qa_ar.py (1,046 EN/AR pairs: 0 problems). English unchanged; layout re-tested below.

## v1.2 (14 Dec)

- Real client screens swapped for the blurred masters from src/screen-privacy (uec-pay, uec-phone, uec-payslip, cka-dashboard, cka-staff-phone, cka-checkin-tablet): every readable personal name and real pay figure is blurred. Used on ai-payroll, contracting, manpower and nurseries (EN + AR). No other change.

## Found and fixed in v1.1 (13 Dec)

1. **Empty form was sent (all 60 pages).** The forms use `novalidate` and the script did not check the fields, so one click on "Book my demo" with nothing typed posted a blank enquiry to contact.php and fired `generate_lead` (would inflate Google Ads conversions). Fix in the shared script (src/ads-month1/lp.py): name required, phone needs at least 7 digits, email checked only if typed; red field + message in the page language; nothing sent, no GA4 event.
2. **Month-1 pages hreflang** listed only the other language; now self + other, same as the industry pages.
3. **Five zips → one.** Seven screen files (uec-pay, uec-phone, aacc-web, ts-camera, ts-filled, lt-web, ew-web) were in several zips as slightly different re-encodes of the same picture (same size, a few bytes different) — harmless, the bundle keeps one copy. img/lt-phone.jpg is used by no page and is left out.

## Not changed (on purpose)

- websites / websites-ar send form type `website` (not `websites`) — kept, contact.php may already know it.
- Eastwinds Marine Consultancy appears in English on marine-ar (company name).

## Per page

| Page | WhatsApp links | form type | problems |
|---|---|---|---|
| ac-mep-maintenance-ar.html | 2 | ac-mep-maintenance | none |
| ac-mep-maintenance.html | 2 | ac-mep-maintenance | none |
| accounting-firms-ar.html | 2 | accounting-firms | none |
| accounting-firms.html | 2 | accounting-firms | none |
| ai-payroll-ar.html | 3 | ai-payroll | none |
| ai-payroll.html | 3 | ai-payroll | none |
| auto-garages-ar.html | 2 | auto-garages | none |
| auto-garages.html | 2 | auto-garages | none |
| car-rental-ar.html | 2 | car-rental | none |
| car-rental.html | 2 | car-rental | none |
| catering-ar.html | 2 | catering | none |
| catering.html | 2 | catering | none |
| cleaning-ar.html | 2 | cleaning | none |
| cleaning.html | 2 | cleaning | none |
| clinics-ar.html | 2 | clinics | none |
| clinics.html | 2 | clinics | none |
| contracting-ar.html | 2 | contracting | none |
| contracting.html | 2 | contracting | none |
| engineering-consultancies-ar.html | 2 | engineering-consultancies | none |
| engineering-consultancies.html | 2 | engineering-consultancies | none |
| equipment-rental-ar.html | 2 | equipment-rental | none |
| equipment-rental.html | 2 | equipment-rental | none |
| events-ar.html | 2 | events | none |
| events.html | 2 | events | none |
| furniture-joinery-ar.html | 2 | furniture-joinery | none |
| furniture-joinery.html | 2 | furniture-joinery | none |
| gyms-ar.html | 2 | gyms | none |
| gyms.html | 2 | gyms | none |
| interior-fitout-ar.html | 2 | interior-fitout | none |
| interior-fitout.html | 2 | interior-fitout | none |
| it-companies-ar.html | 2 | it-companies | none |
| it-companies.html | 2 | it-companies | none |
| laundry-ar.html | 2 | laundry | none |
| laundry.html | 2 | laundry | none |
| law-firms-ar.html | 2 | law-firms | none |
| law-firms.html | 2 | law-firms | none |
| logistics-ar.html | 2 | logistics | none |
| logistics.html | 2 | logistics | none |
| manpower-ar.html | 2 | manpower | none |
| manpower.html | 2 | manpower | none |
| marine-ar.html | 2 | marine | none |
| marine.html | 2 | marine | none |
| nurseries-ar.html | 2 | nurseries | none |
| nurseries.html | 2 | nurseries | none |
| pest-control-ar.html | 2 | pest-control | none |
| pest-control.html | 2 | pest-control | none |
| pharmacies-ar.html | 2 | pharmacies | none |
| pharmacies.html | 2 | pharmacies | none |
| printing-signage-ar.html | 2 | printing-signage | none |
| printing-signage.html | 2 | printing-signage | none |
| real-estate-ar.html | 2 | real-estate | none |
| real-estate.html | 2 | real-estate | none |
| recruitment-agencies-ar.html | 2 | recruitment-agencies | none |
| recruitment-agencies.html | 2 | recruitment-agencies | none |
| restaurants-ar.html | 2 | restaurants | none |
| restaurants.html | 2 | restaurants | none |
| retail-ar.html | 2 | retail | none |
| retail.html | 2 | retail | none |
| salons-spas-ar.html | 2 | salons-spas | none |
| salons-spas.html | 2 | salons-spas | none |
| schools-training-ar.html | 2 | schools-training | none |
| schools-training.html | 2 | schools-training | none |
| security-services-ar.html | 2 | security-services | none |
| security-services.html | 2 | security-services | none |
| trading-ar.html | 2 | trading | none |
| trading.html | 2 | trading | none |
| travel-agencies-ar.html | 2 | travel-agencies | none |
| travel-agencies.html | 2 | travel-agencies | none |
| veterinary-clinics-ar.html | 2 | veterinary-clinics | none |
| veterinary-clinics.html | 2 | veterinary-clinics | none |
| websites-ar.html | 2 | website | none |
| websites.html | 2 | website | none |
