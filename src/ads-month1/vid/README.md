# Month-1 ad videos (drafts)

`TTS=<dir with kokoro-v1.0.onnx + voices-v1.0.bin> python3 make.py <name>...` → out/<name>.mp4 (1080×1920, 60 fps, about −14.5 LUFS).
Needs: kokoro-onnx, soundfile, pyfluidsynth + /usr/share/sounds/sf2/TimGM6mb.sf2, Playwright, ffmpeg. `SNAP=4,7` renders still frames only (tmp/).

## v2 (18 Dec 2026, item 20aq) — sample screens only
- s1-payroll-tt / -ig and s2-nursery-tt / -ig rebuilt with SAMPLE screens (invented companies, people and figures; each screen carries "Sample screen · invented data"):
  site-checkin-ph, mp-pay, mp-ph (Sample Manpower Services / Sample Contracting), nursery, nursery-tab, nursery-ph (Sample Nursery).
  The old blurred real UEC / CKA screens (uec-pay, uec-phone, cka-dash, cka-tab) and the CKA "46 of 55" pill are gone.
- s1-ig hook tag "Inside a real payroll system" → "Inside a payroll system"; s2-ig hook tag "CKA Connect" → "Nurseries · UAE" (screens are not CKA's).
- img/ now lives next to engine.html (was ../prof/img, not in the repo). make.py takes the TTS folder from $TTS.
- Not rebuilt: s3-website-tt / -ig (need client website shots aacc-phone / ew-phone / ew-web / lt-phone, not in img/) and ad-ai-timesheets (unchanged spec).
- Drafts only: not in plan.json, not in Buffer, no ads created.

## v3 (19 Dec 2026, item 20aw) — s3-website-tt / -ig rebuilt with demo websites only
- The old s3 spec showed client websites (AACC, Eastwinds, LumiTech phone shots that were never in the repo). Now every screen is a page from the Global Link
  website DEMO set (src/website-demos, fictional companies, each page carries the ribbon "Demo website by Global Link · fictional company · AI-generated photos"):
  tt = Sandline Contracting (desktop), Little Lanterns Nursery (phone), Meadowcare Medical in Arabic (phone);
  ig = Amberleaf Salon & Spa (phone), Harbourline Marine Services (desktop), Saffron & Salt in Arabic (phone).
- `python3 ../../website-demos/build.py && python3 shots_s3.py` → img/web-*.jpg (phone 600×1298 at 390 px CSS width, desktop 1400×875).
- Pills say "Demo site · …"; voice lines describe what Global Link builds, no client names. tt list "Trusted by clients in UAE / KSA / UK & USA" (claim still waiting for Abrar's review)
  → "Built for UAE businesses: Phone-first design · English & Arabic · Enquiries on WhatsApp". ig list and both end cards unchanged.
- Phone focus boxes ≤ 0.7 of the width (a full-width focus zooms out below cover size and leaves a white strip in the phone frame).
- s3-website-tt 19.4 s (−14.2 LUFS), s3-website-ig 17.5 s (−14.7 LUFS), 1080×1920 60 fps; out/contact-sheet-ads-s3-20aw.jpg.
- Drafts only: not in plan.json, not in Buffer, no ads created.
