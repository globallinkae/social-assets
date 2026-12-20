# Social videos · style v2 rebuild (break work, Dec 2026)

Prepared only — NOT posted, NOT in Buffer, plan.json NOT changed. Abrar decides on Monday 14 Dec.

- `make.py` + `specs_b3.py` + `engine.html` + `rec.js` + `music.py`: 1080×1920, 60 fps, frame-by-frame render, Kokoro voice, original FluidSynth music (own style/seed/key per video), loudness ≈ −14 LUFS.
- Frame 1 = clear title frame (TikTok cover); hook words "pop" instead of fading in.
- `img/`: device screens recovered from the batch-3 reels (`extract_screens.py`, originals were in a lost scratchpad) + ads-month1 screens. Personal names on payslip / staff phone / release log / HR overview are blurred.
- `videos/`: finished MP4s (-tt = TikTok, -ig = separate Instagram version: different hook, screen order, voice, music, ending).
- Run: `TTS=<dir with kokoro-v1.0.onnx + voices-v1.0.bin> python3 make.py <name>...`

## Status (see claude/break-work-queue.md in the Global Link project)
| Topic | TikTok date | TT | IG |
|---|---|---|---|
| r01 NCR | 11 Dec | already scheduled in Buffer with the old reel — not rebuilt | — |
| r02 nursery staff | 12 Dec | done | done |
| r03 install | 13 Dec | done (sample screens, 11 Dec) | done |
| r04 cleaning | 14 Dec | done (sample AED screens, 11 Dec) | done |
| r05 audit documents | 15 Dec | done | done |
| r06 payslips | 16 Dec | done | done |
| r07 learning app / quiz | 17 Dec | done | done |
| r08 Arabic day | 18 Dec | needs Arabic voice (Flow TTS / Chrome relay) — for Abrar | — |
| r09 marine website | 19 Dec | done | done |
| r10 daily report PDF | 20 Dec | done | done |
| r11 private office | 21 Dec | done (sample screens, no office name, 11 Dec) | done |
| r12 LED website | 22 Dec | done | done |
| r13 year end | 23 Dec | done | done |
| r14 tablet sign-in | 24 Dec | done | done |

Instagram caption drafts: captions-ig.md. Names blurred also on the Eastwinds invoice (bill-to), DSR sign-offs and the quiz app header.

## r03 / r04 / r11 rebuilt (11 Dec, phase 2 item 18)
- `shots_b4.py` renders 9 fresh SAMPLE screens into `img/` (inst-orders, inst-service, inst-tech-ph, clean-profit, clean-payroll, clean-crew-ph, po-entities, po-payroll, po-approve-ph): invented companies/people, AED, small "Sample screen · invented data" note. No client data, no Rs, no private-office details.
- `specs_b4.py` = copy/voices/music for r03-install-tt/-ig, r04-cleaning-tt/-ig, r11-office-tt/-ig (make.py loads it after specs_b3).
- Still open: r01 (already in Buffer with the old reel), r08 Arabic (needs an Arabic voice), AI presenter sample (needs Flow video).

## Privacy rebuild (phase 2 item 20p, 14 Dec 2026)
r02-nursery-staff, r06-payslips, r13-year-end and r14-tablet-signin (tt + ig) were rebuilt from the blurred safe screens of src/screen-privacy (UEC payroll / overview / staff phone, CKA dashboard / staff phone / class tablet). Two more fixes in this rebuild: **img/uec-staff-phone.jpg** (r06-tt) still showed the worker's first name under the header → blurred; **r13-year-end-tt** used img/ops-dashboard-aed.jpg with real AED figures → the scene now shows the SAMPLE screen clean-profit.jpg (invented data), and ops-dashboard-aed.jpg itself is blurred. Frames checked on videos/contact-sheet-r02-r06-r13-r14.jpg: no readable personal names, real figures or child names. Same copy, voices, music seeds as before. Drafts only — plan.json, media/ and Buffer untouched.

## Item 20q (14 Dec 2026)
r10-daily-pdf-ig rebuilt: img/ew-invoice.jpg now blurs the real project line, subject and every amount (src/screen-privacy). img/qms-chat-phone.jpg and img/uec-attendance.jpg replaced by blurred masters; img/qms-ar-dashboard.jpg is now the Eastwinds Arabic QMS dashboard. Frames: videos/contact-sheet-r10-ig-20q.jpg. Drafts only — plan.json, media/ and Buffer untouched.

