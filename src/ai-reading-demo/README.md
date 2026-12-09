# AI document reading demo (break work, item 4)

Public demo: upload a handwritten timesheet photo / scan / PDF (or tap a sample) and see the fields filled,
hours checked and odd lines flagged. EN (`index.html`) + AR (`ar.html`). Not uploaded anywhere.

- `demo/` = the folder to upload to `public_html/ai-demo/` (README-INSTALL.txt inside).
- `demo/read.php` = endpoint: checks file (8 MB, JPG/PNG/WEBP/PDF), rate limits, resizes, calls the Claude
  Messages API with a forced tool (`record_timesheet`), then checks hours (in/out minus break), >10 h, unclear, missing.
  API key only from `/home/<user>/private/ai-demo-config.php` (sample in `config-sample/`). Without a key the
  3 samples return their prepared result (marked "Sample result") and uploads get a friendly "switching on" message.
- `samples.py` renders the 3 sample sheets (Caveat / Kalam / Patrick Hand fonts via npm @fontsource, invented names)
  and writes `demo/samples/ts-N.json` (sha1 + expected result). Re-run it and the JSON hashes update together.
- `build.py` builds `demo/index.html` + `demo/ar.html` (texts EN + AR in one dict).
- `dist/global-link-ai-reading-demo-v1.0.zip` = demo/ + private/ai-demo-config.php (empty key).

Tested 9 Dec: PHP 8.3 built-in server, preview mode and AI mode against a mock API (headers, forced tool, cache,
rate limit, bad type, missing header); Playwright EN/AR at 1440 and 390 px, no overflow, no console errors.
Not tested against the real Claude API (no key in this environment) — first live test on Monday after the key is set.
