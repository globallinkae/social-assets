"""Schools & training centres — buyer questions answered (EN + AR). Item 20bz, 25 Dec 2026.

Why: next-run idea logged since 20bm ("a schools & training-centre buyer Q&A sheet"). The nursery sheet (20bk) is
written for nurseries; training centres, institutes and private schools get the system on the schools & training
centres landing page (src/industry-lp-2/content.py P['schools-training']) and outreach set 2 "Schools & training".

Wording rules:
- Every product statement comes from already-checked wording: the schools & training centres landing page
  (hero, pains, 6 modules, regulator FAQ), the websites & portals Q&A sheet (src/services-faq: Arabic, data safety,
  Excel / existing system, price fixed in writing and paid in stages, written quote within 24 hours, approved proof
  names) and the online demo kit ("Training & go-live: short online sessions for each team"). Nothing new is claimed.
- Left out on purpose: paying online (the landing page says "enrol and pay"; payment links wait for go-live, so the
  sheet says "enrol" only), prices or AED amounts, set-up time, hosting location, backup schedule ("confirmed in
  writing in your proposal"), named regulators (ADEK / KHDA are only claimed for nurseries), product name.
- Proof = approved names only (UEC, Eastwinds, CKA Connect), no figures. Screens are the landing-page SAMPLE screens
  (invented "Sample Training Institute", invented trainers and students); they are in English on the Arabic sheet too.
- CTA = request flow (19 Dec 22:06 / 22:09): "Request a free 20-minute online demo (Microsoft Teams)" +
  "Our team will confirm a time with you, Monday to Thursday." No booking link.
- No person named, no "founder" (standing rule 20 Dec). Brand "Global Link" only, no legal name.
"""
WA = '971505242292'
WA_SHOW = '+971 50 524 2292'
SITE = 'global-link.ae'
EMAIL = 'info@global-link.ae'
IMG1 = 'school.jpg'      # industry-lp-2/img: "Courses & batches" office screen (sample institute)
IMG2 = 'school-ph.jpg'   # industry-lp-2/img: student app on the phone (sample)
NAME = 'Global-Link-Schools-and-Training-Centres-QA'

