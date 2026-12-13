# Print QA report: sales flyers, services overview, proposal templates (13 Dec 2026)

Checked: 8 service flyers (EN front + AR back), services overview EN + AR, proposal-template review book. 11 PDFs, 74 pages. Tool: GitHub src/print-qa/qa.py (one row per page in pages.csv).

## Found and fixed

1. **Arabic back pages sent an English WhatsApp message.** The QR code on every Arabic flyer page opened WhatsApp with the English pre-filled text ("Hello Global Link, I would like…"). Each Arabic page now has its own Arabic text, for example «مرحباً، أود عرضاً لنظام الرواتب وحماية الأجور.» (flyer 04). The texts are kept short because Arabic is percent-encoded in the link: a long text makes a dense QR code. Every code now has modules of 0.41 mm or larger at its 29 mm print size (English 0.50–0.60 mm). All 18 codes decode, also when the page is rendered at only 120 dpi. Rebuilt: all 8 flyers (same file names). The overview PDFs were already correct (Arabic text on the Arabic overview); they were rebuilt with no change.
2. **Proposal book used Type 3 fonts.** Text was set in the system's CFF Inter, which Chromium writes as Type 3 glyph procedures. That looks fine on screen, but some print shops' RIPs render it soft, and the book also depended on Inter being installed. Inter is now embedded from @fontsource (TrueType), and the page footer uses Liberation Sans. → **Global-Link-Proposal-Templates-v1.1.pdf** (54 pages, same text, same prices, same layout; 667 KB instead of 858 KB). price-list.csv / .json and templates/*.md are unchanged.

## Passed (all 74 pages)

- A4 size, all fonts embedded (flyers: Manrope + IBM Plex Sans Arabic, CID TrueType).
- No Al Falaj, no Urdu-only letters, Arabic brand spelling جلوبال لينك everywhere, no Rs/PKR, the new legal name is not used (rebrand not applied), no placeholder text.
- Prices: flyers and overview show only "AED 2,500" / "2,500 درهم" (one-page website). Proposal book: all 13 list prices from price-list.csv appear; 29 `[price]` placeholders are still open. That is expected: these are the prices Abrar has to set.
- Legal/brand line "Global Link International LLC · Abu Dhabi…", WhatsApp +971 50 524 2292 and global-link.ae are on every flyer page and on the last overview page.
- Arabic pages: no stray English text (only brand and product names such as UEC, CKA Connect, WPS, ISO, Excel).
- No odd links.

## Warnings left as they are

- **Hero photo resolution:** flyer 01 is 124 ppi (1024 px photo across the full A4 width), and flyers 07 + 08 are 145 ppi. All other photos are at least 150 ppi. These are Image Library originals (generated at 1024–1376 px, so there is no larger source). Behind the dark gradient this is fine for an office or digital print. For a large offset run, upscale these three photos or regenerate them at 2K first.
- **Proposal book:** it has two footers on each page (the in-page footer and the page-number footer). This was already the case in v1.0, and it only matters if the book itself is printed. The book is a review copy, not a client document.

## Not changed

- Copy, claims and layout of the flyers. The Arabic copy was read again in this run and no corrections were needed. The review points in item 12 still apply.
- Nothing printed, sent or uploaded to any server.
