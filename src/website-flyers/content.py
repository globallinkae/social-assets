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
               ('معرض الصور والسلامة', 'صور الفصول، وفريقك، وكيف تحافظ على سلامة الأطفال.')])),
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
               ('طريقة عملك', 'المعاينة، وجدول الكميات المسعّر، والبرنامج الزمني، والتقارير الأسبوعية، والتسليم.'),
               ('السلامة والاعتمادات', 'نهجك في الصحة والسلامة والبيئة، وبيانات الرخصة التجارية، والاعتمادات في مكان واحد.')])),
 W('W3', 'clinics', 'meadowcare-medical', 'clinic-0014.jpg',
   'Hello Global Link, I would like a website for our clinic.', 'مرحباً، أرغب في موقع إلكتروني لعيادتنا.',
   dict(tag='Websites for clinics', h1='A clinic website that <em>turns searches into appointments.</em>',
        lead='Departments, doctors, opening hours and insurance on clear pages in English and Arabic. Patients find you on Google, read on their phone and send an appointment request or a WhatsApp message.',
        feats=[('Departments and doctors', 'A page per department with your doctors and services.'),
               ('Appointment requests', 'A request form and WhatsApp button; your reception confirms the time.'),
               ('Insurance and directions', 'Accepted insurance, opening hours, parking and a map.')]),
   dict(tag='مواقع العيادات', h1='موقع لعيادتك <em>يحوّل البحث إلى مواعيد.</em>',
        lead='الأقسام والأطباء ومواعيد العمل والتأمين في صفحات واضحة بالعربية والإنجليزية. يجدك المراجعون في جوجل، ويقرؤون على هواتفهم، ثم يرسلون طلب موعد أو رسالة واتساب.',
        feats=[('الأقسام والأطباء', 'صفحة لكل قسم مع أطبائك وخدماتك.'),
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
               ('طلبات عروض الأسعار', 'نموذج قصير وواتساب، وتردّ بعرض سعر ثابت.'),
               ('الثقة والمعايير', 'فريق مدرَّب، ومتابعة من المشرفين، والتزامك بجودة الخدمة.')])),
 # ---- part 2 (25 Dec 2026): website demo set sites_c / sites_d
 W('W7', 'salon-spa', 'amberleaf-salon-spa', 'salon-0031.jpg',
   'Hello Global Link, I would like a website for our salon.', 'مرحباً، أرغب في موقع إلكتروني لصالوننا.',
   dict(tag='Websites for salons & spas', h1='A salon website that <em>fills your appointment book.</em>',
        lead='Your services, your team and your opening hours, in English and Arabic, with photos that show the care you take. Clients choose a service and send an appointment request or a WhatsApp message from their phone.',
        feats=[('Services by category', 'Hair, nails, skin and spa, each with a short description.'),
               ('Appointment requests', 'A request form and WhatsApp button; your reception confirms the time.'),
               ('Gallery and gift cards', 'Photos of your work and your space, plus gift card and loyalty offers.')]),
   dict(tag='مواقع الصالونات ومراكز السبا', h1='موقع لصالونك <em>يملأ جدول مواعيدك.</em>',
        lead='خدماتك وفريقك ومواعيد العمل بالعربية والإنجليزية، مع صور تُظهر اهتمامك بالتفاصيل. يختار العملاء الخدمة ويرسلون طلب موعد أو رسالة واتساب من هواتفهم.',
        feats=[('الخدمات حسب الفئة', 'الشعر والأظافر والبشرة والسبا، لكلٍّ منها وصف قصير.'),
               ('طلبات المواعيد', 'نموذج طلب وزر واتساب، ويؤكد موظفو الاستقبال الموعد.'),
               ('معرض الصور وبطاقات الهدايا', 'صور أعمالك ومكانك، مع عروض بطاقات الهدايا وبرنامج الولاء.')])),
 W('W8', 'gym-fitness', 'ironpeak-fitness', 'gym-0003.jpg',
   'Hello Global Link, I would like a website for our gym.', 'مرحباً، أرغب في موقع إلكتروني لنادينا الرياضي.',
   dict(tag='Websites for gyms & fitness clubs', h1='A gym website that <em>turns visitors into members.</em>',
        lead='Your training zones, classes, coaches and memberships, in English and Arabic. People compare gyms on their phone; yours shows what you offer and lets them ask for a tour or a membership call in one tap.',
        feats=[('Classes and timetable', 'Each class with its level, and your weekly timetable.'),
               ('Tour and membership requests', 'A short enquiry form and WhatsApp; your front desk calls back.'),
               ('Coaches and memberships', 'Your coaches, their specialities and your membership options.')]),
   dict(tag='مواقع الأندية الرياضية', h1='موقع لناديك الرياضي <em>يحوّل الزوّار إلى أعضاء.</em>',
        lead='مناطق التدريب والحصص والمدرّبون والعضويات بالعربية والإنجليزية. يقارن الناس بين الأندية على هواتفهم، وموقعك يعرض ما تقدّمه ويتيح لهم طلب جولة في النادي أو اتصال بشأن العضوية بلمسة واحدة.',
        feats=[('الحصص والجدول', 'كل حصة مع مستواها، وجدولك الأسبوعي.'),
               ('طلبات الجولات والعضوية', 'نموذج استفسار قصير وواتساب، ويعاود موظفو الاستقبال الاتصال.'),
               ('المدرّبون والعضويات', 'مدرّبوك وتخصصاتهم وخيارات العضوية لديك.')])),
 W('W9', 'logistics', 'northgate-logistics', 'logistics-0014.jpg',
   'Hello Global Link, I would like a website for our logistics company.', 'مرحباً، أرغب في موقع إلكتروني لشركتنا اللوجستية.',
   dict(tag='Websites for logistics companies', h1='A logistics website that <em>wins you shipping enquiries.</em>',
        lead='Freight, customs, warehousing and delivery explained on clear pages in English and Arabic. Shippers see your routes and services, then send a quote request with their cargo details.',
        feats=[('A page per service', 'Sea and air freight, customs clearance, warehousing and last-mile delivery.'),
               ('Quote requests', 'A form for cargo, origin and destination, plus WhatsApp.'),
               ('Coverage and tracking', 'Your routes and the emirates you cover, with a link to your tracking page if you have one.')]),
   dict(tag='مواقع شركات الخدمات اللوجستية', h1='موقع لشركتك اللوجستية <em>يجلب لك طلبات الشحن.</em>',
        lead='الشحن والتخليص الجمركي والتخزين والتوصيل في صفحات واضحة بالعربية والإنجليزية. يطّلع الشاحنون على خطوطك وخدماتك، ثم يرسلون طلب عرض سعر مع تفاصيل شحنتهم.',
        feats=[('صفحة لكل خدمة', 'الشحن البحري والجوي، والتخليص الجمركي، والتخزين، والتوصيل إلى باب العميل.'),
               ('طلبات عروض الأسعار', 'نموذج لتفاصيل الشحنة ونقطة الانطلاق والوجهة، إضافةً إلى واتساب.'),
               ('التغطية والتتبع', 'خطوطك والإمارات التي تغطيها، مع رابط لصفحة التتبع لديك إن وُجدت.')])),
 W('W10', 'trading', 'crestmark-trading', 'trading-0030.jpg',
   'Hello Global Link, I would like a website for our trading company.', 'مرحباً، أرغب في موقع إلكتروني لشركتنا التجارية.',
   dict(tag='Websites for trading companies', h1='A trading website that <em>brings in quote requests.</em>',
        lead='Your product range, brands and delivery areas, in English and Arabic. Contractors and buyers browse by category and send their material list for a quotation by form or WhatsApp.',
        feats=[('Products by category', 'Each category with photos, brands and key items.'),
               ('Send your list', 'Buyers upload a material list or send it on WhatsApp for a quotation.'),
               ('Company profile', 'Your warehouse, delivery areas, trade terms and certificates.')]),
   dict(tag='مواقع الشركات التجارية', h1='موقع لشركتك التجارية <em>يجلب لك طلبات عروض الأسعار.</em>',
        lead='منتجاتك وعلاماتك التجارية ومناطق التوصيل بالعربية والإنجليزية. يتصفح المقاولون والمشترون المنتجات حسب الفئة، ويرسلون قائمة المواد لطلب عرض سعر عبر نموذج أو واتساب.',
        feats=[('المنتجات حسب الفئة', 'كل فئة مع الصور والعلامات التجارية وأهم الأصناف.'),
               ('أرسل قائمتك', 'يرفع المشتري قائمة المواد أو يرسلها عبر واتساب للحصول على عرض سعر.'),
               ('ملف الشركة', 'المستودع، ومناطق التوصيل، وشروط التعامل، والشهادات.')])),
 W('W11', 'it-companies', 'bluecircuit-it', 'it-0007.jpg',
   'Hello Global Link, I would like a website for our IT company.', 'مرحباً، أرغب في موقع إلكتروني لشركة تقنية المعلومات.',
   dict(tag='Websites for IT companies', h1='An IT company website that <em>earns trust before the first call.</em>',
        lead='Your managed services, projects and partnerships, in English and Arabic. Business owners and office managers check you out online, then request an IT check or a quotation by form or WhatsApp.',
        feats=[('Services and plans', 'Managed support, networks, CCTV, cloud and security, each on its own page.'),
               ('IT check requests', 'A short form for company size and needs, plus WhatsApp.'),
               ('Partners and certifications', 'Vendor partnerships, certified engineers and how your help desk works.')]),
   dict(tag='مواقع شركات تقنية المعلومات', h1='موقع لشركة تقنية المعلومات <em>يكسب الثقة قبل أول اتصال.</em>',
        lead='خدماتك المُدارة ومشاريعك وشراكاتك بالعربية والإنجليزية. يتعرّف عليك أصحاب الشركات ومديرو المكاتب عبر الإنترنت، ثم يطلبون فحصاً لأنظمتهم التقنية أو عرض سعر عبر نموذج أو واتساب.',
        feats=[('الخدمات والباقات', 'الدعم المُدار، والشبكات، وكاميرات المراقبة، والخدمات السحابية، والأمن، لكلٍّ منها صفحة.'),
               ('طلبات فحص الأنظمة', 'نموذج قصير لحجم الشركة واحتياجاتها، إضافةً إلى واتساب.'),
               ('الشراكات والشهادات', 'شراكاتك مع الموردين، ومهندسوك المعتمدون، وطريقة عمل مكتب الدعم لديك.')])),
 W('W12', 'marine-services', 'harbourline-marine', 'marine-0040.jpg',
   'Hello Global Link, I would like a website for our marine services company.', 'مرحباً، أرغب في موقع إلكتروني لشركة الخدمات البحرية.',
   dict(tag='Websites for marine services', h1='A marine services website that <em>owners and superintendents rely on.</em>',
        lead='Repairs, maintenance, dry-dock work and ship supply on clear pages in English and Arabic. Owners and superintendents see your capabilities and send a quotation request with the vessel details.',
        feats=[('Capabilities by service', 'Afloat repairs, engines, dry-dock projects, inspections and supply.'),
               ('Quotation requests', 'A form for vessel type, location and job, plus WhatsApp.'),
               ('Projects and safety', 'Completed jobs with photos, your facilities and your safety approach.')]),
   dict(tag='مواقع شركات الخدمات البحرية', h1='موقع لخدماتك البحرية <em>يعتمد عليه الملّاك والمشرفون الفنيون.</em>',
        lead='الإصلاحات والصيانة وأعمال الحوض الجاف وتموين السفن في صفحات واضحة بالعربية والإنجليزية. يطّلع الملّاك والمشرفون الفنيون على قدراتك، ويرسلون طلب عرض سعر مع بيانات السفينة.',
        feats=[('القدرات حسب الخدمة', 'الإصلاحات على الماء، والمحركات، ومشاريع الحوض الجاف، والفحوصات، والتموين.'),
               ('طلبات عروض الأسعار', 'نموذج لنوع السفينة وموقعها والعمل المطلوب، إضافةً إلى واتساب.'),
               ('المشاريع والسلامة', 'أعمال منجزة مع الصور، ومرافقك، ونهجك في السلامة.')])),
 # W13 (item 20co, 27 Dec 2026): demo site Talewood Training Institute (website demo set v2.3, item 20cn);
 # hero = schools-0015 (computer classroom, no national dress / landmark), not the demo's own hero (schools-0040)
 W('W13', 'training-centres', 'talewood-training', 'schools-0015.jpg',
   'Hello Global Link, I would like a website for our training centre.', 'مرحباً، أرغب في موقع إلكتروني لمركز التدريب.',
   dict(tag='Websites for training centres', h1='A training centre website that <em>helps fill your next course.</em>',
        lead='Your courses, start dates and certificates on clear pages in English and Arabic. Learners and HR managers compare courses on their phone and send a registration or a company-training request by form or WhatsApp.',
        feats=[('Courses and start dates', 'Each course with level, duration, next start date and what learners get.'),
               ('Registrations and company groups', 'A form for one learner or a group course for a company, plus WhatsApp.'),
               ('Trainers and certificates', 'Your trainers, your classrooms and the certificate learners receive.')]),
   dict(tag='مواقع مراكز التدريب', h1='موقع لمركز التدريب <em>يساعدك على ملء دورتك القادمة.</em>',
        lead='دوراتك ومواعيد بدئها وشهاداتها في صفحات واضحة بالعربية والإنجليزية. يقارن المتدربون ومديرو الموارد البشرية بين الدورات على هواتفهم، ويرسلون طلب تسجيل أو طلب تدريب لموظفي شركتهم عبر نموذج أو واتساب.',
        feats=[('الدورات ومواعيد البدء', 'كل دورة مع مستواها ومدتها وموعد بدئها القادم وما يحصل عليه المتدرب.'),
               ('التسجيل ومجموعات الشركات', 'نموذج لتسجيل متدرب واحد أو لطلب دورة جماعية لشركة، إضافةً إلى واتساب.'),
               ('المدربون والشهادات', 'مدربوك وقاعاتك التدريبية والشهادة التي يحصل عليها المتدرب.')])),
 # W14 (item 20da, 28 Dec 2026): demo site Quillmark Accounting & Tax (website demo set v2.5, item 20cz);
 # hero = finance-0024 (accountant reviewing papers, hazy generic skyline, business wear), not the demo's own hero (finance-0053).
 # No claim that the client is an audit firm or a registered tax agent; no prices.
 W('W14', 'accounting-tax-firms', 'quillmark-accounting', 'finance-0024.jpg',
   'Hello Global Link, I would like a website for our accounting firm.', 'مرحباً، أرغب في موقع إلكتروني لمكتب المحاسبة.',
   dict(tag='Websites for accounting & tax firms', h1='An accounting firm website that <em>turns owners into clients.</em>',
        lead='Bookkeeping, VAT and corporate tax support, payroll and year-end accounts explained on clear pages in English and Arabic. Business owners compare firms on their phone, then request a free consultation by form or WhatsApp.',
        feats=[('A page per service', 'Bookkeeping, VAT and corporate tax, year-end accounts and payroll.'),
               ('Consultation requests', 'A short form for company type and needs, plus WhatsApp.'),
               ('How you work', 'Your monthly routine, your team and the reminders before each filing date.')]),
   dict(tag='مواقع مكاتب المحاسبة والضرائب', h1='موقع لمكتب المحاسبة <em>يحوّل أصحاب الأعمال إلى عملاء.</em>',
        lead='مسك الدفاتر، ودعم ضريبة القيمة المضافة وضريبة الشركات، والرواتب، والحسابات الختامية في صفحات واضحة بالعربية والإنجليزية. يقارن أصحاب الأعمال بين المكاتب على هواتفهم، ثم يطلبون استشارة مجانية عبر نموذج أو واتساب.',
        feats=[('صفحة لكل خدمة', 'مسك الدفاتر، وضريبة القيمة المضافة وضريبة الشركات، والحسابات الختامية، والرواتب.'),
               ('طلبات الاستشارة', 'نموذج قصير لنوع الشركة واحتياجاتها، إضافةً إلى واتساب.'),
               ('طريقة عملك', 'برنامجك الشهري، وفريقك، والتذكيرات قبل كل موعد إقرار.')])),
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

