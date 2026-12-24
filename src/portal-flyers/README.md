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

- **Wording:** tag, headline, lead and the 6 modules are read at build time from the checked industry landing pages
  (`../industry-lp*/content.py`, Arabic reviewed in 20z / 20al), so flyer and page always match. Proof boxes (no counts, no
  client names): UAE · KSA business systems in daily use / EN + AR screens, PDFs and messages / fixed quote in writing after a
  free online demo. No prices, no client screens, no person named.
- **Layout, CTA, QR, legal line** come from `../sales-flyers/build.py` (v1.4 request flow: "Request a free 20-minute online demo
  (Microsoft Teams)", "Our team will confirm a time with you, Monday to Thursday", WhatsApp · website · info@global-link.ae,
  WhatsApp QR with a short pre-filled text per industry, Global Link Technology Solutions L.L.C – S.P.C · Licence CN-6932282).
- **Add an industry:** one line in `SERIES` (content.py) with a landing-page key, a library photo (check for national dress /
  landmarks) and two short WhatsApp texts; then `python3 build.py && python3 qa.py`.

## Build and check
```
pip install qrcode            # + Node Playwright (pre-installed)
python3 build.py              # out/*.html, dist/*.pdf, out/prev/*.png
python3 qa.py --selftest      # 6/6
python3 qa.py --md dist/QA-REPORT.md
python3 ../print-qa/qa.py dist/*.pdf   # fonts, A4, QR decode
```
24 Dec 2026: render 0 problems, qa.py 0 problems (QR versions 7–10, limit 11), print-qa 0 problems / 0 warnings,
cta-lint 0, name-sweep 0; all 8 pages reviewed visually.
24 Dec 2026 (20br, part 2: P5–P10): render 0, qa.py 0 (selftest 6/6), print-qa 0 problems / 2 warnings (P9 events photo
124 ppi — the library has no higher-resolution events photo yet), cta-lint 0, name-sweep 0; 12 new pages reviewed visually. Not printed, not sent, not uploaded anywhere.
