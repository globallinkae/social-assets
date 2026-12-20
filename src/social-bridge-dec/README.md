# Social post drafts · 25 Dec 2026 – 3 Jan 2027 (bridge · phase 2 item 20ay)

**DRAFTS ONLY.** Nothing here is in Buffer or plan.json, nothing is scheduled or posted. Abrar reviews first.

Why: the live plan (`plan.json`) ends on 24 Dec and the January drafts (`src/social-jan2027`) start on Mon 4 Jan. This set fills the 10 days in between for Instagram + LinkedIn (TikTok needs videos — not in this set).

- 10 posts, every day 25 Dec – 3 Jan, 09:00 Dubai → 20 calendar entries.
- Pillars by weekday (RULES.md): Fri behind the build · Sat Arabic · Sun proof · Mon tip · Tue client story · Wed product screen · Thu industry. 1 Jan = New Year greeting (no offer).
- Instagram follows the weekday pillar (post i on day i); LinkedIn shows a different post on the same day (`LI_ORDER` in content.py); each post once per channel.

| Post | Theme | Instagram | LinkedIn |
|---|---|---|---|
| b01 | Behind the build · go-live checks | Fri 25 Dec | Sat 26 Dec |
| b02 | Arabic · crane & equipment rental | Sat 26 Dec | Sun 27 Dec |
| b03 | Proof · built by Global Link, in daily use (names only) | Sun 27 Dec | Mon 28 Dec |
| b04 | Tip · year-end HR check | Mon 28 Dec | Fri 25 Dec |
| b05 | Client story · LumiTech website | Tue 29 Dec | Wed 30 Dec |
| b06 | Product · HR document expiry reminders | Wed 30 Dec | Tue 29 Dec |
| b07 | Industry · clinics | Thu 31 Dec | Fri 1 Jan |
| b08 | New Year 2027 greeting | Fri 1 Jan | Sat 2 Jan |
| b09 | Arabic · employee app / payslip on the phone | Sat 2 Jan | Sun 3 Jan |
| b10 | Call to action · live demo by business type | Sun 3 Jan | Thu 31 Dec |

## v1.1 (20 Dec 2026, item 20ba)
Call to action → "Request a free 20-minute online demo" (19 Dec request flow, no self-booking): b02 + b09 Arabic captions, b10 image line + IG + LinkedIn captions. Script: ../social-cta-v2/apply.py. 0 problems / 4 intended warnings; render 0.

## Rules applied
No prices, no real figures. Client names only UEC, CKA Connect / Creative Kids Academy, Eastwinds, LumiTech, Al Ain Community Center (no Mr Cleaner / Darsgah in social, as social-qa enforces). Every system screen is a SAMPLE with invented data, labelled on the image (crane timesheet + handover phone from industry-lp-6, HR overview + clinic from industry-lp, payslip phone from sales-flyers, industry screens from industry-lp-2); LumiTech is its public website. Library photos only, invented people, no national dress. Instagram ≤ 5 hashtags, ≤ 3 emoji; LinkedIn ≤ 1 emoji.

## Files (dist/)
`images/bNN-<theme>.jpg` (1080×1350) · `Global-Link-Social-Bridge-Dec-Jan.xlsx` (About + Calendar + Posts) · `calendar.csv` · `captions.md` · `contact-sheet.pdf`.

## Rebuild + QA
`python3 build.py` (engine copied from src/social-jan2027; new `greet` layout; mosaic note) → render 0 problems.
`python3 ../social-qa/qa.py --src social-bridge-dec --daily` → 0 problems, 4 intended warnings (b08 greeting has no call to action; 1 Jan public holiday). Report: ../social-qa/dist/social-bridge-dec/QA-RESULTS.md.
