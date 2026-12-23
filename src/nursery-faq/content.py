"""Nursery & school platform — buyer questions answered (EN + AR). Item 20bk, 23 Dec 2026.

Wording rules:
- Every product statement is taken from already-checked wording: the nurseries landing page
  (src/industry-lp/content.py P['nurseries']), flyer 05 (src/sales-flyers/content.py), the nursery admin
  time calculator feature lines (src/nursery-calc, item 20bf) and the online demo kit nursery script answers
  (src/online-demo-kit/content.py: WhatsApp, data safety, ADEK / KHDA / EYFS, teachers and technology, price model).
  Nothing new is claimed: no prices, no online payment, no trial offer, no set-up time, no backup schedule,
  no hosting location, no product name (trademark not filed yet).
- No real figures or data; CKA Connect named only as the line used on the landing page; screens are samples
  with an invented nursery and invented children.
- CTA = request flow (19 Dec 22:06 / 22:09): "Request a free 20-minute online demo (Microsoft Teams)" +
  "Our team will confirm a time with you, Monday to Thursday." No booking link.
- No person named, no "founder" (standing rule 20 Dec). Brand "Global Link" only, no legal name.
"""
WA = '971505242292'
WA_SHOW = '+971 50 524 2292'
SITE = 'global-link.ae'
EMAIL = 'info@global-link.ae'
IMG1 = 'nursery-sample.jpg'   # sales-flyers/img: manager dashboard "Today at a glance" (sample)
IMG2 = 'nursery-tab.jpg'      # industry-lp/img: class tablet sign-in (sample)
NAME = 'Global-Link-Nursery-Platform-QA'

