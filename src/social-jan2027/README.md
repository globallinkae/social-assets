# Social post drafts · January 2027 (phase 2 item 15)

**DRAFTS ONLY.** Nothing here is in Buffer, scheduled or posted, and nothing is added to plan.json. Abrar reviews first.

- 20 posts, Mon–Fri 4–29 Jan 2027, 09:00 Dubai, LinkedIn + Instagram (40 calendar entries).
- Weekly rhythm: Mon tip · Tue client story · Wed product screen · Thu Arabic · Fri behind the build / websites / industries / call to action.
- LinkedIn gets post N on day N. Instagram gets the next post of the same week (Fri → Mon), so the two channels never show the same post on the same day, and each image is used once per channel.
- Arabic posts p04, p09, p14, p19: Instagram caption in Arabic, LinkedIn caption EN + AR.

## v1.8 (20 Dec 2026, item 20ba)
Call to action → the 19 Dec request flow (no self-booking): "Book a free 20-minute demo" / "Book a demo" / «احجز عرضًا مجانيًا» replaced by "Request a free 20-minute online demo" (LinkedIn adds Microsoft Teams + "our team will confirm a time with you, Monday to Thursday"; Arabic = landing pages v2.1). Captions p04, p05, p13, p18, p20; image footers p13 + p18. Script: ../social-cta-v2/apply.py. social-qa bans booking wording and Abrar's name / "founder" from now on. 0 problems / 1 intended warning; render 0.

## v1.7 (18 Dec 2026, item 20au)
p04, p12 and p13 no longer show real (blurred) Eastwinds screens — now every screen in the set is a SAMPLE with invented data (17 Dec rule). p04 (Arabic) → sample Arabic internal-audit screen (../sales-flyers/img/qms-sample-ar.jpg, 20ar), note «شاشة نموذجية · بيانات افتراضية»; p12 (Eastwinds client story) → sample daily supervision reports laptop + surveyor phone (../industry-lp-2/img/marine-dsr.jpg / marine-dsr-ph.jpg, 20as) — Eastwinds stays named as the client, as on the marine landing page; p13 (ISO 9001) → sample corrective-actions laptop + NCR phone (qms-sample.jpg / marine-ncr-ph.jpg). Notes "Names hidden" → "Sample screens · invented data"; alt texts say sample. Captions unchanged. The v1.6 build could no longer find qms-ar-dashboard.jpg (removed from sales-flyers in 20ar) — fixed by this change. Unused real-screen copies img/cka-dashboard.jpg, cka-staff-phone.jpg, uec-phone.jpg removed. social-qa now flags real client screen files and a "Names hidden" note.

## v1.6 (18 Dec 2026, item 20an)
No post shows a real client screen any more (17 Dec rule: screens use sample data only, no real figures). p02 / p08 use the SAMPLE manpower payroll + worker phone from src/industry-lp (20am) and a new sample site check-in phone; p06 / p16 a new sample bilingual payslip (invented worker, adds up: 1,600 + 225 + 300 − 100 = 2,025); p07 / p09 the sample nursery dashboard, class tablet and staff policies phone. New screens: `shots_v16.py` → img/site-checkin-ph.jpg, img/payslip-doc.jpg. UEC's staff count and payroll time removed from p02 (now "In daily use — payroll from the site gate to the bank file") and the p08 LinkedIn caption; client quotes unchanged. Sample notes added under p07 / p08 / p09. Eastwinds screens in p04 / p12 / p13 kept (Eastwinds is the named proof, as on the marine landing page). social-qa: 0 problems, 1 intended warning; render 0 problems.

## v1.5 (17 Dec 2026, priority P5)
Client name fixed: **Al Ain Community Center** (was "Al Ain Civic Center") in p17 (image chip, sub line, alt text, IG + LinkedIn captions), and p17 now shows the center's current home page (same screenshot as the live landing pages). Caption line reworded to "a garden shopping address in Al Jimi". Only p17, the xlsx, calendar.csv, captions.md and the contact sheet changed.

## v1.4 (15 Dec 2026, item 20ac)
Arabic wording of the Arabic posts aligned with the decisions in the landing pages, flyers and sales kit (English unchanged; every old → new pair in `ar_fixes_v14.py`): p04 «بدّل اللغة بضغطة واحدة مع بقاء البيانات نفسها»; p14 demo-site note «مواقع نموذجية» (was «تجريبية» = trial), Google-ready «جاهز للظهور في جوجل», «صفحات سريعة مصمَّمة للهاتف أولًا»; p19 «بخط اليد», «إكسل» in Arabic text, LinkedIn line matches the Instagram line. Changed images: p04, p14, p19 (+ xlsx, calendar.csv, captions.md, contact sheet). social-qa now has an Arabic glossary check (`--selftest`: 8/8 caught, 0 false positives); before 4 problems, after 0 problems / 1 intended warning. render.js 0 problems; the 3 images reviewed visually.

## v1.3 (14 Dec 2026, item 20q)
p04 (Arabic "systems" post) now shows the real Eastwinds Arabic QMS dashboard; the previous laptop screen came from a different client system and was mislabelled. Only p04, the xlsx and the contact sheet changed. social-qa: 0 problems.

## v1.2 (14 Dec 2026, item 20o)
The real UEC / CKA screens now come from src/screen-privacy/safe (copied into img/, sales-flyers/img and industry-lp/img): every readable personal name and real pay figure is blurred. Changed images: p02, p06, p07, p08, p09, p16 (+ xlsx thumbnails and contact sheet). Text unchanged; social-qa: 0 problems.

## Files (dist/)
- `images/pNN-<theme>.jpg`: 1080×1350 post images
- `Global-Link-Social-January-2027.xlsx`: About + Calendar (40 rows, status drop-down) + Posts (thumbnails, dates, alt text)
- `calendar.csv`: same as the Calendar sheet (UTF-8 with BOM)
- `captions.md`: every caption with hashtags and alt text, ready to paste
- `contact-sheet.pdf`: all 20 images on 2 A4 pages

## Rebuild
`python3 build.py` (needs Node + Playwright, Pillow, openpyxl). Copy is in `content.py`. `render.js` checks each image for broken images, footer overlap and overflow (last run: 0 problems).
Pictures are taken from earlier builds in this repo: library photos (Global Link Image Library) and screens from src/sales-flyers, src/industry-lp, src/industry-lp-2 and src/website-demos. Fonts come from src/website-demos/fonts (OFL).

## Rules applied
No prices. Client names only UEC, CKA Connect / Creative Kids Academy, Eastwinds, LumiTech and Al Ain Community Center. No Al Falaj. Invented people only, no national dress. Sample screens and demo websites are labelled on the image. Big-company tone. Emoji and hashtag counts follow the social rulebook (LinkedIn ≤ 1 emoji and 5 hashtags, Instagram ≤ 3 emoji and **5 hashtags** — Instagram's limit since Dec 2025; v1.1 13 Dec 2026, see src/social-qa).
