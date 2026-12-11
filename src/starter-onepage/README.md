# Starter one-page website kit v1.1 (phase 2 item 19, 11 Dec 2026; v1.1 = +4 presets, item 20) — nothing uploaded

A fast-delivery template so a **one-page website order (from AED 2,500)** can be built and checked in an afternoon:
one client file (JSON) → a finished bilingual one-page site (EN `index.html` + AR `ar.html`) and an upload zip.

**12 industry presets** with EN + AR copy: nursery · clinic · cleaning · contracting · restaurant & café · ladies salon & spa · real estate · trading · gym & fitness · IT services · logistics · marine services (last four added in v1.1).
**9 themes** (colours + self-hosted fonts): clean · fresh · bold · warm · soft · elegant · energy · tech · ocean (last three added in v1.1). Any colour can be overridden per client.

Each site has: sticky header with logo or monogram, language switch, WhatsApp button · photo hero with tag, headline, two buttons, three facts ·
6 service cards with icons · about block with 3 points · 4-photo gallery · call-to-action band · contact (call / WhatsApp / email / address / hours / Google Map) ·
contact form (default: opens WhatsApp with the message ready — works on any hosting; or `"form": "php"` → send.php emails the client) ·
floating WhatsApp button · footer with social links and "Website by Global Link" credit (can be turned off).
SEO: title, description, Open Graph, hreflang + canonical (when `domain` is set), schema.org LocalBusiness subtype per industry, robots.txt, sitemap.xml, favicon. Optional GA4 with `generate_lead` on WhatsApp / phone clicks.
Pages weigh about 0.8–1.1 MB with all photos and fonts; no external requests except an optional Google Map / GA4.

## Files
- `build.py` — the builder. `python3 build.py clients/<slug>.json` · `--samples` (12 sample sites + gallery in out/) · `--kit` (kit zip in dist/).
- `presets.py` — all EN/AR copy per industry (placeholders `{company}` `{area}` `{city}`), default theme, icon and photos.
- `themes.py` — the 6 themes. Fonts (SIL OFL) are shared with `../website-demos/fonts`, photos with `../website-demos/img` (Global Link Image Library, AI-generated); the kit zip ships both next to build.py.
- `samples/*.json` — 12 sample client files (fictional companies, placeholder phone/email, `"sample": true` → ribbon + noindex).
- `clients/_template.json` — start here for a real client. Every text field takes `{"en": .., "ar": ..}`; `overrides` replaces any preset text.
- `check.js` — Playwright check (overflow, broken images, script errors, 1440 + 390 px) and screenshots.
- `INTAKE.md` — what to ask the client (EN + AR). `DELIVERY-CHECKLIST.md` — same-day build → review → go-live steps.

## Rules
- Preset text is generic. Before delivery, confirm every fact with the client or replace it via `overrides`; no invented reviews, awards, years or numbers.
- Arabic brand spelling for Global Link is جلوبال لينك. Client names exactly as on their licence.
- Nothing goes live until the client approves in writing; Global Link uploads only with Abrar's / the client's OK.

## Checked 11 Dec 2026
8 samples × EN/AR × 1440 + 390 px: 0 problems (no overflow, no broken images, no console errors). Clinic EN, contracting AR, restaurant AR desktop and nursery AR, salon EN phone reviewed visually.

v1.1 (11 Dec 2026): +gym (Corestone Fitness Club, Khalifa City · theme energy), IT services (Brightnode IT Services, Al Danah · tech), logistics (Swiftbay Logistics, Mussafah · ocean), marine services (Tidemark Marine Services, Mina Zayed · ocean) — all fictional; 10 new icons; schema types ExerciseGym / ProfessionalService / LocalBusiness. 12 samples × EN/AR × 1440 + 390 px: 0 problems; gym EN + AR phone, IT AR, logistics EN, marine AR desktop + EN phone reviewed visually.