T = {
 'en': dict(
  lbl='Schools &amp; training centres',
  tag='For owners and managers of training centres, institutes and schools',
  h1='From enquiry to certificate in one system: <em>straight answers.</em>',
  lead='The questions training-centre, institute and school managers ask us before they move enrolment, attendance, fees and certificates off spreadsheets, phone calls and WhatsApp, answered in plain words.',
  cap='Sample screen: courses and batches starting in the next 30 days, with trainers, seats left, fees overdue and certificates (invented institute).',
  cap2='Sample screen: the student app with the next class, attendance, test results and the next fee instalment (invented student).',
  qa=[
   ('What does the system cover?', 'Courses and batches, online enrolment, attendance, fees and instalments, certificates and a student and parent app, in one bilingual system for training centres, institutes and schools.'),
   ('We lose enquiries from the website and WhatsApp.', 'Enquiries from your website, calls and WhatsApp are kept in one place, from the first enquiry to the certificate, so none is forgotten. Students enrol from your website or a WhatsApp link.'),
   ('How are courses and batches planned?', 'Courses, batches, trainers, rooms and timetables sit in one place, with the seats left in every batch, so the front desk sees at a glance what is almost full and what needs promoting.'),
   ('How is attendance taken?', 'Class attendance is taken on the trainer’s tablet or by the student’s QR code, with absence alerts, so nobody checks registers by hand at the end of a course.'),
   ('How are fees and instalments handled?', 'Invoices, instalment plans and receipts with VAT, with automatic reminders. The office sees fees overdue at a glance instead of chasing them by phone from a spreadsheet.'),
   ('How are certificates issued?', 'Certificates carry a verification QR code and are issued for a whole batch in one click, instead of being typed one by one at the end of each course.'),
   ('What do students and parents see?', 'A student and parent app with the timetable, attendance, results and fees on the phone.'),
   ('Do you replace the system our regulator requires?', 'No. We cover enrolment, fees, attendance, certificates and communication, and can sit next to the system your regulator asks you to use.'),
   ('Is the Arabic done properly?', 'Yes. Every system we build works fully in English and Arabic, with proper right-to-left screens, written for your students and parents, not machine-translated.'),
   ('Is our students’ data safe?', 'Each user signs in with their own account and sees only what their role allows. The data belongs to you: export it at any time. Hosting and backups are confirmed in writing in your proposal.'),
   ('We use Excel, or we already have a system.', 'Excel is a good start, and you can still export everything to Excel. The system does the checking for you and keeps one version for everyone. We can also connect to what you already use, and train each team in short online sessions.'),
   ('How much does it cost?', 'The price is fixed in writing before we start and paid in stages, so there are no surprises. You do not need everything on day one: we start with the part that saves the most time. After the demo we send a written quote within 24 hours.'),
   ('How do we see it for our centre?', 'Request a free 20-minute online demo on Microsoft Teams. Tell us your courses and how you handle enrolment and fees today, and we show the course board, attendance, fees, certificates and the student app with sample data. Our business systems are in daily use at UEC, Eastwinds and CKA Connect.'),
  ],
  cta_h='Request a free 20-minute online demo (Microsoft Teams)',
  cta_p='Our team will confirm a time with you, Monday to Thursday.',
  qr='Scan to request on WhatsApp',
  wa_l='WhatsApp', web_l='Website', mail_l='Email',
  foot='Global Link · Abu Dhabi, UAE · All screens in this document are samples with invented data.',
  wa_text='Hello Global Link, I would like a free 20-minute online demo of the system for training centres and schools.',
  title='Schools & training centres: straight answers | Global Link',
 ),
 'ar': dict(
  lbl='المدارس ومراكز التدريب',
  tag='لملّاك مراكز التدريب والمعاهد والمدارس ومديريها',
  h1='من الاستفسار إلى الشهادة في نظام واحد: <em>إجابات واضحة.</em>',
  lead='الأسئلة التي يطرحها علينا مديرو مراكز التدريب والمعاهد والمدارس قبل أن ينقلوا التسجيل والحضور والرسوم والشهادات من الجداول والمكالمات وواتساب إلى نظام واحد، مع إجابات بكلمات بسيطة.',
  cap='شاشة نموذجية: الدورات والمجموعات التي تبدأ خلال 30 يوماً، مع المدربين والمقاعد المتبقية والرسوم المتأخرة والشهادات (معهد افتراضي).',
  cap2='شاشة نموذجية: تطبيق الطالب مع الحصة التالية والحضور ونتائج الاختبارات والقسط التالي من الرسوم (طالب افتراضي).',
  qa=[
   ('ماذا يغطي النظام؟', 'الدورات والمجموعات، والتسجيل عبر الإنترنت، والحضور، والرسوم والأقساط، والشهادات وتطبيق للطلاب وأولياء الأمور، في نظام واحد ثنائي اللغة لمراكز التدريب والمعاهد والمدارس.'),
   ('نفقد استفسارات تصلنا من الموقع وواتساب.', 'تُحفظ الاستفسارات الواردة من موقعكم والمكالمات وواتساب في مكان واحد، من أول استفسار حتى الشهادة، فلا يُنسى أي منها. ويسجّل الطالب من موقعكم أو من رابط واتساب.'),
   ('كيف تُخطَّط الدورات والمجموعات؟', 'الدورات والمجموعات والمدربون والقاعات والجداول في مكان واحد، مع المقاعد المتبقية في كل مجموعة، فيعرف موظفو الاستقبال بنظرة واحدة ما اقترب من الاكتمال وما يحتاج إلى ترويج.'),
   ('كيف يُسجَّل الحضور؟', 'يُسجَّل حضور الحصص من جهاز المدرب اللوحي أو برمز QR الخاص بالطالب، مع تنبيهات الغياب، فلا أحد يراجع كشوف الحضور يدوياً في نهاية الدورة.'),
   ('كيف تُدار الرسوم والأقساط؟', 'فواتير وخطط أقساط وإيصالات بضريبة القيمة المضافة، مع تذكيرات تلقائية. وترى الإدارة الرسوم المتأخرة بنظرة واحدة بدلاً من متابعتها بالهاتف من جدول إكسل.'),
   ('كيف تُصدر الشهادات؟', 'تحمل الشهادات رمز QR للتحقق، وتُصدر لمجموعة كاملة بنقرة واحدة، بدلاً من كتابتها واحدة تلو الأخرى في نهاية كل دورة.'),
   ('ماذا يرى الطلاب وأولياء الأمور؟', 'تطبيقاً للطلاب وأولياء الأمور فيه الجدول والحضور والنتائج والرسوم على الهاتف.'),
   ('هل تستبدلون النظام الذي تطلبه الجهة المنظمة؟', 'لا. نغطي التسجيل والرسوم والحضور والشهادات والتواصل، ويمكن أن يعمل إلى جانب النظام الذي تطلبه الجهة المنظمة.'),
   ('هل النسخة العربية صحيحة فعلاً؟', 'نعم. كل نظام نبنيه يعمل بالكامل بالعربية والإنجليزية، مع شاشات صحيحة من اليمين إلى اليسار، ونصوص مكتوبة لطلابكم وأولياء الأمور لا ترجمة آلية.'),
   ('هل بيانات طلابنا آمنة؟', 'يدخل كل مستخدم بحسابه الخاص ولا يرى إلا ما تسمح به صلاحياته. والبيانات ملك لكم ويمكنكم تصديرها في أي وقت. وتُؤكَّد تفاصيل الاستضافة والنسخ الاحتياطي كتابياً في العرض.'),
   ('نستخدم Excel، أو لدينا نظام بالفعل.', 'برنامج Excel بداية جيدة، ويمكنكم دائماً تصدير كل البيانات إليه. والنظام يقوم بالتدقيق عنكم ويحفظ نسخة واحدة للجميع. ويمكننا أيضاً الربط مع ما تستخدمونه حالياً، وتدريب كل فريق في جلسات قصيرة عبر الإنترنت.'),
   ('كم التكلفة؟', 'السعر ثابت ومكتوب قبل البدء ويُدفع على مراحل، فلا مفاجآت. ولا تحتاجون إلى كل شيء من اليوم الأول، فنبدأ بالجزء الذي يوفّر أكبر قدر من الوقت. وبعد العرض التوضيحي نرسل لكم عرض سعر مكتوباً خلال 24 ساعة.'),
   ('كيف نراه لمركزنا؟', 'اطلب عرضاً توضيحياً مجانياً لمدة 20 دقيقة على Microsoft Teams. أخبرنا بدوراتكم وكيف تديرون التسجيل والرسوم اليوم، وسنعرض لوحة الدورات والحضور والرسوم والشهادات وتطبيق الطالب ببيانات نموذجية. وأنظمة أعمالنا مستخدمة يومياً لدى UEC وEastwinds وCKA Connect.'),
  ],
  cta_h='اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة (Microsoft Teams)',
  cta_p='سيؤكد فريقنا الموعد معك، من الإثنين إلى الخميس.',
  qr='امسح الرمز للطلب عبر واتساب',
  wa_l='واتساب', web_l='الموقع', mail_l='البريد',
  foot='جلوبال لينك · أبوظبي، الإمارات · جميع الشاشات في هذا المستند نموذجية ببيانات افتراضية.',
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي مجاني لمدة 20 دقيقة لنظام مراكز التدريب والمدارس.',
  title='المدارس ومراكز التدريب: إجابات واضحة | جلوبال لينك',
 ),
}
SPLIT = 8   # questions on page 1; the rest on page 2
