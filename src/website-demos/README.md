# Website demo set v1.0 (break work, 9 Dec 2026) — NOT uploaded

Six sample websites (EN + AR, 4 pages each = 48 pages) for fictional companies, to show prospects what a Global Link website looks like, plus a gallery page (EN + AR).
Industries: nursery · contracting · clinic · real estate · restaurant & café · cleaning/facility services. Each has its own look (fonts, colours, hero layout) to show range.

- **Deliverable:** `dist/global-link-website-demos-v1.0.zip` (README-UPLOAD.txt + website-demos/). Upload only after Abrar's Go Ahead (suggested demo.global-link.ae/websites/).
- `sites_a.py` (nursery, contracting, clinic) and `sites_b.py` (real estate, restaurant, cleaning) — all copy EN + AR. `build.py` — builds `out/` (+ `--zip` for dist/). `check.js` — Playwright check of all 48 pages at 1440 + 390 px and renders `shots/` (gallery thumbnails). `rev.js` — one full-page screenshot.
- `img/` — 52 photos from the Global Link Image Library (AI-generated, OneDrive "Global Link Image Library"). `fonts/` — self-hosted woff2 (OFL). `gl-logo.png` — Global Link logo for the gallery.
- Build: `python3 build.py --zip`; check: `python3 -m http.server 8731 -d out & node check.js http://localhost:8731 shots`.
- Checked 9 Dec: 48 pages × 2 widths, no horizontal overflow, no broken images, no script/console errors; EN + AR reviewed visually (desktop + phone).
- Rules kept: fictional companies only, clearly labelled ribbon, placeholder phone/email, forms don't send, noindex, no Global Link prices, no client names, AI photos labelled, Arabic brand spelling جلوبال لينك.
