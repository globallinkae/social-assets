# 20cx · Arabic voice guard wired into the print-piece, landing-page and sample-site builds (28 Dec 2026)

Follow-up to 20cw (message kits guarded: 1-to-1 messages stay plural). 20cx does the same for the other side of the
house rule: **print pieces, sheets, landing pages and sample websites speak to the owner in the singular** (20cq–20cu).
Until now the one-voice checks for them (`check_sheets.py`, `check_lp.py`, `check_sites.py`) were stand-alone reports.

## What changed
- `check_sheets.py`: new `check_piece(piece, path=None)` and `guard(piece)` (exit 1 on any plural "you"; questions ending
  in «؟» = the client speaking, still skipped); `--selftest` adds a guard self-test (3/3).
  Called right after `from content import …` in the `build.py` of the 12 pieces: services-faq, schools-faq, nursery-faq,
  ai-reading-faq, project-steps, project-intake, industry-lp, industry-lp-2 … -6 — a plural "you" stops the build
  before any file is written.
- `check_sites.py`: new `scan(folder)` and `guard(folder, name)`. Called at the end of `website-demos/build.py` `build()`
  (before `--zip` packs) and after `starter-onepage/build.py --samples` (before `--samples-zip`).
- `../lp-qa/lint.py` (landing-page bundle QA): every `*-ar.html` is read with `check_lp.page_hits` → problem
  `arabic voice: plural "you" [...]`.

## Checks (28 Dec 2026)
- Clean: check_sheets 12 pieces 0; all 12 builds run (dist md unchanged); website-demos 53 Arabic pages OK; starter
  samples 29 Arabic pages OK; lint all-v2.3 = 72 pages, 0 problems.
- Regression: lint on the old all-v2.2 bundle = 36 problems (`مكتبكم` on the 36 Arabic pages, the leak fixed by 20ct).
- Fault injection: one plural phrase appended to each of the 12 `content.py` → all 12 builds exit 1; «تفضّل بزيارتنا» →
  «تفضّلوا» in website-demos sites_a.py (3 pages) and starter presets.py (1 page) → both builds exit 1. Content restored.
- Self-tests: check_sheets 3/3 + 3/3 + guard 3/3, check_sites 4/4 + 5/5; check_msgs 0; cta-lint 0; name-sweep 0.

No copy change, no version change: PDFs, bundles, demo and starter zips are unchanged. Nothing sent, nothing live.
