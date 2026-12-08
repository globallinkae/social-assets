# Social videos · style v2 rebuild (break work, Dec 2026)

Prepared only — NOT posted, NOT in Buffer, plan.json NOT changed. Abrar decides on Monday 14 Dec.

- `make.py` + `specs_b3.py` + `engine.html` + `rec.js` + `music.py`: 1080×1920, 60 fps, frame-by-frame render, Kokoro voice, original FluidSynth music (own style/seed/key per video), loudness ≈ −14 LUFS.
- Frame 1 = clear title frame (TikTok cover); hook words "pop" instead of fading in.
- `img/`: device screens recovered from the batch-3 reels (`extract_screens.py`, originals were in a lost scratchpad) + ads-month1 screens. Personal names on payslip / staff phone / release log / HR overview are blurred.
- `videos/`: finished MP4s (-tt = TikTok, -ig = separate Instagram version: different hook, screen order, voice, music, ending).
- Run: `TTS=<dir with kokoro-v1.0.onnx + voices-v1.0.bin> python3 make.py <name>...`

## Status (see claude/break-work-queue.md in the Global Link project)
| Topic | TikTok date | TT | IG |
|---|---|---|---|
| r01 NCR | 11 Dec | already scheduled in Buffer with the old reel — not rebuilt | — |
| r02 nursery staff | 12 Dec | done | done |
| r05 audit documents | 15 Dec | done | done |
| r06 payslips | 16 Dec | done | done |
