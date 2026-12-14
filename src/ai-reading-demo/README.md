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
- `dist/global-link-ai-reading-demo-v1.1.zip` = demo/ + private/ai-demo-config.php (empty key). Build: `python3 build.py && python3 zip.py`.

Tested 9 Dec: PHP 8.3 built-in server, preview mode and AI mode against a mock API (headers, forced tool, cache,
rate limit, bad type, missing header); Playwright EN/AR at 1440 and 390 px, no overflow, no console errors.
Not tested against the real Claude API (no key in this environment) — first live test on Monday after the key is set.

## v1.1 QA pass (14 Dec 2026, phase 2 item 20s)
Found and fixed: Arabic page showed English server errors (server now returns an error key, app.js maps it to
`T.errs` EN/AR); no browser-side size/type check; huge photos could exhaust PHP memory (40 MP cap, memory_limit 256M);
images over the API's 5 MB base64 limit were sent anyway (clear message now); no PDF page cap (5); CSV formula
injection (= + - @ prefixed with '); out-before-in lines counted negative hours; WhatsApp text not URL-encoded;
rate-limit files never cleaned. Tested with PHP built-in server + a mock API (`qa/`): status, txt / 48 MP PNG /
6-page PDF / 1-page PDF / JPG / sample, key and no-key modes; Playwright EN + AR at 1440 and 390 px: 0 overflow,
0 script errors, errors shown in the page language, CSV checked. Still not tested against the real Claude API.
