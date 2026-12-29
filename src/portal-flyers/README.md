# Business-portal flyers per industry (phase 2 item 20bq, 24 Dec 2026)

Services first (Abrar, 23 Dec 21:34): one A4 flyer per industry for the custom business portal, English front + Arabic back.

| File | Industry | Hero photo (Image Library) | Screens (SAMPLE, invented data) |
|---|---|---|---|
| dist/Global-Link-Portal-Flyer-P1-clinics.pdf | Clinics & medical centres | clinic-0006 | industry-lp clinic / clinic-ph |
| dist/Global-Link-Portal-Flyer-P2-real-estate.pdf | Real estate & property management | construction-0002 | industry-lp-2 realestate / -ph |
| dist/Global-Link-Portal-Flyer-P3-ac-mep-maintenance.pdf | AC, MEP & technical maintenance | mep-0009 | industry-lp-4 acmep / -ph |
| dist/Global-Link-Portal-Flyer-P4-interior-fitout.pdf | Interior fit-out & joinery | mep-0050 | industry-lp-3 fitout / -ph |
| dist/Global-Link-Portal-Flyer-P5-car-rental.pdf | Car rental & leasing | kit-carrental-01 | industry-lp-3 carrental / -ph |
| dist/Global-Link-Portal-Flyer-P6-auto-garages.pdf | Garages & auto workshops | kit-garage-04 | industry-lp-3 garage / -ph |
| dist/Global-Link-Portal-Flyer-P7-laundry.pdf | Laundry & dry cleaning | kit-laundry-01 | industry-lp-3 laundry / -ph |
| dist/Global-Link-Portal-Flyer-P8-pest-control.pdf | Pest control | kit-pest-03 | industry-lp-4 pest / -ph |
| dist/Global-Link-Portal-Flyer-P9-events.pdf | Events, production & exhibitions | hotel-0049 (124 ppi) | industry-lp-3 events / -ph |
| dist/Global-Link-Portal-Flyer-P10-engineering-consultancies.pdf | Engineering & design consultancies | construction-0010 | industry-lp-5 eng / -ph |
| dist/Global-Link-Portal-Flyer-P11-logistics.pdf | Logistics & transport | logistics-0010 | industry-lp-2 logistics / -ph |
| dist/Global-Link-Portal-Flyer-P12-trading.pdf | Trading & distribution | trading-0006 (no person, no skyline) | industry-lp-2 trading / -ph |
| dist/Global-Link-Portal-Flyer-P13-security-services.pdf | Security guarding services | kit-security-01 | industry-lp-3 security / -ph |
| dist/Global-Link-Portal-Flyer-P14-schools-training.pdf | Schools & training centres | schools-0015 (adult learners from behind) | industry-lp-2 school / -ph |
| dist/Global-Link-Portal-Flyer-P15-accounting-firms.pdf | Accounting, audit & tax firms | finance-0018 (figures not readable, no landmark) | industry-lp-4 accounting / -ph |
| dist/Global-Link-Portal-Flyer-P16-law-firms.pdf | Law firms & legal consultants | finance-0080 (team reviewing files, business wear, hazy generic towers; papers not readable) | industry-lp-5 legal / -ph |
| dist/Global-Link-Portal-Flyer-P17-recruitment-agencies.pdf | Recruitment agencies | manpower-0004 (recruiters interviewing a candidate, business wear, hazy generic towers; already used by the recruitment starter preset) | industry-lp-5 recruit / -ph |
| dist/Global-Link-Portal-Flyer-P18-catering.pdf | Catering & central kitchens | restaurant-0034 (kitchen staff in hairnets and gloves, work wear, generic towers; also the catering starter preset hero) | industry-lp-5 catering / -ph |

- **Wording:** tag, headline, lead and the 6 modules are read at build time from the checked industry landing pages
  (`../industry-lp*/content.py`, Arabic reviewed in 20z / 20al), so flyer and page always match. Proof boxes (no counts, no
  client names): UAE · KSA business systems in daily use / EN + AR screens, PDFs and messages / fixed quote in writing after a
  free online demo. No prices, no client screens, no person named.
- **Layout, CTA, QR, legal line** come from `../sales-flyers/build.py` (v1.4 request flow: "Request a free 20-minute online demo
  (Microsoft Teams)", "Our team will confirm a time with you, Monday to Thursday", WhatsApp · website · info@global-link.ae,
  WhatsApp QR with a short pre-filled text per industry, Global Link Technology Solutions L.L.C – S.P.C · Licence CN-6932282).
