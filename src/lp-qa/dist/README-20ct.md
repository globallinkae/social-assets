# 20ct — Landing pages bundle all-v2.3: Arabic in one voice (28 Dec 2026)

**Use:** global-link-landing-pages-all-v2.3.zip (replaces all-v2.2 in "20k Landing pages bundle" / "P7 Online demo CTA"; v2.2 and older = DO NOT USE).
NOT uploaded to global-link.ae — uploading is Abrar's call.

What changed (text only):
- All 36 Arabic pages, form meeting option: «زيارة إلى مكتبكم (حسب التوفر)» → «زيارة إلى مكتبك (حسب التوفر)» (label + value sent to contact.php).
  Found by the new one-voice check of the built pages (the 20cs survey read the page sources, not the form text added by cta_v2.py).
- clinics-ar.html FAQ answer: «… الذي تستخدمونه» → «… الذي تستخدمه» (20cs source fix, now in the bundle).
- 36 English pages, pages.csv, all 87 images: byte-identical to v2.2 (make_v23.py refuses any other change).

QA: check_lp.py (plural "you") v2.2 = 36 pages → v2.3 = 0; lint 72 pages 0; check_request.js 0; check.js 1440 + 390 px + form tests 0;
contact_mail_v2.php self-test OK (visit still recognised); cta-lint 0; name-sweep 0.

Files: zip, README-UPLOAD.txt, QA-REPORT.md, pages.csv, make_v23.py, check_lp.py. Sources: GitHub src/lp-qa, src/ar-voice.
