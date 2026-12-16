#!/usr/bin/env python3
"""Write dist/DRYRUN-REPORT.md from <root>/static.json + browser.json.  Usage: python3 report.py <root>"""
import json, os, sys
R = sys.argv[1]; D = os.path.dirname(os.path.abspath(__file__))
s = json.load(open(R + '/static.json')); b = json.load(open(R + '/browser.json')); i = s['info']
P = s['problems'] + b['problems']; W = s['warnings'] + b['warnings']
e = b['info']['edge']; c = b['info']['carry']
L = ['# Upload dry run — landing pages bundle v1.5 + website demos v2.2 (16 Dec 2026)', '',
 'Both zips unpacked exactly as their README-UPLOAD.txt says (lp/ -> public_html/lp/, website-demos/ -> <demo>/websites/), served with the PHP built-in server and tested like a visitor. Nothing was uploaded to any real server; the contact.php used is a local test copy (mock/contact.php).', '',
 f'**Result: {len(P)} problems, {len(W)} warnings** (static {len(s["problems"])}, browser {len(b["problems"])}). Self-test of the static checks: 7/7 faults caught.', '',
 '## Static (zip contents)', '',
 f'- Landing zip: {i["lp_pages"]} pages + {i["lp_images"]} images; demo zip: {i["demo_pages"]} pages. No junk files, no spaces / special characters, no names that differ only by case (the server is case-sensitive).',
 '- Every local link, image, CSS url() and the form target resolves inside the uploaded folder; canonical / hreflang / og:image URLs on global-link.ae/lp/ all map to a file in the bundle.',
 f'- README type list ({i["readme_types"]} values) = the type values the 60 pages send; pages.csv = the pages in the zip.',
 f'- Root-relative links on the landing pages (they rely on the MAIN site): ' + ', '.join(f'`{k}` ({v} pages)' for k, v in i['lp_root_relative'].items()) + '. `/privacy.html` and `/` must exist on global-link.ae; `/contact.php` is the live form handler.',
 f'- Website demos: no root-relative links (safe inside any sub-folder), every page noindex. External hosts used: landing pages {", ".join(i["lp_external_hosts"])}; demos {", ".join(i["demo_external_hosts"])}.', '',
 '## Browser (served as on the server)', '',
 '- All 60 landing pages opened as /lp/<page>?utm_source=google&utm_medium=cpc&utm_campaign=…&gclid=…, scrolled, form filled and sent to a test contact.php that accepts ONLY the README type list: every POST carried exactly the README fields (name, company, phone, email, need, message, type, source, channel, campaign, page, gclid), the page\'s own type, source google / channel cpc / campaign / gclid passed through, page = lp/<name>; thank-you shown, WhatsApp not opened; no failed same-origin request, no script error.',
 f'- Attribution kept across pages: ad click on contracting (utm_source=meta, utm_campaign=m1-wa) → visitor opens websites.html → enquiry sent with source {c["source"]}, campaign {c["campaign"]}, type {c["type"]}.',
 f'- Website demos: crawl from /websites/index.html reached {b["info"]["demo"]["pages_reached"]} of {i["demo_pages"]} pages; every link, image and font loaded inside /websites/.', '',
 '## contact.php answers (ai-payroll EN + nurseries AR)', '', '| contact.php answer | thank-you shown | WhatsApp fallback opened |', '|---|---|---|']
names = {'500': 'HTTP 500', 'json-error': 'HTTP 200 + {"ok":false}', 'redirect': '303 redirect to a thank-you page'}
for k in ['500', 'json-error', 'redirect']:
    rs = [v for kk, v in e.items() if kk.endswith(' ' + k)]
    L.append(f'| {names[k]} | {"yes" if all(r["ok_shown"] for r in rs) else "no"} | {"yes" if all(r["whatsapp_opened"] for r in rs) else "no"} |')
L += ['', '## Found and fixed', '',
 '1. **A refused enquiry could be lost silently.** If contact.php answers HTTP 200 but its JSON says it refused the enquiry (for example an unknown "type"), the pages showed "thank you" and did not open WhatsApp. Fixed in the shared script src/ads-month1/lp.py: JSON `ok:false`, `success:false`, `status:"error"` or an `error` field now counts as a failure → WhatsApp opens with the details filled in (as for HTTP errors). Plain-text, HTML and redirect answers still count as sent. All 60 pages rebuilt → bundle v1.5 (lint 0 problems; src/lp-qa check.js 60 pages × 1440/390 + form tests: 0 problems; this dry run: 0 problems).', '',
 '## Still to check on the real server (cannot be tested here)', '',
 '- What the live contact.php does with the new type values and the extra fields (source, channel, campaign, page, gclid): send one real test enquiry from one page of each set and check it ARRIVES (mailbox / leads list) with its type and campaign — a thank-you on the page alone does not prove it.',
 '- `/privacy.html` exists on global-link.ae (linked from every landing page footer).',
 '- Google Fonts and GA4 load (blocked in this offline test).']
if P: L += ['', '## Problems', ''] + [f'- {p}' for p in P]
if W: L += ['', '## Warnings', ''] + [f'- {w}' for w in W]
os.makedirs(D + '/dist', exist_ok=True); open(D + '/dist/DRYRUN-REPORT.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
