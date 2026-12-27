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

Every page: QR code + WhatsApp +971 50 524 2292 (wa.me link with a pre-filled message per service), global-link.ae, legal line "Global Link Technology Solutions L.L.C – S.P.C · Licence CN-6932282" (updated 22 Dec 2026).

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
- Screens: UEC payroll / phone, CKA dashboard / staff phone, Eastwinds QMS dashboards (names hidden or not readable at print size); AI-reading, operations and IT-desk screens are rendered samples with invented data; website shots are Al Ain Community Center, LumiTech and the fictional demo set.
- Not printed, not sent, not uploaded anywhere public.

## Item 20q (14 Dec 2026)
Flyer 06 (ISO 9001): the second screen was not an Eastwinds QMS screen but a dashboard from a different client system. img/qms-ar-dashboard.jpg is now the real Eastwinds Arabic QMS dashboard (src/screen-privacy/safe). Only flyer 06 rebuilt (print-qa: 0 problems, 0 warnings).

## Item 20ab (15 Dec 2026) — Arabic review v1.2
Arabic wording of the 8 flyers' back pages and the Arabic services overview aligned with the decisions of the landing-page / message reviews (items 20u, 20y, 20z, 20aa). English unchanged; the QR pre-filled texts (WA_AR) unchanged, so every QR code is identical to 20m. 18 fixes, every old → new pair in `ar_fixes_v12.py`:
- section heading «شاهده أثناء العمل» → «شاهد النظام وهو يعمل» (system flyers) and «شاهد أمثلة» (website flyers 01 / 02 — new `see_web_h`; EN stays "See it working");
- «جاهز لمحرك جوجل» → «جاهز للظهور في جوجل» (flyers 01, 02); demo / sample notes «التجريبية / تجريبية» → «النموذجية / نموذجية» (flyers 01, 03, 07);
- AI reading: «يقرؤه الذكاء الاصطناعي ويُدخله إلى نظامك» (was «يقرأه … إلى نظامك»), 650-staff proof «تُعالَج بياناتهم لدى أحد عملائنا في أقل من ساعتين», overview «المكتوبة بخط اليد تُقرأ وتُدخل إلى نظامك»;
- «إكسل» instead of Latin Excel (flyers 03, 04); «يُستخدم يومياً» instead of «قيد الاستخدام اليومي» (flyer 04 UEC proof, flyer 07 «أنظمة لإدارة العمليات تُستخدم يومياً» — was «أنظمة تشغيل» = operating systems);
- overview: «ملف نظام حماية الأجور وقسائم الرواتب», «للشركات المتنامية», «الولايات المتحدة» (as in the who-we-are text); flyer 06 headline «محدَّث دائماً وجاهز للتدقيق» (was «حيّ» = alive).
Kept on purpose: «رمز PIN» (same as the landing pages), «جداول الدوام» (same as the landing pages; open wording call vs «كشوف الدوام» in the messages / sales kit).
New `qa/qa_ar.py` (266 EN/AR pairs incl. WA_AR: structure, numbers, Latin leftovers, punctuation, Urdu letters, banned terms, prices = only AED 2,500 on flyer 01, glossary, `<em>`; `--selftest` 9/9): before 20 problems, after **0 problems, 3 length warnings** (short Arabic QR texts and one trust label — fine). render.js 0 problems; print-qa 10 PDFs 0 problems, 6 known ppi warnings (flyers 01 / 07 / 08). Rebuilt: flyers 01–08 and the Arabic overview (English overview unchanged).

## Priority P4 (17 Dec 2026) — flyers 03 + 04 v1.3: AI timesheet-pack reading + cost model
Only flyers 03 (AI document reading) and 04 (HR, payroll & WPS) changed; same file names.
- **Flyer 03:** lead + 6 tiles now describe the portal's AI reading: whole monthly packs (one page or hundreds) read in the background; handwritten, partly bilingual and rotated pages, days-across or one-row-per-date layouts; self-check against the total written on the sheet (page read again if it does not match); unclear cells, close name matches and pages from another month flagged for a person; overtime forms counted once, overtime split only where the sheet has its own column; client sheet draft → client approval → payroll, WPS file and payslips, QuickBooks Online. Proof boxes: whole packs / self-checked / EN + AR (the earlier client staff-count figure removed — no real client figures). Screen: sample "Timesheet pack" screen (invented company) + the sample camera phone.
- **Flyer 04:** new tile "Paper timesheets read by AI"; "Client approval to WPS"; "Bill clients, sync accounts" (QuickBooks Online); lead mentions AI-read timesheets and client approval. Screens are now SAMPLE screens (client sheets → payroll flow, sample payslip phone) instead of the blurred real portal screens; UEC stays named only as "In daily use for payroll and attendance".
- **Cost line on both** (new `cost` field, amber box under the screens): "runs on your own Claude API account (you pay Anthropic directly and set your own spend limit), or we bill AI usage monthly." No per-page price.
- qa/qa_ar.py: allow-list + Claude, API, Anthropic, QuickBooks, Online; number self-test moved off the old proof box (selftest 9/9). 270 pairs: 0 problems, 3 known length warnings. render.js 0 problems; print-qa 10 PDFs 0 problems, 6 known ppi warnings; flyer 03 EN + AR and 04 AR reviewed visually.

## Priority P5 (17 Dec 2026) — client name fix
The client is **Al Ain Community Center** (not "Al Ain Civic Center"). Flyer 02 (business website: screen note EN + AR) and the services overview EN + AR ("Trusted by" chip, "Our work" note) now use the right name, and img/aacc-web.jpg is the center's current home page (same screenshot as the live landing pages). The Arabic pages keep the Latin name, as before. Other flyers unchanged. qa/qa_ar.py and ../print-qa/qa.py now flag the old name. print-qa: 0 problems (6 known ppi warnings).

