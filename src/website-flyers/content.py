# -*- coding: utf-8 -*-
"""Company-website flyers per industry (phase 2 item 20bw, 25 Dec 2026; services first per Abrar 23 Dec 21:34).
One A4 flyer per industry: English front + Arabic back, same layout, CTA band (website version), contact row and legal
line as the sales flyers (../sales-flyers, v1.4 request flow). Screens = the Global Link website demo set
(../website-demos, FICTIONAL companies, AI-generated photos), rendered by shots.js: the English page shows the English
demo site, the Arabic page the Arabic one. Hero photos = Global Link Image Library photos already used in the demo set
(checked: no national dress, no landmark).
Common lines reuse the checked flyer 02 (business website) wording, EN + AR. Rules: no prices, no client figures, no
client names or screens, no person named, request-demo CTA only."""

PROOF = {
 'en': [('EN + AR', 'Every page in both languages'), ('2–4 weeks', 'Live, depending on size'), ('Fixed quote', 'In writing, after a free online demo')],
 'ar': [('عربي + إنجليزي', 'كل صفحة باللغتين'), ('2–4 أسابيع', 'حسب حجم الموقع'), ('عرض سعر ثابت', 'مكتوب، بعد عرض مجاني عبر الإنترنت')],
}
NOTE = {'en': 'Sample site from the Global Link demo set: a fictional company and AI-generated photos.',
        'ar': 'موقع نموذجي من مجموعة مواقع جلوبال لينك النموذجية: شركة افتراضية وصور مولَّدة بالذكاء الاصطناعي.'}
TAGLINE = {'en': 'Company website', 'ar': 'موقع الشركة'}

# last three "What you get" lines on every flyer (flyer 02 wording, Arabic checked there)
COMMON_FEATS = {
 'en': [('English and Arabic', 'Every page in both, with proper right-to-left Arabic.'),
        ('Leads, not just visits', 'WhatsApp button, enquiry forms and Google Maps.'),
        ('Google-ready and secure', 'Titles, descriptions, sitemap, SSL and spam-protected forms.')],
 'ar': [('العربية والإنجليزية', 'كل صفحة باللغتين، مع عربية صحيحة من اليمين إلى اليسار.'),
        ('عملاء لا مجرد زيارات', 'زر واتساب، ونماذج استفسار، وخرائط جوجل.'),
        ('جاهز لجوجل وآمن', 'عناوين وأوصاف وخريطة موقع، وشهادة SSL، ونماذج محمية من الرسائل المزعجة.')],
}

def W(num, slug, demo, photo, wa_en, wa_ar, en, ar):
    return dict(num=num, slug=slug, demo=demo, photo=photo, wa_text=wa_en, wa_ar=wa_ar, web=True, en=en, ar=ar)

