# site-qa — website demo set + starter one-page samples: one QA suite (phase 2 item 20l, 13 Dec 2026)

Tests every page of `src/website-demos` (12 fictional sites × EN/AR × 4 pages + gallery = 98 pages) and
`src/starter-onepage` samples (24 fictional sites × EN/AR + gallery = 49 pages). Nothing is uploaded anywhere.

```
(cd ../website-demos && python3 build.py --zip)              # out/ + dist/global-link-website-demos-v2.1.zip
(cd ../starter-onepage && python3 build.py --samples)         # out/
python3 -m http.server 8751 -d ../website-demos/out &  python3 -m http.server 8752 -d ../starter-onepage/out &
python3 lint.py ../website-demos/out ../starter-onepage/out out          # static checks -> out/lint.json
OUT=out/check-results.json node check.js http://localhost:8751 http://localhost:8752 ../website-demos/out ../starter-onepage/out
node recheck.js out/check-results.json http://localhost:8751 http://localhost:8752   # lazy images on long phone pages
python3 report.py                                                         # -> dist/QA-REPORT.md + dist/pages.csv
(cd ../starter-onepage && node check.js http://localhost:8752 out/shots && python3 build.py --kit --samples-zip)
```

- `lint.py` — lang/dir, title/description, noindex, demo/sample ribbon, local links/images/CSS urls, #anchors, language-switch
  link, img alt, WhatsApp/tel/mailto formats, banned terms (Falaj, Rs, Urdu, national dress words, legal names, placeholders),
  Global Link prices, Arabic brand spelling, English leftovers on AR pages, JSON-LD, duplicate titles, form targets, robots.txt.
- `check.js` — Playwright at 1440 + 390: overflow, broken images, script errors, requests to other hosts, POSTs; mobile menu;
  language switch; demo forms (empty → nothing, filled → demo message); quote/search boxes; starter forms (empty / blank name /
  no-digit phone → nothing opens + message; filled → wa.me with the text).
- Fixes found by this suite: demo AR hreflang (website-demos v2.1); starter samples zip without gallery thumbnails, starter form
  validation, Arabic footer credit spelling (starter kit v1.7). See dist/QA-REPORT.md.
