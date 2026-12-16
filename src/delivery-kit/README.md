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
