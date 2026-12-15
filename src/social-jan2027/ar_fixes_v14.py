"""v1.4 (15 Dec 2026, item 20ac): Arabic wording of the January 2027 drafts aligned with the
20u-20ab decisions (landing pages, flyers, sales kit). English unchanged.
Run once: python3 ar_fixes_v14.py  (idempotent: skips pairs already applied)."""
import pathlib, sys
FIXES = [
  # p04: "same data" reads as a fragment
  ('بدّل اللغة بضغطة واحدة، والبيانات نفسها.', 'بدّل اللغة بضغطة واحدة مع بقاء البيانات نفسها.'),
  # p14: sample/demo note: «تجريبية» (= trial) -> «نموذجية» (20z / 20ab)
  ("note='مواقع تجريبية لشركات خيالية'", "note='مواقع نموذجية لشركات خيالية'"),
  ('(المواقع في الصورة مواقع تجريبية لشركات خيالية.)', '(المواقع في الصورة مواقع نموذجية لشركات خيالية.)'),
  # p14: Google-ready (20ab «جاهز للظهور في جوجل»)
  ("'جاهز لمحركات البحث'", "'جاهز للظهور في جوجل'"),
  ('Google-ready · جاهز لمحركات البحث', 'Google-ready · جاهز للظهور في جوجل'),
  ('وصفحات جاهزة لمحركات البحث', 'وصفحات جاهزة للظهور في جوجل'),
  # p14: "mobile-first fast design" -> fast pages made for the phone first
  ('تصميم سريع يناسب الهاتف أولًا، وزر واتساب', 'صفحات سريعة مصمَّمة للهاتف أولًا، وزر واتساب'),
  ('Mobile-first, fast pages · تصميم سريع يناسب الهاتف أولًا', 'Mobile-first, fast pages · صفحات سريعة مصمَّمة للهاتف أولًا'),
  # p19: handwritten = «بخط اليد» (20ab)
  ('أوراق الدوام المكتوبة باليد خلال ثوانٍ، ويتحقق', 'أوراق الدوام المكتوبة بخط اليد خلال ثوانٍ، ويتحقق'),
  ('تحوّل أوراق الدوام المكتوبة باليد إلى جدول', 'تحوّل أوراق الدوام المكتوبة بخط اليد إلى جدول'),
  # p19: Excel in Arabic script «إكسل» (20z / 20ab); LinkedIn line aligned with the IG line
  ("'تصدير إلى Excel'", "'تصدير إلى إكسل'"),
  ('• تصدير إلى Excel أو إرسال مباشر إلى الرواتب\\n', '• تصدير إلى إكسل أو إرسال مباشر إلى الرواتب\\n'),
  ('Export to Excel, or straight into payroll · تصدير إلى Excel أو إلى الرواتب مباشرة',
   'Export to Excel, or straight into payroll · تصدير إلى إكسل أو إرسال مباشر إلى الرواتب'),
]
if __name__ == '__main__':
    f = pathlib.Path(__file__).with_name('content.py'); s = f.read_text(encoding='utf-8'); n = 0
    for old, new in FIXES:
        c = s.count(old)
        if c == 0:
            if new in s: continue
            sys.exit(f'NOT FOUND: {old}')
        s = s.replace(old, new); n += c
    f.write_text(s, encoding='utf-8'); print(f'{n} replacements')
