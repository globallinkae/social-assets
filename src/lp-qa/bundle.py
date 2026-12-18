#!/usr/bin/env python3
"""Merge ALL Global Link landing pages (month-1 + industry sets 1-6) into ONE upload bundle:
out/lp/ (74 pages + img/), dist/global-link-landing-pages-all-v1.12.zip with README-UPLOAD.txt + pages.csv + QA-REPORT.md.
Run the set builders first (src/ads-month1/lp.py, src/industry-lp*/build.py), then: python3 bundle.py && python3 lint.py out/lp out && node check.js out/lp"""
import os, re, shutil, zipfile, hashlib, csv, html
D = os.path.dirname(os.path.abspath(__file__)); S = os.path.abspath(D + '/..'); OUT = D + '/out/lp'; DIST = D + '/dist'
SETS = [('Month-1 ad pages', S + '/ads-month1/lp'), ('Industry set 1', S + '/industry-lp/out/lp'), ('Industry set 2', S + '/industry-lp-2/out/lp'),
        ('Industry set 3', S + '/industry-lp-3/out/lp'), ('Industry set 4', S + '/industry-lp-4/out/lp'),
        ('Industry set 5', S + '/industry-lp-5/out/lp'), ('Industry set 6', S + '/industry-lp-6/out/lp')]
SKIP = {'README-UPLOAD.txt', 'lt-phone.jpg', 'uec-pay.jpg', 'uec-phone.jpg'}   # not used by any page (uec-* real screens dropped from ai-payroll in v1.8; the files left the repo 19 Dec, item 20av)
if os.path.exists(D + '/out'): shutil.rmtree(D + '/out')
os.makedirs(OUT + '/img'); os.makedirs(DIST, exist_ok=True)
rows = []; seen = {}
for name, root in SETS:
    assert os.path.isdir(root), f'build {root} first'
    for dp, _, fs in os.walk(root):
        for f in sorted(fs):
            if f in SKIP: continue
            p = os.path.join(dp, f); rel = os.path.relpath(p, root)
            if rel in seen: continue          # same screen re-encoded by a later set (same size/content) - keep the first
            seen[rel] = name; shutil.copy2(p, os.path.join(OUT, rel))
            if f.endswith('.html'):
                t = open(p, encoding='utf-8').read(); ar = f.endswith('-ar.html'); base = f[:-8] if ar else f[:-5]
                ty = re.search(r'name="type" value="([^"]*)"', t)
                rows.append({'set': name, 'page': f, 'lang': 'Arabic' if ar else 'English', 'form_type': ty.group(1) if ty else '',
                             'title': html.unescape(re.search(r'<title>(.*?)</title>', t, re.S).group(1).strip()),
                             'url': f'https://global-link.ae/lp/{f}'})
