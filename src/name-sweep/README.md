# P10 · Name sweep (20 Dec 2026)

Standing rule (Abrar, 20 Dec 2026): never Abrar's photo, face or likeness in any Global Link video, ad, post or design; never name him or call anyone "founder" in Global Link material. Client-facing text signs as **"Global Link team" / «فريق جلوبال لينك»**.

## What changed (build only — nothing sent, nothing uploaded to any website)
| File | Before | Now |
|---|---|---|
| Online demo kit **v1.2** (PDF, md, csv) | sign-offs and email signature "Muhammad Abrar · Global Link …" | "Global Link team · +971 50 524 2292 · global-link.ae"; email signature adds info@global-link.ae |
| Intro screens (Global-Link-Intro-EN/AR.pdf, intro-en-5.png, intro-ar-5.png) | screen 5 contact "Muhammad Abrar · +971 …" | "Global Link team / فريق جلوبال لينك · +971 50 524 2292 · info@global-link.ae · global-link.ae" (screens 1–4 unchanged) |
| Enquiry-to-meeting SOP **v1.1** (PDF, md, csv, log xlsx) | client messages T1, T1b, T1c, T2, T7 said "with Muhammad Abrar" / «مع الأستاذ محمد أبرار», "Muhammad Abrar's schedule" | "with our team" / «مع فريقنا», "with Global Link" / «مع جلوبال لينك», "our team's schedule" / «جدول فريقنا». Internal staff steps still say whose calendar to use (not shown to clients). |
| Sales follow-up kit v1.6 PDF | footer note "Muhammad Abrar · Global Link …" | "Global Link team · … · info@global-link.ae" (messages were already fixed in v1.6) |

Old files — **DO NOT USE**: Global-Link-Online-Demo-Kit-v1.0.pdf and v1.1.pdf, Global-Link-Enquiry-to-Meeting-SOP-v1.0.pdf, Global-Link-Enquiry-Log-v1.0.xlsx (empty template; v1.1 is the same with the new version name).

## Checked and clean (scan.py: 0 problems)
Every built file under src/*/dist (md, csv, txt, html, json, PDF text, xlsx cells, zip contents incl. landing pages v2.1 and flyers v1.4), all first-message drafts (messages.md sets 1–5), plan.json captions. No file in the repo is a photo of Abrar (file names and library catalogue checked; AI presenters are invented people).

## Still open (outside the repo)
- Target-list xlsx per-row drafts (OneDrive, prospect data, sets 1–5) still carry the old first message with the name; use messages-set1..5.md (v1.3) until those columns are regenerated. Prospect data is kept out of this public repo, so this is done in OneDrive.
- Project doc claude/referral-partners.md email draft signs as "Muhammad Abrar, Lead Developer" — fix before use.
- Fiverr / Upwork profiles are Abrar's personal freelancer accounts (live — not edited).

## Scripts
- `sweep.py` — the replacements (idempotent); then rebuild enquiry-sop, online-demo-kit, sales-kit.
- `scan.py` — fails on "Muhammad Abrar", «محمد أبرار», founder / co-founder, «مؤسس» / «المؤسس» (not «مؤسسات»); `--selftest` 5/5 faults caught, 0 false positives.
