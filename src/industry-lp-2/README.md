# Industry landing pages set 2 v1.0 (phase 2 item 13, 10 Dec 2026) — NOT uploaded

8 industries × English + Arabic = 16 pages, same look, form, WhatsApp and GA4 tracking as set 1 (src/industry-lp) and the month-1 ad pages (src/ads-month1/lp.py).
logistics · real-estate · salons-spas · gyms · restaurants · schools-training · marine · trading

- **Deliverable:** `dist/global-link-industry-pages-set2-v1.0.zip` (README-UPLOAD.txt + lp/ with 16 pages and img/). Upload into public_html/lp/ only after Abrar's Go Ahead.
- `content.py` — all copy EN + AR (reuses COMMON from ../industry-lp/content.py). `build.py` — builds out/lp/ and the zip (`python3 build.py`). `shots.py` — renders the SAMPLE screens (invented companies and people) with the set-1 look (`NODE_PATH=$(npm root -g) python3 shots.py`). `check.js` — Playwright check.
- `img/` — 14 rendered samples + rota.jpg (set 1) + Eastwinds screens from src/social-v2/img (DSR laptop/phone, NCR phone, QMS compliance, website; names hidden) + two fictional demo-set websites (Keystone Bay, Saffron & Salt).
- Only client named: Eastwinds (marine). No prices. Footer says "Global Link" only (no legal name).
- Checked 10 Dec: Playwright 1440 px + 390 px, all 16 pages: 0 problems (no horizontal overflow, no broken images, no script errors); marine EN desktop + AR phone reviewed visually.

## Item 20as (18 Dec 2026): marine page → sample screens only
- `shots_marine.py` renders 4 SAMPLE screens with an invented consultancy ("Sample Marine Consultancy"), invented vessels and yards; figures add up (yard manpower 38+24+31+17+22+12 = 144; 5 open NCRs on both screens): `marine-dsr` (daily supervision reports, hero laptop), `marine-dsr-ph` (surveyor app on board, hero phone), `marine-ncr-ph` (NCR to the yard, screen 1), `marine-qms` (ISO 9001 NCRs & corrective actions, screen 2).
- They replace the blurred REAL Eastwinds screens dsr-laptop / dsr-phone / qms-ncr-phone / qms-compliance (removed from img/). Eastwinds stays named (proof band, offer line) and screen 3 is still its public website. Captions 1–2 end "(sample)" / «(نموذج)»; note under the band: "The portal is in daily use at Eastwinds Marine Consultancy … Screens on this page are samples with invented data".
- Goes into the all-pages bundle v1.12 (src/lp-qa). Not uploaded.
