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
