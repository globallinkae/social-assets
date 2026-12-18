# Real-screen privacy pass (phase 2 item 20o)

`python3 privacy.py` reads the original screens from git commit b79a768 (so running it again never blurs a blurred copy) and writes `safe/<screen>.jpg`: the real client screens (UEC, CKA Connect) with every readable personal name and every real pay figure blurred. Every deliverable that shows these screens should copy its image from `safe/`.

| Screen | Blurred |
|---|---|
| uec-pay (UEC payroll, laptop) | signed-in admin user, net-pay total tile, totals line, employee names / IDs / branch / client company, earnings and net pay per row |
| cka-dashboard (CKA office dashboard) | greeting name (item 20n) + signed-in user name bottom left |
| cka-staff-phone (CKA staff app) | greeting name (item 20n) + "from <name>" on the task line |
| uec-phone (UEC staff app) | header name + greeting (item 20n, unchanged) |
| uec-payslip | employee name (already blurred at source, unchanged) |
| ew-invoice (Eastwinds invoice, r10-daily-pdf-ig video) | project line, subject, every amount and the amount in words (item 20q; bill-to already blurred at source) |
| qms-chat-phone (Eastwinds QMS chat) | three staff names + @mention (item 20q) |
| uec-attendance (UEC timesheets grid) | employee names / IDs / pay type + signed-in HR user (item 20q) |
| qms-ar-dashboard | **replaced** (item 20q): the old file was not an Eastwinds QMS screen but a dashboard from a different client system, mislabelled "Arabic dashboard" of the ISO portal. safe/qms-ar-dashboard.jpg is now the real Eastwinds Arabic QMS dashboard (from qms-ar-risk.jpg, resized to 1000 px wide and cropped to 1000×625 so layouts are unchanged). |
| uec-staff-phone (UEC staff app, r06 video) | worker's first name under the header (item 20p) |
| ops-dashboard-aed (operations dashboard, r13 video) | every AED amount (item 20p; the video now uses a sample screen) |

## Where the safe screens are used (14 Dec 2026)
- **Done (part 1, 13 Dec):** src/gig-refresh (Fiverr / Upwork images).
- **Done (part 2, 14 Dec):** the safe files were copied over the old ones in src/sales-flyers/img, src/industry-lp/img, src/ads-month1/lp/img, src/social-jan2027/img and src/social-v2/img, then rebuilt: flyers 04 + 05 + services overview EN/AR (print-qa 0 problems), all 60 landing pages → src/lp-qa bundle **v1.2** (lint + Playwright 0 problems), January 2027 social drafts **v1.2** (p02, p06, p07, p08, p09, p16 changed; social-qa 0 problems).
- **Done (item 20p, 14 Dec):** the 8 social-v2 draft videos below were rebuilt.
- **Was not rebuilt (before 20p):** the social-v2 draft videos that show these screens — r02-nursery-staff (tt/ig), r06-payslips (tt/ig), r13-year-end (tt/ig), r14-tablet-signin (tt/ig). Their img/ inputs are now safe, so a plain rebuild (`TTS=<dir> python3 make.py <name>`) fixes them.
- **Older reels in media/batch3/** (used by the live social plan) were made from the unblurred screens; they are not changed by this work.

- **Done (item 20q, 14 Dec):** flyer 06 ISO 9001 (EN + AR pages), Fiverr / Upwork g3-qms-2 + contact sheet, January 2027 social post p04 (v1.3) rebuilt with the new qms-ar-dashboard; social-v2 draft video r10-daily-pdf-ig rebuilt with the blurred invoice. qms-chat-phone and uec-attendance are not used by any current build; their img copies are now the blurred masters anyway.

- **Item 20av (19 Dec):** since the 17 Dec rule (sample data only) no build reads the blurred img/ copies of cka-* / uec-* / dsr-laptop / qms-compliance in industry-lp, ads-month1/lp or social-v2 (r02 / r06 / r13 / r14 videos now use sample screens), so those copies were removed from the repo. privacy.py still rebuilds safe/ from git history (commit b79a768). Still using real (blurred) screens: social-v2 r05 / r07 / r10 drafts and live-plan-fix (qms-ar-dashboard) — see src/social-v2/qa_real.py.
