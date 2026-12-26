# Global Link · delivery & hand-over kit (phase 2 item 20af)

Internal drafts for the step after the sale — test version → go-live → first 60 days — for business websites and the five systems
(HR & payroll with WPS, operations portal, ISO 9001 quality portal, nursery platform, AI document reading). One-page websites keep
`src/starter-onepage/HANDOVER.md`.

- `content.py` — all copy, EN + AR: ground rules, placeholders, website messages (final check, go-live, day 7, day 30), system messages
  (test version, go-live, day 7, day 50 bug-fix reminder, how to report a problem), per-system welcome texts for the client's own staff /
  parents (sent by the client's administrator), training agendas, checklists, review notes.
- `build.py` → `dist/` PDF (A4, EN + AR side by side), md, xlsx (Messages + checklists + training + placeholders), csv. Needs openpyxl,
  Node + Playwright; fonts from `../website-demos/fonts`, logo from `../sales-flyers/img`.
- `qa.py` — placeholders EN = AR, no prices / client names / change-round counts / Al Falaj / new legal name, no password or PIN handed
  over in a message, Arabic brand spelling, Urdu letters, Latin leftovers, punctuation, numbers EN → AR, list structure, glossary;
  `--selftest` (10 injected faults).

Rules: no prices, no passwords, no client names; scope, rounds of changes and free periods come from each client's signed proposal
(free website updates in year 1, free bug fixes 60 days after a system go-live — from the proposal templates). Nothing is sent by Claude.
`out/` is git-ignored.

## v1.1 (17 Dec 2026, phase 2 item 20ak) — Arabic review
Arabic of all 30 EN/AR pairs re-read; 15 wording fixes, English unchanged (every old → new pair in `ar_fixes_v11.py`):
web-live «إن بدا لكم أي شيء غير صحيح» (was «إن لاحظتم أي ملاحظة»), «يحين موعد تجديد الاستضافة والنطاق» (renewal date, not auto-renewal),
«وربط Google Analytics»; sys-test «قائمة التحقق التي شاركناها معكم»; sys-d7 «فكيف يجده فريق العمل لديكم؟» (verb agreement);
sys-d50 «فترة الإصلاح المجاني للأخطاء الخاصة بـ{system}»; sys-report «أرقام هويات الموظفين أو أرقام الحسابات البنكية كاملةً»;
HR welcome «تسجّل حضورك وانصرافك» + «يجب أن تكون في موقع العمل وأن تكون خدمة تحديد الموقع مفعّلة في هاتفك» (site vs location);
QMS welcome «ستكون مستندات الجودة…» (tense); AI {system} = «نظام قراءة المستندات بالذكاء الاصطناعي», photo tips reworded.
qa.py glossary +4 entries (catches the old wording); 0 problems, 0 warnings; selftest 10/10. PDF 13 pages, render 0 errors.

## v1.2 (26 Dec 2026, phase 2 item 20ck) — kick-off call
New part **0 · Kick-off call** (PDF pages 3–4, md, xlsx sheet "Kick-off", csv) for the step between the written yes
(online demo kit `accept-web` + Project start checklist, `src/project-intake`) and the build:
- before the call (signed agreement + first payment as in the proposal, checklist logged, Teams invitation Mon–Thu
  10:00–15:00 from the shared calendar, what to open, screen hygiene) and after the call (recap the same day, approver
  named in the checklist, missing items logged with dates + one reminder after 2 working days, out-of-scope requests to
  Abrar for a separate quote, test-link date in the calendar);
- agenda **company website · 30 min** (roles + approver, checklist line by line, pages and languages from the signed
  quote, style from the demo set, domain / hosting / form — no passwords, dates) and **business portal or system ·
  45 min** (roles + approver + administrator, their forms and Excel for the first stage with no salaries / ID / bank
  numbers on screen, first-stage scope, roles and accounts — each person sets their own password, lists in our Excel
  template, training and test period as in the proposal, dates);
- messages **kick-invite** (after the first payment) and **kick-recap** (same day: approver, still needed, first test
  link, open points, no passwords), EN + AR, signed "Global Link"; 4 new placeholders.
Website and system checklists now start with the kick-off. qa.py: kick-off messages + agenda checked, `Microsoft` /
`Teams` allowed in Arabic, email addresses ignored by the Latin check; 0 problems, 0 warnings; selftest 12/12.
PDF 15 pages, render 0 errors; kick-off pages reviewed visually. cta-lint 0, name-sweep 0. Nothing sent.
