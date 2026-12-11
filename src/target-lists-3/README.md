# Target client lists, set 3 (phase-2 item 20d) — NOT CONTACTED

Segments (the set-3 landing-page industries): auto garages, interior fit-out, events & exhibitions, security services, laundry & dry cleaning, car rental. ~20 UAE companies each, mid-size and independent (no dealer service centres, franchises, big groups or marketplaces).

**This repo is public, so the prospect data is NOT here.** Data CSVs and the built xlsx live on OneDrive:
`Global Link/Work 2026-12 phase 2/20d Target client lists set 3/` (data/<segment>.csv, Global-Link-Target-Clients-set3-v1.0.xlsx, target-clients-set3-all.csv, messages.md).

- messages.md — WhatsApp EN + AR and email EN for all 6 segments (no client names, no prices).
- build.py — `DATA=<csv folder> OUT=<out folder> python3 build.py` builds the xlsx/csv from whichever segment CSVs exist (same format as src/target-lists-2).
- data/ and dist/ are git-ignored on purpose.
