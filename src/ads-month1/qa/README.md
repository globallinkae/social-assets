# Month-1 ad pages + ad copy — Arabic review (phase 2 item 20aa, 15 Dec 2026)

English unchanged. 25 Arabic wording fixes in lp.py (websites-ar, ai-payroll-ar) and copy.py (Google RSA AR headlines /
descriptions, Meta AR texts). Every old → new pair: ../ar_fixes_m1.py. Main ones:
- «قيد الاستخدام اليومي لدى…» → «يُستخدم يومياً لدى…» (same as the industry pages, 20z) — page offer + Meta AI text
- «ملف حماية الأجور» → «ملف نظام حماية الأجور» (20u term) — RSA headline, page proof band, RSA description
- «جداول العملاء» → «كشوف العملاء» (client sheets, RSA) / «جداول دوام العملاء» (client timesheets, page)
- upload line grammar «ارفع صوراً أو نسخاً ممسوحة ضوئياً…», «ولا يراجع فريقك إلا ما يُميَّز للمراجعة»
- «الأرقام الوظيفية» (EN "IDs"), «+400 جدول دوام … قرأها الذكاء الاصطناعي», «تستغرق معظم وقت فريقك» (20t)
- websites: «15 صفحة أو أكثر» (EN "Up to 15+"), «نبذة عن شركتك», «نكتب المحتوى ونترجمه ونبني الموقع باللغتين»,
  «تدفع فقط مقابل ما تطلبه من أعمال», «كلمات مرور قوية للوحة التحكم», «ترجمة آلية عبر إضافة جاهزة»
- Meta AI video text now uses one voice (plural «صوّروا / فريقكم / أرسلوا»); RSA «نظام رواتب جلوبال لينك»

QA: `python3 ../qa_ar.py` (189 EN/AR pairs: structure, numbers, Latin leftovers, Latin punctuation, Urdu letters,
banned terms, prices = only AED 2,500, glossary, <em>, RSA AR limits 30/90) → 0 problems, 1 length warning (tag line,
fine). `--selftest` 7/7. Bundle v1.4: lint 60 pages 0 problems, Playwright 60 pages × 1440/390 + form tests 0 problems.
Open wording point (unchanged, Abrar's call): pages + ads say «جداول الدوام», sales kit / target-list messages say «كشوف الدوام».
