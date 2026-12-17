# -*- coding: utf-8 -*-
"""Delivery kit v1.1 — Arabic review (17 Dec 2026). Every old → new pair applied to content.py. English unchanged.
Run once: python3 ar_fixes_v11.py  (idempotent: skips pairs already applied)."""
import os, sys
FIXES = [
    # web-live
    ("وإبلاغنا إن لاحظتم أي ملاحظة.", "وإبلاغنا إن بدا لكم أي شيء غير صحيح."),
    ("التجديد: تتجدد الاستضافة والنطاق {domain} في {renewal_date}.", "التجديد: يحين موعد تجديد الاستضافة والنطاق {domain} في {renewal_date}."),
    ("وإرسال خريطة الموقع إلى Google Search Console، وGoogle Analytics", "وإرسال خريطة الموقع إلى Google Search Console، وربط Google Analytics"),
    # sys-test
    ("(راجعوا القائمة التي أرسلناها)", "(راجعوا قائمة التحقق التي شاركناها معكم)"),
    # sys-d7 (grammar: teams + singular verb)
    ("فكيف تجده فرق العمل لديكم؟", "فكيف يجده فريق العمل لديكم؟"),
    ("فأرسلوه لنا في قائمة واحدة لنراجعه معكم.", "فأرسلوه لنا في قائمة واحدة لنراجعه معاً."),
    # sys-d50
    ("للتذكير: تنتهي فترة إصلاح الأخطاء المجانية لـ{system} في {bugfix_until}.", "للتذكير: تنتهي في {bugfix_until} فترة الإصلاح المجاني للأخطاء الخاصة بـ{system}."),
    ("النقاط المفتوحة لدينا: {point1}؛ {point2}.", "النقاط المفتوحة في قائمتنا: {point1}؛ {point2}."),
    # sys-golive
    ("(60 يوماً بعد التشغيل الفعلي)", "(60 يوماً من التشغيل الفعلي)"),
    # sys-report (EN: full staff ID / bank numbers)
    ("نرجو عدم إرسال كلمات المرور أو أرقام الهوية أو الحسابات البنكية كاملة في الرسالة.", "نرجو عدم إرسال كلمات المرور أو أرقام هويات الموظفين أو أرقام الحسابات البنكية كاملةً في الرسالة."),
    # HR welcome (site vs location ambiguity; direct address)
    ("ابتداءً من {golive_date} يتم تسجيل الحضور والانصراف من هاتفك في موقع العمل:", "ابتداءً من {golive_date} تسجّل حضورك وانصرافك من هاتفك في موقع العمل:"),
    ("يجب أن يكون هاتفك في الموقع مع تفعيل خدمة تحديد الموقع.", "يجب أن تكون في موقع العمل وأن تكون خدمة تحديد الموقع مفعّلة في هاتفك."),
    # QMS welcome (tense)
    ("ابتداءً من {golive_date} أصبحت مستندات الجودة والنماذج والتقارير في مكان واحد:", "ابتداءً من {golive_date} ستكون مستندات الجودة والنماذج والتقارير في مكان واحد:"),
    # AI
    ("system_ar='قراءة المستندات بالذكاء الاصطناعي'", "system_ar='نظام قراءة المستندات بالذكاء الاصطناعي'"),
    ("نصائح: صفحة واحدة في كل صورة، مستوية وبإضاءة جيدة. الإدخالات غير الواضحة تُميَّز ولا يتم تخمينها أبداً، فنرجو مراجعة كل إدخال مميَّز.",
     "نصائح: صفحة واحدة في كل صورة، والورقة مستوية والإضاءة جيدة. تُميَّز الإدخالات غير الواضحة ولا تُخمَّن أبداً، فنرجو مراجعة كل إدخال مميَّز."),
]
if __name__ == '__main__':
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'content.py')
    s = open(p, encoding='utf-8').read(); n = 0
    for old, new in FIXES:
        c = s.count(old)
        if c == 0 and new in s: continue
        if c != 1: sys.exit(f'not found once ({c}): {old}')
        s = s.replace(old, new); n += 1
    s = s.replace("VERSION = 'v1.0 (16 Dec 2026)'", "VERSION = 'v1.1 (17 Dec 2026)'")
    open(p, 'w', encoding='utf-8').write(s); print(f'{n} fixes applied')
