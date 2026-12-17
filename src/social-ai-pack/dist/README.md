# Social drafts · AI reading of a paper timesheet pack (priority P3, 17 Dec 2026)

**DRAFTS ONLY.** Not in plan.json, not in Buffer, nothing scheduled or posted. Abrar reviews first.

- **4 posts** (LinkedIn + Instagram, 1080×1350): a1 "A month of paper timesheets. Read with AI." (paper stack → laptop reading the pack) · a2 "When the hours don't add up, it reads the page again." (flagged cell + phone review) · a3 "From a stack of paper to payslips" (4 steps + cost line) · a4 Arabic version of a1 (Instagram caption in Arabic, LinkedIn EN + AR).
- **1 reel, two separate files** (src/social-v2/videos/ai-pack-tt.mp4 21.2 s and ai-pack-ig.mp4 18.7 s; 1080×1920, 60 fps, ≈ −14.5 LUFS; own Kokoro voice + own FluidSynth music each; specs in src/social-v2/specs_b5.py; new scene type `photo` in engine.html). Captions: reel-captions.md.
- Content = the AI-reading points of portal v2.16.0 (claude/priority-queue-17dec.md): whole monthly packs read in the background, handwritten / partly bilingual / rotated sheets, both layouts, self-check against the written total with re-read, unclear cells flagged for a person, overtime forms counted once, other-month pages flagged, name matching never silent, new workers without guessed rates, client sheet (draft) → client approval → payroll → WPS file and payslips → QuickBooks Online. Cost line: "runs on your own Claude API account — or we bill AI usage monthly" (a3, a4, IG reel). No per-page price.
- **Screens are SAMPLES** (shots.py: "Sample Manpower Services", invented sites and workers, each with "Sample screen · invented data"): paper-stack.png, pack-upload, pack-review, pack-flow (1440×900), pack-phone (780×1688). No UEC figures (no headcount, volumes); UEC appears only as "The same AI reading is in daily use at UEC" (a1 LinkedIn).

## Files
`shots.py` (sample screens → img/), `content.py` (all copy), `build.py` (reuses src/social-jan2027/build.py look + a new `pack` layout → dist/images, captions.md, posts.csv), `qa.py` (limits / banned terms / Arabic glossary of src/social-qa + P3 rules: no 650 / 400+, UEC wording, cost line, "Civic Center" banned; images and videos), `reel-captions.md`, fonts/ (Caveat, OFL).

## Rebuild
`python3 shots.py && python3 build.py && python3 qa.py` · reel: copy img/* into ../social-v2/img, then `TTS=<kokoro dir> python3 make.py ai-pack-tt ai-pack-ig` in src/social-v2.

## Checks (17 Dec 2026)
render.js 0 problems (4 images); qa.py 0 problems, 0 warnings (fault test: Civic Center, a price, "650", 8 IG hashtags, old Arabic WPS term → all caught); all 4 images and 12 reel frames reviewed visually (contact sheets in dist/ and src/social-v2/videos/contact-sheet-ai-pack.jpg). Arabic written and checked by Claude.
