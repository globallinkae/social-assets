#!/usr/bin/env python3
"""Write out/QA-REPORT.md from lint + check results and zip the bundle into dist/."""
import json, os, zipfile, subprocess, collections
D = os.path.dirname(os.path.abspath(__file__)); O = D + '/out'
res = json.load(open(O + '/check-results.json')); lint = subprocess.run(['python3', D + '/lint.py', O + '/lp', O], capture_output=True, text=True).stdout.strip().splitlines()
bad = [r for r in res if r['problems']]
L = ['# Global Link landing pages — QA report (20 Dec 2026, bundle v2.1)', '',
 f'Pages tested: **{len(res)}** ({len(res)//2} English + {len(res)//2} Arabic), served over http as /lp/, Chromium (Playwright).', '',
 '## Result', '', f'- Layout + form test: **{len(bad)} pages with problems**.', f'- Static checks: **{lint[-1]}**.', '',
 '## What was tested on every page', '',
 '- Width 1440 px and 390 px (phone): no sideways scrolling, every image loads (after scrolling down for lazy images), every image has alt text, no script errors.',
 '- WhatsApp buttons all go to wa.me/971505242292 with a pre-filled message.',
 '- Form, empty: pressing the button sends **nothing** and shows a red message (fixed in v1.1 — before, a blank enquiry was sent and counted as a lead in GA4).',
 '- Form, filled, contact.php OK: POST to /contact.php with type, page, source, channel, campaign (UTM test values passed through), thank-you message shown.',
 '- Form, filled, contact.php failing (HTTP 500): WhatsApp opens with the name and details filled in.',
 '- Static: lang/dir (Arabic = rtl), title, meta description 50–200 characters, canonical, hreflang EN↔AR pair (self + other), the other-language page exists, all local links and images exist, form type value, GA4 id + generate_lead, one WhatsApp number only, no banned words (Al Falaj, Rs/INR, Urdu, Darsgah, Mr Cleaner, "Civic Center", national-dress words, legal name, lorem/TODO/{placeholders}, $/USD), no AED amount except 2,500, no long English text on Arabic pages (brand names allowed), no duplicate titles/descriptions, no unused images.', '',
 '## v2.1 (20 Dec, early morning) — online demo by request (replaces v2.0)', '', 'All 74 pages: main button "Request a free 20-minute online demo (Microsoft Teams)" (AR «اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة (Microsoft Teams)») opens the form; WhatsApp second; note "Our team will confirm a time with you, Monday to Thursday."; header "Request a free demo". No booking link, no booking script, no {BOOKING_URL}. Form asks: industry (pre-filled), staff/children (where the need list does not already), meeting type (online default / office visit), preferred day (Mon–Thu) and time (10–12 / 12–15). Extra test `node check_request.js out/lp`: 2 request buttons pointing to the form, hero button fully visible at 1440 + 390 with Microsoft Teams text, Mon–Thu note, no overflow, floating WhatsApp, form questions present with online demo checked, hero click scrolls to the form, submit with office visit + day + time → POST carries industry, meeting, day, time; no booking link / Abrar\'s name / founder: **0 problems** (self-test: old v2.0 pages and 3 injected faults all caught). Email layout for contact.php: CONTACT-EMAIL-LAYOUT.md + contact_mail_v2.php (build only; `php contact_mail_v2.php --preview` self-test OK).', '',
 '## v2.0 (19 Dec, night) — SUPERSEDED (public booking link retired 22:06)', '', 'All 74 pages: main button "Book a free 20-minute online demo (Microsoft Teams)" (AR «احجز عرضاً توضيحياً مجانياً لمدة 20 دقيقة عبر الإنترنت (Microsoft Teams)»), enquiry form second, header button "Book a free demo", form section heading + booking button, WhatsApp pre-filled text asks for the online demo; WhatsApp floating button kept. Booking link = placeholder {BOOKING_URL}, once per page (script var B); while it is the placeholder the buttons scroll to the form. Extra test `node check_book.js out/lp placeholder` (3 booking buttons, hero button fully visible at 1440 + 390, no overflow, fallback anchors exist, hero click scrolls to the form) and the same pages rebuilt with a test link (`BOOKING_URL=https://… cta_v2.py --dir`, `node check_book.js <dir> <link>`: every button opens the link in a new tab): **0 problems in both modes**.', '',
 '## v1.12 (18 Dec, afternoon)', '', 'marine EN + AR: real (blurred) Eastwinds screens (daily report laptop + phone, NCR phone, quality compliance) replaced by SAMPLE screens (invented consultancy, vessels, yards). Eastwinds still named; its public website shot unchanged. Other 72 pages unchanged.', '',
 '## v1.11 (18 Dec)', '', 'private-offices EN + AR: real (blurred) quality-portal screen replaced by a SAMPLE access-log & audit screen (invented data). Other 72 pages unchanged.', '',
 '## v1.10 (17 Dec, night)', '', 'nurseries / contracting / manpower EN + AR: real client screens replaced by SAMPLE screens (invented data); UEC figures removed from the proof bands. Other 68 pages unchanged.', '',
 '## v1.9 (17 Dec, later)', '',
 '- Industry set 6 added (equipment-rental EN + AR, 3 sample screens). Arabic checked with src/lp-ar-qa/qa_ar.py (now sets 1–6): 0 problems. Other 72 pages unchanged.', '',
 '## v1.8 (17 Dec, afternoon)', '',
 '- ai-payroll EN + AR: AI-reading points from portal v2.16.0 (monthly packs, self-check, flagged cells, overtime forms, matching, client approval → payroll / WPS / QuickBooks Online), cost-model line, UEC figures removed, sample screen img/ai-pack.jpg instead of the real UEC payroll screen. AACC name fix on retail + websites (EN + AR) and real AACC screenshot. src/ads-month1/qa_ar.py and src/lp-ar-qa/qa_ar.py: 0 problems; layout re-tested below.', '',
 '## v1.7 (17 Dec)', '',
 '- Arabic copy review of the 12 set-5 pages (22 fixes, English unchanged; src/lp-ar-qa/ar_fixes_set5.py). qa_ar.py sets 1–5: 0 problems; layout re-tested below.', '',
 '## v1.6 (16 Dec, later run)', '',
 '- Industry set 5 added (12 pages: engineering-consultancies, law-firms, catering, recruitment-agencies, furniture-joinery, veterinary-clinics). Arabic checked with src/lp-ar-qa/qa_ar.py (now sets 1–5). Other 60 pages unchanged.', '',
 '## v1.5 (16 Dec)', '',
 '- Upload dry run (src/upload-dryrun, PHP built-in server + test contact.php): all 60 pages opened from /lp/ with UTM + gclid; POST fields = README list, type = README list, attribution kept across pages. Fix in the shared script: a contact.php answer of HTTP 200 with JSON ok:false / success:false / status:error / error now opens the WhatsApp fallback instead of a false thank-you.', '',
 '## v1.4 (15 Dec, later run)', '',
 '- Arabic copy review of the 2 month-1 ad pages (websites-ar, ai-payroll-ar) + new src/ads-month1/qa_ar.py (pages + ad copy, 189 EN/AR pairs: 0 problems). English unchanged; layout re-tested below.', '',
 '## v1.3 (15 Dec)', '',
 '- Arabic copy review of the 28 industry pages (sets 1–4) + new src/lp-ar-qa/qa_ar.py (1,046 EN/AR pairs: 0 problems). English unchanged; layout re-tested below.', '',
 '## v1.2 (14 Dec)', '',
 '- Real client screens swapped for the blurred masters from src/screen-privacy (uec-pay, uec-phone, uec-payslip, cka-dashboard, cka-staff-phone, cka-checkin-tablet): every readable personal name and real pay figure is blurred. Used on ai-payroll, contracting, manpower and nurseries (EN + AR). No other change.', '',
 '## Found and fixed in v1.1 (13 Dec)', '',
 '1. **Empty form was sent (all 60 pages).** The forms use `novalidate` and the script did not check the fields, so one click on "Book my demo" with nothing typed posted a blank enquiry to contact.php and fired `generate_lead` (would inflate Google Ads conversions). Fix in the shared script (src/ads-month1/lp.py): name required, phone needs at least 7 digits, email checked only if typed; red field + message in the page language; nothing sent, no GA4 event.',
 '2. **Month-1 pages hreflang** listed only the other language; now self + other, same as the industry pages.',
 '3. **Five zips → one.** Seven screen files (uec-pay, uec-phone, aacc-web, ts-camera, ts-filled, lt-web, ew-web) were in several zips as slightly different re-encodes of the same picture (same size, a few bytes different) — harmless, the bundle keeps one copy. img/lt-phone.jpg is used by no page and is left out.', '',
 '## Not changed (on purpose)', '',
 '- websites / websites-ar send form type `website` (not `websites`) — kept, contact.php may already know it.',
 '- Eastwinds Marine Consultancy appears in English on marine-ar (company name).', '',
 '## Per page', '', '| Page | WhatsApp links | form type | problems |', '|---|---|---|---|']
for r in res: L.append(f"| {r['page']} | {r.get('wa','')} | {r.get('type','')} | {'; '.join(r['problems']) or 'none'} |")
open(O + '/QA-REPORT.md', 'w').write('\n'.join(L) + '\n')
os.makedirs(D + '/dist', exist_ok=True); z = D + '/dist/global-link-landing-pages-all-v2.1.zip'
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
    for f in ['README-UPLOAD.txt', 'pages.csv', 'QA-REPORT.md']: zf.write(O + '/' + f, f)
    for f in ['CONTACT-EMAIL-LAYOUT.md', 'contact_mail_v2.php']: zf.write(D + '/' + f, 'contact-php-v2/' + f)
    for dp, _, fs in os.walk(O + '/lp'):
        for f in sorted(fs): p = os.path.join(dp, f); zf.write(p, os.path.relpath(p, O))
for f in ['README-UPLOAD.txt', 'pages.csv', 'QA-REPORT.md']: open(D + '/dist/' + f, 'wb').write(open(O + '/' + f, 'rb').read())
print(z, os.path.getsize(z))