## Priority P3 (17 Dec 2026): AI timesheet-pack reel
`ai-pack-tt` / `ai-pack-ig` (specs_b5.py) — AI reading of a paper timesheet pack, SAMPLE screens from src/social-ai-pack/shots.py (paper-stack.png, pack-upload, pack-review, pack-flow, pack-phone in img/). engine.html has a new scene type `photo` (image without a device frame, slow zoom; existing scenes unchanged). videos/ai-pack-tt.mp4 21.2 s, ai-pack-ig.mp4 18.7 s, contact sheet videos/contact-sheet-ai-pack.jpg. Drafts only — plan.json, media/ and Buffer untouched.

## Item 20av (19 Dec 2026) · sample screens only in r02 / r06 / r13 / r14
17 Dec rule: screens use sample data only (no real client screens, even blurred). Rebuilt with SAMPLE screens (invented
companies / people / figures, each labelled "Sample screen · invented data"):
- r02 nursery staff (tt + ig): new `img/nursery-staff-ph.jpg` (staff app: clocked in, rota, leave, payslip — `shots_b6.py`) + `nursery.jpg` dashboard. r02-ig dashboard line now "Classes, staff and daily reports, on one dashboard."
- r14 tablet sign-in (tt + ig): `nursery-tab.jpg` class tablet + `nursery.jpg` + `nursery-policy-ph.jpg` (staff app). r14-ig hook tag "CKA Connect" → "Nursery systems" (a sample screen must not look like CKA's own); policy line now "Staff read and sign nursery policies right in the app."
- r06 payslips (tt + ig): `mp-ph.jpg` worker app, `mp-payslip-ph.jpg` (phone payslip), `mp-pay.jpg` (WPS button), `hr-overview.jpg`.
- r13 year end (tt + ig): `hr-overview.jpg`, `mp-pay.jpg`, `qms-sample.jpg`, `mp-payslip-ph.jpg` (clean-profit was already a sample).
- Copy, voices, music, seeds unchanged except the lines named above.
- `qa_real.py` lists the videos that still show a real client screen and img/ files no spec uses. Left (next run): **r05 audit docs** (qms-release-log, qms-compliance), **r07 quiz** (quiz-ask, quiz-phone), **r10 daily PDF** (dsr-laptop, dsr-phone, ew-invoice) — need sample QMS release-log / quiz / DSR + invoice screens (src/industry-lp-2/shots_marine.py and src/sales-flyers/shots_qms.py can be reused).
- Real-screen files no build uses any more were removed from the repo (still in git history): industry-lp/img cka-* ×4, uec-* ×4, dsr-laptop, qms-compliance; ads-month1/lp/img uec-pay, uec-phone; social-v2/img cka-* ×4, uec-* ×6, qms-ar-risk, qms-chat-phone, qms-ncr-phone, ops-dashboard-aed. src/screen-privacy/safe/ (blurred masters) is kept; privacy.py rebuilds from git history.
- Still a real (blurred) screen: `img/qms-ar-dashboard.jpg`, read by src/live-plan-fix/build.py (20r drafts) — check those drafts next.

## Item 20av part 2 (19 Dec 2026) · sample screens only in r05 / r07 / r10
Same rule (17 Dec: screens use sample data only). `shots_b7.py` renders new SAMPLE screens (invented companies, school,
roles and figures; figures add up; each labelled "Sample screen · invented data"):
- r05 audit docs (tt + ig): `qms-release-sample.jpg` (report release log: author / peer reviewer / released by, one report at rev 3)
  + `qms-objectives-sample.jpg` (quality objectives, training and drills by area). Replace qms-release-log / qms-compliance.
- r07 quiz (tt + ig): `quiz-phone-sample.jpg` (Sample Academy, Grade 8 science quiz, "Check answer", textbook page)
  + `quiz-ask-sample.jpg` (lesson with textbook pages + "ask the teacher" thread; answer links back to the textbook page). Replace quiz-phone / quiz-ask.
- r10 daily PDF (tt + ig): `marine-dsr-ph.jpg` + `marine-dsr.jpg` (copied from src/industry-lp-2, item 20as), `qms-release-sample.jpg`
  for "reviewed and released" (tt), `invoice-sample.jpg` (invoice lines taken from released daily reports, AED, VAT 5 %; ig).
  Replace dsr-phone / dsr-laptop / ew-invoice.
- Copy, voices, music, seeds unchanged; only images and focus boxes changed in specs_b3.py.
- `qa_real.py`: now 0 videos with real client screens (files named `*-sample.*` count as invented data).
- Real client screen files removed from the repo (still in git history): img/dsr-laptop, dsr-phone, ew-invoice, qms-compliance,
  qms-release-log, quiz-ask, quiz-phone, qms-ar-dashboard. src/live-plan-fix/build.py: the l08 Arabic-day card now uses the Arabic
  SAMPLE QMS screen (img/qms-sample-ar.jpg from src/sales-flyers); out/l08-arabic-day.jpg re-rendered (draft; the live l08 was posted 18 Dec).

## Item 20az part 1 (19 Dec 2026) · TikTok drafts for 25–29 Dec (x01–x05)
plan.json has no entries after 24 Dec; the Instagram + LinkedIn bridge posts are in src/social-bridge-dec (20ay). These are the TikTok
videos for the same gap: `specs_b6.py` (x01 crane & equipment rental, x02 HR document expiry, x03 clinics, x04 auto garages,
x05 AC & MEP maintenance). SAMPLE screens only, copied from src/industry-lp (clinic, clinic-ph), -3 (garage), -4 (acmep), -6
(crane-ts, custody-ph, rental-inv). Own voice + own music (style/seed/key) per video; 17–21 s, 1080×1920 60 fps, ≈ −15 LUFS.
Captions: `captions-tt-bridge.md`. Frames: `videos/contact-sheet-x01-x05.jpg`. DRAFTS — not in plan.json / Buffer.

## Item 20az part 2 (19 Dec 2026) · TikTok drafts for 30 Dec – 3 Jan (x06–x10)
Same engine and rules, appended to `specs_b6.py`: x06 logistics (Wed 30 Dec), x07 property management (Thu 31 Dec), x08 New Year
2027 greeting (Fri 1 Jan — no offer, no WhatsApp CTA; end card shows only global-link.ae / @globallink.ae), x09 websites in English +
Arabic (Sat 2 Jan — website DEMO pages of fictional companies, ribbon visible), x10 free live demo with sample data (Sun 3 Jan).
SAMPLE screens copied into img/ from src/industry-lp-2 (logistics, realestate, school), -4 (pharmacy) and src/ads-month1/vid/img
(web-clinic-ar-ph, web-restaurant-ar-ph, web-marine). Voices am_michael, bf_emma, af_heart, am_echo, bf_isabella; music pop / piano /
marimba / oud / electro with seeds 206–210 and own keys. Captions: `captions-tt-bridge.md`. Frames: `videos/contact-sheet-x06-x10.jpg`.
DRAFTS — not in plan.json / Buffer.

## Item 20ba part 2 (20 Dec 2026) · "Request a free online demo" voice-overs
Abrar's 19 Dec flow: no self-booking, our team confirms a time Monday–Thursday. Instagram end card voice-over
`END_IG` default "Book a free demo. Link in bio." → "Request a free 20-minute online demo. Link in bio." (specs_b3, specs_b5;
same in src/ads-month1/vid/specs.py), r11 "Book a private demo" → "Request a private online demo", x10 list scene
"Book a free live demo" → "Request a free online demo, in English or Arabic." Rebuilt (copy, voices, music, seeds otherwise unchanged):
r03-install-ig, r04-cleaning-ig, r05-audit-docs-ig, r06-payslips-ig, r10-daily-pdf-ig, r11-office-ig, ai-pack-ig, x10-live-demo-tt
(+ ads-month1 s1-payroll-ig). End frames: videos/contact-sheet-20ba-end-cards.jpg. Drafts only — plan.json, media/ and Buffer untouched.

## Item 20bc (20 Dec 2026) · Instagram reel versions of x01–x10
`specs_b8.py` adds `x01…x10-*-ig`, the Instagram pair of every 20az TikTok draft: different hook, screen order, voice, music
(style + seeds 211–220 + key) and ending. Same SAMPLE screens as the -tt versions (no new images; qa_real.py: 0 real screens).
Ending = `END_IG` "Request a free 20-minute online demo. Link in bio." (19 Dec request flow); x08 New Year has its own
greeting end card without an offer. Captions: `captions-ig-bridge.md`. Frames: `videos/contact-sheet-x01-x10-ig.jpg`.
make.py and qa_real.py load specs_b8. DRAFTS — not in plan.json / Buffer.
