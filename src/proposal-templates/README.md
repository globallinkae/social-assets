# Global Link proposal templates v1.0 (break work, 9 Dec 2026)

27 proposal templates, one for every service in the Sales Plan "Full service list", and 33 price-list lines.
Nothing was loaded into the live portal or sent to anyone.

## Files
- `dist/Global-Link-Proposal-Templates-v1.2.pdf`: the review book (v1.2, 22 Dec: legal name Global Link Technology Solutions L.L.C – S.P.C and licence CN-6932282 in the footer; v1.1, 13 Dec: Inter is now embedded as TrueType instead of Type 3 system fonts, for print shops) (54 A4 pages). Page 2 is the price list with a status for each line. After that, each template gets about 2 pages, with a yellow review note at the end that is not part of the proposal.
- `dist/price-list.csv`: one row per item for the portal price list. It opens in Excel (UTF-8 with BOM). The columns are code, group, portal_section (package / module / monthly plan / rate, the sections of portal v1.2), name, unit, list_price_aed, floor_price_aed, price_status, suggested, note and template.
- `dist/price-list.json`: the same lines plus the full template content, for a future importer.
- `templates/<CODE>.md`: proposal text per service, ready to paste into the proposal builder. Sections: Summary, Scope (Schedule A), Options and price (Schedule B), Timeline, Payment, After delivery (Schedule C), Not included, Why Global Link, Next steps, Terms. The proposals are in English with Arabic headings.
- Sources: `services.py` (all data, edit here), `build.py` and `pdf.js`.

## Price status
| status | meaning |
|---|---|
| agreed | Agreed by Abrar on 8 Dec: website list prices 6,500 / 9,500 / 15,000 (lowest 5,000 / 7,500 / 12,000); one-page 2,500–3,000; hosting +500–1,000/yr; first-year updates free; pay per service after that; optional AED 500/month plan |
| sales-plan | Written in the Sales Plan but not confirmed (HR from 25,000, nursery from 30,000, Arabic upgrade 3,000–6,000, e-invoicing check 1,500–3,000, profile 2,000–5,000, GBP 1,500, social 2,500–4,000/month) |
| guidance | Rough floor from 5 Nov (systems ~25,000, modules 8,000–15,000, private office ~40,000, system plan ≥1,500/month) |
| suggested | Claude's suggestion only. The list price is left empty, and the template shows `[price]` |

## Placeholders filled by the proposal builder
`{{proposal_no}}` (next is GL-PRO-2026-108), `{{date}}`, `{{valid_until}}`, `{{client_company}}`, `{{client_contact}}` and `{{vat_line}}`. Proposals so far said "No VAT is charged at present", so check whether that still holds.

## Loading into the portal
The portal v1.2 source is not in this repo; it was lost with an old container. So there is no automatic importer yet. Two ways to load the templates:
1. Type the lines into Price list from the CSV. Only the green and blue rows have prices.
2. Build a small import page (price-list.json → price list + proposal sections) once Abrar sends the current portal zip. This needs a Go Ahead.

## Rebuild
```
npm pack @fontsource/ibm-plex-sans-arabic@5.0.20 && tar xzf *.tgz   # Arabic font, anywhere
npm pack @fontsource/inter@5.0.20 && tar xzf fontsource-inter-*.tgz     # Latin font (v1.1)
ARFONT=<plex>/package/files LATFONT=<inter>/package/files python3 build.py && node pdf.js
```
