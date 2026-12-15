# Starter kit v1.8 · end-to-end test files (fictional)
- `e2e-client.json` — Northwind Facility Services (fictional, cleaning preset): local-format WhatsApp, domain with https://, logo with spaces in its name, 2 gallery photos, PHP form, GA4, overrides EN + AR, credit off. `python3 build.py qa/e2e-client.json` → builds with 5 warnings, 0 problems.
- `e2e-bad.json` — the same with 5 mistakes (php form without email, UA- analytics ID, template override example, 2 facts, typo key) → `python3 build.py --check qa/e2e-bad.json` exits 1 and the build refuses it.
