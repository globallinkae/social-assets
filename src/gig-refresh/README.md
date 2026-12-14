# Fiverr / Upwork refresh v1.1 (phase 2 item 17; v1.1 = item 20o privacy pass)

**DRAFTS ONLY.** Nothing has been changed on the live Fiverr, Upwork or Hsoub profiles. Abrar reviews first.

## Files (dist/)
- `gig-texts.md` — updated profile text (Fiverr + Upwork), two NEW gigs / catalog listings (G9 AI document reading, G10 one-page website: titles, tags, 3 packages, description, FAQ, requirements, Upwork steps; prices marked ▲ are suggestions), refresh lines for the existing gigs, 4 new Upwork portfolio items, list of decisions for Abrar.
- `images/` — 34 JPGs:
  - `<gig>-1.jpg`, `-2.jpg`, `-3.jpg` (1280×769, Fiverr gallery size; Upwork accepts it too) for g1-hr, g2-ops, g3-qms, g4-web, g6-nur, g8-soc, g9-ai (new), g10-one (new). Image 1 = hero, 2 = screens, 3 = what you get.
  - `<gig>-1-thumb.jpg` (1280×960, 4:3) — Upwork catalog cover (Upwork crops to 4:3).
  - `pf2-demos.jpg`, `pf4-lp.jpg` (1280×960) — new Upwork portfolio covers (items 8 and 10; items 7 and 9 use g9-ai-1-thumb and g10-one-1-thumb).
- `contact-sheet.pdf` — every image on 6 pages with file names.

G5 (proposals) and G7 (accounting, Upwork only) keep their current images in media/upwork/. The old media/upwork/ images are left untouched (they are what is live now).

## Rules applied
- No phone numbers, emails, website addresses or QR codes on any image (Fiverr/Upwork ban off-platform contact). Social post images were cropped above their footer for that reason.
- Real client screens only where names are hidden (UEC payroll/payslip/staff app, CKA dashboard/staff app, Eastwinds QMS/DSR); each image says "Real system · names hidden". Everything else is a sample screen or a demo site for a fictional company, and the image says so.
- Approved names only (LumiTech appears as "Client website · LumiTech"). Library photos without national dress.

## Rebuild
1. `node shots-sites.js <website-demos dir> <industry lp dir>` (unzip src/website-demos/dist/...v2.0.zip and src/industry-lp-2/dist/*.zip first) and the AI demo shots (`php -S 127.0.0.1:8765` in src/ai-reading-demo/demo, then `node shots-ai.js`) → img/. Already done; img/ is committed.
2. `python3 build.py && node render.js out out/png` → checks every image for broken images, footer overlap, overflow and text/visual overlap (last run 11 Dec: 34 pages, 0 problems).
3. `python3 to_jpg.py && python3 contact.py` → dist/images + dist/contact-sheet.pdf.

Copy: `content.py` (image text) and `gig-texts.md` (listing text). Fonts from src/website-demos/fonts (OFL).

## v1.1 (13 Dec 2026, item 20o)
Real client screens now come from ../screen-privacy/safe/: the UEC payroll laptop screen had readable employee names, IDs, a client company, per-row pay and the net-pay total, and the CKA screens still showed a signed-in user name and a "from <name>" task line although the images say "Real system · names hidden". All are blurred now; the g8 social cards use the v1.1 social post images (p07, p19). Rebuilt images: g1-hr-1, g1-hr-2, g1-hr-1-thumb, g6-nur-1, g6-nur-2, g6-nur-1-thumb, g8-soc-1, g8-soc-2, g8-soc-1-thumb + contact-sheet.pdf. render.js: 34 pages, 0 problems. Text unchanged.

## v1.2 (14 Dec 2026, item 20q)
g3-qms-2 "Arabic dashboard" now shows the real Eastwinds Arabic QMS dashboard (the old screen came from a different client system). Rebuilt g3-qms-2 + contact-sheet.pdf; render.js 34 pages, 0 problems.
