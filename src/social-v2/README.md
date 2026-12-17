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
