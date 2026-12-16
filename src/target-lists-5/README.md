# Target client lists, set 5 (phase-2 item 20ah) — first messages ready, prospect rows 6/6 segments, 120 rows (17 Dec, OneDrive only), NOT CONTACTED

Segments (the set-5 landing-page industries, src/industry-lp-5): engineering & design consultancies, law firms, catering companies & central kitchens, recruitment agencies, furniture & joinery workshops, veterinary clinics. Planned: ~20 mid-size independent UAE companies each (Abu Dhabi + Al Ain first), public business info only, no named individuals.

**This repo is public, so prospect data is NOT here.** When rows are researched, data CSVs and the built xlsx go to OneDrive only:
`Global Link/Work 2026-12 phase 2/20ah Target client lists set 5/` (data/<segment>.csv, Global-Link-Target-Clients-set5-v1.0.xlsx, target-clients-set5-all.csv, messages.md).

- messages.md — WhatsApp EN + AR and email EN for all 6 segments (no client names, no prices), matching the set-5 landing pages. Law firms = practice management only (no legal advice, no court-system link); catering = no certification promised; recruitment = candidate consent recorded.
- build.py — `DATA=<csv folder> OUT=<out folder> python3 build.py` builds the xlsx/csv from whichever segment CSVs exist (header: segment,company,area,emirate,website,phone,email,branches,source_url,notes; slugs engineering, law, catering, recruitment, joinery, vet). With no CSVs it still builds the About + Messages sheets.
- Checked by src/target-msg-qa/qa.py (sets 1–5).
- data/ and dist/ are git-ignored on purpose.

## Status
- 16 Dec 2026 (item 20ai): engineering consultancies 20 + law firms 20 researched (public business info, mostly directory / embassy lawyer lists — confirm before contacting). Data + xlsx in OneDrive folder 20ah only. Still to do: catering, recruitment, joinery, vet.
- 16 Dec 2026 (later run): catering & central kitchens 20 + recruitment agencies 20 researched (same rules; mostly directory — confirm). OneDrive folder 20ah only. Still to do: joinery, vet.
- 17 Dec 2026: furniture & joinery workshops 20 + veterinary clinics 20 researched (same rules; joinery mostly directory, vets mostly own sites — confirm). OneDrive folder 20ah only. All 6 segments done.
