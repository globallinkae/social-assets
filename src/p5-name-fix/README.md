# Priority P5 — client name fix (17 Dec 2026)

The client is **Al Ain Community Center** (مركز العين المجتمعي, www.aacc-alain.ae), not "Al Ain Civic Center".
The live landing pages were fixed on 17 Dec (bundle v1.8+); proposal templates v1.3 were fixed in P4. This pass fixed everything else.

## Changed deliverables (replaced in place in OneDrive)
- **12 Sales flyers/**: Global-Link-Flyer-02-business-website.pdf (screen note EN + AR), Global-Link-Services-Overview-EN.pdf + -AR.pdf ("Trusted by" chip, "Our work" note), README.md. The website screen is now the center's current home page (same screenshot as the live landing pages). Arabic pages keep the Latin name, as before. Flyers 01, 03–08 unchanged.
- **15 Social drafts January 2027/** → v1.5: images/p17-websites.jpg (chip, sub line, screen), Global-Link-Social-January-2027.xlsx, calendar.csv, captions.md (p17 alt text + IG + LinkedIn captions; line now "a garden shopping address in Al Jimi"), contact-sheet.pdf, README.md. Other 19 images unchanged.
- **16 Sales follow-up kit/**: v1.2 PDF / xlsx / sales-follow-up-kit.md (ground-rules line listing named proof clients). Messages unchanged.
- **17 Fiverr Upwork refresh/**: gig-texts.md (approved-client list line). No image showed the old name.

## Sources only (no deliverable to replace)
- Target-list builders sets 2–5 (About sheet "Excluded on purpose" line) — the xlsx files in OneDrive still carry the old name in that one About line; it changes at the next rebuild.
- Month-1 ad video spec (src/ads-month1/vid/specs.py pill text) — the ad video itself is not in the repo; rebuild before use.
- QA tools now flag the old name (social-qa, sales-flyers qa_ar, print-qa) and accept the new one (sales-kit, target-msg-qa, starter qa_presets, delivery-kit).
- Starter kit: no occurrence (nothing to change).

## Checks
print-qa 10 PDFs 0 problems (6 known ppi warnings); flyers qa_ar 270 pairs 0 problems; social-qa 0 problems (1 intended warning); sales-kit qa 0; target-msg-qa 0; qa_presets 0; delivery-kit qa 0. Flyer 02 p1, overview EN p2 and p17 reviewed visually.
