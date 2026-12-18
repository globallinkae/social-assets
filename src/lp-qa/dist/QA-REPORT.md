# Global Link landing pages — QA report (18 Dec 2026, bundle v1.12)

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

## v1.12 (18 Dec, afternoon)

marine EN + AR: real (blurred) Eastwinds screens (daily report laptop + phone, NCR phone, quality compliance) replaced by SAMPLE screens (invented consultancy, vessels, yards). Eastwinds still named; its public website shot unchanged. Other 72 pages unchanged.

## v1.11 (18 Dec)

private-offices EN + AR: real (blurred) quality-portal screen replaced by a SAMPLE access-log & audit screen (invented data). Other 72 pages unchanged.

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
| ac-mep-maintenance-ar.html | 3 | ac-mep-maintenance | none |
| ac-mep-maintenance.html | 3 | ac-mep-maintenance | none |
| accounting-firms-ar.html | 3 | accounting-firms | none |
| accounting-firms.html | 3 | accounting-firms | none |
| ai-payroll-ar.html | 4 | ai-payroll | none |
| ai-payroll.html | 4 | ai-payroll | none |
| auto-garages-ar.html | 3 | auto-garages | none |
| auto-garages.html | 3 | auto-garages | none |
| car-rental-ar.html | 3 | car-rental | none |
| car-rental.html | 3 | car-rental | none |
| catering-ar.html | 3 | catering | none |
| catering.html | 3 | catering | none |
| cleaning-ar.html | 3 | cleaning | none |
| cleaning.html | 3 | cleaning | none |
| clinics-ar.html | 3 | clinics | none |
| clinics.html | 3 | clinics | none |
| contracting-ar.html | 3 | contracting | none |
| contracting.html | 3 | contracting | none |
| engineering-consultancies-ar.html | 3 | engineering-consultancies | none |
| engineering-consultancies.html | 3 | engineering-consultancies | none |
| equipment-rental-ar.html | 3 | equipment-rental | none |
| equipment-rental.html | 3 | equipment-rental | none |
| events-ar.html | 3 | events | none |
| events.html | 3 | events | none |
| furniture-joinery-ar.html | 3 | furniture-joinery | none |
| furniture-joinery.html | 3 | furniture-joinery | none |
| gyms-ar.html | 3 | gyms | none |
| gyms.html | 3 | gyms | none |
| interior-fitout-ar.html | 3 | interior-fitout | none |
| interior-fitout.html | 3 | interior-fitout | none |
| it-companies-ar.html | 3 | it-companies | none |
| it-companies.html | 3 | it-companies | none |
| laundry-ar.html | 3 | laundry | none |
| laundry.html | 3 | laundry | none |
| law-firms-ar.html | 3 | law-firms | none |
| law-firms.html | 3 | law-firms | none |
| logistics-ar.html | 3 | logistics | none |
| logistics.html | 3 | logistics | none |
| manpower-ar.html | 3 | manpower | none |
| manpower.html | 3 | manpower | none |
| marine-ar.html | 3 | marine | none |
| marine.html | 3 | marine | none |
| nurseries-ar.html | 3 | nurseries | none |
| nurseries.html | 3 | nurseries | none |
| pest-control-ar.html | 3 | pest-control | none |
| pest-control.html | 3 | pest-control | none |
| pharmacies-ar.html | 3 | pharmacies | none |
| pharmacies.html | 3 | pharmacies | none |
| printing-signage-ar.html | 3 | printing-signage | none |
| printing-signage.html | 3 | printing-signage | none |
| private-offices-ar.html | 3 | private-offices | none |
| private-offices.html | 3 | private-offices | none |
| real-estate-ar.html | 3 | real-estate | none |
| real-estate.html | 3 | real-estate | none |
| recruitment-agencies-ar.html | 3 | recruitment-agencies | none |
| recruitment-agencies.html | 3 | recruitment-agencies | none |
| restaurants-ar.html | 3 | restaurants | none |
| restaurants.html | 3 | restaurants | none |
| retail-ar.html | 3 | retail | none |
| retail.html | 3 | retail | none |
| salons-spas-ar.html | 3 | salons-spas | none |
| salons-spas.html | 3 | salons-spas | none |
| schools-training-ar.html | 3 | schools-training | none |
| schools-training.html | 3 | schools-training | none |
| security-services-ar.html | 3 | security-services | none |
| security-services.html | 3 | security-services | none |
| trading-ar.html | 3 | trading | none |
| trading.html | 3 | trading | none |
| travel-agencies-ar.html | 3 | travel-agencies | none |
| travel-agencies.html | 3 | travel-agencies | none |
| veterinary-clinics-ar.html | 3 | veterinary-clinics | none |
| veterinary-clinics.html | 3 | veterinary-clinics | none |
| websites-ar.html | 3 | website | none |
| websites.html | 3 | website | none |
