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

- v2.3 (27 Dec, phase 2 item 20cn): 13th site **Talewood Training Institute** (training centre, `sites_e.py`; EN + AR, 4 pages each):
  short practical courses (computer & Excel, accounting & bookkeeping, English for work, workplace safety & first aid), company team
  training, no course prices, no accreditation claims. Theme indigo + amber, Jost + DM Sans / El Messiri + IBM Plex Sans Arabic, hero
  `split-card`, new `cap` icon. Photos from the Image Library: schools-0040 (hero, computer lab), 0009, 0003, 0028, 0022, 0006, 0001, 0015 —
  business wear only; schools-0002 left out (a recognisable Dubai tower in the window), 0038 / 0044 left out (national dress).
  Gallery now says thirteen. The full set is just over 20 MB, so `pack()` writes two zips (< 20 MB each, unpack both into the same
  folder): `dist/global-link-website-demos-v2.3-part1.zip` (README-UPLOAD + gallery + sites 1–7) and `-part2.zip` (sites 8–13);
  v2.2 zip removed from dist/ (it is what is live on demo.global-link.ae/websites since 17 Dec; copy in OneDrive).
  Checks: qa/qa_ar.py 1,357 pairs 0 problems / 6 warnings (as before; selftest 7/7); check.js 104 pages × 1440 + 390 px: 0 problems;
  site-qa lint.py 106 pages 0 problems (the gallery meta description was 219 characters, over the 200 limit since v2.0 → EN gallery lead
  shortened); cta-lint 0, name-sweep 0; training EN home, AR phone home, AR courses and gallery reviewed visually. Nothing uploaded.

- v2.4 (28 Dec, phase 2 item 20cu): Arabic one voice. Two sites mixed singular "you" («احجز زيارة», «احجز طاولة», «يصلك يوم طفلك») with plural;
  now singular throughout, like the landing pages and flyers. Little Lanterns Nursery: visit band «تفضّل بزيارتنا» / «تعرّف على المعلمات وشاهد الصفوف
  واسأل ما تشاء.», contact «زرنا أو تواصل معنا» / «للزيارة اختر صباح أحد أيام العمل.»; Saffron & Salt: «اسأل عن صيد اليوم.», band «لديك مناسبة؟».
  English unchanged; only 7 Arabic pages differ from v2.3 (nursery ×4, restaurant ×3). Check over the built pages: `python3 ../ar-voice/check_sites.py out`
  (v2.3: 7 pages, v2.4: 0). Deliverable `dist/global-link-website-demos-v2.4-part1.zip` + `-part2.zip` (v2.3 zips removed from dist/). Nothing uploaded.

- v2.5 (28 Dec, phase 2 item 20cz): 14th site **Quillmark Accounting & Tax** (accounting & tax firm, `sites_f.py`; EN + AR, 4 pages each):
  monthly bookkeeping, VAT & corporate tax registration / returns support, year-end accounts & audit support (prepares the schedules
  FOR the client's auditor — no claim to be an audit firm or a registered tax agent), payroll & advisory; no prices, no licence or
  accreditation claims. Theme deep green + brass, Lora + Manrope / Amiri + IBM Plex Sans Arabic, hero `full-left`, new `calc` icon.
  Photos already in img/ and unused by the other sites: finance-0053 (hero), finance-0018, 0024, 0067, 0012, familyoffice-0004 —
  business wear, hazy generic skylines; left out finance-0008 / 0009, familyoffice-0002 / 0008 / 0010 / 0011 / 0012 / 0032
  (recognisable Dubai towers or marina in the window). Gallery says fourteen. Zips: part 1 = README-UPLOAD + gallery + sites 1–7
  (12.4 MB), part 2 = sites 8–14 (10.0 MB); v2.4 zips removed from dist/. The other 13 sites are byte-identical to v2.4 (diff of the
  unpacked zips: only index.html, index-ar.html and the new site + its 2 gallery shots differ).
  Checks: qa/qa_ar.py 1,458 pairs 0 problems / 6 warnings (as before; selftest 7/7); check.js 112 pages × 1440 + 390 px: 0 problems;
  site-qa lint.py demos 0 problems (same "#" notes as every site); ar-voice check_sites 57 Arabic pages 0; cta-lint 0, name-sweep 0;
  EN home (desktop), AR home (phone) and AR services reviewed visually. Nothing uploaded.
