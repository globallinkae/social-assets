# Company-website flyers per industry (phase 2 item 20bw, 25 Dec 2026)

Services first (Abrar, 23 Dec 21:34): one A4 flyer per industry for a company website, English front + Arabic back.
Same layout, CTA band (website version), contact row, WhatsApp QR and legal line as the sales flyers (`../sales-flyers`, v1.4
request flow) and the business-portal flyers (`../portal-flyers`).

| File | Industry | Hero photo (Image Library) | Screens (website demo set, fictional company) |
|---|---|---|---|
| dist/Global-Link-Website-Flyer-W1-nurseries.pdf | Nurseries | nursery-0015 | Little Lanterns Nursery |
| dist/Global-Link-Website-Flyer-W2-contracting.pdf | Contracting | construction-0001 | Sandline Contracting |
| dist/Global-Link-Website-Flyer-W3-clinics.pdf | Clinics | clinic-0014 | Meadowcare Medical |
| dist/Global-Link-Website-Flyer-W4-real-estate.pdf | Real estate | realestate-0009 (145 ppi) | Keystone Bay Properties |
| dist/Global-Link-Website-Flyer-W5-restaurants-cafes.pdf | Restaurants & cafés | restaurant-0003 | Saffron & Salt |
| dist/Global-Link-Website-Flyer-W6-cleaning-facility-services.pdf | Cleaning & facility services | cleaning-0014 | Brightway Facility Services |
| dist/Global-Link-Website-Flyer-W7-salon-spa.pdf | Salons & spas | salon-0031 | Amberleaf Salon & Spa |
| dist/Global-Link-Website-Flyer-W8-gym-fitness.pdf | Gyms & fitness clubs | gym-0003 | Ironpeak Fitness Club |
| dist/Global-Link-Website-Flyer-W9-logistics.pdf | Logistics | logistics-0014 | Northgate Logistics |
| dist/Global-Link-Website-Flyer-W10-trading.pdf | Trading | trading-0030 | Crestmark General Trading |
| dist/Global-Link-Website-Flyer-W11-it-companies.pdf | IT companies | it-0007 (145 ppi) | Bluecircuit IT Solutions |
| dist/Global-Link-Website-Flyer-W12-marine-services.pdf | Marine services | marine-0040 | Harbourline Marine Services |
| dist/Global-Link-Website-Flyer-W13-training-centres.pdf | Training centres | schools-0015 | Talewood Training Institute |
| dist/Global-Link-Website-Flyer-W14-accounting-tax-firms.pdf | Accounting & tax firms | finance-0024 | Quillmark Accounting & Tax |
| dist/Global-Link-Website-Flyers-Overview-EN.pdf / -AR.pdf | Overview sheet: W1–W14 (3 columns + closing card since 20co; 14 cards + closing card since 20da) (photo, tag, headline, 3 industry lines) + "every website includes" | globallink-0026 (no person) | — |

- **Screens:** `shots.js` renders each demo home page (desktop 1400×875 + phone 600×1300) from `../website-demos/out`;
  the English page shows the English site, the Arabic page the Arabic one. Hero photos differ from the demo's own hero.
- **Wording:** tag, headline, lead and 3 industry lines per flyer (EN + AR, written for 20bw, Arabic checked by Claude) +
  3 common lines from flyer 02 (business website). Proof: EN + AR / 2–4 weeks / fixed quote after a free online demo.
  No prices, no client names or screens, no person named.
- Part 2 (25 Dec, later run): W7–W12 from sites_c / sites_d + overview sheet (`overview.py`, copied from ../portal-flyers; 12 cards in 2 columns).

## Build and check
```
pip install qrcode
(cd ../website-demos && python3 build.py && python3 -m http.server 8731 -d out &)
node shots.js http://localhost:8731 <demo slugs…>
python3 build.py && python3 overview.py && python3 qa.py --selftest && python3 qa.py --md dist/QA-REPORT.md
python3 ../print-qa/qa.py dist/*.pdf
```
25 Dec 2026: render 0 problems (free 33 px EN / 24 px AR), qa.py 0 problems (selftest 9/9 incl. wrong-language screen and a
client name), QR versions 7–10, print-qa 6 PDFs 0 problems / 2 warnings (W4 photo 145 ppi), cta-lint 0, name-sweep 0; all
12 pages reviewed visually. Not printed, not sent, not uploaded anywhere public.

25 Dec 2026 (part 2): W7–W12 + overview EN/AR — render 0 problems, qa.py 14 pages 0 problems (selftest 11/11, incl. a dropped
industry and a price on the overview), QR versions 7–11, print-qa 14 PDFs 0 problems / 4 warnings (W4 + W11 photos 145 ppi),
cta-lint 0, name-sweep 0; W7, W8, W10, W11, W12 and both overview pages reviewed visually. "trial" stays banned, so the gym
flyer asks for a tour / membership call.

27 Dec 2026 (item 20co): W13 training centres from the Talewood Training Institute demo site (website demo set v2.3, item 20cn),
hero schools-0015 (computer classroom; not the demo's own hero); overview → 13 cards in 3 columns with the "Another
industry?" card in the 2 free cells, hero 61 mm. render 0 problems (W13 free 17 px EN / 24 px AR; overview 41 / 55 px),
qa.py 15 pages 0 problems (selftest 11/11), QR versions 7 / 10, print-qa 15 PDFs 0 problems / 4 warnings (W4 + W11 as before),
cta-lint 0, name-sweep 0, qa_flyers 0; W13 both pages and both overview pages reviewed visually. W1–W12 PDFs unchanged.

27 Dec 2026 (item 20cq): **one voice in the Arabic.** The flyers speak to the owner in the singular (headline, lead, CTA band
«اطلب … معك», «ماذا تحصل عليه»), but 17 phrases in W1, W2, W3, W6, W7, W8, W9, W11, W12, W13 and the overview's closing card
used the plural «-كم / تحافظون / حدّثونا». All → singular (`ar_voice_20cq.py`, every old → new pair; English unchanged).
qa.py has a new voice rule (plural pronoun -كم, ت…ون, plural imperative …وا / …ونا on the Arabic page; third-person «يتصلوا» allowed);
selftest 12/12. render 0 problems, qa.py 15 pages 0 problems, print-qa 15 PDFs 0 problems / 4 warnings (W4 + W11 as before),
cta-lint 0, name-sweep 0; W11 Arabic page and the Arabic overview reviewed visually. W4, W5, W10 and the English overview unchanged.

28 Dec 2026 (item 20da): W14 accounting & tax firms from the Quillmark Accounting & Tax demo site (website demo set v2.5,
item 20cz), hero finance-0024 (accountant with papers, hazy generic skyline; not the demo's own hero finance-0053). No
claim that a client firm is an audit firm or a registered tax agent; no prices. Overview → 14 cards in 3 columns, closing
card in the 1 free cell. render 0 problems (W14 free 33 px EN / 24 px AR; overview 40 / 55 px), Arabic voice guard OK,
qa.py 16 pages 0 problems (selftest 12/12), QR versions 7 / 10, print-qa 16 PDFs 0 problems / 4 warnings (W4 + W11 as
before), cta-lint 0, name-sweep 0, check_sheets 15 pieces 0; W14 both pages and the Arabic overview reviewed visually.
W1–W13 PDFs unchanged (text identical, committed files kept).
