# Starter one-page website kit v1.3 (phase 2 item 19, 11 Dec 2026; v1.1 = +4 presets, item 20a; v1.2 = +5 presets, item 20c; v1.3 = +security services, item 20f; v1.4 = +AC & MEP maintenance and accounting & tax, item 20g) — nothing uploaded

A fast-delivery template so a **one-page website order (from AED 2,500)** can be built and checked in an afternoon:
one client file (JSON) → a finished bilingual one-page site (EN `index.html` + AR `ar.html`) and an upload zip.

**20 industry presets** with EN + AR copy: nursery · clinic · cleaning · contracting · restaurant & café · ladies salon & spa · real estate · trading · gym & fitness · IT services · logistics · marine services (v1.1) · auto garage · interior fit-out · events & exhibitions · laundry & dry cleaning · car rental (v1.2) · security services (v1.3) · AC & MEP maintenance · accounting & tax (v1.4).
**11 themes** (colours + self-hosted fonts): clean · fresh · bold · warm · soft · elegant · energy · tech · ocean (v1.1) · studio · drive (v1.2). Any colour can be overridden per client.

Each site has: sticky header with logo or monogram, language switch, WhatsApp button · photo hero with tag, headline, two buttons, three facts ·
6 service cards with icons · about block with 3 points · 4-photo gallery · call-to-action band · contact (call / WhatsApp / email / address / hours / Google Map) ·
contact form (default: opens WhatsApp with the message ready — works on any hosting; or `"form": "php"` → send.php emails the client) ·
floating WhatsApp button · footer with social links and "Website by Global Link" credit (can be turned off).
SEO: title, description, Open Graph, hreflang + canonical (when `domain` is set), schema.org LocalBusiness subtype per industry, robots.txt, sitemap.xml, favicon. Optional GA4 with `generate_lead` on WhatsApp / phone clicks.
Pages weigh about 0.8–1.1 MB with all photos and fonts; no external requests except an optional Google Map / GA4.

## Files
- `build.py` — the builder. `python3 build.py clients/<slug>.json` · `--samples` (18 sample sites + gallery in out/) · `--kit` (kit zip in dist/).
- `presets.py` — all EN/AR copy per industry (placeholders `{company}` `{area}` `{city}`), default theme, icon and photos.
- `themes.py` — the 11 themes. Fonts (SIL OFL) are shared with `../website-demos/fonts`, photos with `../website-demos/img` (Global Link Image Library, AI-generated); the kit zip ships both next to build.py.
- `samples/*.json` — 18 sample client files (fictional companies, placeholder phone/email, `"sample": true` → ribbon + noindex).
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

v1.2 (11 Dec 2026): +auto garage (Gearwell Auto Service, Mussafah · theme bold), interior fit-out (Oakframe Interiors, Al Reem Island · studio), events & exhibitions (Silverhall Events, Al Zahiyah · elegant), laundry & dry cleaning (Fresh Fold Laundry, Al Mushrif · fresh), car rental (Sandway Car Rental, Al Nahyan · drive) — all fictional; 2 new themes (studio = Archivo/Jost + Almarai, drive = Montserrat/Inter + Cairo); 8 new icons (car, tyre, fan, shirt, hanger, iron, calendar, mic); schema types AutoRepair / HomeAndConstructionBusiness / ProfessionalService / DryCleaningOrLaundry / AutoRental. Photos: garage, laundry and car-rental photos are new AI images made for this kit (`kit-*.jpg` in ../website-demos/img, Google Flow Nano Banana 3, 11 Dec); fit-out and events use Global Link Image Library photos (national dress checked: none). A security-services preset is planned once more photos are made (the library has too few, and one new image showed national dress in the background, so it was dropped). 17 samples × EN/AR × 1440 + 390 px: 0 problems; garage EN, fit-out AR, events EN desktop, laundry AR + car rental AR phone, car rental EN desktop reviewed visually.

v1.3 (12 Dec 2026): +security services (Shieldcrest Security Services, Al Khalidiyah · theme clean; fictional) — manned guarding, reception & lobby security, mobile & site patrols with phone-logged checkpoints, event security, CCTV monitoring, incident reports; schema type ProfessionalService; INTAKE.md business-type list updated (EN + AR). Photos: 7 new AI images made for this preset (`kit-security-01…07.jpg` in ../website-demos/img, Google Flow Nano Banana 3, 12 Dec; western uniforms / suits, no national dress, no logos; 6 used, 07 = spare mall patrol). The kit zip now re-saves photos over 120 KB at JPEG quality 76 so it stays under 20 MB (built sites are unchanged — they are made from the originals). 18 samples × EN/AR × 1440 + 390 px: 0 problems; security EN desktop + AR phone reviewed visually.

v1.4 (12 Dec 2026): +AC & MEP maintenance (`mep`: Coolpoint Technical Services, Mussafah · theme ocean · icon fan · schema HVACBusiness) — AC servicing & repair, maintenance contracts (AMC), electrical works, plumbing & water, emergency call-outs, service reports; +accounting & tax (`accounting`: Ledgerline Accounting & Tax, Al Maryah Island · theme clean · icon chart · schema AccountingService) — bookkeeping, VAT registration & returns, corporate tax, audit & assurance support, payroll & WPS, advisory / CFO support. Both fictional, generic copy (no numbers, licences, awards; confirm every service line with the client — e.g. only a licensed audit firm may offer audit itself). Photos: Global Link Image Library mep-0009/0070/0044/0021/0019/0050 and finance-0053/0067/0018/0009/0024/0008 (checked: no national dress; rejected mep-0039, mep-0045, finance-0027/0032/0035/0049 for national dress). check.js now scrolls to the bottom and waits for lazy images before checking (a slow last gallery image was reported as broken). Kit zip: non-hero photos are now shipped at 1000 px wide (the widest size build.py makes from them), so the kit dropped to ~15 MB — if a client file uses one of them as a hero, take the full-size photo from the Image Library. INTAKE.md business-type list updated (EN + AR). 20 samples × EN/AR × 1440 + 390 px: 0 problems; AC/MEP EN desktop + accounting AR desktop reviewed visually.
