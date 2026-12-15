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
- Retail: «يعتمد علينا Al Ain Civic Center في موقعه…». Salons: «التغيّب عن المواعيد». Garages: «ورش ومراكز صيانة السيارات»
  (was «الكراجات», same as 20u). AC & MEP / accounting: «إكسل» instead of Latin "Excel"; salons «جوجل» instead of "Google".

## Left as is (decide later)
- The pages use «جداول الدوام» for timesheets; the 20u target-list messages and the sales kit use «كشوف الدوام». Both are
  understood in the UAE; changing the pages would touch ~40 lines and the month-1 ads too — Abrar's call.