T = {
 'en': dict(
  lbl='Nursery &amp; school platform',
  tag='For nursery owners, managers and admin heads',
  h1='Running a nursery on one app: <em>straight answers.</em>',
  lead='The questions nursery owners and managers ask us before they move off paper registers, WhatsApp groups and fee spreadsheets, answered in plain words.',
  cap='Sample screen: the manager’s “Today at a glance” — children in, staff on site, daily reports sent and fees overdue (invented nursery).',
  cap2='Sample screen: the class tablet at the door — children signed in with one tap, with the time (invented children).',
  qa=[
   ('How are children signed in and out?', 'On the class tablet at the door: one tap per child, with the time and who collected them. Teachers sign in to the tablet with their own PIN, and the office sees who is in, class by class.'),
   ('What do parents see?', 'One parent app with today’s report, photos, news and fees, in English and Arabic. Parents sign in with their child code and PIN and see only their own child. It installs straight from the browser on iPhone and Android, with no App Store wait.'),
   ('How are the daily reports written?', 'Teachers log meals, naps, nappies and activities on the class tablet as they happen. The daily report builds itself and reaches each family’s app, with no separate report to type at the end of the day.'),
   ('Our parents already use WhatsApp.', 'That is why the app feels familiar: photos and messages, but private to each family, with the daily report, fees and forms in one place. Staff stop sharing personal numbers, and the nursery keeps a record.'),
   ('How do notices reach families?', 'One notice reaches every family in a class or the whole nursery at once, in the app, with a phone notification. Nothing gets lost in group chats.'),
   ('How are fees handled?', 'Invoices come from the fee table for each class, with reminders and paid marking, and invoices and receipts in English and Arabic. The office sees fees overdue at a glance; teachers never see fees.'),
   ('Learning journals, EYFS, ADEK or KHDA?', 'Observations with photos and learning areas go straight into each child’s learning journal, and AI writing help tidies the wording. The platform is used in a UAE nursery with EYFS journals and ADEK-style records; curriculum and authority are settings per nursery, so a Dubai nursery switches to KHDA.'),
   ('What about staff and policies?', 'Staff clock in by location, with tasks, leave requests online and documents for every teacher. Payroll runs with the WPS file. Health, medication and safeguarding policies are read and signed on the phone.'),
   ('Is the children’s data safe?', 'Each nursery sees only its own data, every user has their own sign-in, access follows each person’s role, and parents see only their own child. The nursery can export its data at any time. Hosting and backups are confirmed in writing in your proposal.'),
   ('Our teachers are not good with technology.', 'The class tablet is built for that: a PIN, big buttons, a few taps per child. Training takes about 45 minutes per group, and we stay with you in the first week.'),
   ('How much does it cost?', 'A monthly subscription per enrolled child, with the modules you choose, so a small nursery pays less than a large one. After the demo we send the exact figure for your nursery in a written proposal within 24 hours.'),
   ('Is it in real use?', 'Yes. It powers CKA Connect, the parent and staff platform of a UAE nursery. The screens we show are samples with an invented nursery and invented children.'),
   ('How do we see it for our nursery?', 'Request a free 20-minute online demo on Microsoft Teams. Tell us how many children and classes you have, and we show the parent app, the class tablet and the office view, and work out the staff time you could save from your own numbers.'),
  ],
  cta_h='Request a free 20-minute online demo (Microsoft Teams)',
  cta_p='Our team will confirm a time with you, Monday to Thursday.',
  qr='Scan to request on WhatsApp',
  wa_l='WhatsApp', web_l='Website', mail_l='Email',
  foot='Global Link · Abu Dhabi, UAE · All screens in this document are samples with invented data.',
  wa_text='Hello Global Link, I would like a free 20-minute online demo of the nursery platform and parent app.',
  title='Nursery & school platform: straight answers | Global Link',
 ),
 'ar': dict(
  lbl='منصة الحضانات والمدارس',
  tag='لملّاك الحضانات ومديريها ومسؤولي الإدارة',
  h1='إدارة الحضانة من تطبيق واحد: <em>إجابات واضحة.</em>',
  lead='الأسئلة التي يطرحها علينا ملّاك الحضانات ومديروها قبل أن يتركوا السجلات الورقية ومجموعات واتساب وجداول الرسوم، مع إجابات بكلمات بسيطة.',
  cap='شاشة نموذجية: لوحة الإدارة «اليوم بنظرة واحدة»، مع الأطفال الحاضرين والموظفين في الموقع والتقارير اليومية المرسلة والرسوم المتأخرة (حضانة افتراضية).',
  cap2='شاشة نموذجية: جهاز الصف اللوحي عند الباب، لتسجيل حضور الأطفال بلمسة واحدة مع الوقت (أطفال افتراضيون).',
  qa=[
   ('كيف يُسجَّل دخول الأطفال وخروجهم؟', 'على جهاز الصف اللوحي عند الباب: لمسة واحدة لكل طفل، مع الوقت واسم من استلمه. ويدخل المعلمون إلى الجهاز برمز PIN خاص بكل منهم، وترى الإدارة من حضر في كل صف.'),
   ('ماذا يرى أولياء الأمور؟', 'تطبيقاً واحداً لأولياء الأمور فيه تقرير اليوم والصور والأخبار والرسوم، بالعربية والإنجليزية. يدخل ولي الأمر برمز الطفل ورمز PIN، ولا يرى إلا طفله. ويُثبَّت التطبيق مباشرة من المتصفح على آيفون وأندرويد دون انتظار متجر التطبيقات.'),
   ('كيف تُكتب التقارير اليومية؟', 'يسجّل المعلمون الوجبات والقيلولة وتغيير الحفاضات والأنشطة على جهاز الصف اللوحي أولاً بأول. ويُعدّ التقرير اليومي نفسه ويصل إلى تطبيق كل عائلة، دون تقرير منفصل يُكتب في نهاية اليوم.'),
   ('أولياء الأمور يستخدمون واتساب بالفعل.', 'ولهذا يبدو التطبيق مألوفاً لهم: صور ورسائل، لكنها خاصة بكل أسرة، مع التقرير اليومي والرسوم والنماذج في مكان واحد. ولا يضطر الموظفون إلى مشاركة أرقامهم الشخصية، وتحتفظ الحضانة بسجل كامل.'),
   ('كيف تصل الإشعارات إلى العائلات؟', 'يصل الإشعار الواحد إلى جميع عائلات الصف أو الحضانة كلها دفعة واحدة داخل التطبيق، مع تنبيه على الهاتف. فلا يضيع شيء في المجموعات.'),
   ('كيف تُدار الرسوم؟', 'تُنشأ الفواتير من جدول الرسوم لكل صف، مع التذكيرات وتسجيل الدفعات المستلمة، وفواتير وإيصالات بالعربية والإنجليزية. وترى الإدارة الرسوم المتأخرة بنظرة واحدة، ولا يرى المعلمون الرسوم.'),
   ('ملفات التعلّم وEYFS ودائرة التعليم والمعرفة وهيئة المعرفة؟', 'تُحفظ الملاحظات مع الصور ومجالات التعلّم مباشرة في ملف تعلّم كل طفل، ويساعد الذكاء الاصطناعي في تحسين الصياغة. وتُستخدم المنصة في حضانة داخل الإمارات مع سجلات التعلّم وفق منهج EYFS وسجلات بأسلوب دائرة التعليم والمعرفة، والمنهج والجهة المشرفة إعدادات خاصة بكل حضانة، فتختار حضانة دبي هيئة المعرفة.'),
   ('وماذا عن الموظفين والسياسات؟', 'يسجّل الموظفون الحضور حسب الموقع، مع المهام وطلبات الإجازة إلكترونياً والمستندات لكل معلم، وتُعدّ الرواتب مع ملف نظام حماية الأجور (WPS). وتُقرأ سياسات الصحة والأدوية وحماية الطفل وتُوقَّع على الهاتف.'),
   ('هل بيانات الأطفال آمنة؟', 'كل حضانة لا ترى إلا بياناتها، ولكل مستخدم حسابه الخاص، والصلاحيات حسب دور كل شخص، ولا يرى ولي الأمر إلا طفله. ويمكن للحضانة تصدير بياناتها في أي وقت. وتُؤكَّد تفاصيل الاستضافة والنسخ الاحتياطي كتابياً في عرض السعر.'),
   ('معلماتنا لسن متمرّسات في التقنية.', 'جهاز الصف اللوحي مصمم لهذا الغرض: رمز دخول، وأزرار كبيرة، وبضع نقرات لكل طفل. يستغرق التدريب نحو 45 دقيقة لكل مجموعة، ونبقى معكم خلال الأسبوع الأول.'),
   ('كم التكلفة؟', 'اشتراك شهري حسب عدد الأطفال المسجلين، مع الوحدات التي تختارونها، فتدفع الحضانة الصغيرة أقل من الكبيرة. وبعد العرض التوضيحي نرسل لكم المبلغ الدقيق لحضانتكم في عرض سعر مكتوب خلال 24 ساعة.'),
   ('هل تُستخدم فعلياً؟', 'نعم. فهي تشغّل منصة CKA Connect لأولياء الأمور والموظفين في إحدى حضانات الإمارات. والشاشات التي نعرضها نموذجية لحضانة افتراضية وأطفال افتراضيين.'),
   ('كيف نراها لحضانتنا؟', 'اطلب عرضاً توضيحياً مجانياً لمدة 20 دقيقة على Microsoft Teams. أخبرنا بعدد الأطفال والصفوف لديكم، وسنعرض تطبيق أولياء الأمور وجهاز الصف اللوحي وشاشة الإدارة، ونحسب معكم وقت الموظفين الذي يمكن توفيره من أرقامكم أنتم.'),
  ],
  cta_h='اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة (Microsoft Teams)',
  cta_p='سيؤكد فريقنا الموعد معك، من الإثنين إلى الخميس.',
  qr='امسح الرمز للطلب عبر واتساب',
  wa_l='واتساب', web_l='الموقع', mail_l='البريد',
  foot='جلوبال لينك · أبوظبي، الإمارات · جميع الشاشات في هذا المستند نموذجية ببيانات افتراضية.',
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي مجاني لمدة 20 دقيقة لمنصة الحضانات وتطبيق أولياء الأمور.',
  title='منصة الحضانات والمدارس: إجابات واضحة | جلوبال لينك',
 ),
}
SPLIT = 8   # questions on page 1; the rest on page 2
