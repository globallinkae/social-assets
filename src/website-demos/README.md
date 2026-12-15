# Website demo set v2.0 (v1.0 break work 9 Dec 2026; v2.0 phase 2 item 14, 10 Dec 2026) — NOT uploaded

Twelve sample websites (EN + AR, 4 pages each = 96 pages) for fictional companies, to show prospects what a Global Link website looks like, plus a gallery page (EN + AR).
Industries: nursery · contracting · clinic · real estate · restaurant & café · cleaning/facility services (v1.0) + salon & spa · gym · logistics · trading · IT company · marine services (v2.0). Each has its own look (fonts, colours, hero layout) to show range.

- **Deliverable:** `dist/global-link-website-demos-v2.0.zip` (19.3 MB; v1.0 zip kept for reference) (README-UPLOAD.txt + website-demos/). Upload only after Abrar's Go Ahead (suggested demo.global-link.ae/websites/).
- `sites_a.py` (nursery, contracting, clinic), `sites_b.py` (real estate, restaurant, cleaning), `sites_c.py` (salon, gym, logistics), `sites_d.py` (trading, IT, marine) — all copy EN + AR. v2.0 build adds hero types `split-track` (tracking box) and `full-navy`, menu images per site, 6 new icons; non-hero photos are resized to 1200 px and gallery thumbnails to 800 px to keep the zip under 20 MB. `build.py` — builds `out/` (+ `--zip` for dist/). `check.js` — Playwright check of all 48 pages at 1440 + 390 px and renders `shots/` (gallery thumbnails). `rev.js` — one full-page screenshot.
- `img/` — 105 photos (52 v1.0 + 53 v2.0; v2.0 skipped trading-0036/0038 and logistics-0038: national dress) from the Global Link Image Library (AI-generated, OneDrive "Global Link Image Library"). `fonts/` — self-hosted woff2 (OFL). `gl-logo.png` — Global Link logo for the gallery.
- Build: `python3 build.py --zip`; check: `python3 -m http.server 8731 -d out & node check.js http://localhost:8731 shots`.
- Checked 9 Dec: 48 pages × 2 widths, no horizontal overflow, no broken images, no script/console errors; EN + AR reviewed visually (desktop + phone).
- Rules kept: fictional companies only, clearly labelled ribbon, placeholder phone/email, forms don't send, noindex, no Global Link prices, no client names, AI photos labelled, Arabic brand spelling جلوبال لينك.

- Checked 10 Dec (v2.0): 96 pages × 2 widths, 0 problems; gallery, salon EN, gym AR phone, logistics AR, marine EN reviewed visually.

- v2.1 (13 Dec, phase 2 item 20l): hreflang links in the <head> of the 48 Arabic pages fixed (pointed to ar/ar/<page>.html and to themselves). Deliverable now `dist/global-link-website-demos-v2.1.zip` (v2.0 zip removed). Full QA of all 98 pages in src/site-qa/: 0 problems.

- v2.2 (15 Dec, phase 2 item 20y): Arabic review of all 12 sites — about 75 wording fixes, English unchanged (list: `qa/ar_fixes_v22.py`).
  Main ones: «مقاول مبانٍ», «يوميات الموقع», «رؤساء العمال»; clinic «للمراجعين بدون موعد مسبق», «مدخل مهيّأ للكراسي المتحركة»;
  nursery «موظفون مدرَّبون على الإسعافات الأولية», «أصوات الحروف»; real estate «غرفة للعاملة المنزلية», «التمويل العقاري»;
  restaurant «بيض بوشيه», «قوائم طعام محددة»; cleaning «المنطقة الصناعية»; gym «349 درهماً شهرياً», «دعوة ضيف», «دراجات ثابتة»;
  trading «مواد منع التسرب» (sealants, was «مواد عزل» = insulation), «عرض سعر مفصّل»; IT «تمديدات كابلات منظّمة», «الشركات المتنامية»;
  marine «أعمال الصلب», «موانع التسرب»; «اليوم نفسه / يوم العمل نفسه» everywhere. New `qa/qa_ar.py` (structure EN = AR, numbers in EN
  also in AR, Latin leftovers, Latin punctuation, Urdu letters, banned terms, glossary; `--selftest` 7/7): 1,260 pairs, 0 problems,
  6 length warnings (short Arabic headlines, by design). check.js 96 pages × 2 widths: 0 problems; gallery thumbnails re-rendered.
  Deliverable `dist/global-link-website-demos-v2.2.zip` (v2.1 removed from dist/).
