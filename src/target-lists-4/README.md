# Target client lists, set 4 (phase-2 item 20j) — NOT CONTACTED

Segments (the set-4 landing-page industries): AC & MEP maintenance, pest control, travel agencies, pharmacies (independent groups), printing & signage, accounting & audit firms. ~20 UAE companies each, mid-size and independent (no big FM groups, international chains/franchises, Big Four networks or marketplaces).

**This repo is public, so the prospect data is NOT here.** Data CSVs and the built xlsx live on OneDrive:
`Global Link/Work 2026-12 phase 2/20j Target client lists set 4/` (data/<segment>.csv, Global-Link-Target-Clients-set4-v1.0.xlsx, target-clients-set4-all.csv, messages.md).

- messages.md — WhatsApp EN + AR and email EN for all 6 segments (no client names, no prices). The pharmacy message says dispensing / e-prescriptions stay in the pharmacy's licensed system — keep that wording.
- build.py — `DATA=<csv folder> OUT=<out folder> python3 build.py` builds the xlsx/csv from whichever segment CSVs exist (header: segment,company,area,emirate,website,phone,email,branches,source_url,notes; slugs mep, pest, travel, pharmacy, printing, accounting).
- data/ and dist/ are git-ignored on purpose.
