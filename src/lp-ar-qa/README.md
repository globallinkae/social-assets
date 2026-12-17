# lp-ar-qa — Arabic review of the industry landing pages (phase 2 item 20z, 15 Dec 2026)

Covers the 28 industry pages of sets 1–4 (src/industry-lp, -2, -3, -4; 1,046 EN/AR text pairs incl. the shared COMMON
block). The two month-1 ad pages (websites, ai-payroll) are not part of this pass.

- `qa_ar.py` — checks every EN/AR pair: same structure, numbers kept, no Latin leftovers (allow-list: codes such as
  PDF / SIF / PIN / QR and the approved client names), no Latin , ; ? in Arabic, no Urdu/Persian letters, banned terms
  (Al Falaj, wrong Arabic brand spelling, new legal name, Rs, prices), glossary of decided wording, `<em>` kept in the
  headline; length warnings. `python3 qa_ar.py [--out dist]`, `python3 qa_ar.py --selftest` (8/8 injected faults caught).
- `ar_fixes_v13.py` — the record of every old → new Arabic change (already applied; re-running stops with "found 0x").
- Result after the fixes: **0 problems, 3 length warnings** (short Arabic for "Every screen in both languages",
  "Shopping-centre website", an events pain title — fine).

## Main changes (English unchanged)
- Sample-screen captions on all 28 pages: «(تجريبي)» ("trial / experimental") → «(نموذج)»; screens note «الشاشات النموذجية».
- «شاهده أثناء العمل» → «شاهد النظام وهو يعمل» (section heading on every page).
- Contracting / manpower: «أي غموض» → «أي إدخال غير واضح»; proof lines made grammatical («جدول دوام مكتوب بخط اليد يقرؤه
  الذكاء الاصطناعي», «ملف رواتب للبنك وفق نظام حماية الأجور»); «ملف نظام حماية الأجور» (same term as the 20u messages);
  HR overview caption names the HR part; contracting description says bilingual + UAE like the English.
- Clinics: no-shows = «التغيّب عن المواعيد» (was «مواعيد فائتة» = "missed / passed appointments"); «نظام السجلات الطبية».
- Nursery: «لوحة الإدارة» (was feminine «لوحة المديرة»). Manpower: «يُستخدم يومياً لدى…», «قسائم رواتب».
- Cleaning: «أنظمة لإدارة العمليات» (was «أنظمة تشغيل» = operating systems). IT: van stock = «مخزون سيارات الخدمة».
- Retail: «يعتمد علينا Al Ain Community Center في موقعه…». Salons: «التغيّب عن المواعيد». Garages: «ورش ومراكز صيانة السيارات»
  (was «الكراجات», same as 20u). AC & MEP / accounting: «إكسل» instead of Latin "Excel"; salons «جوجل» instead of "Google".

## Left as is (decide later)
- The pages use «جداول الدوام» for timesheets; the 20u target-list messages and the sales kit use «كشوف الدوام». Both are
  understood in the UAE; changing the pages would touch ~40 lines and the month-1 ads too — Abrar's call.

## Set 5 review (phase 2 item 20al, 17 Dec 2026)
Read the Arabic of the 12 set-5 pages (src/industry-lp-5/content.py: engineering consultancies, law firms, catering,
recruitment agencies, furniture & joinery, veterinary clinics). 22 wording fixes, English unchanged — every old → new
pair in `ar_fixes_set5.py`. Main ones: engineering «تأخر فواتير المراحل», «لدى الجهات المختصة حتى ورود الرد», fees
«حسب المرحلة أو كنسبة مئوية», FAQ answer made grammatical («يمكن إدارة ضبط الوثائق…»); law firms «وتفويت موعد واحد أكثر
مما يُحتمل» (was «موعد واحد فائت يكفي لخسارة كبيرة» — stronger than the English), access answer «لا يراها إلا من تحددهم
أنت. ويُسجَّل فتح كل مستند»; catering headline «وكل طلب يُسلَّم في موعده» (was colloquial «توصيلة»), «الحد الأدنى للمخزون»;
recruitment headline «كل سيرة ذاتية في متناول البحث، وكل تعيين بفاتورته» (was «سهلة البحث» = "easy to search" said of a
CV), «موعدها النهائي», AI CV line «ليملأ الذكاء الاصطناعي… ثم تراجعها أنت»; joinery «أعمال مسعّرة بأقل من تكلفتها»,
installation «ويوقّع العميل على الهاتف» (EN "signs"); vet headline «السجل الكامل لكل حيوان أليف», «رقم شريحته
الإلكترونية», reminders sentence order, stock «ويُخصم ما يُصرف في كل زيارة». Glossary +3 entries (on the old text they
flag 4 lines). Result: qa_ar.py sets 1–5, 1,256 pairs: **0 problems, 3 length warnings**; selftest 8/8.