with open(D + '/out/pages.csv', 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.DictWriter(fh, rows[0].keys()); w.writeheader(); w.writerows(rows)
types = []
for r in rows:
    if r['form_type'] not in types: types.append(r['form_type'])
by = {}
for r in rows:
    if r['lang'] == 'English': by.setdefault(r['set'], []).append(r['page'][:-5])
lines = ['Global Link - ALL landing pages in one bundle v1.12 (built 18 Dec 2026, NOT uploaded)', '',
 f'This one zip replaces the six separate zips (month-1 pages v1.0 + industry sets 1-6 v1.0). {len(rows)} pages',
 f'({len(rows)//2} English + {len(rows)//2} Arabic) + one shared img/ folder ({len(os.listdir(OUT + "/img"))} images).', '',
 'WHAT CHANGED IN v1.12 (18 Dec, afternoon)',
 '- marine (EN + AR): the hero laptop + phone and screens 1-2 were blurred REAL Eastwinds screens (daily supervision',
 '  report, NCR phone, quality-portal compliance); now SAMPLE screens with an invented consultancy, vessels and yards',
 '  (img/marine-dsr, marine-dsr-ph, marine-ncr-ph, marine-qms). Captions 1-2 now end (sample) / (نموذج); the note under',
 '  the proof band says the portal is in daily use at Eastwinds and the screens are samples. Screen 3 (Eastwinds public',
 '  website) and the Eastwinds proof band are unchanged. Old files dsr-laptop / dsr-phone / qms-ncr-phone are no longer',
 '  in the bundle. The other 72 pages are the same as v1.11.', '',
 'WHAT CHANGED IN v1.11 (18 Dec)',
 '- private-offices (EN + AR): the third screen was a blurred REAL client quality-portal screen (qms-compliance);',
 '  now a SAMPLE "Access log & audit" screen with invented data (img/office-audit.jpg), caption "Access log and',
 '  audit view (sample)" / «سجل الاطلاع وعرض التدقيق (نموذج)». The other 72 pages are the same as v1.10.', '',
 'WHAT CHANGED IN v1.10 (17 Dec, night)',
 '- nurseries, contracting, manpower (EN + AR): the blurred REAL client screens (CKA dashboard / staff phone / class',
 '  tablet / policy phone, UEC payroll / phone / overview / payslip, Eastwinds daily site report + QMS compliance) were',
 '  replaced by SAMPLE screens with invented companies, people and figures (img/nursery*, site-report, hr-overview,',
 '  hse, mp-pay, mp-ph, mp-payslip-ph); captions now say (sample) / (نموذج). Contracting + manpower proof bands no',
 '  longer show UEC figures (650 staff, 400+); UEC named only as "in daily use". Text otherwise unchanged; the other',
 '  68 pages are the same as v1.9.', '',
 'WHAT CHANGED IN v1.9 (17 Dec, later)',
 '- NEW industry set 6 (2 pages): equipment-rental + equipment-rental-ar (equipment & crane rental: crane timesheets',
 '  read by AI, standard day / overtime / Friday / public holiday / breakdown rules per contract, monthly rental',
 '  invoices, operator overtime, handover & return custody record). 3 SAMPLE screens with an invented company.',
 '  New form type value: equipment-rental. The other 72 pages are the same as v1.8.', '',
 'WHAT CHANGED IN v1.8 (17 Dec, afternoon)',
 '- ai-payroll + ai-payroll-ar: what the AI reading does since portal v2.16.0 - whole monthly scanned packs read page',
 '  by page in the background, handwritten / partly bilingual / rotated sheets, both layouts, self-check against the',
 '  total written on the sheet (page read again if it does not match), cells it cannot read flagged for a person,',
 '  overtime forms counted once, people matched by ID or name (never silently; new workers added, rate never guessed),',
 '  client sheet (draft) -> client approval -> payroll -> WPS file + payslips, and QuickBooks Online. New section',
 '  "Built for real paperwork" (6 cards). Cost line: "runs on your own Claude API account, or we bill AI usage monthly"',
 '  (no per-page price). The UEC headcount / timesheet-volume figures (650 staff, 400+) were REMOVED (17 Dec rule: no',
 '  real client figures); UEC is named only as "in daily use at UEC". The real (blurred) UEC payroll screen on this page',
 '  was replaced by a SAMPLE screen img/ai-pack.jpg (invented company and workers).',
 '- Client name fix: Al Ain Civic Center -> Al Ain Community Center (Arabic مركز العين المجتمعي) on retail,',
 '  retail-ar, websites, websites-ar + the real AACC home-page screenshot (img/aacc-web.jpg). These 4 pages are the',
 '  same as the ones patched by hand on the live site on 17 Dec. The other 66 pages are the same as v1.7.', '',
 'WHAT CHANGED IN v1.7 (17 Dec)',
 '- Arabic wording on the 12 set-5 pages reviewed (English unchanged): 22 fixes, e.g. recruitment headline',
 '  «كل سيرة ذاتية في متناول البحث», catering «وكل طلب يُسلَّم في موعده», law-firm access answer «لا يراها إلا من',
 '  تحددهم أنت», vet «رقم شريحته الإلكترونية». Full list: src/lp-ar-qa/ar_fixes_set5.py. Pictures, layout and the',
 '  other 60 pages are the same as v1.6.', '',
 'WHAT CHANGED IN v1.6 (16 Dec, later run)',
 '- NEW industry set 5 (12 pages): engineering-consultancies, law-firms, catering, recruitment-agencies,',
 '  furniture-joinery, veterinary-clinics (EN + AR; sample screens with invented companies; no prices, no client',
 '  names). contact.php must accept their 6 new type values (full list below). The other 60 pages are the same as v1.5.', '',
 'WHAT CHANGED IN v1.5 (16 Dec)',
 '- Upload dry run (src/upload-dryrun): the zip was unpacked exactly as below into a test public_html/lp/ and every',
 '  page was sent once to a test contact.php. One fix: if contact.php answers "200 OK" but its JSON says it refused',
 '  the enquiry ({"ok":false}, {"success":false}, {"status":"error"} or an "error" field), the page used to show',
 '  "thank you" and the lead was lost silently. Now that answer counts as a failure: WhatsApp opens with the details',
 '  filled in, like an HTTP error. Plain-text / HTML / redirect answers still count as sent. Text and layout unchanged.', '',
 'WHAT CHANGED IN v1.4 (15 Dec, later run)',
 '- Arabic wording on the 2 month-1 ad pages (websites-ar, ai-payroll-ar) reviewed (English unchanged): 17 fixes, e.g.',
 '  «يُستخدم يومياً لدى…», «ملف نظام حماية الأجور», «15 صفحة أو أكثر», grammar of the upload line. Full list:',
 '  src/ads-month1/ar_fixes_m1.py. Pictures and layout unchanged; the other 56 pages are the same as v1.3.', '',
 'WHAT CHANGED IN v1.3 (15 Dec)',
 '- Arabic wording on the 28 industry pages reviewed (English unchanged): about 30 wording fixes, e.g. sample-screen',
 '  captions now say (نموذج) instead of (تجريبي), clinics "no-shows" = التغيّب عن المواعيد, garages = ورش ومراكز صيانة',
 '  السيارات, Excel / Google written in Arabic. Full list: src/lp-ar-qa/ar_fixes_v13.py. Pictures and layout unchanged.', '',
 'WHAT CHANGED IN v1.2 (14 Dec)',
 '- Privacy: the real client screens (UEC payroll laptop + staff phone, CKA Connect dashboard, staff phone and class',
 '  tablet) now have every readable personal name and real pay figure blurred (src/screen-privacy). Text and layout unchanged.', '',
 'WHAT CHANGED IN v1.1 (13 Dec)',
 '- Form check on every page: an empty form (or one without a name / a phone number with at least 7 digits, or with a',
 '  badly typed email) is no longer sent. The page marks the field in red and shows "Please add your name and a valid',
 '  phone number" (Arabic on the Arabic pages). Before this fix an empty click sent a blank enquiry to contact.php AND',
 '  counted a generate_lead conversion in GA4 / Google Ads.',
 '- Month-1 pages (websites, ai-payroll) now list themselves in hreflang too, like the industry pages (SEO only).',
 '- Text, pictures and layout are unchanged.', '',
 'UPLOAD (only after Abrar\'s Go Ahead)',
 '1. cPanel > File Manager > public_html/ > create the folder lp (if it is not there yet).',
 '2. Upload the CONTENTS of the lp/ folder in this zip into public_html/lp/ (74 .html files + img/). Overwrite is fine.',
 '3. Test: open https://global-link.ae/lp/websites.html and one industry page on a phone; press the form button once',
 '   with the form empty (it must show the red message and send nothing), then send one real test enquiry.',
 '4. Check the test enquiry ARRIVED where contact.php delivers leads (mailbox / leads list) with its type, page and',
 '   campaign. A thank-you on the page alone does not prove it: if contact.php drops unknown types without an error,',
 '   nothing arrives. Test one page of each set (e.g. websites, nurseries, marine, laundry, pharmacies, law-firms).',
 '5. Links on every page to "/" and "/privacy.html" use the main site; both must exist on global-link.ae.', '',
 'FORM + TRACKING',
 '- Every form posts to /contact.php with: name, company, phone, email, need, message, type, source, channel, campaign,',
 '  page, gclid. If contact.php answers with an error, WhatsApp +971 50 524 2292 opens with the details filled in.',
 '- If contact.php only accepts a fixed list of "type" values, it must accept ALL of these:',
 '  ' + ', '.join(types),
 '  (the websites pages send "website"; every other page sends its page name).',
 '- GA4 G-LHDRMET5RN: generate_lead on form submit and on every WhatsApp click (+ whatsapp_click). UTM tags + gclid kept.', '',
 'PAGES BY SET (each also has an Arabic page: <name>-ar.html)']
for k, v in by.items(): lines.append(f'  {k}: ' + ', '.join(v))
lines += ['', 'Full list with titles and URLs: pages.csv (opens in Excel). Test results: QA-REPORT.md.', '',
 'CONTENT NOTES (unchanged from the set READMEs)',
 '- No prices except "from AED 2,500" for one-page websites on websites.html.',
 '- Client names only where approved: UEC (ai-payroll, contracting, manpower), CKA Connect (nurseries), Al Ain Community',
 '  Center (retail, websites), LumiTech (it-companies), Eastwinds (marine; contracting screen with names blurred). All other',
 '  screens are SAMPLE screens with invented companies and people, labelled under the screen.',
 '- Legal name is not shown anywhere (footer "Global Link"), so the coming rebrand needs no change here.',
 '- Claims to confirm before upload: see the "Waiting for Abrar" notes for items 7, 13, 20b, 20e and 20ag.']
open(D + '/out/README-UPLOAD.txt', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('\n'.join(lines[:6])); print('pages', len(rows), 'types', len(types))
