# Industry landing pages set 3 v1.0 (phase 2 item 20b, 11 Dec 2026) — NOT uploaded

6 industries × English + Arabic = 12 pages, same look, form, WhatsApp and GA4 tracking as sets 1 and 2 (src/industry-lp, src/industry-lp-2) and the month-1 ad pages (src/ads-month1/lp.py).
auto-garages · interior-fitout · events · security-services · laundry · car-rental

- **Deliverable:** `dist/global-link-industry-pages-set3-v1.0.zip` (README-UPLOAD.txt + lp/ with 12 pages and img/). Upload into public_html/lp/ only after Abrar's Go Ahead.
- `content.py` — all copy EN + AR (reuses COMMON from ../industry-lp/content.py). `build.py` — builds out/lp/ and the zip (`python3 build.py`). `shots.py` — renders the 12 SAMPLE screens (invented companies and people) with the set-1 look (`NODE_PATH=$(npm root -g) python3 shots.py`). `check.js` — Playwright check (`NODE_PATH=$(npm root -g) node check.js [page.html]`, screenshots to $SHOTDIR).
- `img/` — 12 rendered samples + rota.jpg and logo.png (set 1).
- No client named, no prices. Footer says "Global Link" only (no legal name).
