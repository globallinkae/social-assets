# One-page website · same-day delivery checklist

Target: order confirmed in the morning → client reviews the draft the same afternoon → live the same day or next morning after the client says yes.

## Before the build day
- [ ] Order and payment terms agreed (one-page website from AED 2,500; hosting and domain as quoted).
- [ ] Intake answers received (INTAKE.md) — at least items 1–5.
- [ ] Domain: existing (DNS access confirmed) or to be registered by the client / by Global Link with the client's OK.

## Build (about 2–3 hours)
1. [ ] `cp samples/<industry>.json clients/<slug>.json` (or `clients/_template.json`) and fill every field. Set `"sample": false`. WhatsApp with the country code (9715XXXXXXXX), domain without https:// (client.ae).
2. [ ] Names in EN and AR exactly as on the licence; Arabic checked (spelling, RTL, numbers).
3. [ ] Read the preset text (presets.py) with the client's answers: replace any line that is not true for this client in `overrides` (facts, services, points). No invented reviews, awards, years or numbers.
4. [ ] Logo in `clients/` and `"logo": "<file>"`; client photos into `img/` and `"photos": {"hero": ..., "about": ..., "gallery": [4 files]}` (landscape, at least 1600 px wide for the hero).
5. [ ] Colours: theme (clean, fresh, bold, warm, soft, elegant, energy, tech, ocean, studio, drive — or leave empty for the industry default) and optional `"colors": {"pri": "#…", "acc": "#…"}` from the logo.
6. [ ] `map_query` (business name + area) and `domain` set; `ga4` if the client has Google Analytics.
6b. [ ] `python3 build.py --check clients/<slug>.json` → 0 problems; read every warning (the build refuses a real client file with problems).
7. [ ] `python3 build.py clients/<slug>.json` → `out/<slug>/` and `dist/<slug>-website.zip`.
8. [ ] Check: `(cd out && python3 -m http.server 8741 &)` then `node check.js http://localhost:8741 shots <slug>` → 0 problems. Look at the EN + AR desktop and phone screenshots yourself.

## Client review
- [ ] Send the client 2 screenshots (desktop + phone) or a private preview link. Max one round of text/photo changes on the starter package.
- [ ] Written OK from the client ("approved") before anything goes live.

## Go live (after the client's OK)
- [ ] Upload the contents of `<slug>-website.zip` to the hosting web root (cPanel: public_html). If `"form": "php"`, test that send.php emails arrive.
- [ ] SSL on (https), www → non-www (or the reverse), test both languages on a phone.
- [ ] Test the WhatsApp button, phone link, form, map, language switch.
- [ ] Google Search Console: add the domain and submit sitemap.xml. Optional: Google Business Profile link to the site.
- [ ] Hand-over message (HANDOVER.md, EN + AR — fill the {placeholders}): what is included, first-year updates, how to request changes, renewal dates for hosting/domain.
