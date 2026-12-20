# Social drafts → online-demo request CTA (phase 2 item 20ba, 20 Dec 2026)

**DRAFTS ONLY.** Nothing here is in Buffer or plan.json; nothing is scheduled or posted.

Why: Abrar, 19 Dec 22:06 / 22:09 — no self-booking by clients. The call to action everywhere is
"Request a free 20-minute online demo (Microsoft Teams) — our team will confirm a time with you, Monday to Thursday"
(landing pages v2.1, flyers v1.4, sales kit v1.6 already use it). The social image drafts still said
"Book a free 20-minute demo" / «احجز عرضًا مجانيًا» / "book a free 20-minute call".

## Part 1 (this commit) — image posts
`apply.py` (idempotent string pairs) changed:
- **social-jan2027** (January 2027, 20 posts → v1.8): captions p04 AR + LI, p05 IG, p13 IG + LI, p18 IG + LI, p20 IG; image footers p13 + p18 → "Request a free 20-minute online demo · global-link.ae".
- **social-bridge-dec** (25 Dec – 3 Jan, 10 posts → v1.1): b02 AR, b09 AR captions; b10 image line + IG + LI captions.
- **social-ai-pack** (AI timesheet pack, 4 posts): IG + LI (four-step post) and a4 AR captions; reel-captions.md caption line.

Wording: IG EN "Request a free 20-minute online demo — link in bio." · LinkedIn "Request a free 20-minute online demo on Microsoft Teams: https://global-link.ae — our team will confirm a time with you, Monday to Thursday." · Arabic (same as landing pages v2.1) «اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة — الرابط في البايو.»

QA: `social-qa/qa.py` now also bans booking wording ("book … demo/call/time/meeting", «احجز», {BOOKING_URL}) and Abrar's name / "founder" / «مؤسس» (20 Dec standing rule) — `--selftest` CTA/name 8/8 caught, 0 false positives (incl. «مؤسسات», «مؤسسة», "appointment booking"). January set 0 problems / 1 intended warning; bridge set 0 / 4 intended; ai-pack qa 0 / 0; render 0 problems; name-sweep scan 0.

## Left for part 2 — videos and ads
Voice-overs / end cards still say "Book a free demo": src/social-v2 specs_b3.py + specs_b5.py END_IG default (reels incl. ai-pack-tt/ig), specs_b6.py x10 live-demo; src/ads-month1/vid/specs.py END_IG; Google ad headline "Book A 20-Minute Demo" / «احجز عرضاً لمدة 20 دقيقة» in src/ads-month1/copy.py. Rebuilding needs new TTS lines.