## Item 20ar (18 Dec 2026) — sample screens only on flyers 05 / 06 / 08 and the services overview
Rule 17 Dec: screens use sample data only; approved clients may still be named.
- **Flyer 05 (nursery):** the blurred REAL CKA dashboard + staff phone → the SAMPLE nursery dashboard + phone from the 20am landing pages (`img/nursery-sample*.jpg`, invented "Sample Nursery"). Note: "Sample screens with an invented nursery and invented names." / «شاشات نموذجية لحضانة افتراضية وبأسماء افتراضية.» CKA Connect stays named in the proof box.
- **Flyer 06 (ISO 9001):** the blurred REAL Eastwinds QMS screens → two new SAMPLE screens from `shots_qms.py` (invented "Sample Engineering Services"): `img/qms-sample.jpg` (corrective actions / NCRs, EN) and `img/qms-sample-ar.jpg` (internal audit plan, Arabic, RTL). Note: "Sample screens with an invented company and invented data." Eastwinds stays named in the proof box.
- **Flyer 08 (social):** the r02 reel frame showed a real nursery dashboard (a staff first name and an enrolment figure) → a frame of the AI timesheet-pack reel (P3, sample screens only), `img/reel-ai-pack.jpg`.
- **Services overview EN + AR:** "Our work" shows the sample nursery dashboard and the sample payroll screen (`img/mp-pay-sample.jpg`) instead of the blurred CKA / UEC screens; note "Nursery platform and payroll portal (sample screens with invented data) · Al Ain Community Center website."; trust note "Screens in our material use sample data; client records are never shown." / «الشاشات في موادنا ببيانات نموذجية، ولا نعرض سجلات العملاء أبداً.»
- The real-screen files (cka-*, uec-*, qms-compliance, qms-ar-dashboard, dsr-laptop, reel-r02) were removed from `img/` so no rebuild can pick them up again.
- Rebuilt and replaced: flyers 05, 06, 08 and the overview EN + AR (flyers 01–04 and 07 unchanged).
- Checks: render.js 0 problems; qa/qa_ar.py 270 pairs 0 problems (3 known length warnings), selftest 9/9; ../print-qa/qa.py 10 PDFs 0 problems (6 known ppi warnings); flyer 05 AR, 06 EN, 08 EN and overview EN p2 reviewed visually.

## P7 part 2 (19 Dec 2026) — v1.3: online demo first
Abrar 19 Dec: sales by online meetings first (Microsoft Bookings + Teams). CTA band on all 8 flyers (EN + AR) and the services overview:
- Heading "Book a free 20-minute online demo (Microsoft Teams)" (AR flyers «احجز عرضاً مجانياً لمدة 20 دقيقة عبر Microsoft Teams»; AR overview «احجز عرضاً توضيحياً مجانياً لمدة 20 دقيقة عبر الإنترنت (Microsoft Teams)»); text "On Microsoft Teams, at a time that suits you …". Website flyers 01–02: "We show you sample sites on Microsoft Teams. Then send us your logo …" (was "Start your website this week").
- QR codes: still WhatsApp (same pre-filled texts, so the flyer QR codes are identical; overview QR text now asks for a free online demo). Label "Scan to book on WhatsApp" / «امسح للحجز عبر واتساب».
- `BOOKING = '{BOOKING_URL}'` in content.py: once it is the real Microsoft Bookings https link, `python3 build.py` puts that link in every QR code instead (label "Scan to book a free demo" / «امسح لحجز عرض مجاني»). Note: print-qa then reports "QR not wa.me" by design — check the QR by phone instead.
- render.js 0 problems (flyer 04 AR back page fits after shortening the QR label); print-qa 0 problems, 9 warnings (same 145-ppi hero photos + brand words as before). Same file names. Not printed, not sent.

## P7 rework (20 Dec 2026) — v1.4: online demo by request (replaces v1.3)
Abrar 19 Dec 22:06: no public booking page — enquiries go to info@global-link.ae and the Global Link support team confirms a time (Mon–Thu).
- CTA band on all 8 flyers (EN + AR) and the overview: "Request a free 20-minute online demo (Microsoft Teams)" / «اطلب عرضاً مجانياً لمدة 20 دقيقة عبر Microsoft Teams» (overview AR «اطلب عرضاً توضيحياً مجانياً لمدة 20 دقيقة عبر الإنترنت (Microsoft Teams)»); text starts "Our team will confirm a time with you, Monday to Thursday." / «يؤكد فريقنا الموعد معك من الإثنين إلى الخميس.»
- Contact row: WhatsApp · Website · **Email info@global-link.ae** (new, constant EMAIL in content.py). QR = WhatsApp (flyer texts unchanged; overview text "request a free online demo"); label "Scan to request on WhatsApp" / «امسح للطلب عبر واتساب» (one line on the AR pages).
- `BOOKING` / `{BOOKING_URL}` removed. qa/qa_ar.py allow-list + Microsoft, Teams (product name).
- Checks: render 0 problems (flyer 04 AR back page 2 px free); qa_ar 271 pairs 0 problems (3 known length warnings), selftest 9/9; print-qa 10 PDFs 0 problems, 9 warnings (known 145-ppi photos + brand words). Same file names. Not printed, not sent.

## Item 20cr (27 Dec 2026) — one voice in the Arabic
Flyer 01 Arabic lead now singular («من أنت، وماذا تقدّم، وأعمالك، وكيف يتواصل معك»), like its headline and the CTA band. qa/qa_ar.py has a new check `voice` (shared rule ../ar-voice/ar_voice.py; selftest 10/10). Only flyer 01 rebuilt.
