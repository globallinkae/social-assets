# Social drafts January 2027 · QA report (item 20n · 13 Dec 2026)

Scope: the 20 post images and 40 captions of item 15 (folder "15 Social drafts January 2027"). Tool: src/social-qa/qa.py. DRAFTS ONLY — nothing in Buffer, nothing scheduled.

## Result
- Before fixes: **24 problems**, 5 warnings.
- After fixes (v1.1): **0 problems**, 1 warning (p09 Arabic image keeps the Latin name "Creative Kids Academy" on purpose).
- Images re-rendered: p02, p07, p08, p09, p19 (same file names). Render check: 0 problems (no broken images, overflow or footer overlap). Changed images reviewed visually.

## Found and fixed
1. **Instagram hashtags: 8–10 per caption on all 20 Instagram posts.** Instagram announced on 18 Dec 2025 (@creators) that posts and reels are limited to **5 hashtags**. Every Instagram caption now has 5 hashtags (topic tags + #AbuDhabi / Arabic tags + #GlobalLinkAE). LinkedIn hashtags unchanged (3–6).
2. **p09 (Arabic, image + caption source):** the CKA Connect line used an Arabic translation of the nursery's name («أكاديمية الأطفال المبدعين»). Now «لحضانة Creative Kids Academy في أبوظبي», keeping the client's own name.
3. **p19 (Arabic image):** sample-screen note «شاشات تجريبية · شركة وموظفون من الخيال» read oddly → «شاشات نموذجية · شركة وموظفون افتراضيون».
4. **p04 (Arabic Instagram caption):** the brand was not named → «في كل نظام من جلوبال لينك: لوحة الإدارة والتقارير وتطبيق الموظفين…».
5. **p15 (Instagram):** first line was 131 characters (cut before "more") → "…marine and IT. 🏗️🧸⚓" (122).
6. **Large readable first names on client screens** (rulebook: no real client staff names in screens): blurred in this set's own copies of cka-dashboard.jpg ("Good afternoon, …"), cka-staff-phone.jpg ("Hello, …") and uec-phone.jpg (header name and "Hello …") → p02, p07, p08, p09.

## Arabic review (p04, p09, p14, p19)
Read in full (images + captions). Apart from the fixes above, no corrections: grammar and spelling correct, brand spelled جلوبال لينك, ADEK = دائرة التعليم والمعرفة, numbers and Latin product terms (PDF, QR, PIN, EYFS, Excel) read correctly in RTL. «الرابط في البايو» is informal Gulf Instagram usage — kept (common on business accounts); «الرابط في الحساب» is the formal alternative.

## Open review points
Listed in the project work queue (not in this public repo).

Per-caption numbers: QA-RESULTS.md and posts.csv.
