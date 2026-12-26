"""How a project works — from first enquiry to support (EN + AR). Item 20ce, 26 Dec 2026.

Why: next-run idea logged by 20cd ("a services one-page 'how a project works' sheet EN + AR for portal / website
enquiries"). Services first (Abrar, 23 Dec 21:34): company websites and business portals. The sheet answers the
first questions after "how much?": what happens after we ask, how long, what do you need from us, what is in
writing, what happens after go-live.

Wording rules:
- Every statement comes from already-checked wording: the online demo kit intro screen 4 "How a project works"
  (src/online-demo-kit/content.py INTRO s4), the websites & portals buyer Q&A sheet (src/services-faq/content.py:
  timings, what we need, Arabic, after launch, data safety, price fixed in writing and paid in stages, written quote
  within 24 hours, approved proof names), the request flow of the enquiry SOP (src/enquiry-sop: enquiry → our team
  confirms a time Monday to Thursday) and the "built in stages, you test each stage" line (src/social-jan2027 p05).
  Nothing new is claimed.
- Left out on purpose: prices or AED amounts, payment percentages (they are in each proposal), "6–12 weeks" for
  systems (the checked Q&A says "a few weeks, scheduled in the proposal"), the 60-day bug-fix period (internal
  delivery kit; the client sheet says "free after go-live" as in the Q&A), hosting location, backup schedule
  ("confirmed in writing in your proposal"), trials (nursery trial waits for Stage 1), product names.
- Proof = approved names only (websites: Al Ain Community Center, LumiTech; systems: UEC, Eastwinds, CKA Connect),
  no figures. Screens: the public AACC home page built by Global Link and the operations portal SAMPLE screen
  (invented company) — the same two images as the websites & portals Q&A sheet. No photos of people.
- CTA = request flow (19 Dec 22:06 / 22:09): "Request a free 20-minute online demo (Microsoft Teams)" +
  "Our team will confirm a time with you, Monday to Thursday." No booking link.
- No person named, no "founder" (standing rule 20 Dec). Brand "Global Link" only, no legal name.
"""
WA = '971505242292'
WA_SHOW = '+971 50 524 2292'
SITE = 'global-link.ae'
EMAIL = 'info@global-link.ae'
IMG1 = 'aacc-web.jpg'   # sales-flyers/img: public home page of the Al Ain Community Center website built by Global Link
IMG2 = 'cleaning.jpg'   # sales-flyers/img: operations portal sample screen (invented company, flyer 07)
NAME = 'Global-Link-How-a-Project-Works'

