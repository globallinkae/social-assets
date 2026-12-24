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

- **Screens:** `shots.js` renders each demo home page (desktop 1400×875 + phone 600×1300) from `../website-demos/out`;
  the English page shows the English site, the Arabic page the Arabic one. Hero photos differ from the demo's own hero.
- **Wording:** tag, headline, lead and 3 industry lines per flyer (EN + AR, written for 20bw, Arabic checked by Claude) +
  3 common lines from flyer 02 (business website). Proof: EN + AR / 2–4 weeks / fixed quote after a free online demo.
  No prices, no client names or screens, no person named.
- Part 2 (next run): salon & spa, gym, logistics, trading, IT company, marine services (sites_c / sites_d) + an overview sheet.

## Build and check
```
pip install qrcode
(cd ../website-demos && python3 build.py && python3 -m http.server 8731 -d out &)
node shots.js http://localhost:8731 <demo slugs…>
python3 build.py && python3 qa.py --selftest && python3 qa.py --md dist/QA-REPORT.md
python3 ../print-qa/qa.py dist/*.pdf
```
25 Dec 2026: render 0 problems (free 33 px EN / 24 px AR), qa.py 0 problems (selftest 9/9 incl. wrong-language screen and a
client name), QR versions 7–10, print-qa 6 PDFs 0 problems / 2 warnings (W4 photo 145 ppi), cta-lint 0, name-sweep 0; all
12 pages reviewed visually. Not printed, not sent, not uploaded anywhere public.
