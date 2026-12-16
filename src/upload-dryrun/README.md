# upload-dryrun — test the upload zips exactly as they would sit on the server (16 Dec 2026)

Follows the README-UPLOAD.txt steps of the landing-pages bundle (src/lp-qa/dist) and the website demo set
(src/website-demos/dist) on a local copy: unpack → serve with the PHP built-in server → test like a visitor.
Nothing is uploaded anywhere; mock/contact.php is a local test handler (modes ok / strict / json-error / redirect / 500).

```
R=/tmp/dryrun
python3 static.py ../lp-qa/dist/global-link-landing-pages-all-v1.5.zip ../website-demos/dist/global-link-website-demos-v2.2.zip $R
node browser.js $R          # PHP built-in server on 127.0.0.1:8731 (site) + :8732 (demo); ~4 min
python3 report.py $R        # -> dist/DRYRUN-REPORT.md
python3 selftest.py <lp.zip> <demos.zip> /tmp/dryrun-st   # 7 injected faults must be caught
```

- static.py: zip layout + junk / unsafe file names / case clashes, every local reference resolves inside the uploaded
  folder, root-relative references listed (they depend on the main site), absolute global-link.ae/lp/ URLs map to a
  file, README type list = page types, pages.csv = zip, demo pages noindex and free of root-relative links.
- browser.js: all landing pages from /lp/ with UTM + gclid → form POST checked against the README field list and type
  list (strict mock), thank-you / WhatsApp behaviour, contact.php edge answers, attribution across pages; demo crawl
  from /websites/index.html (every page, image, font).

Result 16 Dec: 0 problems after one fix (bundle v1.5: a contact.php "200 + {"ok":false}" answer now opens the
WhatsApp fallback instead of a false thank-you). See dist/DRYRUN-REPORT.md.
