# 20cw · Arabic voice guard wired into the four message kits (28 Dec 2026)

Follow-up to 20cv (decision: 1-to-1 client messages stay in the respectful plural; print pieces / sheets speak in the singular).
20cv added `check_msgs.py` as a stand-alone report. 20cw makes it part of every kit build and QA, so a later edit cannot
quietly mix voices or drop the plural.

## What changed
- `src/ar-voice/check_msgs.py`
  - new `check_kit(kit, module=None)` → problem list:
    - **MIXED** — one Arabic string with both plural and singular "you" forms;
    - **SINGULAR** — a singular-only string in a message kit (they are plural), except paths in `SINGULAR_OK`
      (delivery kit `SYS[n].welcome_ar`: welcome texts written to one employee / parent / user — singular by design).
  - new `guard(kit)` → prints the problems and stops with exit 1.
  - `--kit <kit>` runs one kit; the full run now counts SINGULAR too; `--selftest` adds a guard self-test (5/5).
- `build.py` of **enquiry-sop, online-demo-kit, sales-kit, delivery-kit**: calls `guard('<kit>')` right after `from content import *`
  — a build with a mixed or singular client message stops before any file is written.
- `sales-kit/qa.py`: voice problems are counted in QA-REPORT.md ("Arabic voice: …").
- `delivery-kit/qa.py`: voice problems are kind `voice` in `check()`; its self-test has a new `voice` fault (13/13).

## Checks (28 Dec 2026)
- check_msgs: 472 Arabic strings, 0 mixed, 0 unexpected singular (report: check_msgs-report-20cw.txt).
- Self-tests: check_msgs 2/2 + 4/4, guard 5/5, delivery-kit qa 13/13.
- Fault injection: one mixed phrase put into each kit's content.py → all four `build.py` stop with exit 1 (content restored after).
- Clean builds of all four kits run; md / csv outputs unchanged (no content change, kit versions unchanged).
- sales-kit qa 0 / 0, delivery-kit qa 0 / 0, cta-lint 0, name-sweep 0.

Nothing sent, nothing live. No version bump: the kits' content and PDFs are unchanged.
