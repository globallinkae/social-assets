# 20cy · Arabic voice guard wired into the sales, website and portal flyer builds (28 Dec 2026)

Follow-up to 20cx (next-run idea: "the same singular guard in the website / portal / sales flyer builds — their qa.py
already checks, call it from build.py"). The flyers address the owner in the singular (20cq / 20cr); until now that
rule was only checked AFTER the build, by `website-flyers/qa.py`, `portal-flyers/qa.py` and `sales-flyers/qa/qa_ar.py`.

## What changed
- `check_sheets.py`: `guard(piece, extra=())` — `extra` = more pieces (folder names under src/) or `.py` paths whose
  Arabic strings the build also prints. New list `FLYERS = ['sales-flyers', 'website-flyers', 'portal-flyers']`;
  `run()` now checks 15 pieces + the 2 Arabic strings in `sales-flyers/build.py`. Guard self-test 3/3 → 5/5 (a plural
  phrase only in an extra file stops the build; a clean extra file does not).
- `sales-flyers/build.py`: `guard('sales-flyers', extra=(build.py,))` right after `from content import …`.
- `website-flyers/build.py` and `portal-flyers/build.py`: `guard('<piece>', extra=('sales-flyers', ../sales-flyers/build.py))`
  right after `from content import F, TAGLINE` — they print the shared sales-flyers COMMON copy (CTA band, contact
  row) and exec its page functions, so a plural phrase there stops them too.
- Guard placement: before `out/` is cleared, so a stopped build leaves the previous output untouched. The guard line in
  sales-flyers/build.py sits above `FONTS = [`, outside the slice the website / portal builds exec.

## Checks (28 Dec 2026, 16:00 Dubai)
- Clean: check_sheets 15 pieces, 0 problems; all 3 builds run (sales 10, website 13, portal 14 files; render
  problems 0). The 37 rebuilt PDFs have text identical to the committed ones (pdftotext) — only PDF metadata changed,
  so dist/ was restored: no new PDFs, no version change.
- Fault injection (content restored after each): plural phrase in each of the 3 content.py → its build exits 1;
  plural phrase in the shared sales-flyers/content.py → website + portal builds exit 1; plural string in
  sales-flyers/build.py → sales + website builds exit 1.
- After-build QA unchanged: website-flyers qa 0, portal-flyers qa 0, sales-flyers qa_ar 271 pairs 0 problems
  (3 length warnings as before); check_msgs 0; check_sites 0; cta-lint 0; name-sweep 0.
- Self-tests: check_sheets 3/3 + 3/3 + guard 5/5.

Not guarded yet (0 plural today; no decided voice rule for them yet): gig-refresh images, social-jan2027,
social-bridge-dec, social-ai-pack captions. No copy change. Nothing sent, nothing live.
