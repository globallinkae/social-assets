# -*- coding: utf-8 -*-
"""Phase 2 item 20ab (15 Dec 2026): Arabic wording fixes for the sales flyers + services overview.
English copy unchanged. WA_AR (QR pre-filled texts) unchanged, so the QR codes stay identical.
Each pair: (old, new). Run once: python3 ar_fixes_v12.py (refuses if an old string is missing)."""
import sys, io
PAIRS = [
 # shared section heading (same wording as the landing pages, item 20z); website flyers get their own heading
 ("feats_h='ماذا تحصل عليه', see_h='شاهده أثناء العمل',",
  "feats_h='ماذا تحصل عليه', see_h='شاهد النظام وهو يعمل', see_web_h='شاهد أمثلة',"),
 ("wa='WhatsApp', web='Website', scan='Scan to chat on WhatsApp', flyer='Service sheet'),",
  "wa='WhatsApp', web='Website', scan='Scan to chat on WhatsApp', flyer='Service sheet', see_web_h='See it working'),"),
 # "Google-ready" (was "ready for Google's engine")
 ("('جاهز لمحرك جوجل', 'عناوين وأوصاف", "('جاهز للظهور في جوجل', 'عناوين وأوصاف"),
 ("('جاهز لمحرك جوجل', 'Search Console", "('جاهز للظهور في جوجل', 'Search Console"),
 # demo / sample wording (item 20z: «تجريبي» reads as trial/experimental)
 ("نماذج من مجموعة مواقع جلوبال لينك التجريبية:", "نماذج من مجموعة مواقع جلوبال لينك النموذجية:"),
 ("    note='شاشات تجريبية لشركة افتراضية وبأسماء افتراضية.'))\n\nflyer(slug='hr-payroll-wps'",
  "    note='شاشات نموذجية لشركة افتراضية وبأسماء افتراضية.'))\n\nflyer(slug='hr-payroll-wps'"),
 ("    note='شاشات تجريبية لشركة افتراضية وبأسماء افتراضية.'))\n\nflyer(slug='managed-social-media'",
  "    note='شاشات نموذجية لشركة افتراضية وبأسماء افتراضية.'))\n\nflyer(slug='managed-social-media'"),
 # AI reading: "reads into your system" calque + hamza spelling
 ("يقرأه الذكاء الاصطناعي إلى نظامك خلال ثوانٍ،", "يقرؤه الذكاء الاصطناعي ويُدخله إلى نظامك خلال ثوانٍ،"),
 ("('650 موظفاً', 'يعالجهم أحد عملائنا في أقل من ساعتين')", "('650 موظفاً', 'تُعالَج بياناتهم لدى أحد عملائنا في أقل من ساعتين')"),
 ("'جداول الدوام والنماذج المكتوبة باليد تُقرأ إلى نظامك خلال ثوانٍ.'",
  "'جداول الدوام والنماذج المكتوبة بخط اليد تُقرأ وتُدخل إلى نظامك خلال ثوانٍ.'"),
 # Excel in Arabic script (item 20z)
 ("مع تصدير إلى Excel.'", "مع التصدير إلى إكسل.'"),
 ("واستيراد قائمة الموظفين من Excel.'", "واستيراد قائمة الموظفين من إكسل.'"),
 # "in daily use" (items 20z / 20aa) + "operating systems" (item 20u / 20z)
 ("('UEC', 'قيد الاستخدام اليومي للرواتب والحضور')", "('UEC', 'يُستخدم يومياً للرواتب والحضور')"),
 ("('الإمارات · السعودية', 'أنظمة تشغيل قيد الاستخدام اليومي')", "('الإمارات · السعودية', 'أنظمة لإدارة العمليات تُستخدم يومياً')"),
 # WPS file term (item 20u) + payslips
 ("'الحضور بالهاتف وجداول الدوام والرواتب وملف حماية الأجور والقسائم.'",
  "'الحضور بالهاتف وجداول الدوام والرواتب وملف نظام حماية الأجور وقسائم الرواتب.'"),
 # ISO: "live" calque
 ("h1='نظام الأيزو 9001 لديك، <em>حيّ وجاهز للتدقيق.</em>'", "h1='نظام الأيزو 9001 لديك، <em>محدَّث دائماً وجاهز للتدقيق.</em>'"),
 # overview: growing businesses (item 20y), country name as in who_p
 ("<em>للشركات النامية في الإمارات.</em>", "<em>للشركات المتنامية في الإمارات.</em>"),
 ("('الإمارات · السعودية · بريطانيا · أمريكا', 'عملاء في أربع دول')", "('الإمارات · السعودية · بريطانيا · الولايات المتحدة', 'عملاء في أربع دول')"),
]
if __name__ == '__main__':
    p = 'content.py'
    t = io.open(p, encoding='utf-8').read()
    for a, b in PAIRS:
        n = t.count(a)
        if n != 1:
            sys.exit('expected 1 match, found %d: %r' % (n, a[:60]))
        t = t.replace(a, b)
    io.open(p, 'w', encoding='utf-8').write(t)
    print('applied', len(PAIRS), 'fixes')
