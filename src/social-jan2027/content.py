# Global Link · social post drafts, January 2027 (phase 2 item 15)
# 20 posts (4 weeks x 5 working days). Each post has ONE image (1080x1350) and TWO captions:
# LinkedIn (EN, Arabic posts get EN + AR) and Instagram (EN, or AR on Arabic posts).
# Rules: claude/social-rulebook.md + standing rules (no prices, approved client names only,
# big-company tone, no small counts, no Al Falaj, no Urdu, invented people only, no national dress).
# DRAFTS ONLY - nothing goes to Buffer.

WA = '+971 50 524 2292'
DEMO = 'demo.global-link.ae'
SITE = 'global-link.ae'

CORE_IG = '#AbuDhabi #UAEBusiness #SmallBusinessUAE #BusinessSoftware #GlobalLinkAE'
PAY_IG = '#PayrollUAE #WPS #HRSystem #HRUAE'
LI_BASE = '#UAE #SMEs #DigitalTransformation'

# layout: list | stat | showcase | mosaic | steps
# dev: list of (kind, img) kind = laptop | phone | tablet | web
POSTS = [
# ---------------- WEEK 1 ----------------
dict(id='p01', pillar='Tip', theme='Payroll', lang='en', layout='list',
  photo='finance-0023.jpg',
  tag='Payroll tip', h='5 signs your payroll has <em>outgrown spreadsheets</em>',
  items=['Salary day takes days, not hours', 'Overtime is copied by hand from timesheets',
         'The WPS bank file is rebuilt every month', 'Nobody can tell who changed what', 'Payslips go out one by one'],
  foot='See a payroll system running · ' + DEMO,
  alt='Office photo with the headline "5 signs your payroll has outgrown spreadsheets" and a numbered list of five signs.',
  ig=("Still running payroll in Excel? Here are 5 signs it's time to move on 👇\n\n"
      "1. Salary day takes days, not hours\n2. Overtime is copied by hand from timesheets\n3. The WPS bank file is rebuilt every month\n"
      "4. Nobody can tell who changed what\n5. Payslips go out one by one\n\n"
      "If you ticked two or more, a payroll system will give your HR team their time back — with approvals, an audit trail and the WPS file ready in one click.\n\n"
      "Try the live demo — link in bio."),
  ig_tags=CORE_IG + ' ' + PAY_IG + ' #Payroll',
  li=("Spreadsheets are a great way to start payroll. They are a poor way to grow it.\n\n"
      "Five signs your payroll has outgrown Excel:\n"
      "1. Salary day takes days, not hours\n2. Overtime is copied by hand from timesheets\n3. The WPS bank file is rebuilt every month\n"
      "4. Nobody can tell who changed what\n5. Payslips go out one by one\n\n"
      "A payroll system fixes all five: hours flow in from attendance, deductions and leave are applied automatically, a second person approves with a pin, "
      "and the WPS bank file is produced in one click — with a full audit trail behind every number.\n\n"
      "How many of the five apply to your company?\n\nSee one running: https://demo.global-link.ae/?biz=workforce"),
  li_tags='#UAE #Payroll #HRTech #WPS #SMEs'),

dict(id='p02', pillar='Client story', theme='Payroll', lang='en', layout='stat',
  photo='construction-0037.jpg',
  tag='Client story · UEC', big='In daily use', h='Payroll from the site gate <em>to the bank file</em>',
  sub='Phone check-in, AI-read timesheets, the WPS bank file in one click, salaries released only after pin approval. Screens: samples with invented data.',
  dev=[('laptop', 'mp-pay.jpg'), ('phone', 'mp-ph.jpg')],
  foot='UEC Projects Services for Contracting · Saudi Arabia',
  alt='Client story card: "In daily use — payroll from the site gate to the bank file" for UEC, with a sample payroll screen on a laptop and a sample worker app on a phone.',
  ig=("From the site gate to the bank file. ⏱️\n\n"
      "UEC, a contracting and manpower company in Saudi Arabia, runs its payroll every day on the portal Global Link built for them. "
      "Staff check in on their phones inside the site geofence, hours become timesheets, timesheets become payroll and client invoices — "
      "and the WPS bank file comes out in one click.\n\n"
      "Salaries are released only after pin approval.\n\nWant the same for your team? Link in bio."),
  ig_tags=CORE_IG + ' ' + PAY_IG + ' #Contracting',
  li=("Payroll at UEC no longer takes the week it used to.\n\n"
      "UEC Projects Services for Contracting runs its whole workforce on the portal Global Link built around how their business really works:\n"
      "• phone check-in inside the site geofence\n• timesheets that feed payroll and client invoices\n"
      "• the WPS (Mudad) bank file in one click\n• salaries released only after pin approval\n\n"
      "\"Global Link turned our vision for the UEC Portal into something better than we imagined. It is beautifully designed, easy to use and built around how our business really works.\"\n"
      "— Rizwan Ulhaq, Managing Director, UEC Projects Services for Contracting Company LLC\n\n"
      "If payroll still eats a week of your month, let's talk: https://global-link.ae"),
  li_tags='#Payroll #WPS #Contracting #HRTech #SaudiArabia #UAE'),

dict(id='p03', pillar='Product screen', theme='AI', lang='en', layout='showcase',
  photo=None, tag='AI document reading', h='Photo of a timesheet in. <em>Clean table out.</em>',
  sub='Paper timesheets, site sheets and client sheets — read by AI in seconds and checked before anyone pays.',
  dev=[('laptop', 'ts-filled.jpg'), ('phone', 'ts-camera.jpg')],
  chips=['Hours checked against in / out', 'Missing or unclear entries flagged', 'Export to Excel or CSV'],
  note='Sample screens · invented company and staff',
  foot='Try it with a sample sheet · ' + SITE,
  alt='A phone photographing a paper timesheet and a laptop showing the same timesheet as a clean table, with three feature chips.',
  ig=("Your site supervisor sends a photo of a paper timesheet. 📸\n\n"
      "Seconds later you have a clean table: names, days, in and out times, total hours — already checked. "
      "Hours that don't match the in/out times, shifts over 10 hours and anything unclear or missing are flagged before payroll, not after.\n\n"
      "Export to Excel or CSV, or send it straight into payroll.\n\nSee it on a sample sheet — link in bio."),
  ig_tags=CORE_IG + ' #AI #Timesheets #Payroll #Automation',
  li=("Most payroll mistakes start on paper.\n\n"
      "Site sheets, cleaning rotas and client timesheets are still filled in by hand across the UAE — then typed again in the office. "
      "Global Link's AI document reading takes a phone photo of the sheet and returns a clean table in seconds.\n\n"
      "Before anyone is paid, it checks:\n• hours against in and out times (minus breaks)\n• shifts over 10 hours\n• entries that are unclear or missing\n\n"
      "The result exports to Excel or CSV, or flows straight into payroll and client invoices.\n\n"
      "Which paper form in your company would you retire first?\n\nhttps://global-link.ae"),
  li_tags='#AI #Payroll #Automation #UAE #SMEs'),

dict(id='p04', pillar='Arabic', theme='Systems', lang='ar', layout='showcase',
  photo=None, tag='عربي · English', h='أنظمة أعمال <em>بالعربية والإنجليزية</em> في كل شاشة',
  sub='من لوحة الإدارة إلى تطبيق الهاتف: بدّل اللغة بضغطة واحدة مع بقاء البيانات نفسها.',
  dev=[('laptop', 'qms-sample-ar.jpg')],
  chips=['ملفات PDF موثّقة برمز QR', 'اعتمادات برمز PIN', 'سجل تدقيق لكل تعديل', 'تطبيق على الهاتف'],
  note='شاشة نموذجية · بيانات افتراضية',
  foot='واتساب ' + WA + ' · global-link.ae',
  alt='Sample Arabic internal-audit screen of a business system on a laptop (invented data), Arabic headline "Business systems in Arabic and English on every screen" and four feature chips.',
  ig=("نظامك بالعربية والإنجليزية في كل شاشة\n\n"
      "في كل نظام من جلوبال لينك: لوحة الإدارة والتقارير وتطبيق الموظفين على الهاتف — كلها باللغتين، وتنتقل بينهما بضغطة واحدة.\n\n"
      "• ملفات PDF موثّقة برمز QR\n• اعتمادات برمز PIN\n• سجل تدقيق لكل تعديل\n• النظام وبياناته ملك لشركتك\n\n"
      "اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة — الرابط في البايو."),
  ig_tags='#أبوظبي #الإمارات #أنظمة_الأعمال #الموارد_البشرية #الرواتب #تحول_رقمي #AbuDhabi #GlobalLinkAE',
  li=("Every Global Link system works in Arabic and English — on every screen, in every report, and in the phone app.\n\n"
      "كل نظام من جلوبال لينك يعمل بالعربية والإنجليزية في كل شاشة وكل تقرير وفي تطبيق الهاتف.\n\n"
      "• QR-verified PDFs · ملفات PDF موثّقة برمز QR\n• Approvals with a pin · اعتمادات برمز PIN\n"
      "• A full audit trail · سجل تدقيق لكل تعديل\n• You own the system and the data · النظام وبياناته ملك لشركتك\n\n"
      "Request a free 20-minute online demo on Microsoft Teams: https://global-link.ae — our team will confirm a time with you, Monday to Thursday."),
  li_tags='#UAE #AbuDhabi #DigitalTransformation #Arabic #SMEs'),

dict(id='p05', pillar='Behind the build', theme='Process', lang='en', layout='steps',
  photo='globallink-0002.jpg', tag='How we work', h='From first call to <em>go-live</em>, in stages',
  steps=[('Free 20-minute demo', 'See a system like yours running, with your questions answered.'),
         ('Fixed scope', 'We map how your business really works and agree what gets built.'),
         ('Built in stages', 'You test each stage as it lands — no big surprise at the end.'),
         ('Training & go-live', 'Your team is trained in English and Arabic; you own the system and the data.')],
  sub='Business systems typically go live in 6–12 weeks, in stages.',
  foot='WhatsApp ' + WA + ' · ' + SITE,
  alt='Meeting room photo with four numbered steps: free demo, fixed scope, built in stages, training and go-live.',
  ig=("How a Global Link system gets built 🛠️\n\n"
      "1. Free 20-minute demo\n2. Fixed scope — built around how your business really works\n3. Built in stages you test as they land\n"
      "4. Training in English and Arabic, then go-live\n\n"
      "Business systems typically go live in 6–12 weeks, in stages. And the system and its data are yours.\n\nRequest a free 20-minute online demo — link in bio."),
  ig_tags=CORE_IG + ' #ERP #HRSystem #DigitalTransformation #UAESME',
  li=("\"How long will it take?\" is the first question every business owner asks us. Here is the honest answer.\n\n"
      "1. Free 20-minute demo — see a system like yours running.\n"
      "2. Fixed scope — we map how your business really works and agree what gets built.\n"
      "3. Built in stages — you test each stage as it lands, so there is no big surprise at the end.\n"
      "4. Training and go-live — in English and Arabic. You own the system and the data.\n\n"
      "Business systems typically go live in 6–12 weeks, staff and customer apps in 4–8 weeks, websites in 2–4 weeks.\n\n"
      "What would you want live first? https://global-link.ae"),
  li_tags='#UAE #ERP #DigitalTransformation #SMEs #ProjectDelivery'),

# ---------------- WEEK 2 ----------------
dict(id='p06', pillar='Tip', theme='Payroll', lang='en', layout='list',
  photo='globallink-0026.jpg', dev=[('doc', 'payslip-doc.jpg')], note='Sample payslip · invented worker',
  tag='WPS checklist', h='Before you release salaries: <em>a 5-point check</em>',
  items=['Every ID and IBAN matches the bank file', 'Leave, overtime and deductions are approved',
         'New joiners and leavers are included', 'Totals match last month — or the difference is explained',
         'A second person approves, with a pin'],
  foot='Ask us for the full checklist · WhatsApp ' + WA,
  alt='Payroll checklist card with five points to check before releasing salaries, next to a sample payslip with invented data.',
  ig=("Salary day checklist ✅ Save this for your next payroll run.\n\n"
      "1. Every ID and IBAN matches the bank file\n2. Leave, overtime and deductions are approved\n3. New joiners and leavers are included\n"
      "4. Totals match last month — or the difference is explained\n5. A second person approves, with a pin\n\n"
      "A good payroll system checks the first four for you and makes the fifth impossible to skip.\n\nMessage us on WhatsApp for the full checklist — link in bio."),
  ig_tags=CORE_IG + ' ' + PAY_IG + ' #Gratuity',
  li=("A rejected WPS file is rarely a bank problem. It is usually a data problem that nobody checked.\n\n"
      "Before you release salaries:\n"
      "1. Every employee ID and IBAN matches the bank file\n2. Leave, overtime and deductions are approved\n"
      "3. New joiners and leavers are included\n4. Totals match last month — or the difference is explained\n"
      "5. A second person approves, with a pin\n\n"
      "In a Global Link payroll system, checks 1–4 run automatically and the release button stays locked until step 5 is done. "
      "Every change is in the audit trail.\n\n"
      "What else is on your salary-day checklist?"),
  li_tags='#UAE #Payroll #WPS #HR #SMEs'),

dict(id='p07', pillar='Client story', theme='Nursery', lang='en', layout='showcase',
  photo='nursery-0009.jpg', tag='Client story · CKA Connect', h='One nursery. <em>Four connected apps.</em>',
  sub='Office, class tablets, staff and parents — all on CKA Connect, built by Global Link for Creative Kids Academy, Abu Dhabi.',
  dev=[('laptop', 'nursery.jpg'), ('tablet', 'nursery-tab.jpg'), ('phone', 'nursery-policy-ph.jpg')],
  chips=['English & Arabic on every screen', 'EYFS observations ready for ADEK', 'A pin for every teacher'],
  quote='"Our parents absolutely love it."', quote_by='Nursery Director, Creative Kids Academy',
  note='Sample screens · invented nursery and staff', foot='Nursery demo · ' + DEMO,
  alt='Nursery platform sample screens on a laptop, class tablet and staff phone, with the headline "One nursery. Four connected apps."',
  ig=("One nursery. Four connected apps. 🧸\n\n"
      "CKA Connect runs Creative Kids Academy in Abu Dhabi: the office portal, shared class tablets (a pin for every teacher), the staff app and the parent app.\n\n"
      "EYFS observations are ready for ADEK, parents sign policies in the app with QR-checked PDFs, and every screen works in English and Arabic.\n\n"
      "\"Our parents absolutely love it.\" — Nursery Director, Creative Kids Academy\n\nSee the nursery demo — link in bio."),
  ig_tags=CORE_IG + ' #NurseryUAE #EarlyYears #EYFS #ADEK',
  li=("CKA Connect is four apps that share one set of data:\n"
      "• the office portal for admissions, staff and HR\n• shared class tablets, with a pin for every teacher\n"
      "• the staff app\n• the parent app — parents join by invitation\n\n"
      "Built by Global Link for Creative Kids Academy, Abu Dhabi. EYFS observations are ready for ADEK, parents sign policies in the app with QR-checked PDFs, "
      "and every screen is in English and Arabic.\n\n"
      "\"From the parent portal and HR to EYFS tracking, CKA Connect makes our day smoother and easier. Our parents absolutely love it. The team truly understands what a nursery needs.\"\n"
      "— Marwa Balasmeh, Nursery Director, Creative Kids Academy\n\n"
      "Running a nursery? See the demo: https://demo.global-link.ae/?biz=nursery"),
  li_tags='#EarlyYears #EYFS #Nursery #AbuDhabi #EdTech'),

dict(id='p08', pillar='Product screen', theme='Attendance', lang='en', layout='showcase',
  photo='construction-0003.jpg', tag='Phone check-in', h='Check-in that only works <em>on site</em>',
  sub='Staff check in on their phones inside the site geofence. Hours flow to timesheets, payroll and client invoices.',
  dev=[('phone', 'site-checkin-ph.jpg')],
  chips=['Inside the site geofence', 'Timesheets build themselves', 'Client invoices from timesheets'],
  note='Sample screen · invented company and staff', foot='Workforce demo · ' + DEMO,
  alt='Site team photo with a phone showing a sample staff check-in screen and the headline "Check-in that only works on site".',
  ig=("No more buddy punching. No more paper sign-in sheets. 📍\n\n"
      "With Global Link's staff app, workers check in on their own phones — and it only works inside the site geofence. "
      "Hours flow into timesheets, timesheets into payroll and into client invoices.\n\n"
      "Built for contracting, manpower, cleaning and field teams.\n\nTry the workforce demo — link in bio."),
  ig_tags=CORE_IG + ' #Attendance #Contracting #Manpower #ConstructionUAE',
  li=("For contracting and manpower companies, attendance is not an HR detail — it is the invoice.\n\n"
      "Global Link's staff app lets workers check in on their own phones, and only inside the site geofence. From there:\n"
      "• hours become timesheets automatically\n• timesheets feed payroll and overtime\n• the same hours produce the client invoice\n\n"
      "One source of truth, from the site gate to the bank file. This is how UEC runs its workforce every day in Saudi Arabia.\n\n"
      "Try the workforce demo: https://demo.global-link.ae/?biz=workforce"),
  li_tags='#Contracting #Manpower #Attendance #UAE #HRTech'),

dict(id='p09', pillar='Arabic', theme='Nursery', lang='ar', layout='showcase',
  photo='nursery-0005.jpg', tag='منصّة الحضانات', h='الإدارة والمعلمات وأولياء الأمور <em>في نظام واحد</em>',
  sub='منصّة CKA Connect التي طوّرتها جلوبال لينك لحضانة Creative Kids Academy في أبوظبي.',
  dev=[('laptop', 'nursery.jpg'), ('phone', 'nursery-policy-ph.jpg')],
  chips=['ملاحظات EYFS جاهزة لدائرة التعليم والمعرفة', 'رمز PIN لكل معلمة على أجهزة الصف', 'توقيع السياسات من التطبيق'],
  note='شاشات نموذجية · بيانات افتراضية', foot='عرض الحضانات · ' + DEMO,
  alt='Arabic post: nursery platform sample screens on a laptop and a phone, headline "Management, teachers and parents in one system".',
  ig=("حضانتك كلها في نظام واحد 🧸\n\n"
      "منصّة CKA Connect من جلوبال لينك تربط الإدارة وأجهزة الصفوف وتطبيق المعلمات وتطبيق أولياء الأمور.\n\n"
      "• ملاحظات EYFS جاهزة لدائرة التعليم والمعرفة\n• رمز PIN لكل معلمة على أجهزة الصف المشتركة\n"
      "• أولياء الأمور يوقّعون السياسات من التطبيق\n• كل شاشة بالعربية والإنجليزية\n\n"
      "شاهد العرض التجريبي — الرابط في البايو."),
  ig_tags='#أبوظبي #الإمارات #حضانة #تعليم_مبكر #EYFS #NurseryUAE #AbuDhabi #GlobalLinkAE',
  li=("Management, teachers and parents — in one system.\nالإدارة والمعلمات وأولياء الأمور في نظام واحد.\n\n"
      "CKA Connect, built by Global Link for Creative Kids Academy in Abu Dhabi:\n"
      "• EYFS observations ready for ADEK · ملاحظات EYFS جاهزة لدائرة التعليم والمعرفة\n"
      "• A pin for every teacher on shared class tablets · رمز PIN لكل معلمة\n"
      "• Policies signed in the parent app · توقيع السياسات من التطبيق\n\n"
      "Nursery demo · العرض التجريبي: https://demo.global-link.ae/?biz=nursery"),
  li_tags='#EarlyYears #Nursery #AbuDhabi #EdTech #UAE'),

dict(id='p10', pillar='Websites', theme='Websites', lang='en', layout='showcase',
  photo=None, tag='Business websites', h='Your website, in <em>English and Arabic</em>',
  sub='Fast on every phone, a WhatsApp button on every page, ready for Google — with free updates in the first year.',
  dev=[('web', 'demo-sandline-contracting.jpg'), ('web', 'demo-little-lanterns-nursery.jpg'), ('web', 'demo-saffron-and-salt-ar.jpg')],
  chips=['Mobile-first design', 'WhatsApp on every page', 'Free updates in year one'],
  note='Demo websites for fictional companies', foot='Start your website · WhatsApp ' + WA,
  alt='Three sample business websites (contracting, nursery and an Arabic restaurant site) with the headline "Your website, in English and Arabic".',
  ig=("A website that works as hard as you do. 🌐\n\n"
      "Every Global Link website is built in English and Arabic, fast on any phone, with a WhatsApp button on every page and everything Google needs to find you. "
      "And the first year of updates is free.\n\n"
      "(The three sites here are demo websites for fictional companies — yours will be built around your business.)\n\nStart yours — link in bio."),
  ig_tags=CORE_IG + ' #WebsiteDesignUAE #WebDesign #ArabicWebsite',
  li=("Most UAE customers will see your website on a phone, and many will want it in Arabic.\n\n"
      "Every Global Link business website includes:\n• English and Arabic\n• mobile-first design that loads fast\n"
      "• a WhatsApp button on every page\n• Google-ready pages, map and contact form\n• free updates in the first year\n\n"
      "Websites typically go live in 2–4 weeks. The examples shown are demo sites for fictional companies.\n\n"
      "Message us on WhatsApp +971 50 524 2292 or visit https://global-link.ae"),
  li_tags='#WebDesign #UAE #SMEs #DigitalMarketing #AbuDhabi'),

# ---------------- WEEK 3 ----------------
dict(id='p11', pillar='Tip', theme='Websites', lang='en', layout='list',
  photo='it-0013.jpg', tag='Website tip', h='6 things every business website needs <em>in 2027</em>',
  items=['Loads fast on a phone', 'A WhatsApp button on every page', 'English and Arabic',
         'Clear services and the areas you cover', 'Map, hours and your Google profile', 'An enquiry form that really reaches you'],
  foot='Get a website that does all six · ' + SITE,
  alt='Website checklist card: six things every business website needs in 2027.',
  ig=("Is your website ready for 2027? Check these 6 👇\n\n"
      "1. Loads fast on a phone\n2. A WhatsApp button on every page\n3. English and Arabic\n4. Clear services and the areas you cover\n"
      "5. Map, hours and your Google profile\n6. An enquiry form that really reaches you\n\n"
      "Missing two or more? That's leads walking past your door. 🚪\n\nLink in bio."),
  ig_tags=CORE_IG + ' #WebsiteDesignUAE #WebDesign #SEO',
  li=("A quick website health check for the new year. Does yours:\n\n"
      "1. load fast on a phone?\n2. have a WhatsApp button on every page?\n3. work in English and Arabic?\n"
      "4. say clearly what you do and which areas you cover?\n5. show your map, hours and Google profile?\n"
      "6. have an enquiry form that really reaches someone?\n\n"
      "Number 6 is the one we see fail most often — forms that send to an old mailbox nobody reads.\n\n"
      "How did your site score? https://global-link.ae"),
  li_tags='#WebDesign #SEO #UAE #SMEs'),

dict(id='p12', pillar='Client story', theme='Marine / ISO', lang='en', layout='showcase',
  photo='marine-0013.jpg', tag='Client story · Eastwinds', h='A marine consultancy, <em>run from one portal</em>',
  sub='Integrated management portal and bilingual website built by Global Link for Eastwinds Marine Consultancy, Abu Dhabi.',
  dev=[('laptop', 'marine-dsr.jpg'), ('phone', 'marine-dsr-ph.jpg')],
  chips=['Daily supervision reports', 'NCRs from the phone', 'ISO compliance dashboard'],
  note='Sample screens · invented data', foot='See how it works · ' + SITE,
  alt='Shipyard photo with sample screens (invented data): daily supervision reports on a laptop and a surveyor\'s daily report on a phone, like the portal built for Eastwinds Marine Consultancy.',
  ig=("From the shipyard to the audit file — in one portal. ⚓\n\n"
      "Eastwinds Marine Consultancy in Abu Dhabi runs daily supervision reports, non-conformity reports and ISO compliance on the integrated management portal Global Link built for them — "
      "plus a bilingual website with vessel specification sheets.\n\n"
      "Surveyors file reports from the phone; managers see compliance on one dashboard.\n\nLink in bio."),
  ig_tags=CORE_IG + ' #Marine #ISO9001 #QualityManagement',
  li=("Eastwinds Marine Consultancy works on vessels and in shipyards — far from a desk. So the system had to work there too.\n\n"
      "Global Link built Eastwinds an integrated management portal and a bilingual website:\n"
      "• daily supervision reports filed on site\n• non-conformity reports raised from the phone\n"
      "• an ISO compliance dashboard for management\n• a website in English and Arabic with vessel specification sheets\n\n"
      "\"They understood our business and our industry, and it shows on every page.\" — Eastwinds Marine Consultancy\n\n"
      "https://global-link.ae"),
  li_tags='#Marine #ISO9001 #QualityManagement #AbuDhabi #UAE'),

dict(id='p13', pillar='Product screen', theme='ISO / QMS', lang='en', layout='showcase',
  photo=None, tag='ISO 9001 quality portal', h='ISO 9001, <em>without the binders</em>',
  sub='Documents, audits, NCRs, corrective actions and objectives — live on one dashboard, ready for your auditor.',
  dev=[('laptop', 'qms-sample.jpg'), ('phone', 'marine-ncr-ph.jpg')],
  chips=['Document control with versions', 'Audits and NCRs tracked to closure', 'Management review in one click'],
  note='Sample screens · invented data', foot='Request a free 20-minute online demo · ' + SITE,
  alt='Sample screens (invented data): ISO 9001 corrective actions on a laptop and a non-conformity report on a phone, headline "ISO 9001, without the binders".',
  ig=("Audit week shouldn't mean a week of hunting for files. 📂\n\n"
      "Global Link's ISO 9001 quality portal keeps documents, audits, non-conformities, corrective actions and quality objectives in one place — "
      "with versions, owners and due dates. When the auditor asks, it's one click.\n\n"
      "English and Arabic, on desktop and phone.\n\nRequest a free 20-minute online demo — link in bio."),
  ig_tags=CORE_IG + ' #ISO9001 #QualityManagement #Compliance',
  li=("Most ISO 9001 systems still live in binders and shared folders. They pass the audit — and then nobody opens them until the next one.\n\n"
      "Global Link's quality portal makes the system part of daily work:\n"
      "• document control with versions and approvals\n• internal audits and NCRs tracked to closure\n"
      "• corrective actions with owners and due dates\n• quality objectives and KPIs on a live dashboard\n• management review pack in one click\n\n"
      "English and Arabic, desktop and phone.\n\nRequest a free 20-minute online demo on Microsoft Teams: https://global-link.ae — our team will confirm a time with you, Monday to Thursday."),
  li_tags='#ISO9001 #QualityManagement #Compliance #UAE #SMEs'),

dict(id='p14', pillar='Arabic', theme='Websites', lang='ar', layout='showcase',
  photo=None, tag='مواقع الشركات', h='موقع شركتك <em>باللغتين</em>، وجاهز للهاتف',
  sub='صفحات سريعة مصمَّمة للهاتف أولًا، وزر واتساب في كل صفحة، وتحديثات مجانية في السنة الأولى.',
  dev=[('web', 'demo-saffron-and-salt-ar.jpg'), ('web', 'demo-little-lanterns-nursery.jpg')],
  chips=['عربي وإنجليزي', 'زر واتساب في كل صفحة', 'جاهز للظهور في جوجل'],
  note='مواقع نموذجية لشركات خيالية', foot='ابدأ موقعك · واتساب ' + WA,
  alt='Arabic post: two sample websites (Arabic restaurant site and a nursery site), headline "Your company website in both languages, ready for the phone".',
  ig=("موقع شركتك بالعربية والإنجليزية 🌐\n\n"
      "مع جلوبال لينك تحصل على موقع سريع يناسب الهاتف، وزر واتساب في كل صفحة، وصفحات جاهزة للظهور في جوجل — مع تحديثات مجانية في السنة الأولى.\n\n"
      "(المواقع في الصورة مواقع نموذجية لشركات خيالية.)\n\n"
      "ابدأ موقعك اليوم — الرابط في البايو."),
  ig_tags='#أبوظبي #الإمارات #تصميم_مواقع #موقع_إلكتروني #تسويق_رقمي #WebsiteDesignUAE #AbuDhabi #GlobalLinkAE',
  li=("Your company website, in Arabic and English — ready for the phone.\nموقع شركتك باللغتين، وجاهز للهاتف.\n\n"
      "• Mobile-first, fast pages · صفحات سريعة مصمَّمة للهاتف أولًا\n• WhatsApp on every page · زر واتساب في كل صفحة\n"
      "• Google-ready · جاهز للظهور في جوجل\n• Free updates in the first year · تحديثات مجانية في السنة الأولى\n\n"
      "The sites shown are demo websites for fictional companies.\n\nhttps://global-link.ae"),
  li_tags='#WebDesign #Arabic #UAE #AbuDhabi #SMEs'),

dict(id='p15', pillar='Industries', theme='Brand', lang='en', layout='mosaic',
  photo=None, tag='Industries we serve', h='One team. Systems for <em>12 industries.</em>',
  tiles=[('construction-0003.jpg', 'Contracting'), ('nursery-0009.jpg', 'Nurseries'), ('clinic-0006.jpg', 'Clinics'),
         ('cleaning-0012.jpg', 'Cleaning & FM'), ('logistics-0010.jpg', 'Logistics'), ('trading-0026.jpg', 'Trading'),
         ('realestate-0010.jpg', 'Real estate'), ('restaurant-0005.jpg', 'Restaurants'), ('salon-0012.jpg', 'Salons & spas'),
         ('gym-0006.jpg', 'Gyms'), ('marine-0013.jpg', 'Marine'), ('it-0005.jpg', 'IT services')],
  sub='Business systems trusted across the UAE and Saudi Arabia.',
  foot='Find yours · ' + SITE,
  alt='Grid of twelve industry photos (contracting, nurseries, clinics, cleaning, logistics, trading, real estate, restaurants, salons, gyms, marine, IT) under the headline "One team. Systems for 12 industries."',
  ig=("Contracting, nurseries, clinics, cleaning, logistics, trading, real estate, restaurants, salons, gyms, marine and IT. 🏗️🧸⚓\n\n"
      "Different industries, the same promise: a system built around how your business really works — in English and Arabic, with a phone app, and owned by you.\n\n"
      "Which one is yours? Tell us in the comments, or find your industry page — link in bio."),
  ig_tags=CORE_IG + ' #ERP #HRSystem #DigitalTransformation #UAESME',
  li=("Business systems trusted across the UAE and Saudi Arabia — in 12 industries.\n\n"
      "Contracting · nurseries · clinics · cleaning & facility management · logistics · trading · real estate · restaurants · salons & spas · gyms · marine · IT services\n\n"
      "Different work, the same foundations: English and Arabic on every screen, approvals with a pin, QR-verified PDFs, a full audit trail, a phone app — and a system you own.\n\n"
      "Which industry should we cover next? https://global-link.ae"),
  li_tags='#UAE #SaudiArabia #ERP #DigitalTransformation #SMEs'),

# ---------------- WEEK 4 ----------------
dict(id='p16', pillar='Tip', theme='Controls', lang='en', layout='list',
  photo='globallink-0014.jpg', dev=[('doc', 'payslip-doc.jpg')], note='Sample payslip · invented worker',
  tag='Finance tip', h='Why every salary release should <em>need a pin</em>',
  items=['One person prepares, another approves', 'Every approval is recorded in the audit trail',
         'Nothing changes after approval without a new one', 'Every PDF carries a QR code anyone can verify'],
  foot='See approvals in the demo · ' + DEMO,
  alt='Card explaining four reasons every salary release should need a pin, with a sample payslip with invented data.',
  ig=("The most expensive payroll mistake is the one nobody approved. 🔐\n\n"
      "In every Global Link system:\n• one person prepares, another approves — with a pin\n• every approval is recorded in the audit trail\n"
      "• nothing changes after approval without a new one\n• every PDF carries a QR code anyone can verify\n\n"
      "Simple controls, big peace of mind.\n\nSee it in the demo — link in bio."),
  ig_tags=CORE_IG + ' ' + PAY_IG + ' #InternalControls',
  li=("Owners often ask: \"Who actually pressed the button on salaries this month?\" In a spreadsheet, the honest answer is often: nobody knows.\n\n"
      "Every Global Link system is built with four simple controls:\n"
      "1. One person prepares, another approves — with a personal pin\n2. Every approval is recorded in the audit trail\n"
      "3. Nothing changes after approval without a new approval\n4. Every PDF — payslip, invoice, report — carries a QR code anyone can verify\n\n"
      "Controls like these are what auditors, banks and investors look for.\n\nSee them in the demo: https://demo.global-link.ae"),
  li_tags='#Finance #InternalControls #Payroll #UAE #SMEs'),

dict(id='p17', pillar='Client story', theme='Websites', lang='en', layout='showcase',
  photo=None, tag='Our work · websites', h='Websites that <em>reflect the brand</em>',
  sub='LumiTech, Al Ain Community Center and Eastwinds — hand-built websites by Global Link, fast on every phone.',
  dev=[('web', 'lt-web.jpg'), ('web', 'aacc-web.jpg'), ('web', 'ew-web.jpg')],
  chips=['LumiTech: whole site under 3 MB', 'Al Ain Community Center', 'Eastwinds: English & Arabic'],
  quote='"A beautiful, modern website that reflects our brand perfectly."', quote_by='LumiTech',
  note='', foot='Your website next · ' + SITE,
  alt='Three client websites built by Global Link: LumiTech, Al Ain Community Center and Eastwinds Marine Consultancy.',
  ig=("Three brands, three very different websites — one team behind them. ✨\n\n"
      "LumiTech (LED displays, Abu Dhabi): a hand-built site that replaced a site builder — the whole site is under 3 MB.\n"
      "Al Ain Community Center: a garden shopping address in Al Jimi, online.\n"
      "Eastwinds Marine Consultancy: English and Arabic, with vessel specification sheets.\n\n"
      "\"A beautiful, modern website that reflects our brand perfectly.\" — LumiTech\n\nYours next? Link in bio."),
  ig_tags=CORE_IG + ' #WebsiteDesignUAE #WebDesign #Portfolio',
  li=("A website should feel like the company behind it.\n\n"
      "• LumiTech (LED display solutions, Abu Dhabi) — a hand-built site that replaced a site builder; the whole site is under 3 MB, so it opens fast on any phone.\n"
      "• Al Ain Community Center — a garden shopping address in Al Jimi, presented online.\n"
      "• Eastwinds Marine Consultancy — English and Arabic, with vessel specification sheets.\n\n"
      "\"A beautiful, modern website that reflects our brand perfectly. The process was smooth from start to finish.\" — LumiTech\n\n"
      "https://global-link.ae"),
  li_tags='#WebDesign #AbuDhabi #AlAin #UAE #Branding'),

dict(id='p18', pillar='Product screen', theme='Operations', lang='en', layout='showcase',
  photo='cleaning-0014.jpg', tag='Operations portal', h='Every job, team and invoice <em>on one board</em>',
  sub='For cleaning, maintenance and field-service companies: jobs, teams, photos, cash and invoices in one portal.',
  dev=[('laptop', 'cleaning.jpg'), ('phone', 'cleaning-ph.jpg')],
  chips=['Job board across cities', 'Team app with before / after photos', 'Cash reconciliation built in'],
  note='Sample screens · invented company and staff', foot='Request a free 20-minute online demo · ' + SITE,
  alt='Operations portal job board on a laptop and the team app on a phone, for a cleaning company (sample data).',
  ig=("Running a cleaning or field-service team on WhatsApp groups? 🧽\n\n"
      "Global Link's operations portal puts every job, team and invoice on one board. Teams get their jobs in the app, upload before/after photos and collect payment; "
      "the office sees it live, reconciles cash and invoices the same day.\n\n"
      "Works across cities, in English and Arabic.\n\nRequest a free 20-minute online demo — link in bio."),
  ig_tags=CORE_IG + ' #CleaningBusiness #FacilityManagement #FieldService',
  li=("For cleaning and field-service companies, the hardest part of the day is not the work — it is keeping track of it.\n\n"
      "Global Link's operations portal brings it together:\n• one job board across cities and teams\n"
      "• a team app with job details, before/after photos and sign-off\n• cash collected in the field reconciled in the office\n"
      "• invoices and payslips straight from completed jobs\n\n"
      "Screens shown are samples with an invented company and staff.\n\nRequest a free 20-minute online demo on Microsoft Teams: https://global-link.ae — our team will confirm a time with you, Monday to Thursday."),
  li_tags='#FacilityManagement #FieldService #Operations #UAE #SMEs'),

dict(id='p19', pillar='Arabic', theme='AI', lang='ar', layout='showcase',
  photo=None, tag='قراءة المستندات بالذكاء الاصطناعي', h='صوّر ورقة الدوام… <em>واحصل على جدول جاهز</em>',
  sub='يقرأ الذكاء الاصطناعي أوراق الدوام المكتوبة بخط اليد خلال ثوانٍ، ويتحقق منها قبل صرف الرواتب.',
  dev=[('laptop', 'ts-filled.jpg'), ('phone', 'ts-camera.jpg')],
  chips=['مطابقة الساعات مع أوقات الدخول والخروج', 'تنبيه للخانات الناقصة أو غير الواضحة', 'تصدير إلى إكسل'],
  note='شاشات نموذجية · شركة وموظفون افتراضيون', foot='واتساب ' + WA + ' · global-link.ae',
  alt='Arabic post: a phone photographing a paper timesheet and a laptop with the resulting table, headline "Photograph the timesheet… get a ready table".',
  ig=("صوّر ورقة الدوام… واحصل على جدول جاهز 📸\n\n"
      "تقنية قراءة المستندات بالذكاء الاصطناعي من جلوبال لينك تحوّل أوراق الدوام المكتوبة بخط اليد إلى جدول منظم خلال ثوانٍ:\n\n"
      "• مطابقة الساعات مع أوقات الدخول والخروج\n• تنبيه للورديات الأطول من 10 ساعات\n• تنبيه للخانات الناقصة أو غير الواضحة\n• تصدير إلى إكسل أو إرسال مباشر إلى الرواتب\n\n"
      "جرّبها على ورقة نموذجية — الرابط في البايو."),
  ig_tags='#أبوظبي #الإمارات #ذكاء_اصطناعي #الرواتب #الموارد_البشرية #أتمتة #AI #GlobalLinkAE',
  li=("Photograph the timesheet — get a ready table.\nصوّر ورقة الدوام… واحصل على جدول جاهز.\n\n"
      "• Hours checked against in/out times · مطابقة الساعات مع أوقات الدخول والخروج\n"
      "• Shifts over 10 hours flagged · تنبيه للورديات الأطول من 10 ساعات\n"
      "• Missing or unclear entries flagged · تنبيه للخانات الناقصة أو غير الواضحة\n"
      "• Export to Excel, or straight into payroll · تصدير إلى إكسل أو إرسال مباشر إلى الرواتب\n\n"
      "Screens shown are samples. https://global-link.ae"),
  li_tags='#AI #Payroll #Automation #UAE #Arabic'),

dict(id='p20', pillar='Call to action', theme='Brand', lang='en', layout='steps',
  photo='globallink-0016.jpg', tag='Free 20-minute demo', h='See a system like yours, <em>running</em>',
  steps=[('Tell us your business', 'Industry, team size and what slows you down today.'),
         ('We show it working', 'A live system for your industry — screens, phone app and reports.'),
         ('You get a clear plan', 'What to build first, in stages, with a fixed quote.')],
  sub='No slides. No obligation. In English or Arabic.',
  foot='WhatsApp ' + WA + ' · ' + SITE,
  alt='Business meeting photo with the headline "See a system like yours, running" and three steps of the free 20-minute demo.',
  ig=("20 minutes. No slides. A real system, running. 💻\n\n"
      "Tell us your business, and we'll show you a live system for your industry — the screens, the phone app and the reports — then give you a clear plan for what to build first.\n\n"
      "In English or Arabic, no obligation.\n\nRequest your free 20-minute online demo on Microsoft Teams — form or WhatsApp, link in bio. Our team will confirm a time with you, Monday to Thursday."),
  ig_tags=CORE_IG + ' #ERP #HRSystem #DigitalTransformation #UAESME',
  li=("If 2027 is the year you stop running the business on spreadsheets and WhatsApp groups, start with 20 minutes.\n\n"
      "In a free Global Link demo:\n1. You tell us your business — industry, team and what slows you down today.\n"
      "2. We show a live system for your industry — screens, phone app and reports.\n"
      "3. You leave with a clear plan: what to build first, in stages, with a fixed quote.\n\n"
      "No slides, no obligation, in English or Arabic.\n\nWhatsApp +971 50 524 2292 · https://global-link.ae"),
  li_tags='#UAE #SMEs #DigitalTransformation #ERP #AbuDhabi'),
]

