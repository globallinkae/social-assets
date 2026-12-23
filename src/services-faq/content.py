"""Company websites & business portals — buyer questions answered (EN + AR). Item 20bo, 24 Dec 2026.

Why: Abrar's 23 Dec 21:34 direction — marketing starts with the services business first (company websites,
business portals and similar custom systems); the subscription products launch later. Same pattern and look as
the AI timesheet reading sheet (20bi) and the nursery platform sheet (20bk).

Wording rules:
- Every statement comes from already-checked wording: flyers 01 / 02 / 07 (src/sales-flyers/content.py), the online
  demo kit website script and its objection answers (src/online-demo-kit/content.py) and the sales follow-up kit
  objection answers (src/sales-kit/content.py: price in stages, Excel, data safety, Arabic, already have a system,
  support). Nothing new is claimed.
- NO prices or AED amounts (public repo; the price goes in the written quote / proposal). No backup schedule, no
  hosting location ("confirmed in writing in your proposal"), no daily-backup promise.
- Client names: only approved ones, as on flyer 02 / demo kit proof (websites: Al Ain Community Center, LumiTech;
  business systems: UEC, Eastwinds, CKA Connect). No real figures. The portal screen is a SAMPLE (invented company).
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
NAME = 'Global-Link-Websites-and-Portals-QA'

T = {
 'en': dict(
  lbl='Company websites &amp; business portals',
  tag='For owners and managers of UAE companies',
  h1='A website that brings enquiries, a portal your team uses: <em>straight answers.</em>',
  lead='The questions company owners and managers ask us before they replace an old website, start their first one, or move their daily work off spreadsheets and paper, answered in plain words.',
  cap='The Al Ain Community Center website, built by Global Link: English and Arabic, fast on every phone, with clear ways to get in touch.',
  cap2='Sample screen: an operations portal with jobs, field teams, invoices and profit per job on one dashboard (invented company).',
  qa=[
   ('What does a company website include?', 'A bilingual website in your brand colours: home, about, a page for every service, projects, news and contact. Every site has WhatsApp and call buttons, enquiry forms, Google Maps and fast-loading pages that work well on Google.'),
   ('One page or a full website?', 'A one-page website puts who you are, what you do, your work and how to reach you on one clean page. A full company website gives every service its own page and its own enquiry form. On the demo we help you choose what fits.'),
   ('How long does it take?', 'Once we have your logo, photos and services, most one-page websites are ready for review within a week. Larger websites take 2–4 weeks depending on size; business portals usually take a few weeks and are scheduled in the proposal.'),
   ('What do you need from us?', 'Your logo, photos (or we suggest professional images), your list of services and your contact details. We write the English and Arabic text with you, send a test link to review, and go live once you approve.'),
   ('Is the Arabic done properly?', 'Yes. Every website and system we build works fully in English and Arabic, with proper right-to-left pages, written for your customers, not machine-translated. Visitors switch language with one tap.'),
   ('Will it bring us enquiries?', 'It is built for that: a WhatsApp button, an enquiry form per service and Google Maps, plus Search Console, Google Analytics, titles, descriptions and a sitemap so Google can find you. Instagram and Google send people to your website to check you before they call.'),
   ('Can’t we build one ourselves?', 'You can, and some owners do. What we add is the Arabic version done properly, text written for your customers, Google-friendly pages, security from day one and someone to call when something needs changing.'),
   ('What happens after launch?', 'The first year of updates is free. After that, hosting and care plans are available. For portals, bug fixes are free after go-live, and you talk to the same team that built your system.'),
   ('What is a business portal?', 'One system your office and your teams in the field actually use: for example quotes that become jobs, job cards with photos and customer sign-off, invoices and statements, HR and payroll with the WPS file, or quality documents. It is built around the way your company already works.'),
   ('We use Excel, or we already have a system.', 'Excel is a good start, and you can still export everything to Excel. The portal does the checking for you and keeps one version for everyone. Many clients keep their accounting software and use us for the part it does not cover well; we can also connect to what you have.'),
   ('Is our data safe?', 'Websites come with SSL, security headers and spam-protected forms. In a portal, each user signs in with their own account and sees only what their role allows. The data belongs to you: export it at any time. Hosting and backups are confirmed in writing in your proposal.'),
   ('How much does it cost?', 'The price is fixed in writing before we start and paid in stages, so there are no surprises. A portal does not need everything on day one: we start with the part that saves the most time and add the rest later. After the demo we send a written quote within 24 hours.'),
   ('Have you built these for real companies?', 'Yes. Websites for Al Ain Community Center and LumiTech, and business systems in daily use at UEC, Eastwinds and CKA Connect. Portal screens we show are samples, so no client’s real information is on screen.'),
   ('How do we start?', 'Request a free 20-minute online demo on Microsoft Teams. We show demo websites close to your industry, in English and Arabic and at phone size, or portal screens for your kind of work, and agree the pages or the first stage with you.'),
  ],
  cta_h='Request a free 20-minute online demo (Microsoft Teams)',
  cta_p='Our team will confirm a time with you, Monday to Thursday.',
  qr='Scan to request on WhatsApp',
  wa_l='WhatsApp', web_l='Website', mail_l='Email',
  foot='Global Link · Abu Dhabi, UAE · Portal screens in this document are samples with invented data.',
  wa_text='Hello Global Link, I would like a free 20-minute online demo for a company website or business portal.',
  title='Company websites & business portals: straight answers | Global Link',
 ),
 'ar': dict(
  lbl='مواقع الشركات وبوابات الأعمال',
  tag='لملّاك الشركات ومديريها في الإمارات',
  h1='موقع يجلب الاستفسارات، وبوابة يستخدمها فريقك: <em>إجابات واضحة.</em>',
  lead='الأسئلة التي يطرحها علينا ملّاك الشركات ومديروها قبل أن يستبدلوا موقعاً قديماً، أو ينشئوا موقعهم الأول، أو ينقلوا عملهم اليومي من الجداول والأوراق إلى نظام واحد، مع إجابات بكلمات بسيطة.',
  cap='موقع مركز العين المجتمعي (Al Ain Community Center) من تنفيذ جلوبال لينك: بالعربية والإنجليزية، سريع على كل الهواتف، مع طرق واضحة للتواصل.',
  cap2='شاشة نموذجية: بوابة لإدارة العمليات تعرض المهام والفرق الميدانية والفواتير والربح لكل مهمة في لوحة واحدة (شركة افتراضية).',
  qa=[
   ('ماذا يشمل موقع الشركة؟', 'موقع ثنائي اللغة بألوان علامتك التجارية: الرئيسية، ومن نحن، وصفحة لكل خدمة، والمشاريع، والأخبار، والتواصل. وفي كل موقع أزرار واتساب والاتصال، ونماذج استفسار، وخرائط جوجل، وصفحات سريعة ملائمة لمحركات البحث.'),
   ('صفحة واحدة أم موقع كامل؟', 'موقع الصفحة الواحدة يعرض من أنتم وماذا تقدّمون وأعمالكم وطرق التواصل في صفحة واحدة أنيقة. أما موقع الشركة الكامل فيخصص لكل خدمة صفحتها ونموذج استفسارها. وفي العرض التوضيحي نساعدكم على اختيار الأنسب.'),
   ('كم يستغرق الإنجاز؟', 'بعد استلام الشعار والصور والخدمات، تكون معظم مواقع الصفحة الواحدة جاهزة للمراجعة خلال أسبوع. وتستغرق المواقع الأكبر من أسبوعين إلى أربعة أسابيع حسب حجمها، أما بوابات الأعمال فتستغرق عادةً بضعة أسابيع ويُحدَّد موعدها في العرض.'),
   ('ماذا تحتاجون منا؟', 'شعاركم، والصور (أو نقترح عليكم صوراً احترافية)، وقائمة خدماتكم، وبيانات التواصل. ونكتب معكم النصوص بالعربية والإنجليزية، ونرسل رابطاً تجريبياً للمراجعة، ثم يُطلق الموقع بعد موافقتكم.'),
   ('هل النسخة العربية صحيحة فعلاً؟', 'نعم. كل موقع ونظام نبنيه يعمل بالكامل بالعربية والإنجليزية، مع صفحات صحيحة من اليمين إلى اليسار، ونصوص مكتوبة لعملائكم لا ترجمة آلية. ويبدّل الزائر اللغة بنقرة واحدة.'),
   ('هل سيجلب لنا استفسارات؟', 'هذا ما صُمم من أجله: زر واتساب، ونموذج استفسار لكل خدمة، وخرائط جوجل، إلى جانب Search Console وGoogle Analytics والعناوين والأوصاف وخريطة الموقع ليجدكم جوجل. فإنستغرام وجوجل يرسلان إلى موقعكم من يريد التأكد منكم قبل الاتصال.'),
   ('ألا يمكننا إنشاؤه بأنفسنا؟', 'هذا ممكن، وبعض أصحاب الأعمال يفعلون ذلك. وما نضيفه هو نسخة عربية صحيحة، ونصوص مكتوبة لعملائكم، وصفحات ملائمة لمحركات البحث، وحماية من اليوم الأول، وشخص تتصلون به عندما يحتاج أي شيء إلى تعديل.'),
   ('ماذا بعد الإطلاق؟', 'التحديثات مجانية في السنة الأولى، وبعدها تتوفر خطط للاستضافة والصيانة. وفي بوابات الأعمال يكون إصلاح الأخطاء مجانياً بعد التشغيل، وتتعاملون مع الفريق نفسه الذي بنى نظامكم.'),
   ('ما هي بوابة الأعمال؟', 'نظام واحد يستخدمه مكتبك وفرقك في الميدان فعلاً: مثل عروض أسعار تتحول إلى مهام، وبطاقات عمل بالصور وتوقيع العميل، والفواتير وكشوف الحساب، والموارد البشرية والرواتب مع ملف نظام حماية الأجور، أو مستندات الجودة. وهو مبني حول طريقة عمل شركتك الحالية.'),
   ('نستخدم Excel، أو لدينا نظام بالفعل.', 'برنامج Excel بداية جيدة، ويمكنكم دائماً تصدير كل البيانات إليه. والبوابة تقوم بالتدقيق عنكم وتحفظ نسخة واحدة للجميع. وكثير من عملائنا يحتفظون ببرنامج المحاسبة لديهم ويستخدموننا للجزء الذي لا يغطيه جيداً، ويمكننا أيضاً الربط مع ما لديكم.'),
   ('هل بياناتنا آمنة؟', 'تأتي المواقع مع شهادة SSL وإعدادات حماية ونماذج محمية من الرسائل المزعجة. وفي البوابة يدخل كل مستخدم بحسابه الخاص ولا يرى إلا ما تسمح به صلاحياته. والبيانات ملك لكم ويمكنكم تصديرها في أي وقت. وتُؤكَّد تفاصيل الاستضافة والنسخ الاحتياطي كتابياً في العرض.'),
   ('كم التكلفة؟', 'السعر ثابت ومكتوب قبل البدء ويُدفع على مراحل، فلا مفاجآت. ولا تحتاج البوابة إلى كل شيء من اليوم الأول، فنبدأ بالجزء الذي يوفّر أكبر قدر من الوقت ونضيف الباقي لاحقاً. وبعد العرض التوضيحي نرسل لكم عرض سعر مكتوباً خلال 24 ساعة.'),
   ('هل نفّذتم ذلك لشركات حقيقية؟', 'نعم. مواقع لمركز العين المجتمعي ولـ LumiTech، وأنظمة أعمال تُستخدم يومياً لدى UEC وEastwinds وCKA Connect. وشاشات البوابات التي نعرضها نموذجية، حتى لا تظهر أي معلومات حقيقية لعملائنا.'),
   ('كيف نبدأ؟', 'اطلب عرضاً توضيحياً مجانياً لمدة 20 دقيقة على Microsoft Teams. نعرض لكم مواقع نموذجية قريبة من مجال عملكم، بالعربية والإنجليزية وبحجم الهاتف، أو شاشات بوابة تناسب نوع عملكم، ونتفق معكم على الصفحات أو المرحلة الأولى.'),
  ],
  cta_h='اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة (Microsoft Teams)',
  cta_p='سيؤكد فريقنا الموعد معك، من الإثنين إلى الخميس.',
  qr='امسح الرمز للطلب عبر واتساب',
  wa_l='واتساب', web_l='الموقع', mail_l='البريد',
  foot='جلوبال لينك · أبوظبي، الإمارات · شاشات البوابات في هذا المستند نموذجية ببيانات افتراضية.',
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي مجاني لمدة 20 دقيقة لموقع شركة أو بوابة أعمال.',
  title='مواقع الشركات وبوابات الأعمال: إجابات واضحة | جلوبال لينك',
 ),
}
SPLIT = 8   # questions on page 1; the rest on page 2
