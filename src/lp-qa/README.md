# lp-qa — all Global Link landing pages: one bundle + one test suite (13 Dec 2026)

Merges the month-1 ad pages (src/ads-month1/lp) and industry landing pages sets 1–5 (src/industry-lp, -2, -3, -4, -5)
into one upload folder (72 pages since v1.6, shared img/) and tests every page.

```
python3 ../ads-month1/lp.py            # month-1 pages (HTML only if the original screens are not present)
for s in industry-lp industry-lp-2 industry-lp-3 industry-lp-4 industry-lp-5; do (cd ../$s && python3 build.py); done
python3 bundle.py                      # -> out/lp + out/README-UPLOAD.txt + out/pages.csv
python3 cta_v2.py                      # v2.1 (P7 rework 20 Dec): "Request a free 20-minute online demo (Microsoft Teams)" -> form with the 22:09 questions; no booking link
node check_request.js out/lp           # request buttons + new form questions + POST fields
php contact_mail_v2.php --preview dist # enquiry email layout for contact.php (build only) -> dist/preview.html
python3 lint.py out/lp out             # static checks
OUT=out/check-results.json node check.js out/lp   # Playwright: layout 1440/390, WhatsApp, form empty/OK/fail
python3 report.py                      # -> out/QA-REPORT.md + dist/global-link-landing-pages-all-v1.1.zip
python3 ../ar-voice/check_lp.py out/lp # 20ct: Arabic one voice (singular) in the visible text, 0 expected
python3 make_v23.py "<check.js result>" # 20ct: dist/...-all-v2.3.zip = v2.2 zip + only the changed pages (stops on any other change)
```

v1.1 fix (shared script in src/ads-month1/lp.py, so every set gets it on rebuild): the form no longer sends an empty
enquiry (name + phone with ≥ 7 digits required, email checked if typed; red field + message in the page language;
no GA4 generate_lead for a blocked submit). Not uploaded anywhere.