# ---------------------------------------------------------------- overview sheet (item 20bw part 2, 25 Dec 2026)
# One A4 page per language listing all website flyers (W1–W13 since 20co: photo, tag, headline, the 3 industry lines; 13 cards -> 3 columns + closing card).
# "Every website includes" = the checked common lines above + the fixed-quote line; no prices, no person.
OVERVIEW = {
 'en': dict(lbl='Company websites · Overview',
  h1='A company website <em>written for your industry.</em>',
  lead='Your services, your photos and a clear way to contact you, in English and Arabic. Each industry below has its own one-page flyer (<span class="ltr">{RANGE}</span>).',
  grid_h='Choose your industry', inc_h='Every website includes',
  inc=COMMON_FEATS['en'] + [('One clear quote', 'A fixed quote in writing, after a free online demo.')],
  more=('Another industry?', 'Tell us about your business and we will show you sample sites like yours, in a free online demo.'),
  wa='Hello Global Link, I would like a website for our company.'),
 'ar': dict(lbl='مواقع الشركات · نظرة عامة',
  h1='موقع لشركتك <em>مكتوب لقطاعك.</em>',
  lead='خدماتك وصورك وطريقة واضحة للتواصل معك، بالعربية والإنجليزية. لكل قطاع أدناه نشرة خاصة به من صفحة واحدة (<span class="ltr">{RANGE}</span>).',
  grid_h='اختر قطاعك', inc_h='ما يتضمنه كل موقع',
  inc=COMMON_FEATS['ar'] + [('عرض سعر واحد وواضح', 'عرض سعر ثابت ومكتوب، بعد عرض مجاني عبر الإنترنت.')],
  more=('قطاع آخر؟', 'حدّثنا عن عملك، وسنعرض لك مواقع نموذجية مشابهة في عرض مجاني عبر الإنترنت.'),
  wa='مرحباً، أرغب في موقع إلكتروني لشركتنا.'),
}