- **Overview sheet (20bs, 24 Dec 2026):** dist/Global-Link-Portal-Flyers-Overview-EN.pdf + -AR.pdf — one A4 page each:
  all industries in `SERIES` (number, Image Library photo, tag, headline, 6 modules from the same landing-page wording),
  "Every portal includes" (EN + AR, access by role / audit log / daily backups, built around you, fixed quote after a free
  online demo — wording of the checked services overview), request-demo CTA + WhatsApp QR ("a demo of a business portal"),
  legal line. Hero photo globallink-0026 (empty office, no person). `python3 overview.py` (after build.py; it adds its QR
  to out/qr.json). A new line in `SERIES` appears on the sheet too — check it still fits one page (render "free" > 0).
- **Add an industry:** one line in `SERIES` (content.py) with a landing-page key, a library photo (check for national dress /
  landmarks) and two short WhatsApp texts; then `python3 build.py && python3 qa.py`.

## Build and check
```
pip install qrcode            # + Node Playwright (pre-installed)
python3 build.py              # out/*.html, dist/*.pdf, out/prev/*.png
python3 overview.py           # overview sheet EN + AR
python3 qa.py --selftest      # 8/8
python3 qa.py --md dist/QA-REPORT.md
python3 ../print-qa/qa.py dist/*.pdf   # fonts, A4, QR decode
```
24 Dec 2026: render 0 problems, qa.py 0 problems (QR versions 7–10, limit 11), print-qa 0 problems / 0 warnings,
cta-lint 0, name-sweep 0; all 8 pages reviewed visually.
24 Dec 2026 (20br, part 2: P5–P10): render 0, qa.py 0 (selftest 6/6), print-qa 0 problems / 2 warnings (P9 events photo
124 ppi — the library has no higher-resolution events photo yet), cta-lint 0, name-sweep 0; 12 new pages reviewed visually. Not printed, not sent, not uploaded anywhere.
24 Dec 2026 (20bs, overview sheet EN + AR): render 0 problems (free 13 px AR), qa.py 0 problems (selftest 8/8 incl. dropped
industry + price on the overview; overview QR versions 7 / 8), print-qa 12 PDFs 0 problems / 2 warnings (P9 as before),
cta-lint 0, name-sweep 0; both pages reviewed visually. Not printed, not sent, not uploaded anywhere.
24 Dec 2026 (20bt, part 3: P11 logistics, P12 trading, P13 security guarding + overview v2 with 13 industries): flyers render 0
problems (tightest page 2 px, P6/P8 as before); overview now a 3-column compact grid when SERIES > 10 (hero 53 mm, closing
card "Another industry?" / «قطاع آخر؟» in the empty cells), range P1–P13 in the lead read from SERIES; render free 12 px EN /
46 px AR. qa.py 0 problems (selftest 9/9: new fault "Our prices start low"; ALLOW list for the trading page's own wording
"from your price list" / "supplier prices" / "Stock, prices, customer balance" — the client's prices, not ours); QR versions
7–10 (logistics AR text shortened from version 11 to 10); print-qa 15 PDFs 0 problems / 2 warnings (P9 as before); cta-lint 0;
name-sweep 0; the 6 new pages + both overview pages reviewed visually. Not printed, not sent, not uploaded anywhere public.
25 Dec 2026 (20cc, part 4: P14 schools & training centres + overview v3 with 14 industries): wording from the checked
schools-training landing page, except one module line changed on the flyer only (MOD_OVERRIDE in content.py): "Students enrol
from your website or a WhatsApp link." / «يسجّل الطالب من موقعك أو من رابط واتساب.» — the page says "enrol and pay"; online
paying is left out as in the schools Q&A sheet (20bz) until payment links go live. Photo schools-0015 added to
../website-demos/img (Image Library, no landmark, no national dress). Render 0 problems (P14 free 33 / 24 px; overview free
12 px EN / 32 px AR, one closing card), qa.py 0 problems (selftest 9/9; QR versions 8 / 10), print-qa 16 PDFs 0 problems /
2 warnings (P9 as before), cta-lint 0, name-sweep 0; P14 both pages + both overview pages reviewed visually. Not printed,
not sent, not uploaded anywhere public.

## Item 20cr (27 Dec 2026) — one voice in the Arabic
Overview AR closing card now singular («أخبرنا كيف تعمل، وسنعرض لك بوابة مصممة حول عملك …»). qa.py checks the Arabic pages for plural "you" (shared rule ../ar-voice/ar_voice.py; selftest 10/10). Only the Arabic overview rebuilt.

## Item 20dc (29 Dec 2026) — P15 accounting, audit & tax firms + overview v4 (P1–P15)
One line in `SERIES`: wording read unchanged from the checked industry-lp-4 `accounting-firms` page (tag, headline, lead,
6 modules: clients & engagements, deadlines, client portal, timesheets, fees & invoicing, workflow & review); set-4 SAMPLE
screens accounting.jpg / accounting-ph.jpg (invented firm and clients); hero finance-0018 (already cleared in 20cz: figures
not readable, generic towers, no landmark, no national dress); WhatsApp "a demo of the system for accounting firms" /
«مرحباً، أود عرضاً لنظام مكاتب المحاسبة.». No prices, no client names. Overview v4: 15 cards fill the 3-column grid (no
closing card any more). Render 0 problems (P15 free 18 / 24 px; overview free 12 px EN / 32 px AR), qa.py 17 pages 0 problems
(selftest 10/10; QR versions 8 / 10), print-qa 17 PDFs 0 problems / 4 warnings (P9 as before; P15 hero 145 ppi — the
library copy is 1200 px), Arabic voice guard OK, cta-lint 0, name-sweep 0; P15 both pages + both overview pages reviewed
visually. P1–P14 PDFs kept as committed (same content). Not printed, not sent, not uploaded anywhere public.
29 Dec 2026 (20de, part 6: P16 law firms & legal consultants + overview v5 with 16 industries): wording read unchanged from the
checked industry-lp-5 'law-firms' page (tag, headline "Every hearing on the calendar, every hour on the invoice.", lead, 6
modules), set-5 SAMPLE screens legal / legal-ph (invented firm, invented clients), hero finance-0080 copied from the Image Library
into ../website-demos/img (rejected after a look: familyoffice-0070 / 0058 — national dress; 0062 — a child; 0081 / manpower-0069
— recognisable towers). No prices, no claim about courts or licences, no person named. Overview: 16 cards -> 4 x 4 grid (class c4:
thumb strip 7 mm on top of each card, hero 56 mm, no closing card). Checks: render 0 problems (P16 free 2 / 24 px; overview free
EN > 18 / AR 18 px), qa.py 18 pages 0 problems (selftest 10/10; QR versions 8 / 10), print-qa 18 PDFs 0 problems / 6 warnings
(P9 124 ppi; P15 + P16 heroes 145 ppi, library copies are 1200 px), Arabic voice guard OK, check_sheets 0, cta-lint 0,
name-sweep 0; P16 both pages + both overview pages reviewed visually. P1–P15 PDFs unchanged (committed files kept).
29 Dec 2026 (20dg, part 7: P17 recruitment agencies + overview v6 with 17 industries): wording read unchanged from the checked
industry-lp-5 'recruitment-agencies' page (tag, headline "Every CV searchable, every placement invoiced.", lead, 6 modules: job
orders, candidates & AI CV reading, shortlists, interviews & offers, joining documents, fees & invoicing), set-5 SAMPLE screens
recruit / recruit-ph (invented agency and candidates), hero manpower-0004 (no national dress, no landmark). WhatsApp "a demo of
the system for recruitment agencies" / «مرحباً، أود عرضاً لنظام مكاتب التوظيف.». No prices, no client names, no person named.
Overview: 17 cards no longer fit 4 x 4 (97 / 110 px over A4), so 17-20 industries use a new 5-column grid (class c5: 6 mm photo
strip, hero 52 mm, closing card "Another industry?" in the free cells). Checks: render 0 problems (P17 free 18 / 24 px; overview
free 6 px EN / 17 px AR), qa.py 19 pages 0 problems (selftest 10/10; QR versions 8 / 9), print-qa 19 PDFs 0 problems / 8
warnings (P9 124 ppi; P15, P16, P17 heroes 145 ppi — library copies are 1200 px), Arabic voice guard OK, check_sheets 0, cta-lint
0, name-sweep 0; P17 both pages + both overview pages reviewed visually. P1-P16 PDFs unchanged (committed files kept).
