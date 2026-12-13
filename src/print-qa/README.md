# Print QA: sales flyers, services overview, proposal book (phase 2 item 20m)

`qa.py` checks every page of the print PDFs:

- A4 page size; all fonts embedded; Type 3 fonts flagged (print-shop risk)
- text: Al Falaj, Urdu-only letters, wrong Arabic brand spelling (غلوبال), Rs/PKR/INR prices, the new legal name (not applied yet), placeholder text
- flyers + overview: only AED 2,500 may appear; legal/brand line, WhatsApp number and global-link.ae on every flyer page and on the last overview page
- Arabic pages: Latin words left over (brand/product names allowed)
- QR codes: decoded with zbar; must open wa.me/971505242292 with a pre-filled text in the page language; module size at print size (fail < 0.3 mm, warn < 0.4 mm)
- photos: effective print resolution at placed size (fail < 100 ppi, warn < 150 ppi); inline 72-ppi rasters that Chromium writes for CSS gradients/shadows are skipped
- links: http(s) / tel / mailto only
- proposal book: every list price in ../proposal-templates/dist/price-list.csv appears in the book; open `[price]` placeholders counted

```
pip install --break-system-packages pymupdf pyzbar pillow qrcode   # + libzbar0, poppler-utils (pdffonts)
python3 qa.py ../sales-flyers/dist/*.pdf ../proposal-templates/dist/*.pdf   # -> out/report.json + out/pages.csv
```

`dist/` = the 13 Dec 2026 run (report.json, pages.csv) and QA-REPORT.md.
