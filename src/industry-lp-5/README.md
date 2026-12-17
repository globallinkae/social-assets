# Industry landing pages set 5 v1.0 (phase 2 item 20ag, 16 Dec 2026) — NOT uploaded

6 industries × English + Arabic = 12 pages, same look, form, WhatsApp and GA4 tracking as sets 1–4 (src/industry-lp, -2, -3, -4) and the month-1 ad pages (src/ads-month1/lp.py).
engineering-consultancies · law-firms · catering · recruitment-agencies · furniture-joinery · veterinary-clinics

- **Deliverable:** `dist/global-link-industry-pages-set5-v1.0.zip` (README-UPLOAD.txt + lp/ with 12 pages and img/). The same pages are also in the all-pages bundle `src/lp-qa/dist/global-link-landing-pages-all-v1.6.zip` (72 pages) — upload that one. Upload only after Abrar's Go Ahead.
- `content.py` — all copy EN + AR (reuses COMMON from ../industry-lp/content.py; Arabic wording follows the 20u–20ab glossary). `build.py` — builds out/lp/ and the zip. `shots.py` — renders the 12 SAMPLE screens (invented companies and people) with the set-1 look (`NODE_PATH=$(npm root -g) python3 shots.py`). `check.js` — Playwright check.
- `img/` — 12 rendered samples + rota.jpg and logo.png (set 1).
- No client named, no prices, footer "Global Link" only (no legal name). Law-firm page = practice management only (no legal advice / court-system link claimed); recruitment page = AI reads CVs for the consultant to check, candidate consent recorded; catering page = food-safety checklists, no certification claimed.

Checked 16 Dec: set check.js 12 pages × 1440/390: 0 problems; src/lp-ar-qa/qa_ar.py (now sets 1–5, 1,256 pairs): 0 problems, 3 old length warnings; all-pages bundle v1.6: lint 72 pages 0 problems, src/lp-qa check.js 72 pages × 1440/390 + form tests 0 problems, src/upload-dryrun static + browser 0 problems; law-firms EN desktop + AR phone and all 12 sample screens reviewed visually.

Update 17 Dec (item 20al): Arabic review — 22 wording fixes (English unchanged; list in src/lp-ar-qa/ar_fixes_set5.py); zip rebuilt under the same v1.0 name; all-pages bundle → v1.7 (use that one). set pages + bundle re-tested: lint 72 pages 0 problems, check.js 72 × 1440/390 + form tests 0 problems, upload-dryrun static 0 problems.
