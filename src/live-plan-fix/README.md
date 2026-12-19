# Live-plan replacement images (phase 2 item 20r) — DRAFTS

Clean replacements for batch-3 social images that the live `plan.json` still schedules
(`media/batch3/…`) but that show a dashboard with Rs prices, a staff name, or real
figures from a different system. Nothing in `plan.json`, `media/` or Buffer is changed:
swapping these in needs Abrar's Go Ahead.

| Draft (out/) | Replaces | Screen now |
|---|---|---|
| i04-crew-payroll.jpg | media/batch3/i04-crew-payroll.jpg | SAMPLE crew payroll, AED (social-v2/img/clean-payroll.jpg) |
| l04-profit-per-job.jpg | media/batch3/l04-profit-per-job.jpg | SAMPLE profit per job, AED (clean-profit.jpg) |
| i06-payslip-phone.jpg | media/batch3/i06-payslip-phone.jpg | NEW SAMPLE payslip phone, invented worker (img/payslip-ph.jpg) |
| i08-arabic-day.jpg | media/batch3/i08-arabic-day.jpg | NEW SAMPLE Arabic RTL payroll dashboard, invented company/staff (img/ar-hr.jpg) |
| l08-arabic-day.jpg | media/batch3/l08-arabic-day.jpg | Arabic QMS dashboard, privacy-checked master (qms-ar-dashboard.jpg) |
| i11-licence-renewal.jpg | media/batch3/i11-licence-renewal.jpg | NEW SAMPLE licences & renewals, family-office portal (img/po-licences.jpg) |
| l11-renewals.jpg | media/batch3/l11-renewals.jpg | SAMPLE companies view (po-entities.jpg) |

Headlines, art, captions and layout are unchanged — the Instagram images keep the original
art and only the device screen is swapped (perspective warp into the detected screen,
`detect.py`; phone camera island redrawn); the LinkedIn cards are re-rendered with the
original batch-3 card CSS. Every sample screen carries "Sample screen · invented data".

Rebuild: `python3 shots.py && python3 build.py` (needs Playwright, OpenCV, Pillow).
Still open: reels r05-audit-docs and r08-arabic-day-ar have no clean version yet.
- 19 Dec (item 20av part 2): l08-arabic-day now uses the Arabic SAMPLE QMS screen (social-v2/img/qms-sample-ar.jpg) instead of the blurred real one; out/l08-arabic-day.jpg re-rendered. Only l08 was re-rendered (the IG swaps need the original media/batch3 images, which were replaced on 14 Dec).
