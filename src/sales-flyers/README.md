# Sales flyers (phase 2 item 12)

One A4 flyer per main service (English front page + Arabic back page) and a 2-page services overview (EN and AR).

| File | Service |
|---|---|
| dist/Global-Link-Flyer-01-one-page-website.pdf | One-page website (only price shown anywhere: "From AED 2,500") |
| dist/Global-Link-Flyer-02-business-website.pdf | Business website |
| dist/Global-Link-Flyer-03-ai-document-reading.pdf | AI document reading |
| dist/Global-Link-Flyer-04-hr-payroll-wps.pdf | HR, payroll & attendance with WPS |
| dist/Global-Link-Flyer-05-nursery-platform.pdf | Nursery platform & parent app |
| dist/Global-Link-Flyer-06-iso-9001-quality-portal.pdf | ISO 9001 quality portal |
| dist/Global-Link-Flyer-07-operations-portal.pdf | Operations portal |
| dist/Global-Link-Flyer-08-managed-social-media.pdf | Managed social media |
| dist/Global-Link-Services-Overview-EN.pdf / -AR.pdf | 2-page services overview |

Every page: QR code + WhatsApp +971 50 524 2292 (wa.me link with a pre-filled message per service), global-link.ae, legal line "Global Link International LLC" (rebrand not applied yet).

## Changes
- 14 Dec 2026 (phase 2 item 20o): the UEC payroll / staff-phone and CKA dashboard / staff-phone screens in img/ are now the blurred masters from src/screen-privacy (no readable personal names or real pay figures). Rebuilt: flyer 04 (HR & payroll), flyer 05 (nursery) and the services overview EN + AR; other flyers unchanged. print-qa: 0 problems.
- 13 Dec 2026 (phase 2 item 20m, print QA): the QR code on each Arabic back page now opens WhatsApp with an Arabic pre-filled text (`WA_AR` in content.py; v1.0 used the English text on both pages). The texts are kept short, so every QR code has modules of at least 0.4 mm at print size. Same file names. Checked with ../print-qa/qa.py: 0 problems.

## Build
```
pip install qrcode
python3 build.py        # writes out/*.html, renders dist/*.pdf + out/prev/*.png via render.js (Playwright)
```
`content.py` holds all EN/AR copy; `img/` = photos from the Global Link Image Library (AI-generated) + client / sample screens; fonts come from ../website-demos/fonts (OFL, self-hosted).
render.js reports any page whose content is taller than A4 or overlaps the footer (0 problems at v1.0).

## Review points for Abrar
- Arabic copy (checked by Claude) and the claims: "650 staff processed by one client in under 2 hours" (AI reading, reused from the month-1 ads), "Eastwinds: integrated management portal built by Global Link" (ISO flyer, screens from the Eastwinds portal), "UEC: in daily use", "CKA Connect built by Global Link", "Clients in four countries".
- Screens: UEC payroll / phone, CKA dashboard / staff phone, Eastwinds QMS dashboards (names hidden or not readable at print size); AI-reading, operations and IT-desk screens are rendered samples with invented data; website shots are Al Ain Civic Center, LumiTech and the fictional demo set.
- Not printed, not sent, not uploaded anywhere public.

## Item 20q (14 Dec 2026)
Flyer 06 (ISO 9001): the second screen was not an Eastwinds QMS screen but a dashboard from a different client system. img/qms-ar-dashboard.jpg is now the real Eastwinds Arabic QMS dashboard (src/screen-privacy/safe). Only flyer 06 rebuilt (print-qa: 0 problems, 0 warnings).