SERIES = [
 W('W1', 'nurseries', 'little-lanterns-nursery', 'nursery-0015.jpg',
   'Hello Global Link, I would like a website for our nursery.', 'مرحباً، أرغب في موقع إلكتروني لحضانتنا.',
   dict(tag='Websites for nurseries', h1='A nursery website that <em>parents trust before they visit.</em>',
        lead='Show your classrooms, your age groups and your daily routine, in English and Arabic. Parents read it on their phone in the evening and send a visit request or a WhatsApp message in one tap.',
        feats=[('Programmes by age', 'Baby room to pre-KG, with ages, hours and what each day includes.'),
               ('Visit requests', 'A visit or registration request form that reaches your inbox.'),
               ('Gallery and safety', 'Classroom photos, your team and how you keep children safe.')]),
   dict(tag='مواقع الحضانات', h1='موقع لحضانتك <em>يكسب ثقة الأهل قبل زيارتهم.</em>',
        lead='اعرض فصولك وفئاتك العمرية وبرنامجك اليومي بالعربية والإنجليزية. يقرؤه الأهل على هواتفهم في المساء، ويرسلون طلب زيارة أو رسالة واتساب بلمسة واحدة.',
        feats=[('البرامج حسب العمر', 'من غرفة الرضّع إلى ما قبل الروضة، مع الأعمار والمواعيد وما يتضمنه كل يوم.'),
               ('طلبات الزيارة', 'نموذج لطلب زيارة أو تسجيل يصل إلى بريدك الإلكتروني.'),
               ('معرض الصور والسلامة', 'صور الفصول، وفريقك، وكيف تحافظون على سلامة الأطفال.')])),
 W('W2', 'contracting', 'sandline-contracting', 'construction-0001.jpg',
   'Hello Global Link, I would like a website for our contracting company.', 'مرحباً، أرغب في موقع إلكتروني لشركة المقاولات.',
   dict(tag='Websites for contractors', h1='A contractor website that <em>shows the work you have built.</em>',
        lead='Your projects, your services and how you deliver, on one bilingual site that main contractors, consultants and owners can check before they call. Enquiries come straight to your email and WhatsApp.',
        feats=[('Project portfolio', 'Each project with photos, location and scope.'),
               ('How you work', 'Survey, priced BOQ, programme, weekly reporting and handover.'),
               ('Safety and approvals', 'Your HSE approach, trade licence details and approvals in one place.')]),
   dict(tag='مواقع شركات المقاولات', h1='موقع لشركة المقاولات <em>يعرض المشاريع التي نفّذتها.</em>',
        lead='مشاريعك وخدماتك وطريقة تنفيذك، في موقع ثنائي اللغة يطّلع عليه المقاولون الرئيسيون والاستشاريون والملّاك قبل أن يتصلوا بك. وتصل الاستفسارات مباشرة إلى بريدك الإلكتروني وواتساب.',
        feats=[('معرض المشاريع', 'كل مشروع مع صوره وموقعه ونطاق العمل.'),
               ('طريقة عملكم', 'المعاينة، وجدول الكميات المسعّر، والبرنامج الزمني، والتقارير الأسبوعية، والتسليم.'),
               ('السلامة والاعتمادات', 'نهجكم في الصحة والسلامة والبيئة، وبيانات الرخصة التجارية، والاعتمادات في مكان واحد.')])),
 W('W3', 'clinics', 'meadowcare-medical', 'clinic-0014.jpg',
   'Hello Global Link, I would like a website for our clinic.', 'مرحباً، أرغب في موقع إلكتروني لعيادتنا.',
   dict(tag='Websites for clinics', h1='A clinic website that <em>turns searches into appointments.</em>',
        lead='Departments, doctors, opening hours and insurance on clear pages in English and Arabic. Patients find you on Google, read on their phone and send an appointment request or a WhatsApp message.',
        feats=[('Departments and doctors', 'A page per department with your doctors and services.'),
               ('Appointment requests', 'A request form and WhatsApp button; your reception confirms the time.'),
               ('Insurance and directions', 'Accepted insurance, opening hours, parking and a map.')]),
   dict(tag='مواقع العيادات', h1='موقع لعيادتك <em>يحوّل البحث إلى مواعيد.</em>',
        lead='الأقسام والأطباء ومواعيد العمل والتأمين في صفحات واضحة بالعربية والإنجليزية. يجدكم المراجعون في جوجل، ويقرؤون على هواتفهم، ثم يرسلون طلب موعد أو رسالة واتساب.',
        feats=[('الأقسام والأطباء', 'صفحة لكل قسم مع أطبائكم وخدماتكم.'),
               ('طلبات المواعيد', 'نموذج طلب وزر واتساب، ويؤكد موظفو الاستقبال الموعد.'),
               ('التأمين والوصول', 'شركات التأمين المقبولة، ومواعيد العمل، والمواقف، والخريطة.')])),
 W('W4', 'real-estate', 'keystone-bay-properties', 'realestate-0009.jpg',
   'Hello Global Link, I would like a website for our real estate company.', 'مرحباً، أرغب في موقع إلكتروني لشركتنا العقارية.',
   dict(tag='Websites for real estate', h1='A property website that <em>brings you serious enquiries.</em>',
        lead='Your listings with photos, floor plans and permit numbers, plus pages for landlords and owners, in English and Arabic. Buyers and tenants ask for a viewing on WhatsApp straight from the listing.',
        feats=[('Property listings', 'Photos, floor plan, key details and permit number for each property.'),
               ('Viewing requests', 'In person or by video call, by form or WhatsApp.'),
               ('Owner services', 'Valuation, leasing and property management pages for landlords.')]),
   dict(tag='مواقع شركات العقارات', h1='موقع عقاري <em>يجلب لك استفسارات جادة.</em>',
        lead='عقاراتك المعروضة مع الصور والمخططات وأرقام التصاريح، وصفحات للملّاك، بالعربية والإنجليزية. ويطلب المشترون والمستأجرون معاينة عبر واتساب مباشرة من صفحة العقار.',
        feats=[('قوائم العقارات', 'الصور والمخطط والتفاصيل الرئيسية ورقم التصريح لكل عقار.'),
               ('طلبات المعاينة', 'حضورياً أو عبر مكالمة فيديو، من خلال نموذج أو واتساب.'),
               ('خدمات الملّاك', 'صفحات للتقييم والتأجير وإدارة العقارات للملّاك.')])),
 W('W5', 'restaurants-cafes', 'saffron-and-salt', 'restaurant-0003.jpg',
   'Hello Global Link, I would like a website for our restaurant.', 'مرحباً، أرغب في موقع إلكتروني لمطعمنا.',
   dict(tag='Websites for restaurants & cafés', h1='A restaurant website that <em>brings guests to your door.</em>',
        lead='Your menu, your story and your opening hours, in English and Arabic, with photos that make people hungry. Guests request a table or send a WhatsApp message from their phone.',
        feats=[('Menu pages', 'Dishes by section with photos, easy to update.'),
               ('Table requests', 'A table request form, and WhatsApp for groups and events.'),
               ('Find us', 'Opening hours, Google Maps, delivery app links and social media.')]),
   dict(tag='مواقع المطاعم والمقاهي', h1='موقع لمطعمك <em>يأتي بالضيوف إلى بابك.</em>',
        lead='قائمة طعامك وقصتك ومواعيد العمل بالعربية والإنجليزية، مع صور تفتح الشهية. ويطلب الضيوف حجز طاولة أو يرسلون رسالة واتساب من هواتفهم.',
        feats=[('صفحات قائمة الطعام', 'الأطباق حسب الأقسام مع الصور، وسهلة التحديث.'),
               ('طلبات الطاولات', 'نموذج لطلب طاولة، وواتساب للمجموعات والمناسبات.'),
               ('كيف تصل إلينا', 'مواعيد العمل، وخرائط جوجل، وروابط تطبيقات التوصيل، ووسائل التواصل الاجتماعي.')])),
 W('W6', 'cleaning-facility-services', 'brightway-facility-services', 'cleaning-0014.jpg',
   'Hello Global Link, I would like a website for our cleaning company.', 'مرحباً، أرغب في موقع إلكتروني لشركة التنظيف.',
   dict(tag='Websites for cleaning & facility services', h1='A cleaning company website that <em>gets you quote requests.</em>',
        lead='Every service on its own page, for homes and for companies, in English and Arabic. Customers choose a service and send a quote request that reaches your email and WhatsApp.',
        feats=[('A page per service', 'Office, villa, deep cleaning, floor care, windows and contracts.'),
               ('Quote requests', 'A short form and WhatsApp; you reply with a fixed quote.'),
               ('Trust and standards', 'Trained staff, supervisor checks and your service promise.')]),
   dict(tag='مواقع شركات التنظيف وخدمات المرافق', h1='موقع لشركة التنظيف <em>يجلب لك طلبات عروض الأسعار.</em>',
        lead='لكل خدمة صفحتها، للمنازل وللشركات، بالعربية والإنجليزية. يختار العميل الخدمة ويرسل طلب عرض سعر يصل إلى بريدك الإلكتروني وواتساب.',
        feats=[('صفحة لكل خدمة', 'المكاتب، والفلل، والتنظيف العميق، والعناية بالأرضيات، والنوافذ، والعقود.'),
               ('طلبات عروض الأسعار', 'نموذج قصير وواتساب، وتردّون بعرض سعر ثابت.'),
               ('الثقة والمعايير', 'فريق مدرَّب، ومتابعة من المشرفين، والتزامكم بجودة الخدمة.')])),
]

F = []
for s in SERIES:
    fl = dict(s)
    for lang in ('en', 'ar'):
        t = dict(s[lang]); t['feats'] = list(t['feats']) + COMMON_FEATS[lang]
        assert len(t['feats']) == 6, (s['slug'], lang)
        t['proof'] = PROOF[lang]; t['note'] = NOTE[lang]
        fl[lang] = t
    sfx = {'en': 'en', 'ar': 'ar'}
    fl['shots_by_lang'] = {l: [(f"{s['demo']}-{l}.jpg", 'wide'), (f"{s['demo']}-{l}-ph.jpg", 'phone')] for l in ('en', 'ar')}
    fl['shots'] = fl['shots_by_lang']['en']
    F.append(fl)
