# Item 20ap · sample screens instead of real client screens (18 Dec 2026)

Rule 17 Dec: screens use sample data only, no real client figures; approved clients may be named ("in daily use at UEC").

## Landing pages → all-pages bundle v1.11
- private-offices EN + AR: the third screen was the blurred REAL quality-portal screen of a client (qms-compliance.jpg, captioned "Compliance and audit view"). It is now a SAMPLE "Access log & audit" screen of an invented "Sample Private Office" (who viewed / uploaded / approved what, by role; one blocked access; two access requests) — src/industry-lp/shots_v3.py → img/office-audit.jpg.
- Caption: "Access log and audit view (sample)" / «سجل الاطلاع وعرض التدقيق (نموذج)».
- qms-compliance.jpg is still used only on the marine page (set 2), where Eastwinds is the named proof.
- Only private-offices.html, private-offices-ar.html and the new image differ from v1.10.
- Checks: lint 74 pages 0 problems; check.js 74 pages × 1440/390 + form tests 0 problems; lp-ar-qa 1,291 pairs 0 problems (3 old length warnings); upload-dryrun static 0 problems / 0 warnings; screen + AR phone page reviewed visually.

## Sales follow-up kit → v1.4
- Nurseries demo path: show the SAMPLE nursery screens (nurseries landing page) — was "use the CKA Connect screens (names hidden)". CKA Connect may be named; no real CKA screen, no CKA figures.
- Contracting demo path: show the SAMPLE screens (contracting / manpower landing pages, AI timesheet-pack drafts) — was "use the UEC payroll and phone screens (names hidden)". UEC only as "in daily use".
- Objection "Can we see it working at a real company?" (EN + AR): the demo shows the same systems with sample data, so no client's real information is on screen; reference calls only where a client agreed.
- Demo-call prep: sample screens with invented data only, never a live client screen.
- qa.py now flags a demo path that points to real client screens. 0 problems, 0 warnings. PDF 20 A4 pages (page 16 reviewed visually).

Nothing uploaded to any server, nothing sent.