# v1.1 (13 Dec 2026, item 20n): Instagram now allows only 5 hashtags per post/reel (announced 18 Dec 2025),
# so every Instagram caption uses these 5 instead of the 8-10 in the rulebook. LinkedIn hashtags unchanged.
IG5 = {
    'p01': '#PayrollUAE #WPS #HRUAE #AbuDhabi #GlobalLinkAE',
    'p02': '#Payroll #WPS #Contracting #Manpower #GlobalLinkAE',
    'p03': '#AI #Timesheets #Payroll #AbuDhabi #GlobalLinkAE',
    'p04': '#أبوظبي #أنظمة_الأعمال #تحول_رقمي #AbuDhabi #GlobalLinkAE',
    'p05': '#BusinessSoftware #ERP #UAEBusiness #AbuDhabi #GlobalLinkAE',
    'p06': '#PayrollUAE #WPS #HRUAE #AbuDhabi #GlobalLinkAE',
    'p07': '#NurseryUAE #EarlyYears #EYFS #AbuDhabi #GlobalLinkAE',
    'p08': '#Attendance #Contracting #ConstructionUAE #AbuDhabi #GlobalLinkAE',
    'p09': '#أبوظبي #حضانة #تعليم_مبكر #NurseryUAE #GlobalLinkAE',
    'p10': '#WebsiteDesignUAE #WebDesign #ArabicWebsite #AbuDhabi #GlobalLinkAE',
    'p11': '#WebsiteDesignUAE #WebDesign #SEO #AbuDhabi #GlobalLinkAE',
    'p12': '#Marine #ISO9001 #QualityManagement #AbuDhabi #GlobalLinkAE',
    'p13': '#ISO9001 #QualityManagement #Compliance #AbuDhabi #GlobalLinkAE',
    'p14': '#أبوظبي #تصميم_مواقع #موقع_إلكتروني #WebsiteDesignUAE #GlobalLinkAE',
    'p15': '#UAEBusiness #BusinessSoftware #ERP #AbuDhabi #GlobalLinkAE',
    'p16': '#PayrollUAE #InternalControls #HRUAE #AbuDhabi #GlobalLinkAE',
    'p17': '#WebsiteDesignUAE #WebDesign #Portfolio #AbuDhabi #GlobalLinkAE',
    'p18': '#CleaningBusiness #FacilityManagement #FieldService #AbuDhabi #GlobalLinkAE',
    'p19': '#أبوظبي #ذكاء_اصطناعي #الرواتب #AI #GlobalLinkAE',
    'p20': '#BusinessSoftware #ERP #UAEBusiness #AbuDhabi #GlobalLinkAE',
}
for _p in POSTS: _p['ig_tags'] = IG5[_p['id']]
