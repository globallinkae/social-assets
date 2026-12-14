# QA for the AI reading demo (v1.1)
- `mock-api.php` — fake Claude Messages API (returns a forced tool_use with a formula-like name, an out-before-in line and a long shift).
- `check.js` — Playwright: error messages in EN/AR, CSV download, layout at 1440 / 390 px. `node check.js <dir with note.txt ok.jpg>`
Run: `php -S 127.0.0.1:8902 -t qa` (rename mock-api.php to index.php in a temp dir), then read.php on 8900 with
GL_AI_DEMO_CONFIG pointing to a config whose api_url is http://127.0.0.1:8902/ and on 8901 with an empty key.
