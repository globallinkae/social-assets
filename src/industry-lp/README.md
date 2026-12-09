# Industry landing pages v1.0 (break work, 9 Dec 2026) — NOT uploaded

8 industries × English + Arabic = 16 pages, same look, form, WhatsApp and GA4 tracking as the month-1 ad pages (src/ads-month1/lp.py).
nurseries · contracting · clinics · manpower · cleaning · it-companies · retail (malls & retail) · private-offices

- **Deliverable:** `dist/global-link-industry-pages-v1.0.zip` (README-UPLOAD.txt + lp/ with 16 pages and img/). Upload into public_html/lp/ only after Abrar's Go Ahead.
- `content.py` — all copy EN + AR (edit here). `build.py` — builds out/lp/ and the zip (`python3 build.py`). `shots.py` — renders the SAMPLE screens (invented companies and people) for clinics, cleaning, IT, retail stock, private office and a staff rota (`python3 shots.py`, needs Playwright).
- `img/` — rendered samples + approved client screens copied from src/social-v2/img (CKA, UEC with names blurred, Eastwinds DSR, AACC, LumiTech, QMS compliance). uec-attendance.jpg was NOT used (real worker names visible); no Eastwinds accounting/invoice screens (real figures).
- Checked: Playwright 1440 px + 390 px, all 16 pages: no horizontal overflow, no broken images, no script errors.
- No prices shown. No client named on clinics, cleaning, IT (only the LumiTech website shot), private offices. Footer says "Global Link" only (no legal name).
