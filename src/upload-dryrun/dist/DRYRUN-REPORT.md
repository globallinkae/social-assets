# Upload dry run — landing pages bundle v1.5 + website demos v2.2 (16 Dec 2026)

Both zips unpacked exactly as their README-UPLOAD.txt says (lp/ -> public_html/lp/, website-demos/ -> <demo>/websites/), served with the PHP built-in server and tested like a visitor. Nothing was uploaded to any real server; the contact.php used is a local test copy (mock/contact.php).

**Result: 0 problems, 0 warnings** (static 0, browser 0). Self-test of the static checks: 7/7 faults caught.

## Static (zip contents)

- Landing zip: 60 pages + 71 images; demo zip: 98 pages. No junk files, no spaces / special characters, no names that differ only by case (the server is case-sensitive).
- Every local link, image, CSS url() and the form target resolves inside the uploaded folder; canonical / hreflang / og:image URLs on global-link.ae/lp/ all map to a file in the bundle.
- README type list (30 values) = the type values the 60 pages send; pages.csv = the pages in the zip.
- Root-relative links on the landing pages (they rely on the MAIN site): `/` (60 pages), `/contact.php` (60 pages), `/privacy.html` (60 pages). `/privacy.html` and `/` must exist on global-link.ae; `/contact.php` is the live form handler.
- Website demos: no root-relative links (safe inside any sub-folder), every page noindex. External hosts used: landing pages fonts.googleapis.com, fonts.gstatic.com, www.googletagmanager.com; demos global-link.ae, wa.me.

## Browser (served as on the server)

- All 60 landing pages opened as /lp/<page>?utm_source=google&utm_medium=cpc&utm_campaign=…&gclid=…, scrolled, form filled and sent to a test contact.php that accepts ONLY the README type list: every POST carried exactly the README fields (name, company, phone, email, need, message, type, source, channel, campaign, page, gclid), the page's own type, source google / channel cpc / campaign / gclid passed through, page = lp/<name>; thank-you shown, WhatsApp not opened; no failed same-origin request, no script error.
- Attribution kept across pages: ad click on contracting (utm_source=meta, utm_campaign=m1-wa) → visitor opens websites.html → enquiry sent with source meta, campaign m1-wa, type website.
- Website demos: crawl from /websites/index.html reached 98 of 98 pages; every link, image and font loaded inside /websites/.

## contact.php answers (ai-payroll EN + nurseries AR)

| contact.php answer | thank-you shown | WhatsApp fallback opened |
|---|---|---|
| HTTP 500 | yes | yes |
| HTTP 200 + {"ok":false} | yes | yes |
| 303 redirect to a thank-you page | yes | no |

## Found and fixed

1. **A refused enquiry could be lost silently.** If contact.php answers HTTP 200 but its JSON says it refused the enquiry (for example an unknown "type"), the pages showed "thank you" and did not open WhatsApp. Fixed in the shared script src/ads-month1/lp.py: JSON `ok:false`, `success:false`, `status:"error"` or an `error` field now counts as a failure → WhatsApp opens with the details filled in (as for HTTP errors). Plain-text, HTML and redirect answers still count as sent. All 60 pages rebuilt → bundle v1.5 (lint 0 problems; src/lp-qa check.js 60 pages × 1440/390 + form tests: 0 problems; this dry run: 0 problems).

## Still to check on the real server (cannot be tested here)

- What the live contact.php does with the new type values and the extra fields (source, channel, campaign, page, gclid): send one real test enquiry from one page of each set and check it ARRIVES (mailbox / leads list) with its type and campaign — a thank-you on the page alone does not prove it.
- `/privacy.html` exists on global-link.ae (linked from every landing page footer).
- Google Fonts and GA4 load (blocked in this offline test).
