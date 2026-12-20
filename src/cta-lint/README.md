# cta-lint — repo-wide guard for retired wording (item 20bb, 20 Dec 2026)

`python3 src/cta-lint/lint.py` scans every text file in the repo (py, md, txt, csv, json, html, js, php, svg, css —
sources, video specs and voice-over lines, captions, message drafts) for wording that must not come back:

| rule | why |
|---|---|
| `{BOOKING_URL}`, "Book a (free) (20-minute) demo / call / time", "Book your demo", "Book my demo", "Could we book", «احجز … عرض / مكالمة» | Abrar 19 Dec 22:06 / 22:09: no self-booking. CTA = "Request a free 20-minute online demo (Microsoft Teams) — our team will confirm a time with you, Monday to Thursday." |
| his full name (EN/AR), "founder" / «مؤسس» | standing rule 20 Dec 2026 |
| "Civic Center" | client is Al Ain Community Center (17 Dec) |
| Al Falaj | never anywhere |

Not flagged on purpose: product features of client systems / client websites ("Book a visit", "Customers book a slot",
«احجز موعداً», «الحجز عبر الإنترنت»), «مؤسسة / مؤسسات» (establishment), lines that only state a rule or history
("no Al Falaj", "was …", "→", "DO NOT USE", "Excluded on purpose").
Internal docs and QA tools (README*, QA-REPORT*, RULES.md, qa*.py, lint*.py, check*.js) and a short list of files in
`ALLOW_FILES` (replacement tables, base copy that `src/lp-qa/cta_v2.py` rewrites in bundle v2.1, internal SOP steps,
starter-kit client presets) are listed as "allowed" with the reason, not hidden.
`plan.json` (live social plan, run by the social scheduled task) is reported only — never edited from here.

`--selftest`: 12 injected faults must be caught and 14 clean lines (incl. product booking wording and «مؤسسات») must pass.
`--md <file>` writes the report. Complements `src/name-sweep/scan.py`, which checks BUILT files (PDF text, xlsx, zips).

## 20 Dec 2026 run (20bb)
- First run: 2 problems — set-1 contracting + manpower EMAIL asks "Could we book a 20-minute online demo on Microsoft Teams?"
  → "Could we show you a free 20-minute online demo on Microsoft Teams?" (messages.md v1.3.1; set-1 xlsx rebuilt in OneDrive).
- `src/target-msg-qa/qa.py` now also fails on "Could we book" (selftest 8/8).
- `src/social-v2/presenter/README.md` planned presenter line "Book your free demo" → "Request a free online demo".
- After: **0 problems**; report only: plan.json 10 Dec Eid post ("book a demo", already published).
- Video specs (social-v2 specs_b*.py, ads-month1/vid/specs.py, social-ai-pack) already clean after 20ba.
