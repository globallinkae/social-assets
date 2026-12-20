# Global Link · social post drafts for the gap 25 Dec 2026 – 3 Jan 2027 (phase 2 item 20ay)
# The live plan (plan.json) ends 24 Dec; the January drafts (src/social-jan2027) start Mon 4 Jan.
# 10 posts, one per day, each with ONE image (1080x1350) and TWO captions (LinkedIn + Instagram).
# Pillars by weekday as in RULES.md Look 2: Mon tip · Tue client story · Wed product screen · Thu industry ·
# Fri behind the build · Sat Arabic · Sun proof. 1 Jan = New Year greeting (no offer).
# Rules: claude/social-rulebook.md + standing rules (no prices, approved client names only, no real figures,
# sample screens labelled, big-company tone, no Al Falaj, no Urdu, invented people only, no national dress).
# DRAFTS ONLY - nothing goes to Buffer or plan.json.

WA = '+971 50 524 2292'
DEMO = 'demo.global-link.ae'
SITE = 'global-link.ae'

# Instagram: max 5 hashtags per post (Dec 2025 limit, see src/social-qa)
LI_BASE = '#UAE #SMEs #DigitalTransformation'

POSTS = [
# Fri 25 Dec · behind the build
dict(id='b01', pillar='Behind the build', theme='Go-live checks', lang='en', layout='steps',
  photo='it-0016.jpg', tag='Behind the build', h='What we check <em>before a system goes live</em>',
  steps=[('Tested on a copy first', 'Every stage runs on a test copy with sample data first.'),
         ('Roles and permissions', 'Each user sees only what their role allows.'),
         ('Backup and restore', 'We restore a backup on purpose, before anyone needs it.'),
         ('Training and hand-over', 'Your team is trained in English and Arabic.')],
  sub='No big surprises on go-live day.',
  foot='WhatsApp ' + WA + ' · ' + SITE,
  alt='Office photo of two colleagues at a laptop with four numbered checks: tested on a copy, roles and permissions, backup and restore, training and hand-over.',
  ig=("Go-live day should be the quietest day of the project. 🛠️\n\n"
      "Before any Global Link system goes live we check four things:\n"
      "1. Every stage tested on a copy with sample data\n2. Roles and permissions, screen by screen\n"
      "3. A backup restored on purpose — so we know it works\n4. Training in English and Arabic, with a short guide for every role\n\n"
      "Planning a new system for 2027? Link in bio."),
  ig_tags='#AbuDhabi #UAEBusiness #BusinessSoftware #DigitalTransformation #GlobalLinkAE',
  li=("The most expensive bugs are the ones found on go-live day.\n\n"
      "Before any Global Link system goes live, we check four things:\n"
      "1. Tested on a copy first — every stage runs on a test copy with sample data before it touches the live system.\n"
      "2. Roles and permissions — each user sees only what their role allows, checked screen by screen.\n"
      "3. Backup and restore — we restore a backup on purpose, so we know it works before anyone needs it.\n"
      "4. Training and hand-over — in English and Arabic, with a short guide for every role.\n\n"
      "What is on your go-live checklist?\n\nhttps://global-link.ae"),
  li_tags='#UAE #SoftwareDelivery #DigitalTransformation #SMEs #ERP'),

# Sat 26 Dec · Arabic · equipment & crane rental
dict(id='b02', pillar='Arabic', theme='Equipment rental', lang='ar', layout='showcase',
  photo='construction-0001.jpg', tag='تأجير المعدات', h='تأجير الرافعات والمعدات: <em>من التسليم إلى الفاتورة</em>',
  sub='سجل تسليم واستلام بالصور والتوقيع، وساعات تُقرأ من جداول الدوام بالذكاء الاصطناعي، وفاتورة شهرية جاهزة للاعتماد.',
  dev=[('laptop', 'crane-ts.jpg'), ('phone', 'custody-ph.jpg')],
  chips=['سجل عهدة باللغتين برمز QR', 'أيام الأعطال لا تُحتسب', 'العمل الإضافي يصل إلى رواتب المشغّلين'],
  note='شاشات نموذجية · بيانات افتراضية', foot='واتساب ' + WA + ' · global-link.ae',
  alt='Arabic post: construction site with a sample crane timesheet on a laptop and a sample handover record on a phone (invented data).',
  ig=("تأجير الرافعات والمعدات… من غير أوراق ضائعة\n\n"
      "• سجل تسليم واستلام بالصور والأضرار الموجودة وقراءة عدّاد الساعات\n"
      "• توقيع المشغّل وبصمته وصورته، ورمز PIN للمشرف، وخطاب عهدة باللغتين برمز QR\n"
      "• جداول دوام الرافعات تُقرأ بالذكاء الاصطناعي: اليوم العادي والعمل الإضافي والجمعة والعطل الرسمية\n"
      "• أيام الأعطال لا تُحتسب، والعمل الإضافي يصل إلى رواتب المشغّلين\n\n"
      "نظام من جلوبال لينك. اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة — الرابط في البايو."),
  ig_tags='#أبوظبي #الإمارات #تأجير_المعدات #رافعات #GlobalLinkAE',
  li=("Crane and equipment rental, from handover to invoice — in one system.\n\n"
      "تأجير الرافعات والمعدات، من التسليم إلى الفاتورة، في نظام واحد.\n\n"
      "• Handover and return record with photos, existing damage and the hour meter · سجل تسليم واستلام بالصور وقراءة العدّاد\n"
      "• Operator signature, thumb impression and photo, supervisor pin, bilingual custody letter with a QR check · خطاب عهدة باللغتين برمز QR\n"
      "• Crane timesheets read by AI: standard days, overtime, Fridays and public holidays · جداول الدوام تُقرأ بالذكاء الاصطناعي\n"
      "• Breakdown days not charged; operators get the matching overtime · أيام الأعطال لا تُحتسب\n\n"
      "Screens shown are samples with invented data.\n\nhttps://global-link.ae"),
  li_tags='#EquipmentRental #Cranes #Construction #UAE #AbuDhabi'),

# Sun 27 Dec · proof (names only, no figures)
dict(id='b03', pillar='Proof', theme='In daily use', lang='en', layout='list',
  photo='globallink-0005.jpg', tag='Our work', h='Built by Global Link. <em>In daily use.</em>',
  items=['UEC — workforce, payroll and WPS portal', 'CKA Connect — nursery office, class, staff and parent apps',
         'Eastwinds Marine Consultancy — bilingual website', 'LumiTech — company website, hand-built',
         'Al Ain Community Center — website'],
  foot='See a system like yours · ' + DEMO,
  alt='Office photo with the headline "Built by Global Link. In daily use." and five clients with what was built for each.',
  ig=("Built by Global Link — and used every day. ✅\n\n"
      "• UEC — workforce, payroll and WPS portal\n• CKA Connect — four nursery apps: office, class tablets, staff and parents\n"
      "• Eastwinds Marine Consultancy — bilingual website\n• LumiTech — hand-built company website\n• Al Ain Community Center — website\n\n"
      "Every system in English and Arabic, owned by the client.\n\nSee a live demo — link in bio."),
  ig_tags='#AbuDhabi #UAEBusiness #BusinessSoftware #WebsiteDesignUAE #GlobalLinkAE',
  li=("The best proof of a system is that people open it every morning.\n\n"
      "Some of the work Global Link has built that is in daily use:\n"
      "• UEC — the workforce, payroll and WPS portal behind a contracting and manpower company in Saudi Arabia\n"
      "• CKA Connect — office, class tablet, staff and parent apps for Creative Kids Academy, Abu Dhabi\n"
      "• Eastwinds Marine Consultancy — a bilingual website with vessel specification sheets\n"
      "• LumiTech — a hand-built company website that replaced a site builder\n"
      "• Al Ain Community Center — the center's website\n\n"
      "Every system works in English and Arabic, and the client owns the system and the data.\n\n"
      "See one running: https://demo.global-link.ae"),
  li_tags='#UAE #SaudiArabia #SMEs #DigitalTransformation #CaseStudy'),

# Mon 28 Dec · tip · year-end HR
dict(id='b04', pillar='Tip', theme='Year-end HR', lang='en', layout='list',
  photo='finance-0018.jpg', tag='Year-end HR', h='Before 1 January: <em>a 5-point HR check</em>',
  items=['Confirm leave balances carried into 2027', 'List visas and IDs that expire in Q1',
         'Remove leavers from payroll and system access', 'Archive 2026 payslips and WPS files',
         'Load the 2027 public holidays once announced'],
  foot='Ask us for the checklist · WhatsApp ' + WA,
  alt='Office team photo with the headline "Before 1 January: a 5-point HR check" and a numbered list of five checks.',
  ig=("Year-end HR checklist 📋 Save this before 1 January.\n\n"
      "1. Confirm the leave balances carried into 2027\n2. List visas and IDs that expire in Q1\n"
      "3. Remove leavers from payroll and system access\n4. Archive 2026 payslips and WPS files\n"
      "5. Load the 2027 public holidays once they are announced\n\n"
      "A good HR system does most of this for you — with reminders before every document expires.\n\nMessage us on WhatsApp — link in bio."),
  ig_tags='#AbuDhabi #HRUAE #PayrollUAE #WPS #GlobalLinkAE',
  li=("The first payroll of the year is where last year's loose ends show up.\n\n"
      "Five things to check before 1 January:\n"
      "1. Leave balances carried into 2027 are confirmed and signed off\n"
      "2. Visas, Emirates IDs and labour cards that expire in Q1 are listed, with owners\n"
      "3. Leavers are removed from payroll and from system access\n"
      "4. 2026 payslips and WPS files are archived where auditors can find them\n"
      "5. The 2027 public holidays are loaded as soon as they are announced\n\n"
      "In a Global Link HR system, expiry reminders go out automatically and every change sits in the audit trail.\n\n"
      "What is on your year-end list?"),
  li_tags='#UAE #HR #Payroll #WPS #SMEs'),

# Tue 29 Dec · client story · LumiTech (public website)
dict(id='b05', pillar='Client story', theme='Websites', lang='en', layout='showcase',
  photo=None, tag='Client story · LumiTech', h='From a site builder to <em>a hand-built website</em>',
  sub='LumiTech, an LED display company in Abu Dhabi, moved to a fast, hand-built site that works beautifully on a phone.',
  dev=[('laptop', 'lt-web.jpg'), ('phone', 'lt-phone.jpg')],
  chips=['Built for phones first', 'Fast to load', 'Enquiries straight to WhatsApp'],
  quote='"A beautiful, modern website that reflects our brand perfectly."', quote_by='LumiTech',
  note='LumiTech\u2019s public website', foot='Websites · ' + SITE,
  alt='LumiTech public website shown on a laptop and a phone, with a client quote and three feature chips.',
  ig=("A website should load before your client loses interest. ⚡\n\n"
      "LumiTech, an LED display company in Abu Dhabi, moved from a site builder to a hand-built website by Global Link: "
      "built for phones first, fast to load, and every enquiry one tap from WhatsApp.\n\n"
      "\"A beautiful, modern website that reflects our brand perfectly.\" — LumiTech\n\nWant a website like this? Link in bio."),
  ig_tags='#AbuDhabi #WebsiteDesignUAE #WebDesign #UAEBusiness #GlobalLinkAE',
  li=("Site builders are quick to start and slow to load.\n\n"
      "LumiTech, an LED display company in Abu Dhabi, replaced its site-builder website with a hand-built site by Global Link:\n"
      "• built for phones first\n• the whole site kept light, so it loads fast\n• every enquiry one tap from WhatsApp\n\n"
      "\"A beautiful, modern website that reflects our brand perfectly. The process was smooth from start to finish.\" — LumiTech\n\n"
      "Is your website ready for 2027? https://global-link.ae"),
  li_tags='#WebDesign #UAE #AbuDhabi #SMEs #Websites'),

# Wed 30 Dec · product screen · document expiry
dict(id='b06', pillar='Product screen', theme='HR documents', lang='en', layout='showcase',
  photo='manpower-0012.jpg', tag='HR documents', h='No more <em>expired visas</em> found by surprise',
  sub='Visas, Emirates IDs, labour cards and licences tracked for every employee, with reminders before each one expires.',
  dev=[('laptop', 'hr-overview.jpg')],
  chips=['Reminders at 60, 30 and 7 days', 'Every document stored once', 'Owner for every renewal'],
  note='Sample screen · invented company and staff', foot='Workforce demo · ' + DEMO,
  alt='Sample HR overview screen on a laptop listing documents due for renewal (invented data), headline "No more expired visas found by surprise".',
  ig=("An expired visa is never a surprise to a good HR system. 🗂️\n\n"
      "Global Link's HR module tracks visas, Emirates IDs, labour cards and licences for every employee, "
      "sends reminders at 60, 30 and 7 days, and gives every renewal an owner.\n\n"
      "Each document is stored once and opened from the employee's file.\n\nTry the workforce demo — link in bio."),
  ig_tags='#AbuDhabi #HRUAE #HRSystem #UAEBusiness #GlobalLinkAE',
  li=("Most fines for expired documents come from one missing reminder.\n\n"
      "In a Global Link HR system:\n"
      "• visas, Emirates IDs, labour cards and licences are tracked for every employee\n"
      "• reminders go out at 60, 30 and 7 days before expiry\n"
      "• every renewal has an owner — HR, PRO or the site\n"
      "• each document is stored once and opened from the employee's file\n\n"
      "The screen shows a sample company with invented data.\n\n"
      "Try the workforce demo: https://demo.global-link.ae/?biz=workforce"),
  li_tags='#UAE #HRTech #HR #Compliance #SMEs'),

# Thu 31 Dec · industry · clinics
dict(id='b07', pillar='Industry', theme='Clinics', lang='en', layout='showcase',
  photo='clinic-0010.jpg', tag='Clinics', h='Appointments, reminders and insurance <em>in one clinic system</em>',
  sub='Front desk, doctors and patients on the same schedule, in English and Arabic.',
  dev=[('laptop', 'clinic.jpg'), ('phone', 'clinic-ph.jpg')],
  chips=['WhatsApp reminders', 'Insurance approvals tracked', 'Staff licence renewals flagged'],
  note='Sample screens · invented clinic and patients', foot='Clinic demo · ' + DEMO,
  alt='Doctor in a clinic office with a sample appointments screen on a laptop and a sample patient app on a phone (invented data).',
  ig=("Fewer no-shows start with one reminder. 🩺\n\n"
      "A Global Link clinic system puts the front desk, doctors and patients on one schedule: WhatsApp reminders the day before, "
      "insurance approvals tracked, and staff licence renewals flagged before they lapse.\n\n"
      "English and Arabic on every screen.\n\nSee the clinic demo — link in bio."),
  ig_tags='#AbuDhabi #ClinicUAE #HealthcareUAE #UAEBusiness #GlobalLinkAE',
  li=("Clinics lose more time to the phone than to patients.\n\n"
      "A Global Link clinic system keeps everyone on one schedule:\n"
      "• appointments by doctor and room, with check-in at the front desk\n"
      "• WhatsApp reminders the day before, so patients confirm or reschedule themselves\n"
      "• insurance approvals tracked until they are granted\n"
      "• staff licence renewals flagged before they lapse\n\n"
      "Screens shown are samples with invented data.\n\n"
      "See the clinic demo: https://demo.global-link.ae/?biz=ecom,clinic,salon"),
  li_tags='#Healthcare #Clinics #UAE #AbuDhabi #DigitalTransformation'),

# Fri 1 Jan · New Year greeting (no offer)
dict(id='b08', pillar='Greeting', theme='New Year', lang='en', layout='greet',
  photo='familyoffice-0004.jpg', tag='Happy New Year', big='2027', h='Wishing you a <em>happy and successful</em> new year',
  sub='Thank you to our clients and partners for a year of building together.',
  foot='Global Link · ' + SITE,
  alt='Calm office with a window view and the text "2027 — Wishing you a happy and successful new year" from Global Link.',
  ig=("Happy New Year from all of us at Global Link. ✨\n\n"
      "Thank you to our clients and partners for a year of building together. We wish you a happy, healthy and successful 2027."),
  ig_tags='#HappyNewYear #2027 #AbuDhabi #UAE #GlobalLinkAE',
  li=("Happy New Year from the Global Link team.\n\n"
      "Thank you to our clients and partners for a year of building together — systems, apps and websites that people use every day. "
      "We wish you a happy, healthy and successful 2027."),
  li_tags='#HappyNewYear #2027 #UAE'),

# Sat 2 Jan · Arabic · employee app
dict(id='b09', pillar='Arabic', theme='Employee app', lang='ar', layout='showcase',
  photo='construction-0012.jpg', tag='تطبيق الموظف', h='قسيمة الراتب <em>على هاتف كل موظف</em>',
  sub='الحضور والإجازات وقسيمة الراتب بالعربية والإنجليزية، من غير أوراق ولا انتظار عند قسم الموارد البشرية.',
  dev=[('phone', 'payslip-ph.jpg')],
  chips=['تنزيل قسيمة الراتب PDF', 'طلب الإجازة والموافقة عليها', 'تنبيه قبل انتهاء الوثائق'],
  note='شاشة نموذجية · بيانات افتراضية', foot='واتساب ' + WA + ' · global-link.ae',
  alt='Arabic post: site engineer with a tablet and a phone showing a sample bilingual payslip (invented worker and figures).',
  ig=("قسيمة الراتب على هاتف كل موظف\n\n"
      "في تطبيق الموظف من جلوبال لينك:\n"
      "• قسيمة الراتب بالعربية والإنجليزية وتنزيلها PDF\n• طلب الإجازة والموافقة عليها من الهاتف\n"
      "• تنبيه قبل انتهاء التأشيرة أو الهوية\n• تسجيل الحضور من الموقع\n\n"
      "أقل أسئلة لقسم الموارد البشرية، ووقت أكثر للعمل.\n\nاطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة — الرابط في البايو."),
  ig_tags='#أبوظبي #الإمارات #الموارد_البشرية #الرواتب #GlobalLinkAE',
  li=("Every employee's payslip, on their own phone — in Arabic and English.\n\n"
      "قسيمة راتب كل موظف على هاتفه، بالعربية والإنجليزية.\n\n"
      "• Payslips to view and download as PDF · قسيمة الراتب وتنزيلها PDF\n"
      "• Leave requests and approvals · طلب الإجازة والموافقة عليها\n"
      "• Reminders before a visa or ID expires · تنبيه قبل انتهاء الوثائق\n"
      "• Check-in from site · تسجيل الحضور من الموقع\n\n"
      "The screen shows a sample payslip with an invented worker.\n\nhttps://global-link.ae"),
  li_tags='#HRTech #Payroll #UAE #AbuDhabi #Arabic'),

# Sun 3 Jan · call to action (demo)
dict(id='b10', pillar='Call to action', theme='Demo', lang='en', layout='mosaic',
  tag='Free demo', h='Start 2027 with <em>a system built around your business</em>',
  tiles=[('logistics.jpg', 'Logistics'), ('retail.jpg', 'Retail'), ('salon.jpg', 'Salons'), ('gym.jpg', 'Gyms'),
         ('school.jpg', 'Training'), ('restaurant.jpg', 'Restaurants'), ('realestate.jpg', 'Real estate'), ('trading.jpg', 'Trading')],
  sub='Pick your business type in the live demo · request a free <span style="white-space:nowrap">20-minute</span> online demo',
  note='Sample screens · invented companies',
  foot='Live demo · ' + DEMO,
  alt='Grid of eight sample system screens for logistics, retail, salons, gyms, training, restaurants, real estate and trading, with the headline "Start 2027 with a system built around your business".',
  ig=("New year, fewer spreadsheets. 🚀\n\n"
      "Pick your business type in the Global Link live demo and see the screens your team would use: logistics, retail, salons, gyms, "
      "training centres, restaurants, real estate, trading and more.\n\n"
      "Then request a free 20-minute online demo on Microsoft Teams and we'll show you a system like yours running.\n\nLink in bio."),
  ig_tags='#AbuDhabi #UAEBusiness #SmallBusinessUAE #BusinessSoftware #GlobalLinkAE',
  li=("If 2027 is the year your business leaves spreadsheets behind, start with 20 minutes.\n\n"
      "In the Global Link live demo you pick your business type — logistics, retail, salons, gyms, training, restaurants, real estate, trading and more — "
      "and see the screens your team would use every day.\n\n"
      "Then request a free 20-minute online demo on Microsoft Teams — our team will confirm a time with you, Monday to Thursday. We show a system like yours running and answer your questions. Systems go live in stages, "
      "in English and Arabic, and you own the system and the data.\n\n"
      "Try it: https://demo.global-link.ae"),
  li_tags='#UAE #SMEs #DigitalTransformation #ERP #BusinessSoftware'),
]

# Schedule (25 Dec 2026 - 3 Jan 2027, daily 09:00 Dubai). Instagram follows the weekday pillar (post i on day i);
# LinkedIn shows a different post on the same day; each post once per channel.
START = (2026, 12, 25)
IG_ORDER = ['b01', 'b02', 'b03', 'b04', 'b05', 'b06', 'b07', 'b08', 'b09', 'b10']
LI_ORDER = ['b04', 'b01', 'b02', 'b03', 'b06', 'b05', 'b10', 'b07', 'b08', 'b09']
