# Real-screen privacy pass (phase 2 item 20o)

`python3 privacy.py` reads the original screens from git commit b79a768 (so running it again never blurs a blurred copy) and writes `safe/<screen>.jpg`: the real client screens (UEC, CKA Connect) with every readable personal name and every real pay figure blurred. Every deliverable that shows these screens should copy its image from `safe/`.

| Screen | Blurred |
|---|---|
| uec-pay (UEC payroll, laptop) | signed-in admin user, net-pay total tile, totals line, employee names / IDs / branch / client company, earnings and net pay per row |
| cka-dashboard (CKA office dashboard) | greeting name (item 20n) + signed-in user name bottom left |
| cka-staff-phone (CKA staff app) | greeting name (item 20n) + "from <name>" on the task line |
| uec-phone (UEC staff app) | header name + greeting (item 20n, unchanged) |
| uec-payslip | employee name (already blurred at source, unchanged) |
| uec-staff-phone (UEC staff app, r06 video) | worker's first name under the header (item 20p) |
| ops-dashboard-aed (operations dashboard, r13 video) | every AED amount (item 20p; the video now uses a sample screen) |

## Where the safe screens are used (14 Dec 2026)
- **Done (part 1, 13 Dec):** src/gig-refresh (Fiverr / Upwork images).
- **Done (part 2, 14 Dec):** the safe files were copied over the old ones in src/sales-flyers/img, src/industry-lp/img, src/ads-month1/lp/img, src/social-jan2027/img and src/social-v2/img, then rebuilt: flyers 04 + 05 + services overview EN/AR (print-qa 0 problems), all 60 landing pages → src/lp-qa bundle **v1.2** (lint + Playwright 0 problems), January 2027 social drafts **v1.2** (p02, p06, p07, p08, p09, p16 changed; social-qa 0 problems).
- **Done (item 20p, 14 Dec):** the 8 social-v2 draft videos below were rebuilt.
- **Was not rebuilt (before 20p):** the social-v2 draft videos that show these screens — r02-nursery-staff (tt/ig), r06-payslips (tt/ig), r13-year-end (tt/ig), r14-tablet-signin (tt/ig). Their img/ inputs are now safe, so a plain rebuild (`TTS=<dir> python3 make.py <name>`) fixes them.
- **Older reels in media/batch3/** (used by the live social plan) were made from the unblurred screens; they are not changed by this work.
