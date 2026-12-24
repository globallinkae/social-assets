# Business-portal flyers per industry (phase 2 item 20bq, 24 Dec 2026)

Services first (Abrar, 23 Dec 21:34): one A4 flyer per industry for the custom business portal, English front + Arabic back.

| File | Industry | Hero photo (Image Library) | Screens (SAMPLE, invented data) |
|---|---|---|---|
| dist/Global-Link-Portal-Flyer-P1-clinics.pdf | Clinics & medical centres | clinic-0006 | industry-lp clinic / clinic-ph |
| dist/Global-Link-Portal-Flyer-P2-real-estate.pdf | Real estate & property management | construction-0002 | industry-lp-2 realestate / -ph |
| dist/Global-Link-Portal-Flyer-P3-ac-mep-maintenance.pdf | AC, MEP & technical maintenance | mep-0009 | industry-lp-4 acmep / -ph |
| dist/Global-Link-Portal-Flyer-P4-interior-fitout.pdf | Interior fit-out & joinery | mep-0050 | industry-lp-3 fitout / -ph |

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
cta-lint 0, name-sweep 0; all 8 pages reviewed visually. Not printed, not sent, not uploaded anywhere.
