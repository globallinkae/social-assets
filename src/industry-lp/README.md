# Industry landing pages v1.0 (break work, 9 Dec 2026) — NOT uploaded

8 industries × English + Arabic = 16 pages, same look, form, WhatsApp and GA4 tracking as the month-1 ad pages (src/ads-month1/lp.py).
nurseries · contracting · clinics · manpower · cleaning · it-companies · retail (malls & retail) · private-offices

- **Deliverable:** `dist/global-link-industry-pages-v1.0.zip` (README-UPLOAD.txt + lp/ with 16 pages and img/). Upload into public_html/lp/ only after Abrar's Go Ahead.
- `content.py` — all copy EN + AR (edit here). `build.py` — builds out/lp/ and the zip (`python3 build.py`). `shots.py` — renders the SAMPLE screens (invented companies and people) for clinics, cleaning, IT, retail stock, private office and a staff rota (`python3 shots.py`, needs Playwright).
- `img/` — rendered samples + approved client screens copied from src/social-v2/img (CKA, UEC with names blurred, Eastwinds DSR, AACC, LumiTech, QMS compliance). uec-attendance.jpg was NOT used (real worker names visible); no Eastwinds accounting/invoice screens (real figures).
- Checked: Playwright 1440 px + 390 px, all 16 pages: no horizontal overflow, no broken images, no script errors.
- No prices shown. No client named on clinics, cleaning, IT (only the LumiTech website shot), private offices. Footer says "Global Link" only (no legal name).

## 20am (17 Dec 2026, night): sample screens instead of real client screens
nurseries, contracting and manpower (EN + AR) no longer show the blurred REAL screens (CKA dashboard / staff phone / class
tablet / policy phone, UEC payroll / phone / overview / payslip, Eastwinds daily site report + QMS compliance).
`shots_v2.py` renders SAMPLE screens with invented companies, people and figures (figures add up; each has a small
"Sample screen · invented data" note): nursery, nursery-ph, nursery-tab, nursery-policy-ph, site-report, hr-overview,
hse, mp-pay, mp-ph, mp-payslip-ph. Captions say (sample) / (نموذج). Contracting + manpower proof bands use the v1.8
ai-payroll wording (whole month, self-checked, 1 click) — no client figures; UEC named only as "in daily use".
Old real-screen files stay in img/ (unused by this set; marine page in set 2 still uses the Eastwinds screens on purpose).
Bundle: src/lp-qa → global-link-landing-pages-all-v1.10.zip.

## 20ap (18 Dec 2026)
- private-offices EN + AR: shot 3 was the blurred REAL quality-portal screen (qms-compliance.jpg); now a SAMPLE "Access log & audit" screen with invented data (`shots_v3.py` → img/office-audit.jpg), caption "Access log and audit view (sample)" / «سجل الاطلاع وعرض التدقيق (نموذج)». qms-compliance.jpg stays only on the marine page (set 2), where Eastwinds is the named proof. All-pages bundle → v1.11.
