# Social post drafts · January 2027 (phase 2 item 15)

**DRAFTS ONLY.** Nothing here is in Buffer, scheduled or posted, and nothing is added to plan.json. Abrar reviews first.

- 20 posts, Mon–Fri 4–29 Jan 2027, 09:00 Dubai, LinkedIn + Instagram (40 calendar entries).
- Weekly rhythm: Mon tip · Tue client story · Wed product screen · Thu Arabic · Fri behind the build / websites / industries / call to action.
- LinkedIn gets post N on day N. Instagram gets the next post of the same week (Fri → Mon), so the two channels never show the same post on the same day, and each image is used once per channel.
- Arabic posts p04, p09, p14, p19: Instagram caption in Arabic, LinkedIn caption EN + AR.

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
No prices. Client names only UEC, CKA Connect / Creative Kids Academy, Eastwinds, LumiTech and Al Ain Civic Center. No Al Falaj. Invented people only, no national dress. Sample screens and demo websites are labelled on the image. Big-company tone. Emoji and hashtag counts follow the social rulebook (LinkedIn ≤ 1 emoji and 5 hashtags, Instagram ≤ 3 emoji and **5 hashtags** — Instagram's limit since Dec 2025; v1.1 13 Dec 2026, see src/social-qa).