T = {
 'en': dict(
  lbl='How a project works',
  tag='Company websites &amp; business portals',
  h1='From your first message to go-live, <em>step by step.</em>',
  lead='What happens after you contact us, how long it takes, what we need from you and what you get in writing, in plain words. The same steps for a company website and for a business portal.',
  steps_h='Six steps',
  steps=[
   ('Enquiry', 'Send the form on our website, a WhatsApp message or an email to info@global-link.ae.',
    'Our team replies and confirms a time for your demo with you, Monday to Thursday.'),
   ('Free 20-minute online demo', 'On Microsoft Teams. We show demo websites close to your industry, in English and Arabic and at phone size, or portal screens for your kind of work.',
    'We agree the pages, or the first stage of the portal, with you. Screens use sample data only.'),
   ('Written quote within 24 hours', 'Scope, timeline and a fixed price, in writing before we start, paid in stages, so there are no surprises.',
    'A portal does not need everything on day one: we start with the part that saves the most time and add the rest later.'),
   ('Set-up and build', 'You send your logo, photos and services (or we suggest professional images). We write the English and Arabic text with you, and import your lists for you.',
    'Portals are built in stages: you test each stage as it lands, so there is no big surprise at the end.'),
   ('Review, training and go-live', 'We send a test link to review and go live once you approve.',
    'Portal teams get short online training sessions, one for each team, in English and Arabic.'),
   ('Support', 'You talk to the same team that built your website or system.',
    'The first year of website updates is free; portal bug fixes are free after go-live; hosting and care plans are available after that.'),
  ],
  cap='The Al Ain Community Center website, built by Global Link: English and Arabic, fast on every phone.',
  cap2='Sample screen: an operations portal with jobs, field teams, invoices and profit per job (invented company).',
  time_h='How long it takes',
  time=[('One-page website', 'Ready for review within a week, once we have your logo, photos and services.'),
        ('Company website', '2–4 weeks, depending on size.'),
        ('Business portal', 'Usually a few weeks, built in stages and scheduled in your proposal.')],
  need_h='What we need from you',
  need=['Your logo and brand colours', 'Photos, or we suggest professional images', 'Your list of services', 'Contact details and WhatsApp number',
        'For a portal: the forms, Excel sheets and lists you use today', 'Your approval of the test link before go-live'],
  writ_h='Always in writing',
  writ=['Scope: the pages or the portal stages', 'Timeline', 'Fixed price and payment stages', 'Hosting and backups', 'What is included after go-live'],
  data_h='Your data stays yours',
  data='Each user signs in with their own account and sees only what their role allows. The data belongs to you: export it at any time.',
  proof='Websites for Al Ain Community Center and LumiTech; business systems in daily use at UEC, Eastwinds and CKA Connect.',
  cta_h='Request a free 20-minute online demo (Microsoft Teams)',
  cta_p='Our team will confirm a time with you, Monday to Thursday.',
  qr='Scan to request on WhatsApp',
  wa_l='WhatsApp', web_l='Website', mail_l='Email',
  foot='Global Link · Abu Dhabi, UAE · Portal screens in this document are samples with invented data.',
  wa_text='Hello Global Link, I would like a free 20-minute online demo for a company website or business portal.',
  title='How a project works | Global Link',
 ),
 'ar': dict(
  lbl='كيف يسير المشروع',
  tag='مواقع الشركات وبوابات الأعمال',
  h1='من رسالتكم الأولى حتى التشغيل، <em>خطوة بخطوة.</em>',
  lead='ماذا يحدث بعد أن تتواصلوا معنا، وكم يستغرق العمل، وماذا نحتاج منكم، وما الذي تحصلون عليه كتابياً، بكلمات بسيطة. الخطوات نفسها لموقع الشركة ولبوابة الأعمال.',
  steps_h='ست خطوات',
  steps=[
   ('الاستفسار', 'أرسلوا النموذج من موقعنا، أو رسالة عبر واتساب، أو بريداً إلكترونياً إلى info@global-link.ae.',
    'يردّ فريقنا ويؤكد معكم موعد العرض التوضيحي، من الإثنين إلى الخميس.'),
   ('عرض توضيحي مجاني لمدة 20 دقيقة عبر الإنترنت', 'عبر Microsoft Teams. نعرض لكم مواقع نموذجية قريبة من مجال عملكم، بالعربية والإنجليزية وبحجم الهاتف، أو شاشات بوابة تناسب نوع عملكم.',
    'نتفق معكم على الصفحات، أو على المرحلة الأولى من البوابة. والشاشات ببيانات نموذجية فقط.'),
   ('عرض سعر مكتوب خلال 24 ساعة', 'نطاق العمل والجدول الزمني وسعر ثابت، مكتوبة قبل البدء، ويُدفع السعر على مراحل، فلا مفاجآت.',
    'لا تحتاج البوابة إلى كل شيء من اليوم الأول، فنبدأ بالجزء الذي يوفّر أكبر قدر من الوقت ونضيف الباقي لاحقاً.'),
   ('الإعداد والتنفيذ', 'ترسلون شعاركم وصوركم وخدماتكم (أو نقترح عليكم صوراً احترافية). ونكتب معكم النصوص بالعربية والإنجليزية، ونستورد قوائمكم نيابةً عنكم.',
    'تُبنى البوابات على مراحل: تختبرون كل مرحلة فور جاهزيتها، فلا مفاجآت كبيرة في النهاية.'),
   ('المراجعة والتدريب والتشغيل', 'نرسل رابطاً تجريبياً للمراجعة، ونطلق الموقع أو النظام بعد موافقتكم.',
    'تحصل فرق البوابة على جلسات تدريب قصيرة عبر الإنترنت، جلسة لكل فريق، بالعربية والإنجليزية.'),
   ('الدعم', 'تتعاملون مع الفريق نفسه الذي بنى موقعكم أو نظامكم.',
    'التحديثات مجانية في السنة الأولى للمواقع، وإصلاح الأخطاء مجاني بعد تشغيل البوابة، وبعد ذلك تتوفر خطط للاستضافة والصيانة.'),
  ],
  cap='موقع مركز العين المجتمعي (Al Ain Community Center) من تنفيذ جلوبال لينك: بالعربية والإنجليزية، وسريع على كل الهواتف.',
  cap2='شاشة نموذجية: بوابة لإدارة العمليات تعرض المهام والفرق الميدانية والفواتير والربح لكل مهمة (شركة افتراضية).',
  time_h='كم يستغرق العمل',
  time=[('موقع الصفحة الواحدة', 'جاهز للمراجعة خلال أسبوع، بعد استلام الشعار والصور والخدمات.'),
        ('موقع الشركة', 'من أسبوعين إلى أربعة أسابيع، حسب حجمه.'),
        ('بوابة الأعمال', 'بضعة أسابيع عادةً، تُبنى على مراحل ويُحدَّد موعدها في العرض.')],
  need_h='ماذا نحتاج منكم',
  need=['الشعار وألوان العلامة التجارية', 'الصور، أو نقترح عليكم صوراً احترافية', 'قائمة خدماتكم', 'بيانات التواصل ورقم واتساب',
        'للبوابة: النماذج وجداول Excel والقوائم التي تستخدمونها اليوم', 'موافقتكم على الرابط التجريبي قبل التشغيل'],
  writ_h='كل شيء مكتوب',
  writ=['نطاق العمل: الصفحات أو مراحل البوابة', 'الجدول الزمني', 'السعر الثابت ومراحل الدفع', 'الاستضافة والنسخ الاحتياطي', 'ما يشمله الدعم بعد التشغيل'],
  data_h='بياناتكم ملك لكم',
  data='يدخل كل مستخدم بحسابه الخاص ولا يرى إلا ما تسمح به صلاحياته. والبيانات ملك لكم ويمكنكم تصديرها في أي وقت.',
  proof='مواقع لمركز العين المجتمعي ولـ LumiTech، وأنظمة أعمال تُستخدم يومياً لدى UEC وEastwinds وCKA Connect.',
  cta_h='اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة (Microsoft Teams)',
  cta_p='سيؤكد فريقنا الموعد معك، من الإثنين إلى الخميس.',
  qr='امسح الرمز للطلب عبر واتساب',
  wa_l='واتساب', web_l='الموقع', mail_l='البريد',
  foot='جلوبال لينك · أبوظبي، الإمارات · شاشات البوابات في هذا المستند نموذجية ببيانات افتراضية.',
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي مجاني لمدة 20 دقيقة لموقع شركة أو بوابة أعمال.',
  title='كيف يسير المشروع | جلوبال لينك',
 ),
}
