# Target-list first messages — QA + Arabic review (phase-2 item 20u)

Checks the first-message drafts (WhatsApp EN + AR, email EN) of all four target-list sets:
src/target-lists (4 segments), src/target-lists-2, -3, -4 (6 segments each) = 22 segments, 66 messages.
Only the message drafts are read; no prospect data (the repo is public).

    python3 qa.py --selftest   # injects 5 faults, all must be caught
    python3 qa.py              # writes dist/QA-REPORT.md + dist/messages-check.csv, exit 1 on problems

What it checks: see the docstring in qa.py (structure, placeholders, sign-off, opt-out line, prices, banned
words, client names in cold messages, the 650-staff proof in both languages, Arabic letters / punctuation /
Latin words, a small Arabic glossary, WhatsApp length).

## v1.1 changes (14 Dec 2026)
Arabic review of all 22 Arabic WhatsApp drafts. English message text unchanged (the per-row EN drafts in the xlsx stay the same).
- Set 1 (nurseries, contracting, manpower, IT): «ملف حماية الأجور» → «ملف نظام حماية الأجور» (same term as sets 2–4 and the sales follow-up kit).
- Set 1 (contracting, manpower): «جداول الدوام» / «جدول دوام» → «كشوف الدوام» / «كشف دوام» (same term as set 2 and the sales kit).
- Set 1 (IT): word order «نبني للشركات في الإمارات بوابات أعمال باللغتين العربية والإنجليزية».
- Set 2 (trading): «أنظمة تشغيل متكاملة» (reads as "operating systems") → «بوابات متكاملة لإدارة العمليات».
- Set 3 (garages): «للكراجات» → «لورش ومراكز صيانة السيارات» (formal Arabic).
- Set 3 (fit-out): «يومية الموقع» → «يوميات الموقع»; «الفواتير المرحلية مع المحتجزات» → «… مع متابعة المبالغ المحتجزة» (retention).
- Set 3 (laundry): corporate linen «المفارش» → «البياضات».
- Set 3 (car rental): deposits «التأمينات» → «مبالغ التأمين».
- Set 4 (pest control): «بالبريد» → «بالبريد الإلكتروني».
- Set 4 (accounting): engagements «المهام» → «التكليفات» (the usual audit-firm term).
- All sets: a note on the greeting — after 12:00 use "Good afternoon" / «مساء الخير».

Read and kept: all other Arabic lines (nursery, clinics, cleaning, real estate, schools, restaurants, events,
security «نقاط تفتيش الدوريات» — same as the sales kit, MEP, travel, pharmacy incl. the licensed-system line, printing).

QA before the fixes: 8 problems (all glossary); after: 0 problems, 0 warnings.

The xlsx files (v1.1, same rows, Messages sheet + About updated) are built outside this repo from the private
data CSVs on OneDrive and stored only there.

16 Dec 2026 (item 20ah): set 5 (src/target-lists-5, 6 segments) added → 84 messages, 0 problems, 0 warnings; selftest 5/5.
