# -*- coding: utf-8 -*-
"""Global Link · sales follow-up kit v1.1 (phase 2 item 16, 11 Dec 2026; v1.1 = item 20t, 14 Dec 2026: +12 segments from sets 3-4, Arabic review).
All copy in one place (EN + AR). Drafts only: nothing here has been sent to anyone.
No prospect data in this file (the repo is public). No prices except "One-page website from AED 2,500".
Placeholders: {company} {name} {service} {date} {valid_until}. Sign-off: Global Link team (20 Dec rule: Abrar is never named in Global Link material)."""

VERSION = "v1.24 · 29 Dec 2026"
SIGN_EN = "Global Link team · +971 50 524 2292 · global-link.ae"
SIGN_AR = "فريق جلوبال لينك · ‎+971 50 524 2292‎ · global-link.ae"
EMAIL_SIGN = "Kind regards,\nGlobal Link team\nGlobal Link Technology Solutions, Abu Dhabi\n+971 50 524 2292 · info@global-link.ae · global-link.ae\nOnline demos Monday to Thursday"

RULES = [
    "Send every message yourself, from your own WhatsApp or email. Nothing in this kit is automated.",
    "Only message numbers and emails the company publishes for enquiries. Landline-only rows: call or email instead.",
    "The moment someone says no, \"not interested\" or \"stop\", reply once with thanks and mark the row Do not contact. Never send the next step of the sequence.",
    "Maximum four touches per company per sequence (day 0, 2, 5, 10). After day 10 with no reply, mark Not interested and wait at least 3 months.",
    "Best sending times (UAE): Monday to Friday 9:30–12:00 and 16:00–18:00. Avoid Friday 12:00–14:30, weekends, and Ramadan evenings.",
    "Write in the language they used. If they reply in Arabic, continue in Arabic.",
    "No client names in cold messages. Named proof (UEC, CKA Connect, Eastwinds, LumiTech, Al Ain Community Center) only in demos and proposals.",
    "No prices in messages except \"One-page website from AED 2,500\". Systems always get a fixed quote after the demo.",
    "Log every touch in the target-list xlsx: status, date and the reply / next step.",
]

# Status flow used by the target-list xlsx files (items 6 and 11).
STATUS_FLOW = [
    ("Not contacted", "Row researched, nothing sent yet."),
    ("Contacted", "Day-0 message sent. Start sequence A."),
    ("Replied", "Any reply that is not a no. Answer within 1 working hour; aim for a demo date."),
    ("Demo booked", "The Global Link support team has scheduled the Teams call (private Bookings link or Teams invitation from Abrar's calendar, Monday to Thursday 10:00–15:00; see the enquiry-to-meeting SOP). Confirmation and reminder come from the SOP messages."),
    ("Proposal", "Proposal sent after the demo. Start sequence B."),
    ("Won", "Signed and first payment received. Kick-off within 2 working days."),
    ("Not interested", "No reply after day 10, or \"not now\". Check again after 3 months."),
    ("Do not contact", "They said no or asked to stop. Never message again."),
]

# ---------------------------------------------------------------- segments
# topic = what the first message was about (used inside day-2 and day-10 messages)
# d5 = segment-specific day-5 message (gives something useful, asks one easy question)
SEG = [
    dict(key="nurseries", set="Set 1 (item 6)", en="Nurseries", ar="الحضانات",
         topic_en="the nursery system (attendance, parent app, fees and payroll)",
         topic_ar="نظام إدارة الحضانة (الحضور وتطبيق أولياء الأمور والرسوم والرواتب)",
         d5_en="I made a short screen video that shows a nursery morning in our system: children checked in, the parent app updated with a photo, and the fee reminder going out on its own. Shall I send it here? It takes under a minute to watch. I'll also attach a two-page sheet with straight answers to the questions nursery owners ask us most about the platform.",
         d5_ar="أعددتُ فيديو قصيراً يعرض صباحاً في الحضانة على نظامنا: تسجيل حضور الأطفال، وتحديث تطبيق أولياء الأمور بصورة، وإرسال تذكير الرسوم تلقائياً. هل أرسله لكم هنا؟ مدته أقل من دقيقة. وسأرفق لكم أيضاً ورقة من صفحتين تجيب بوضوح عن أكثر الأسئلة التي يطرحها علينا أصحاب الحضانات حول المنصة.",
         mail_subj="A one-minute look at a nursery morning in our system",
         demo="Parent app (photos, daily report, fee statement) → morning attendance and pick-up → fees and reminders → staff payroll with the WPS file. Start with the nursery admin time calculator (offline HTML, EN / AR): type in THEIR children, nursery days and minutes per report, notice, invoice and observation — an estimate from their own numbers, never a quote. Show the SAMPLE nursery screens (nurseries landing page: dashboard, parent app, class tablet, staff policies); CKA Connect may be named as built by Global Link, but show no real CKA screen and quote no CKA figures.",
         tpl="SYS-NURSERY (+ SYS-APP, CARE)"),
    dict(key="contracting", set="Set 1 (item 6)", en="Contracting companies", ar="شركات المقاولات",
         topic_en="site attendance, AI timesheet reading and WPS payroll",
         topic_ar="حضور المواقع وقراءة كشوف الدوام بالذكاء الاصطناعي ورواتب نظام حماية الأجور",
         d5_en="A quick offer: send me a photo of one handwritten site timesheet (cover the names if you like) and I'll send back, the same day, exactly what our AI reads from it — hours, overtime and anything it flags. No cost and no commitment. I'll also attach a two-page sheet with straight answers to the questions companies ask us most about AI timesheet reading.",
         d5_ar="عرض سريع: أرسلوا لي صورة لكشف دوام واحد مكتوب بخط اليد من أحد المواقع (يمكنكم إخفاء الأسماء)، وسأرسل لكم في اليوم نفسه ما يقرؤه الذكاء الاصطناعي منه بالضبط: الساعات والعمل الإضافي وأي ملاحظات. دون أي تكلفة أو التزام. وسأرفق لكم أيضاً ورقة من صفحتين تجيب بوضوح عن أكثر الأسئلة التي تطرحها علينا الشركات حول قراءة كشوف الدوام بالذكاء الاصطناعي.",
         mail_subj="Send us one site timesheet — we'll show you what the AI reads",
         demo="Photo of a handwritten timesheet → AI reading with flags (over 10 h, unclear, missing) → payroll run → WPS file → bilingual payslip on the phone. Start with the payroll time calculator (offline HTML, EN / AR): type in THEIR workers, sheets and minutes — an estimate from their own numbers, never a quote. Show the SAMPLE screens (contracting / manpower landing pages, AI timesheet-pack drafts); name UEC only as 'in daily use' — no real UEC screen, no UEC figures.",
         tpl="SYS-HR + AI-DOC (+ SYS-APP)"),
    dict(key="manpower", set="Set 1 (item 6)", en="Manpower supply companies", ar="شركات توريد العمالة",
         topic_en="AI timesheet reading, client sheets, invoices and WPS payroll",
         topic_ar="قراءة كشوف الدوام بالذكاء الاصطناعي وكشوف العملاء والفواتير ورواتب نظام حماية الأجور",
         d5_en="A quick offer: send me a photo of one client-site timesheet (names hidden is fine) and I'll send back, the same day, what our AI reads from it and how it fills the client sheet, the invoice hours and the payroll hours in one step. No cost and no commitment. I'll also attach a two-page sheet with straight answers to the questions companies ask us most about AI timesheet reading.",
         d5_ar="عرض سريع: أرسلوا لي صورة لكشف دوام واحد من موقع أحد العملاء (لا مانع من إخفاء الأسماء)، وسأرسل لكم في اليوم نفسه ما يقرؤه الذكاء الاصطناعي منه وكيف يملأ كشف العميل وساعات الفاتورة وساعات الرواتب في خطوة واحدة. دون أي تكلفة أو التزام. وسأرفق لكم أيضاً ورقة من صفحتين تجيب بوضوح عن أكثر الأسئلة التي تطرحها علينا الشركات حول قراءة كشوف الدوام بالذكاء الاصطناعي.",
         mail_subj="One timesheet in, client sheet + invoice + payroll hours out",
         demo="Client-site timesheet photo → AI reading → client sheet and invoice hours → payroll and WPS file. Start with the payroll time calculator (offline HTML, EN / AR): type in THEIR workers, sheets and minutes — an estimate from their own numbers, never a quote. This is the flow in daily use at UEC — name UEC only as 'in daily use' and quote no UEC figures (headcount, payroll time); show the sample screens.",
         tpl="SYS-HR + AI-DOC (+ SYS-CPORTAL)"),
    dict(key="it", set="Set 1 (item 6)", en="IT companies (customers and partners)", ar="شركات تقنية المعلومات (عملاء وشركاء)",
         topic_en="an AMC and service portal for your team, and a referral partnership",
         topic_ar="بوابة لعقود الصيانة وطلبات الخدمة لفريقكم، وشراكة إحالة",
         d5_en="One practical idea: many of your clients ask for HR, payroll or a bilingual portal, which is outside what most IT companies build. We can be your software partner for those requests — you keep the client relationship, we build and support the system, and we pay a referral fee for every signed project. Would a 20-minute call to compare notes be useful?",
         d5_ar="فكرة عملية: كثير من عملائكم يطلبون أنظمة للموارد البشرية والرواتب أو بوابات ثنائية اللغة، وهي خارج ما تبنيه معظم شركات تقنية المعلومات. يمكننا أن نكون شريككم البرمجي لهذه الطلبات: تبقى العلاقة مع العميل لديكم، ونحن نبني النظام وندعمه، وندفع عمولة إحالة عن كل مشروع يتم توقيعه. هل تفيدكم مكالمة لمدة 20 دقيقة لتبادل الأفكار؟",
         mail_subj="A software partner for the requests your clients bring you",
         demo="AMC contracts → service tickets with client portal → invoicing and VAT reports. Then the partner model (who sells, who builds, who supports, referral fee). Use the IT desk sample screens.",
         tpl="SYS-OPS (+ SYS-CPORTAL) · partner terms per claude/referral-partners.md"),
    dict(key="clinics", set="Set 2 (item 11)", en="Clinics & medical centres", ar="العيادات والمراكز الطبية",
         topic_en="staff rotas, licence reminders, WPS payroll and the clinic website",
         topic_ar="جداول المناوبات وتنبيهات التراخيص ورواتب نظام حماية الأجور وموقع العيادة",
         d5_en="Something you might find useful: I can send you two screens — a sample clinic website with online appointment requests in English and Arabic, and the staff screen that warns 60 days before a licence, visa or Emirates ID expires. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين، الأولى موقع نموذجي لعيادة مع طلب المواعيد عبر الإنترنت بالعربية والإنجليزية، والثانية شاشة الموظفين التي تنبّه قبل 60 يوماً من انتهاء الترخيص أو الإقامة أو الهوية الإماراتية. هل أشاركها معكم هنا؟",
         mail_subj="Two screens for {company}: appointment website and licence reminders",
         demo="Staff rota and attendance → licence / visa / Emirates ID expiry reminders → payroll with WPS → sample clinic website (Meadowcare demo) with appointment requests.",
         tpl="SYS-HR + SYS-BOOK + WEB-BUSINESS"),
    dict(key="cleaning", set="Set 2 (item 11)", en="Cleaning & facility management", ar="التنظيف وإدارة المرافق",
         topic_en="AI timesheet reading and WPS payroll for site staff",
         topic_ar="قراءة كشوف الدوام بالذكاء الاصطناعي ورواتب نظام حماية الأجور لموظفي المواقع",
         d5_en="A quick offer: send me a photo of one handwritten site timesheet (cover the names if you like) and I'll send back, the same day, what our AI reads from it — hours per person, overtime and the lines it flags for checking. No cost and no commitment. I'll also attach a two-page sheet with straight answers to the questions companies ask us most about AI timesheet reading.",
         d5_ar="عرض سريع: أرسلوا لي صورة لكشف دوام واحد مكتوب بخط اليد من أحد المواقع (يمكنكم إخفاء الأسماء)، وسأرسل لكم في اليوم نفسه ما يقرؤه الذكاء الاصطناعي منه: ساعات كل موظف والعمل الإضافي والأسطر التي تحتاج إلى مراجعة. دون أي تكلفة أو التزام. وسأرفق لكم أيضاً ورقة من صفحتين تجيب بوضوح عن أكثر الأسئلة التي تطرحها علينا الشركات حول قراءة كشوف الدوام بالذكاء الاصطناعي.",
         mail_subj="Send us one site timesheet — we'll show you what the AI reads",
         demo="Weekly site timesheet photo → AI reading with flags → payroll and WPS file → site/team schedule and job sheets (cleaning ops sample). Start with the payroll time calculator (offline HTML, EN / AR): type in THEIR workers, sheets and minutes — an estimate from their own numbers, never a quote.",
         tpl="SYS-HR + AI-DOC (+ SYS-OPS)"),
    dict(key="realestate", set="Set 2 (item 11)", en="Real-estate brokers & property managers", ar="الوساطة العقارية وإدارة العقارات",
         topic_en="a listings website and a portal for leads, tenancies and rent reminders",
         topic_ar="موقع لعرض العقارات وبوابة للعملاء المحتملين وعقود الإيجار وتذكيرات الإيجار",
         d5_en="Something you might find useful: I can send you a few screens of a sample property website (listings, filters and enquiry form in English and Arabic) and the portal screen that lists every cheque and rent due date with automatic reminders. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم بعض الشاشات من موقع عقاري نموذجي (قائمة العقارات والتصفية ونموذج الاستفسار بالعربية والإنجليزية)، وشاشة البوابة التي تعرض كل شيك وموعد استحقاق الإيجار مع تذكيرات تلقائية. هل أشاركها معكم هنا؟",
         mail_subj="A sample property website and rent-reminder screen for {company}",
         demo="Sample property website (Keystone Bay demo) → enquiry lands in the portal as a lead → tenancy, cheques and rent due dates → automatic reminders.",
         tpl="SYS-PROPERTY + WEB-BUSINESS"),
    dict(key="schools", set="Set 2 (item 11)", en="Schools & training centres", ar="المدارس ومراكز التدريب",
         topic_en="registrations, attendance, fees, certificates and the student app",
         topic_ar="التسجيل والحضور والرسوم والشهادات وتطبيق الطلاب",
         d5_en="Something you might find useful: I can send you a short walk-through in screens — a student registers, attends the course, pays the fee with a reminder, and receives the certificate — all in one bilingual system. Shall I share it here? I'll also attach a two-page sheet with straight answers to the questions training centres and schools ask us most before they move enrolment, attendance, fees and certificates into one system.",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم جولة قصيرة بالشاشات: يسجّل الطالب، ويحضر الدورة، ويدفع الرسوم مع تذكير، ثم يستلم الشهادة، وكل ذلك في نظام واحد ثنائي اللغة. هل أشاركها معكم هنا؟ وسأرفق لكم أيضاً ورقة من صفحتين تجيب بوضوح عن أكثر الأسئلة التي تطرحها علينا مراكز التدريب والمدارس قبل نقل التسجيل والحضور والرسوم والشهادات إلى نظام واحد.",
         mail_subj="Registration to certificate in one system — a short walk-through",
         demo="Registration form → class attendance → fees, invoices and reminders → certificate → student/parent app; then staff HR and payroll.",
         tpl="SYS-TRAINING (+ SYS-APP, WEB-BUSINESS)"),
    dict(key="restaurants", set="Set 2 (item 11)", en="Restaurants & cafés", ar="المطاعم والمقاهي",
         topic_en="staff rotas across outlets, WPS payroll and AI reading of supplier invoices",
         topic_ar="جداول الموظفين في الفروع ورواتب نظام حماية الأجور وقراءة فواتير الموردين بالذكاء الاصطناعي",
         d5_en="A quick offer: send me a photo of one supplier invoice (you can cover the prices) and I'll send back, the same day, what our AI reads from it — supplier, items, quantities and totals — ready for your accounts without typing. No cost and no commitment.",
         d5_ar="عرض سريع: أرسلوا لي صورة لفاتورة واحدة من أحد الموردين (يمكنكم إخفاء الأسعار)، وسأرسل لكم في اليوم نفسه ما يقرؤه الذكاء الاصطناعي منها: اسم المورد والأصناف والكميات والإجماليات، جاهزة لحساباتكم دون إدخال يدوي. دون أي تكلفة أو التزام.",
         mail_subj="Send us one supplier invoice — we'll show you what the AI reads",
         demo="Staff rota per outlet → attendance → health card / visa expiry reminders → payroll with WPS → AI reading of a supplier invoice. Optional: sample restaurant website (Saffron & Salt demo).",
         tpl="SYS-HR + AI-DOC (+ WEB-BUSINESS)"),
    dict(key="trading", set="Set 2 (item 11)", en="Trading companies", ar="الشركات التجارية",
         topic_en="quotations, delivery notes, invoices and stock in one system, with AI reading of supplier documents",
         topic_ar="عروض الأسعار وإشعارات التسليم والفواتير والمخزون في نظام واحد، مع قراءة مستندات الموردين بالذكاء الاصطناعي",
         d5_en="Two things that may help: first, send me a photo of one supplier invoice or purchase order and I'll show you, the same day, what our AI reads from it. Second, with UAE e-invoicing being phased in, we offer a short e-invoicing readiness check of your current invoicing. Would either be useful?",
         d5_ar="أمران قد يفيدانكم: أولاً، أرسلوا لي صورة لفاتورة مورد أو أمر شراء، وسأريكم في اليوم نفسه ما يقرؤه الذكاء الاصطناعي منها. ثانياً، مع التطبيق التدريجي للفوترة الإلكترونية في الإمارات، نقدّم فحصاً قصيراً لجاهزية نظام الفوترة الحالي لديكم. هل يفيدكم أيّ منهما؟",
         mail_subj="Supplier invoice reading and an e-invoicing readiness check",
         demo="Quotation → delivery note → invoice with VAT → stock movement; AI reading of a supplier invoice / PO into a purchase entry. Then the e-invoicing readiness check.",
         tpl="SYS-OPS or SYS-STOCK + AI-DOC + EINV-CHECK"),
]

# ---------------------------------------------------------------- v1.1 (14 Dec 2026): sets 3 + 4 (items 20d / 20j)
# Topics and demo paths follow the first messages in src/target-lists-3/messages.md and src/target-lists-4/messages.md
# and the features on the set-3 / set-4 landing pages. Demo screens = the rendered SAMPLE screens of src/industry-lp-3 / -4.
SEG += [
    dict(key="garages", set="Set 3 (item 20d)", en="Auto garages & service workshops", ar="الكراجات ومراكز صيانة السيارات",
         topic_en="the workshop system (job cards with photos, WhatsApp approvals, parts, technician hours and VAT invoices)",
         topic_ar="نظام الورشة (بطاقات العمل مع الصور، وموافقات العملاء عبر واتساب، وقطع الغيار، وساعات الفنيين، والفواتير الضريبية)",
         d5_en="Something you might find useful: I can send you three sample screens — a job card with the check-in photos, the WhatsApp message a customer receives to approve extra work, and the profit per car after parts and technician hours. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم ثلاث شاشات نموذجية: بطاقة عمل مع صور استلام السيارة، ورسالة واتساب التي تصل العميل للموافقة على الأعمال الإضافية، وربح كل سيارة بعد احتساب قطع الغيار وساعات الفنيين. هل أشاركها معكم هنا؟",
         mail_subj="Three workshop screens for {company}: job card, WhatsApp approval, profit per car",
         demo="Job card with check-in photos → extra work sent to the customer and approved on WhatsApp → parts and technician hours per job → VAT invoice and service reminder. Use the set-3 garage sample screens.",
         tpl="SYS-OPS + SYS-BOOK (+ WEB-BUSINESS)"),
    dict(key="fitout", set="Set 3 (item 20d)", en="Interior fit-out companies", ar="شركات التصميم الداخلي والتشطيبات",
         topic_en="the project system (BOQ and variations, site diary, snagging and handover, purchasing and progress billing)",
         topic_ar="نظام إدارة المشاريع (جداول الكميات والأوامر التغييرية، ويومية الموقع، وقوائم الملاحظات والتسليم، والمشتريات، والفوترة المرحلية)",
         d5_en="Something you might find useful: I can send you two sample screens — the daily site diary with photos, and the snag list that turns into the handover report for the client. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين نموذجيتين: يومية الموقع مع الصور، وقائمة الملاحظات التي تتحول إلى تقرير التسليم للعميل. هل أشاركهما معكم هنا؟",
         mail_subj="From site diary to handover report — two screens for {company}",
         demo="BOQ and approved variations → daily site diary with photos → snag list → handover report; then purchasing against the BOQ and progress billing with retention. Use the set-3 fit-out sample screens.",
         tpl="SYS-OPS (+ SYS-APP)"),
    dict(key="events", set="Set 3 (item 20d)", en="Events & exhibition companies", ar="شركات تنظيم الفعاليات والمعارض",
         topic_en="the events system (quotes and budgets, run sheets, crew app, suppliers and equipment)",
         topic_ar="نظام إدارة الفعاليات (عروض الأسعار والميزانيات، وجداول التشغيل، وتطبيق الطاقم، والموردين، والمعدات)",
         d5_en="Something you might find useful: I can send you two sample screens — one event's budget against actual cost, and the run sheet your crew and freelancers see on their phones. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين نموذجيتين: ميزانية فعالية واحدة مقارنةً بالتكلفة الفعلية، وجدول التشغيل الذي يراه الطاقم والمتعاونون على هواتفهم. هل أشاركهما معكم هنا؟",
         mail_subj="Budget against actual and the crew run sheet — two screens for {company}",
         demo="Quote and budget per event → run sheet on the crew phone app → supplier bookings and equipment out / back → invoice and budget against actual. Use the set-3 events sample screens.",
         tpl="SYS-OPS (+ SYS-APP)"),
    dict(key="security", set="Set 3 (item 20d)", en="Security services companies", ar="شركات خدمات الأمن والحراسة",
         topic_en="guard rosters, phone check-in at the post, patrol checkpoints and WPS payroll",
         topic_ar="جداول مناوبات الحراس، وتسجيل الحضور بالهاتف في موقع الحراسة، ونقاط تفتيش الدوريات، ورواتب نظام حماية الأجور",
         d5_en="A quick offer: send me a photo of one handwritten guard attendance sheet (cover the names if you like) and I'll send back, the same day, what our AI reads from it — hours per guard per site, overtime and the lines it flags for checking. No cost and no commitment. I'll also attach a two-page sheet with straight answers to the questions companies ask us most about AI timesheet reading.",
         d5_ar="عرض سريع: أرسلوا لي صورة لكشف حضور واحد للحراس مكتوب بخط اليد (يمكنكم إخفاء الأسماء)، وسأرسل لكم في اليوم نفسه ما يقرؤه الذكاء الاصطناعي منه: ساعات كل حارس في كل موقع، والعمل الإضافي، والأسطر التي تحتاج إلى مراجعة. دون أي تكلفة أو التزام. وسأرفق لكم أيضاً ورقة من صفحتين تجيب بوضوح عن أكثر الأسئلة التي تطرحها علينا الشركات حول قراءة كشوف الدوام بالذكاء الاصطناعي.",
         mail_subj="Send us one guard attendance sheet — we'll show you what the AI reads",
         demo="Roster by site → phone check-in at the post and patrol checkpoints → incident report with photos → licence expiry alerts → payroll with the WPS file. Use the set-3 security sample screens.",
         tpl="SYS-HR + AI-DOC (+ SYS-APP)"),
    dict(key="laundry", set="Set 3 (item 20d)", en="Laundry & dry cleaning", ar="المغاسل وخدمات التنظيف الجاف",
         topic_en="the laundry system (item tagging, pickup and delivery, WhatsApp ready messages and corporate accounts)",
         topic_ar="نظام المغسلة (ترقيم القطع، والاستلام والتوصيل، ورسائل واتساب عند جاهزية الطلب، وحسابات الشركات)",
         d5_en="Something you might find useful: I can send you two sample screens — an order with tagged items and the WhatsApp message the customer receives when it is ready, and a monthly statement for a corporate linen account. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين نموذجيتين: طلب بقطع مرقّمة مع رسالة واتساب التي تصل العميل عند جاهزيته، وكشف حساب شهري لعميل من الشركات (المفارش والبياضات). هل أشاركهما معكم هنا؟",
         mail_subj="Order ready on WhatsApp and a corporate statement — two screens for {company}",
         demo="Order with tagged items → pickup and delivery run → WhatsApp \"ready\" message → prices per piece / per kilo and monthly plans → corporate linen statement. Use the set-3 laundry sample screens.",
         tpl="SYS-OPS + SYS-BOOK (+ WEB-BUSINESS)"),
    dict(key="carrental", set="Set 3 (item 20d)", en="Car rental companies", ar="شركات تأجير السيارات",
         topic_en="the rental system (digital contracts, check-out and return photos, fines and Salik matching, and fleet maintenance)",
         topic_ar="نظام التأجير (العقود الرقمية، وصور التسليم والإرجاع، ومطابقة المخالفات وسالك، وصيانة الأسطول)",
         d5_en="Something you might find useful: I can send you two sample screens — the check-out and return photos side by side for one contract, and the list of traffic fines and Salik charges matched to the right contract and customer. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين نموذجيتين: صور تسليم السيارة وإرجاعها جنباً إلى جنب لعقد واحد، وقائمة المخالفات المرورية ورسوم سالك مطابَقةً مع العقد والعميل الصحيحين. هل أشاركهما معكم هنا؟",
         mail_subj="Fines and Salik matched to contracts — two screens for {company}",
         demo="Booking → digital contract with check-out photos → return photos and damage check → fines and Salik matched to the contract → deposit refund; then fleet maintenance reminders and the booking website. Use the set-3 car-rental sample screens.",
         tpl="SYS-OPS + SYS-BOOK (+ WEB-BUSINESS)"),
    dict(key="mep", set="Set 4 (item 20j)", en="AC & MEP maintenance companies", ar="شركات صيانة التكييف والأعمال الكهروميكانيكية",
         topic_en="the maintenance system (work orders, AMC contracts with planned visits, the technician app and service reports)",
         topic_ar="نظام الصيانة (أوامر العمل، وعقود الصيانة السنوية مع الزيارات المجدولة، وتطبيق الفنيين، وتقارير الخدمة)",
         d5_en="Something you might find useful: I can send you two sample screens — an AMC contract that creates its planned maintenance visits for the whole year automatically, and the service report with before/after photos and the customer's signature. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين نموذجيتين: عقد صيانة سنوي ينشئ زيارات الصيانة المجدولة للسنة كاملة تلقائياً، وتقرير الخدمة مع صور قبل العمل وبعده وتوقيع العميل. هل أشاركهما معكم هنا؟",
         mail_subj="AMC visits planned automatically — two screens for {company}",
         demo="AMC contract → planned maintenance work orders created automatically → technician app (photos before / after, customer signature) → asset history and spare parts per van → invoice and AMC renewal reminder. Use the set-4 AC & MEP sample screens.",
         tpl="SYS-OPS (+ SYS-APP, SYS-CPORTAL)"),
    dict(key="pest", set="Set 4 (item 20j)", en="Pest control companies", ar="شركات مكافحة الآفات",
         topic_en="the pest control system (scheduling, the technician app with bait-station checks, service reports and chemicals by batch)",
         topic_ar="نظام مكافحة الآفات (جدولة الزيارات، وتطبيق الفنيين مع فحص محطات الطُّعوم، وتقارير الخدمة، وتتبع المواد الكيميائية حسب الدفعة)",
         d5_en="Something you might find useful: I can send you a sample service report — the one your customer would receive by email after each visit, with bait-station checks, photos and the chemicals used by batch. Restaurants and food businesses find it handy for their inspections. Shall I share it here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم تقرير خدمة نموذجياً، وهو التقرير الذي يصل عميلكم بالبريد الإلكتروني بعد كل زيارة، ويتضمن فحص محطات الطُّعوم والصور والمواد الكيميائية المستخدمة حسب الدفعة. وتجده المطاعم ومنشآت الأغذية مفيداً عند التفتيش. هل أشاركه معكم هنا؟",
         mail_subj="The service report your customers receive after every visit — a sample for {company}",
         demo="Contract and visit schedule → technician app (bait-station checks, photos, chemicals by batch from van stock) → service report emailed to the customer → follow-up visit and invoice. Use the set-4 pest-control sample screens.",
         tpl="SYS-OPS (+ SYS-APP)"),
    dict(key="travel", set="Set 4 (item 20j)", en="Travel agencies", ar="وكالات السفر والسياحة",
         topic_en="the travel agency system (enquiries and quotes, bookings, visa files, supplier cost and margin, and corporate accounts)",
         topic_ar="نظام وكالة السفر (الاستفسارات وعروض الأسعار، والحجوزات، وملفات التأشيرات، وتكلفة الموردين والهامش، وحسابات الشركات)",
         d5_en="A quick offer: send me one supplier invoice or booking confirmation (please cover the passenger names) and I'll send back, the same day, what our AI reads from it — supplier, reference, dates and cost — and how the margin for that booking is worked out. No cost and no commitment.",
         d5_ar="عرض سريع: أرسلوا لي فاتورة مورد واحدة أو تأكيد حجز واحد (يرجى إخفاء أسماء المسافرين)، وسأرسل لكم في اليوم نفسه ما يقرؤه الذكاء الاصطناعي منها: المورد والمرجع والتواريخ والتكلفة، وكيف يُحتسب هامش الربح لهذا الحجز. دون أي تكلفة أو التزام.",
         mail_subj="Send us one supplier invoice — we'll show you the margin per booking",
         demo="Enquiry → quote → booking with supplier cost → AI reading of the supplier invoice → customer payments and balance → margin per booking; then corporate accounts and visa files. Use the set-4 travel sample screens.",
         tpl="SYS-OPS + AI-DOC (+ WEB-BUSINESS)"),
    dict(key="pharmacy", set="Set 4 (item 20j)", en="Pharmacies (independent groups)", ar="الصيدليات (المجموعات المستقلة)",
         topic_en="a back-office system next to your licensed pharmacy system (stock by batch and expiry, purchasing, branch transfers and insurance claim tracking)",
         topic_ar="نظام للعمليات المساندة يعمل إلى جانب نظام الصيدلية المرخّص لديكم (المخزون حسب الدفعة وتاريخ الانتهاء، والمشتريات، والتحويل بين الفروع، ومتابعة مطالبات التأمين)",
         d5_en="Something you might find useful: I can send you two sample screens — the items expiring in the next 90 days across all branches, and the suggested transfers that move slow stock to the branch that sells it. Dispensing and e-prescriptions stay in your licensed system. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين نموذجيتين: الأصناف التي تنتهي صلاحيتها خلال الأيام التسعين القادمة في جميع الفروع، والتحويلات المقترحة التي تنقل المخزون بطيء الحركة إلى الفرع الذي يبيعه. ويبقى صرف الأدوية والوصفات الإلكترونية في نظامكم المرخّص. هل أشاركهما معكم هنا؟",
         mail_subj="Expiry across branches and suggested transfers — two screens for {company}",
         demo="Stock by batch and expiry across branches → suggested purchasing → branch transfers → insurance claim tracking → WhatsApp / website delivery orders. Say clearly that dispensing and e-prescriptions stay in the pharmacy's licensed system. Use the set-4 pharmacy sample screens.",
         tpl="SYS-STOCK (+ WEB-SHOP)"),
    dict(key="printing", set="Set 4 (item 20j)", en="Printing & signage companies", ar="شركات الطباعة واللافتات",
         topic_en="the print and signage system (quotes, online artwork approval, production board, installation app and job costing)",
         topic_ar="نظام الطباعة واللافتات (عروض الأسعار، واعتماد التصاميم عبر الإنترنت، ولوحة الإنتاج، وتطبيق التركيب، وتكلفة كل عمل)",
         d5_en="Something you might find useful: I can send you two sample screens — the page where your customer approves the artwork proof online (so nothing is printed before a written OK), and the cost and profit of one finished job. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين نموذجيتين: الصفحة التي يعتمد منها عميلكم نموذج التصميم عبر الإنترنت (فلا يُطبع شيء قبل موافقة مكتوبة)، وتكلفة عمل منجز وربحه. هل أشاركهما معكم هنا؟",
         mail_subj="Online artwork approval and job costing — two screens for {company}",
         demo="Quote → artwork proof approved online by the customer → production board → installation app with photos and sign-off → job costing and invoice. Use the set-4 printing & signage sample screens.",
         tpl="SYS-OPS (+ SYS-CPORTAL)"),
    dict(key="accounting", set="Set 4 (item 20j)", en="Accounting & audit firms", ar="مكاتب المحاسبة والتدقيق",
         topic_en="the practice system (clients and engagements, VAT and corporate tax deadlines, a client document portal, timesheets and sign-off)",
         topic_ar="نظام إدارة المكتب (العملاء والمهام، ومواعيد ضريبة القيمة المضافة وضريبة الشركات، وبوابة مستندات العملاء، وسجلات الوقت، والاعتماد)",
         d5_en="Something you might find useful: I can send you two sample screens — the deadline board that shows every client's VAT, corporate tax and payroll dates in one view, and the client portal where documents are uploaded and every access is logged. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين نموذجيتين: لوحة المواعيد التي تعرض مواعيد ضريبة القيمة المضافة وضريبة الشركات والرواتب لكل عميل في شاشة واحدة، وبوابة العملاء التي تُرفع إليها المستندات ويُسجَّل فيها كل دخول. هل أشاركهما معكم هنا؟",
         mail_subj="Every client deadline in one view — two screens for {company}",
         demo="Client and engagement → VAT / corporate tax / audit / payroll deadline board → client document portal with access log → timesheets and fees → preparer → reviewer → partner sign-off. Use the set-4 accounting sample screens.",
         tpl="SYS-CPORTAL + SYS-OPS (+ AUTO-ALERTS)"),
]
# ---------------------------------------------------------------- v1.2 (16 Dec 2026): set 5 (item 20ah)
# Topics and demo paths follow the first messages in src/target-lists-5/messages.md and the features on the
# set-5 landing pages. Demo screens = the rendered SAMPLE screens of src/industry-lp-5 (invented companies / people).
SEG += [
    dict(key="engineering", set="Set 5 (item 20ah)", en="Engineering & design consultancies", ar="المكاتب الاستشارية الهندسية ومكاتب التصميم",
         topic_en="the project system (timesheets per project, a drawing register with revisions and transmittals, site inspections and fees by stage)",
         topic_ar="نظام إدارة المشاريع (سجلات الوقت لكل مشروع، وسجل المخططات بإصداراتها ومذكرات الإرسال، والتفتيش الميداني، والأتعاب حسب المرحلة)",
         d5_en="Something you might find useful: I can send you two sample screens — hours against the budget for every project and stage, and a site inspection report written on the phone with photos and actions. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين نموذجيتين: الساعات مقارنةً بالميزانية لكل مشروع ومرحلة، وتقرير تفتيش ميداني يُكتب على الهاتف مع الصور والإجراءات المطلوبة. هل أشاركهما معكم هنا؟",
         mail_subj="Hours against budget and a site inspection report — two screens for {company}",
         demo="Project and stages → timesheets against budget hours → drawing register with revisions and transmittals → site inspection report with photos and RFIs → fees invoiced by stage. Use the set-5 engineering sample screens.",
         tpl="SYS-OPS (+ SYS-QMS, SYS-APP)"),
    dict(key="law", set="Set 5 (item 20ah)", en="Law firms", ar="مكاتب المحاماة",
         topic_en="the practice management system (matters, a hearings and deadlines calendar, documents by matter, timesheets, billing and a client portal)",
         topic_ar="نظام إدارة المكتب (القضايا، وتقويم الجلسات والمهل، ومستندات كل قضية، وسجلات الوقت، والفوترة، وبوابة الموكّلين)",
         d5_en="Something you might find useful: I can send you two sample screens — the matters list with every next hearing and deadline, and the phone screen where a lawyer records time and the outcome right after a hearing. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين نموذجيتين: قائمة القضايا مع الجلسة القادمة والمهلة لكل قضية، وشاشة الهاتف التي يسجّل منها المحامي الوقت ونتيجة الجلسة فور انتهائها. هل أشاركهما معكم هنا؟",
         mail_subj="Every next hearing in one list — two screens for {company}",
         demo="Matter and client → hearings and deadlines calendar with reminders → documents under the matter with access by role → time entry after a hearing → invoice or retainer statement → client portal. Practice management only: no legal advice, no court-system link. Use the set-5 law-firm sample screens.",
         tpl="SYS-CPORTAL + SYS-OPS (+ AUTO-ALERTS)"),
    dict(key="catering", set="Set 5 (item 20ah)", en="Catering companies & central kitchens", ar="شركات التموين والمطابخ المركزية",
         topic_en="the kitchen system (orders and headcounts, production sheets from recipes, stock by batch and expiry, and the driver app)",
         topic_ar="نظام المطبخ (الطلبات والأعداد، وكشوف الإنتاج من الوصفات، والمخزون حسب الدفعة وتاريخ الانتهاء، وتطبيق السائقين)",
         d5_en="Something you might find useful: I can send you two sample screens — tomorrow's production plan built from the confirmed orders and your recipes, and the driver app that records the delivery temperature and the client's signature. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين نموذجيتين: خطة إنتاج الغد المبنية على الطلبات المؤكدة ووصفاتكم، وتطبيق السائق الذي يسجّل حرارة الطعام عند التسليم وتوقيع العميل. هل أشاركهما معكم هنا؟",
         mail_subj="Tomorrow's production plan and the delivery temperature check — two screens for {company}",
         demo="Client confirms tomorrow's headcount → production sheets and ingredient lists from recipes → stock by batch and expiry with suggested purchasing → driver app with delivery temperature and signature → food safety checklists on a tablet. No certification is promised. Use the set-5 catering sample screens.",
         tpl="SYS-STOCK + SYS-OPS (+ SYS-APP)"),
    dict(key="recruitment", set="Set 5 (item 20ah)", en="Recruitment agencies", ar="وكالات التوظيف",
         topic_en="the recruitment system (job orders, AI reading of CVs, client shortlist links, interviews and placement fees)",
         topic_ar="نظام التوظيف (طلبات التوظيف، وقراءة السير الذاتية بالذكاء الاصطناعي، وروابط القوائم المختصرة للعملاء، والمقابلات، ورسوم التعيين)",
         d5_en="Something you might find useful: I can send you two sample screens — open jobs with their shortlists, and the shortlist your client opens on the phone to reply \"interview\" or \"reject\". Candidate consent is recorded in the system. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين نموذجيتين: الوظائف المفتوحة مع قوائمها المختصرة، والقائمة المختصرة التي يفتحها عميلكم على الهاتف ليرد بطلب مقابلة أو بالرفض. ويسجّل النظام موافقة كل مرشح. هل أشاركهما معكم هنا؟",
         mail_subj="Shortlists your clients answer on the phone — two screens for {company}",
         demo="Job order → CV uploaded and read by AI, checked by the consultant → shortlist link sent to the client → interview and offer → joining-documents checklist → placement fee, replacement period and invoice. Mention that candidate consent is recorded. Use the set-5 recruitment sample screens.",
         tpl="SYS-OPS + AI-DOC (+ SYS-CPORTAL)"),
    dict(key="joinery", set="Set 5 (item 20ah)", en="Furniture & joinery workshops", ar="ورش الأثاث والنجارة",
         topic_en="the workshop system (quotes from drawings, a production board by workshop stage, cutting lists, the installation app and job costing)",
         topic_ar="نظام الورشة (عروض الأسعار من المخططات، ولوحة الإنتاج حسب مرحلة الورشة، وقوائم القص، وتطبيق التركيب، وتكلفة كل عمل)",
         d5_en="Something you might find useful: I can send you two sample screens — the production board that shows every order by workshop stage, and the installation app where the client signs off on the phone with photos. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين نموذجيتين: لوحة الإنتاج التي تعرض كل طلب حسب مرحلة الورشة، وتطبيق التركيب الذي يعتمد منه العميل العمل على الهاتف مع الصور. هل أشاركهما معكم هنا؟",
         mail_subj="Every order by workshop stage — two screens for {company}",
         demo="Quote from drawings → drawings approved online by the client → production board (cutting, assembly, finishing, quality check) → materials and cutting lists → installation app with photos and sign-off → job costing against the quote and stage payments. Use the set-5 furniture & joinery sample screens.",
         tpl="SYS-OPS (+ SYS-APP, SYS-CPORTAL)"),
    dict(key="vet", set="Set 5 (item 20ah)", en="Veterinary clinics", ar="العيادات البيطرية",
         topic_en="the clinic system (appointments, pet records, WhatsApp vaccination reminders and medicine stock)",
         topic_ar="نظام العيادة (المواعيد، وسجلات الحيوانات الأليفة، وتذكيرات التطعيم عبر واتساب، ومخزون الأدوية)",
         d5_en="Something you might find useful: I can send you two sample screens — today's appointments by vet and room, and what the owner sees on the phone: the pet's record and the next vaccination reminder. Shall I share them here?",
         d5_ar="قد يفيدكم هذا: يمكنني أن أرسل لكم شاشتين نموذجيتين: مواعيد اليوم حسب الطبيب والغرفة، وما يراه صاحب الحيوان على هاتفه: سجل حيوانه الأليف وتذكير التطعيم القادم. هل أشاركهما معكم هنا؟",
         mail_subj="Today's appointments and the owner's reminder — two screens for {company}",
         demo="Online or WhatsApp booking → today's appointments by vet and room → pet record with allergies and history → treatment notes and medicine issued from stock by batch → WhatsApp vaccination reminder → invoice; grooming and boarding. Use the set-5 veterinary sample screens.",
         tpl="SYS-BOOK + SYS-STOCK (+ AUTO-ALERTS, WEB-BUSINESS)"),
]
SRC = {"Set 1": "src/target-lists", "Set 2": "src/target-lists-2", "Set 3": "src/target-lists-3", "Set 4": "src/target-lists-4", "Set 5": "src/target-lists-5"}
for _s in SEG: _s["src"] = SRC[_s["set"][:5]]

# v1.11 (24 Dec 2026, item 20bp): services first (Abrar 23 Dec 21:34) — segments whose day 5 offers sample screens of a
# custom business portal or a website also attach the company websites & business portals buyer Q&A sheet (item 20bo).
WEB_QA_FILE_EN, WEB_QA_FILE_AR = "Global-Link-Websites-and-Portals-QA-EN.pdf", "Global-Link-Websites-and-Portals-QA-AR.pdf"
WEB_QA_EN = "I'll also attach a two-page sheet with straight answers to the questions company owners ask us most about websites and business portals."
WEB_QA_AR = "وسأرفق لكم أيضاً ورقة من صفحتين تجيب بوضوح عن أكثر الأسئلة التي يطرحها علينا أصحاب الشركات حول المواقع الإلكترونية وبوابات الأعمال."
WEB_QA_SEGS = ["clinics", "realestate", "garages", "fitout", "events", "laundry", "carrental", "mep", "pest", "pharmacy",
               "printing", "accounting", "engineering", "law", "catering", "recruitment", "joinery", "vet"]
for _s in SEG:
    if _s["key"] in WEB_QA_SEGS:
        _s["d5_en"] = _s["d5_en"] + " " + WEB_QA_EN
        _s["d5_ar"] = _s["d5_ar"] + " " + WEB_QA_AR
assert sum(_s["key"] in WEB_QA_SEGS for _s in SEG) == len(WEB_QA_SEGS)

# v1.12 (24 Dec 2026, item 20bu): day 5 for the 12 segments with their own business-portal flyer (items 20bq / 20br / 20bt,
# src/portal-flyers/dist, A4 English front + Arabic back) attaches that flyer too. P11 logistics has no outreach segment
# (inbound / overview only). Other industries: the portal flyers overview sheet (all 14 industries on one page since 20cc; 15 since 20dc; 16 since 20de; 17 since 20dg).
# v1.14 (25 Dec 2026, item 20ca): schools & training centres buyer Q&A sheet (item 20bz, src/schools-faq/dist, 2 A4 pages
# EN / AR). Day 5 for "Schools & training centres" attaches it; "send me the details" and the call prep use it too.
SCHOOLS_QA_EN, SCHOOLS_QA_AR = "Global-Link-Schools-and-Training-Centres-QA-EN.pdf", "Global-Link-Schools-and-Training-Centres-QA-AR.pdf"
PORTAL_FLYERS = {  # segment key -> flyer number, file in ../portal-flyers/dist
    "clinics": ("P1", "Global-Link-Portal-Flyer-P1-clinics.pdf"),
    "realestate": ("P2", "Global-Link-Portal-Flyer-P2-real-estate.pdf"),
    "mep": ("P3", "Global-Link-Portal-Flyer-P3-ac-mep-maintenance.pdf"),
    "fitout": ("P4", "Global-Link-Portal-Flyer-P4-interior-fitout.pdf"),
    "carrental": ("P5", "Global-Link-Portal-Flyer-P5-car-rental.pdf"),
    "garages": ("P6", "Global-Link-Portal-Flyer-P6-auto-garages.pdf"),
    "laundry": ("P7", "Global-Link-Portal-Flyer-P7-laundry.pdf"),
    "pest": ("P8", "Global-Link-Portal-Flyer-P8-pest-control.pdf"),
    "events": ("P9", "Global-Link-Portal-Flyer-P9-events.pdf"),
    "engineering": ("P10", "Global-Link-Portal-Flyer-P10-engineering-consultancies.pdf"),
    "trading": ("P12", "Global-Link-Portal-Flyer-P12-trading.pdf"),
    "security": ("P13", "Global-Link-Portal-Flyer-P13-security-services.pdf"),
    "schools": ("P14", "Global-Link-Portal-Flyer-P14-schools-training.pdf"),  # v1.15 (26 Dec 2026, item 20cd; flyer = item 20cc)
    "accounting": ("P15", "Global-Link-Portal-Flyer-P15-accounting-firms.pdf"),  # v1.22 (29 Dec 2026, item 20dd; flyer = item 20dc): day 5
    "law": ("P16", "Global-Link-Portal-Flyer-P16-law-firms.pdf"),  # v1.23 (29 Dec 2026, item 20df; flyer = item 20de): day 5
    "recruitment": ("P17", "Global-Link-Portal-Flyer-P17-recruitment-agencies.pdf"),  # v1.24 (29 Dec 2026, item 20dh; flyer = item 20dg): day 5
}
PORTAL_OVERVIEW_EN, PORTAL_OVERVIEW_AR = "Global-Link-Portal-Flyers-Overview-EN.pdf", "Global-Link-Portal-Flyers-Overview-AR.pdf"
FLYER_EN = "Our one-page flyer on the business portal we build for {x} is attached as well (English on one side, Arabic on the other)."
FLYER_AR = "ومرفقة أيضاً نشرة من صفحة واحدة عن بوابة الأعمال التي نبنيها {x} (بالإنجليزية على وجه وبالعربية على الوجه الآخر)."
def _lower_first(t): return t if (len(t) > 1 and t[1].isupper()) else t[0].lower() + t[1:]
def _li(t): return "لل" + t[2:] if t.startswith("ال") else "ل" + t
for _s in SEG:
    _s["attach"] = []
    if _s["key"] in ("contracting", "manpower", "cleaning", "security"): _s["attach"].append("AI timesheet reading Q&A sheet (Global-Link-AI-Timesheet-Reading-QA-EN / -AR.pdf)")
    if _s["key"] == "nurseries": _s["attach"].append("Nursery platform Q&A sheet (Global-Link-Nursery-Platform-QA-EN / -AR.pdf)")
    if _s["key"] == "schools": _s["attach"].append("Schools & training centres Q&A sheet (" + SCHOOLS_QA_EN[:-7] + "-EN / -AR.pdf) — day 5")
    if _s["key"] in WEB_QA_SEGS: _s["attach"].append("Websites & portals Q&A sheet (" + WEB_QA_FILE_EN[:-7] + "-EN / -AR.pdf)")
    if _s["key"] in PORTAL_FLYERS:
        num, fn = PORTAL_FLYERS[_s["key"]]
        _s["flyer"] = fn
        _s["d5_en"] = _s["d5_en"] + " " + FLYER_EN.replace("{x}", _lower_first(_s["en"]))
        _s["d5_ar"] = _s["d5_ar"] + " " + FLYER_AR.replace("{x}", _li(_s["ar"]))
        _s["attach"].append(f"Portal flyer {num} ({fn}, EN front + AR back)")
assert sum(_s["key"] in PORTAL_FLYERS for _s in SEG) == len(PORTAL_FLYERS)

# v1.13 (25 Dec 2026, item 20bx): company-website flyers per industry (item 20bw, src/website-flyers/dist, A4 English front +
# Arabic back; overview sheet W1-W12 per language; W13 training centres + 13-card overview since v1.20, item 20cp; W14 accounting & tax firms + 14-card overview since v1.21, item 20db). Day 5 attaches one only where a website is part of the segment's offer
# and no portal flyer is already attached: restaurants & cafés (W5, template WEB-BUSINESS) and IT companies (the overview,
# as partner material for their own clients). Segments with a matching flyer but a different day-5 offer (nurseries W1,
# contracting W2, clinics W3, real estate W4, cleaning W6, trading W10) keep it "on request" in the Attach column / call prep.
# Sequence C (inbound website enquiries) day 2 attaches the industry flyer or, for other industries, the overview.
WEBSITE_FLYERS = {  # segment key -> flyer number, file in ../website-flyers/dist
    "nurseries": ("W1", "Global-Link-Website-Flyer-W1-nurseries.pdf"),
    "contracting": ("W2", "Global-Link-Website-Flyer-W2-contracting.pdf"),
    "clinics": ("W3", "Global-Link-Website-Flyer-W3-clinics.pdf"),
    "realestate": ("W4", "Global-Link-Website-Flyer-W4-real-estate.pdf"),
    "restaurants": ("W5", "Global-Link-Website-Flyer-W5-restaurants-cafes.pdf"),
    "cleaning": ("W6", "Global-Link-Website-Flyer-W6-cleaning-facility-services.pdf"),
    "trading": ("W10", "Global-Link-Website-Flyer-W10-trading.pdf"),
    "it": ("W11", "Global-Link-Website-Flyer-W11-it-companies.pdf"),
    "schools": ("W13", "Global-Link-Website-Flyer-W13-training-centres.pdf"),  # v1.20 (27 Dec 2026, item 20cp; flyer = item 20co): on request
    "accounting": ("W14", "Global-Link-Website-Flyer-W14-accounting-tax-firms.pdf"),  # v1.21 (29 Dec 2026, item 20db; flyer = item 20da): on request
}
WEBSITE_OVERVIEW_EN, WEBSITE_OVERVIEW_AR = "Global-Link-Website-Flyers-Overview-EN.pdf", "Global-Link-Website-Flyers-Overview-AR.pdf"
WEB_FLYER_D5 = {  # segment key -> (EN line, AR line) added to day 5
    "restaurants": ("Our one-page flyer on the company websites we build for restaurants and cafés is attached as well (English on one side, Arabic on the other).",
                    "ومرفقة أيضاً نشرة من صفحة واحدة عن المواقع الإلكترونية التي نبنيها للمطاعم والمقاهي (بالإنجليزية على وجه وبالعربية على الوجه الآخر)."),
    "it": ("I'll also attach a one-page overview of the bilingual company websites we build for different industries, useful when your clients ask for a website.",
           "وسأرفق لكم أيضاً صفحة واحدة تعرض المواقع الإلكترونية ثنائية اللغة التي نبنيها للشركات في قطاعات مختلفة، وهي مفيدة عندما يطلب عملاؤكم موقعاً إلكترونياً."),
}
for _s in SEG:
    if _s["key"] in WEB_FLYER_D5:
        _en, _ar = WEB_FLYER_D5[_s["key"]]
        _s["d5_en"] = _s["d5_en"] + " " + _en
        _s["d5_ar"] = _s["d5_ar"] + " " + _ar
    if _s["key"] == "it":
        _s["attach"].append(f"Website flyers overview ({WEBSITE_OVERVIEW_EN[:-7]}-EN / -AR.pdf, their language) — day 5, for their clients")
    elif _s["key"] in WEBSITE_FLYERS:
        num, fn = WEBSITE_FLYERS[_s["key"]]
        _s["web_flyer"] = fn
        _s["attach"].append(f"Website flyer {num} ({fn}, EN front + AR back)" + (" — day 5" if _s["key"] in WEB_FLYER_D5 else " — on request, when they ask about a website"))
assert sum(_s["key"] in WEB_FLYER_D5 for _s in SEG) == len(WEB_FLYER_D5)
assert sum(_s["key"] in WEBSITE_FLYERS for _s in SEG) == len(WEBSITE_FLYERS)

# v1.16 (26 Dec 2026, item 20cf): "How a project works" sheet (item 20ce, src/project-steps/dist, 2 A4 pages EN / AR) for
# company-website and business-portal prospects: new objection "How does it work, and how long does it take?", sequence C
# day 5 attaches it, the proposal email (sequence B day 0) carries it for websites / portals, call prep, close checklist,
# Attach column of the website / portal segments. Wording only from the sheet itself (no prices, no payment %).
HOW_EN, HOW_AR = "Global-Link-How-a-Project-Works-EN.pdf", "Global-Link-How-a-Project-Works-AR.pdf"
HOW_LINE_EN = "I'm also attaching a two-page sheet that shows how a project works with us, step by step, and how long each step usually takes."
HOW_LINE_AR = "وأرفق لكم أيضاً ورقة من صفحتين توضّح كيف يسير المشروع معنا خطوة بخطوة، وكم تستغرق كل خطوة عادةً."
HOW_SEGS = WEB_QA_SEGS + ["restaurants", "it"]
for _s in SEG:
    if _s["key"] in HOW_SEGS:
        _s["attach"].append("How a project works sheet (" + HOW_EN[:-7] + "-EN / -AR.pdf, their language) — with the proposal, or when they ask how it works / how long it takes")
assert sum(_s["key"] in HOW_SEGS for _s in SEG) == len(HOW_SEGS)

# v1.17 (26 Dec 2026, item 20ci): Project start checklist "what we need from you" (item 20ch, src/project-intake/dist,
# 2 A4 pages EN / AR, tick boxes) for company-website and business-portal clients who said yes: new sequence B step
# "On the written yes" (WhatsApp EN + AR, email EN) attaches it with the service agreement and first invoice; close
# checklist (Closing, After the win) and the Attach column of the website / portal segments name it.
# Wording only from the checklist itself (no prices, no payment %, no timings, no passwords asked for).
START_EN, START_AR = "Global-Link-Project-Start-Checklist-EN.pdf", "Global-Link-Project-Start-Checklist-AR.pdf"
START_LINE_EN = "I'm also attaching a two-page checklist of what we need from you to start: tick what you can send and send it in one email or WhatsApp. Items marked \"Needed to start\" let us begin; the rest can follow while we build."
START_LINE_AR = "وأرفق لكم أيضاً قائمة من صفحتين بما نحتاجه منكم للبدء: ضعوا علامة على ما يمكنكم إرساله، وأرسلوه في بريد إلكتروني واحد أو عبر واتساب. البنود المعلَّمة بـ«مطلوب للبدء» تتيح لنا أن نبدأ، والباقي يمكن أن يصل أثناء التنفيذ."
# v1.21 (29 Dec 2026, item 20db): website flyer W14 accounting & tax firms (item 20da, Quillmark demo site) on request for accounting &
# audit firms (their day 5 = practice-system screens, unchanged); W1–W14 + the 14-card overview in sequence C day 2, send-details, call prep.
# v1.20 (27 Dec 2026, item 20cp): website flyer W13 training centres (item 20co) on request for schools & training centres;
# W1–W13 + the 13-card overview in sequence C day 2, "send me the details" and the call prep. Messages unchanged.

# v1.19 (27 Dec 2026, item 20cm): kick-off call (delivery & hand-over kit v1.2 part 0, enquiry SOP v1.10 step 9) named in the
# written-yes message — identical to the online demo kit v1.15 accept-web (KICK_WA_* / KICK_MAIL_*).
KICK_WA_EN = 'Once the first payment is received, our team will book a short kick-off call with you on Microsoft Teams.'
KICK_WA_AR = 'وبعد استلام الدفعة الأولى، سيحجز فريقنا معكم مكالمة انطلاق قصيرة عبر Microsoft Teams.'
KICK_MAIL_EN = 'Once the first payment is received, our team will book a short kick-off call with you on Microsoft Teams (30 minutes for a website, 45 minutes for a business portal), Monday to Thursday. On the call we agree the date of the test version and the one person on your side who approves each stage.'
KICK_MAIL_AR = 'وبعد استلام الدفعة الأولى، سيحجز فريقنا معكم مكالمة انطلاق قصيرة عبر Microsoft Teams (30 دقيقة للموقع الإلكتروني، و45 دقيقة لبوابة الأعمال)، من الإثنين إلى الخميس. ونتفق خلالها على موعد النسخة التجريبية والشخص الواحد من جهتكم الذي يعتمد كل مرحلة.'
START_SEGS = HOW_SEGS
for _s in SEG:
    if _s["key"] in START_SEGS:
        _s["attach"].append("Project start checklist (item 20ch, EN / AR) — after the yes")
assert sum(_s["key"] in START_SEGS for _s in SEG) == len(START_SEGS)

# ---------------------------------------------------------------- sequence A (no reply to the first message)
SEQ_A = dict(
    title_en="Sequence A · first message had no reply", title_ar="المتابعة (أ) · لم يصل رد على الرسالة الأولى",
    when="Start when the day-0 message (first-message drafts in the target-list kits) gets no reply. Stop at the first reply of any kind.",
    d0_en="Day 0 — the first message from the segment's messages.md (src/target-lists, -2, -3, -4 or -5). Status → Contacted.",
    d2_en="Good morning {company} team,\n\nJust following up on my message about {topic}. Would a free 20-minute online demo on Microsoft Teams suit you? Reply with a day that suits you (Monday to Thursday) and our team will send the invite.\n\n" + SIGN_EN,
    d2_ar="صباح الخير فريق {company}،\n\nأتابع معكم رسالتي السابقة بخصوص {topic}. هل يناسبكم عرض توضيحي مجاني عبر الإنترنت مدته 20 دقيقة على Microsoft Teams؟ أخبرونا بيوم يناسبكم (من الإثنين إلى الخميس) وسيرسل لكم فريقنا الدعوة.\n\n" + SIGN_AR,
    d5_en_wrap="Hello {company} team,\n\n{d5}\n\n" + SIGN_EN,
    d5_ar_wrap="مرحباً فريق {company}،\n\n{d5}\n\n" + SIGN_AR,
    d5_mail="Subject: {subj}\n\nDear {company} team,\n\n{d5}\n\nIf it's easier, we can show you in a free 20-minute online demo on Microsoft Teams — reply with a day that suits you (Monday to Thursday) and our team will send the invite.\n\n" + EMAIL_SIGN,
    d10_en="Hello {company} team,\n\nI don't want to fill your inbox, so this is my last message about {topic}. If the timing is better later in the year, just reply \"later\" and I'll check back in a few months. If it's not for you, no reply is needed.\n\nThank you for your time.\n" + SIGN_EN,
    d10_ar="مرحباً فريق {company}،\n\nلا أرغب في إزعاجكم بكثرة الرسائل، لذا هذه رسالتي الأخيرة بخصوص {topic}. إن كان التوقيت أنسب لاحقاً هذا العام، يكفي الرد بكلمة «لاحقاً» وسأتواصل معكم بعد بضعة أشهر. وإن لم يكن الموضوع مناسباً، فلا حاجة للرد.\n\nشكراً لوقتكم.\n" + SIGN_AR,
    d10_mail="Subject: Closing the loop — {company}\n\nDear {company} team,\n\nI've written a couple of times about {topic} and don't want to fill your inbox, so this is my last note. If the timing is better later in the year, just reply \"later\" and I'll get back in touch in a few months. If it's not a fit, no reply is needed.\n\nThank you for your time.\n\n" + EMAIL_SIGN,
)

# ---------------------------------------------------------------- sequence B (after the demo / proposal)
SEQ_B = [
    dict(day="Day 0 (same day as the demo)", goal="Thank, recap what they said, send the proposal or the date it will come. Company websites and business portals: attach the How a project works sheet (item 20ce, " + HOW_EN[:-7] + "-EN / -AR.pdf, their language) to the proposal email and add before the valid-until line: \"" + HOW_LINE_EN + "\"",
         en="Hello {name},\n\nThank you for your time today. To recap what we agreed:\n• Your main goal: {goal}\n• What we showed: {what}\n• Next step: I'll send the proposal for {service} by {date}.\n\nIf I missed anything, just reply here.\n" + SIGN_EN,
         ar="مرحباً {name}،\n\nشكراً لوقتكم اليوم. وتلخيصاً لما اتفقنا عليه:\n• هدفكم الرئيسي: {goal}\n• ما عرضناه: {what}\n• الخطوة التالية: سأرسل لكم العرض الخاص بـ{service} في موعد أقصاه {date}.\n\nإن فاتني أي شيء، يكفي الرد هنا.\n" + SIGN_AR,
         mail="Subject: Your Global Link proposal — {service}\n\nDear {name},\n\nThank you for your time today. As promised, the proposal for {service} is attached. It covers the scope we discussed, the timeline, the payment stages and what is included after go-live.\n\nThree points from our conversation:\n1. {point1}\n2. {point2}\n3. {point3}\n\nThe proposal is valid until {valid_until}. I'm happy to walk your team through it on a short call.\n\n" + EMAIL_SIGN),
    dict(day="Day 2", goal="Make it easy to ask questions; offer a short call with whoever decides.",
         en="Hello {name},\n\nDid you get a chance to look at the proposal? If it helps, I can go through it in 15 minutes on Microsoft Teams with you and whoever else will decide. Reply with a day from Monday to Thursday that suits you and our team will send the invitation.\n" + SIGN_EN,
         ar="مرحباً {name}،\n\nهل سنحت لكم الفرصة للاطلاع على العرض؟ إن كان ذلك مفيداً، يمكنني شرحه في 15 دقيقة عبر Microsoft Teams لكم ولمن سيشارك في القرار. أخبروني بيوم يناسبكم من الإثنين إلى الخميس وسيرسل لكم فريقنا الدعوة.\n" + SIGN_AR,
         mail=""),
    dict(day="Day 5", goal="Answer the likely concern before they raise it; offer proof (a screen, a reference call where the client agreed).",
         en="Hello {name},\n\nOne thing companies usually ask at this stage is {concern}. Short answer: {answer}\n\nIf it would help, I can also arrange a short call with one of our clients who uses the system every day.\n" + SIGN_EN,
         ar="مرحباً {name}،\n\nمن الأسئلة التي تطرحها الشركات عادةً في هذه المرحلة: {concern}. والإجابة باختصار: {answer}\n\nوإن كان ذلك مفيداً، يمكنني أيضاً ترتيب مكالمة قصيرة مع أحد عملائنا الذين يستخدمون النظام يومياً.\n" + SIGN_AR,
         mail=""),
    dict(day="Day 10", goal="Ask for a decision, politely; give a real reason to decide (start slot, valid-until date).",
         en="Hello {name},\n\nI'm planning our project start dates for the coming weeks. Would you like me to keep a start slot for {company}? The proposal is valid until {valid_until}. If the timing isn't right, just tell me and I'll check back later — no pressure.\n" + SIGN_EN,
         ar="مرحباً {name}،\n\nأقوم حالياً بتنظيم مواعيد بدء المشاريع للأسابيع القادمة. هل ترغبون في أن أحجز موعد بدء لـ{company}؟ العرض ساري حتى {valid_until}. وإن لم يكن التوقيت مناسباً، يكفي أن تخبروني وسأتواصل معكم لاحقاً، دون أي ضغط.\n" + SIGN_AR,
         mail="Subject: Start date for {company} — {service}\n\nDear {name},\n\nI'm planning project start dates for the coming weeks and wanted to check whether you'd like me to keep a slot for {company}. The proposal is valid until {valid_until}.\n\nIf you'd like to go ahead, reply to confirm the option you prefer and I'll send the service agreement and the first invoice. If the timing isn't right, just let me know and I'll check back later.\n\n" + EMAIL_SIGN),
    dict(day="On the written yes", goal="Thank them, send the service agreement and the first invoice the same day (payment stages as in the quote). Company websites and business portals: attach the Project start checklist (item 20ch, " + START_EN[:-7] + "-EN / -AR.pdf, their language) so the build starts without a long back-and-forth. Other offers: leave the checklist sentence out. Status → Won only when the first payment is received; then the support team books the kick-off Teams call (enquiry SOP v1.10 step 9) — the message says so (item 20cm).",
         en="Hello {name},\n\nThank you for choosing Global Link — we're glad to start on {service} for {company}. I'm sending the service agreement and the first invoice by email today. " + START_LINE_EN + " Please never send passwords in chat, WhatsApp or email. " + KICK_WA_EN + "\n" + SIGN_EN,
         ar="مرحباً {name}،\n\nشكراً لاختياركم جلوبال لينك، ويسعدنا أن نبدأ العمل على {service} لـ{company}. سأرسل لكم اتفاقية الخدمة والفاتورة الأولى بالبريد الإلكتروني اليوم. " + START_LINE_AR + " ونرجو عدم إرسال كلمات المرور في المحادثات أو واتساب أو البريد الإلكتروني. " + KICK_WA_AR + "\n" + SIGN_AR,
         mail="Subject: Welcome to Global Link — {service} for {company}\n\nDear {name},\n\nThank you for choosing Global Link. Attached are the service agreement and the first invoice for {service}, with the payment stages as in your quote.\n\n" + START_LINE_EN + " You can simply reply to this email with the files.\n\nPlease never send passwords by email or WhatsApp: if hosting is needed, we set it up, or you add us as a user.\n\n" + KICK_MAIL_EN + "\n\n" + EMAIL_SIGN),
]

# ---------------------------------------------------------------- sequence C (inbound website enquiry)
SEQ_C = [
    dict(day="Within 2 working hours (support team)", goal="Reply fast; one question only if the form did not carry it; offer the online demo.",
         en="Hello {name}, thank you for contacting Global Link about a website. To suggest the right option, could you tell us what your business does and whether you have a website today (link)? (If you used our enquiry form, we already have this.) Our one-page websites start from AED 2,500, in English and Arabic. We can also show you examples in a free 20-minute online demo on Microsoft Teams — reply with a day that suits you (Monday to Thursday) and our team will send the invite.\n" + SIGN_EN,
         ar="مرحباً {name}، شكراً لتواصلكم مع جلوبال لينك بخصوص الموقع الإلكتروني. حتى نقترح عليكم الخيار المناسب، هل يمكنكم إخبارنا بنشاط شركتكم، وهل لديكم موقع حالياً (الرابط)؟ (إن استخدمتم نموذج الاستفسار، فهذه المعلومات لدينا بالفعل.) تبدأ مواقع الصفحة الواحدة لدينا من 2,500 درهم، بالعربية والإنجليزية. ويمكننا أيضاً أن نريكم أمثلة في عرض توضيحي مجاني عبر الإنترنت مدته 20 دقيقة على Microsoft Teams، أخبرونا بيوم يناسبكم (من الإثنين إلى الخميس) وسيرسل لكم فريقنا الدعوة.\n" + SIGN_AR),
    dict(day="Day 2", goal="Show examples in their industry. Attach the website flyer for their industry (src/website-flyers W1–W14, EN front + AR back) or, for other industries, the website flyers overview in their language.",
         en="Hello {name}, here are a few sample websites we built for businesses like yours (in English and Arabic): {links}. Which style do you like most? From that I can send you a clear quote today. I'm also sending a two-page sheet with straight answers to the questions company owners ask us most about websites and business portals, and a one-page flyer with website examples for businesses like yours.\n" + SIGN_EN,
         ar="مرحباً {name}، إليكم بعض المواقع النموذجية التي صممناها لشركات مشابهة لنشاطكم (بالعربية والإنجليزية): {links}. أيّ أسلوب يعجبكم أكثر؟ وبناءً عليه أرسل لكم عرض سعر واضحاً اليوم. وأرسل لكم أيضاً ورقة من صفحتين تجيب بوضوح عن أكثر الأسئلة التي يطرحها علينا أصحاب الشركات حول المواقع الإلكترونية وبوابات الأعمال، ونشرة من صفحة واحدة فيها أمثلة لمواقع شركات مشابهة لنشاطكم.\n" + SIGN_AR),
    dict(day="Day 5", goal="Remove effort: list what we need from them. Attach the How a project works sheet (item 20ce, their language).",
         en="Hello {name}, to make it easy: all we need to start is your logo, a few photos (or we use professional images), your services list and contact details. We write the English and Arabic text with you. Most one-page websites are ready within a week. " + HOW_LINE_EN + " Shall I send the quote?\n" + SIGN_EN,
         ar="مرحباً {name}، لتسهيل الأمر: كل ما نحتاجه للبدء هو شعاركم، وبعض الصور (أو نستخدم صوراً احترافية)، وقائمة خدماتكم، وبيانات التواصل. ونكتب النصوص بالعربية والإنجليزية معكم. معظم مواقع الصفحة الواحدة تكون جاهزة خلال أسبوع. " + HOW_LINE_AR + " هل أرسل لكم عرض السعر؟\n" + SIGN_AR),
    dict(day="Day 10", goal="Close the loop politely.",
         en="Hello {name}, I'll stop following up so I don't fill your chat. Whenever you're ready for the website, just message here and we'll start within days. Thank you!\n" + SIGN_EN,
         ar="مرحباً {name}، سأتوقف عن المتابعة حتى لا أثقل عليكم بالرسائل. متى ما كنتم جاهزين للموقع، يكفي أن تراسلونا هنا وسنبدأ خلال أيام. شكراً لكم!\n" + SIGN_AR),
]

# ---------------------------------------------------------------- objections
OBJ = [
    dict(q_en="\"It's too expensive.\"", q_ar="«السعر مرتفع.»",
         a_en="That's fair to check. Two things help most companies here: first, you don't need everything on day one — we start with the stage that saves the most time (for example payroll and the WPS file) and add the rest later. Second, the price is fixed in writing before we start and paid in stages, so there are no surprises. If you tell me how many hours your team spends each month on this today, I can show you how quickly it pays for itself.",
         a_ar="من حقكم التأكد من ذلك. أمران يساعدان معظم الشركات: أولاً، لا تحتاجون إلى كل شيء من اليوم الأول، فنبدأ بالمرحلة التي توفّر أكبر قدر من الوقت (مثل الرواتب وملف نظام حماية الأجور) ونضيف الباقي لاحقاً. ثانياً، السعر ثابت ومكتوب قبل البدء ويُدفع على مراحل، فلا مفاجآت. وإذا أخبرتموني بعدد الساعات التي يقضيها فريقكم شهرياً في هذا العمل اليوم، أستطيع أن أريكم خلال كم من الوقت يغطي النظام تكلفته.",
         next_en="Ask: \"Which part costs you the most time today?\" → propose that as stage 1."),
    dict(q_en="\"We use Excel and it works.\"", q_ar="«نستخدم Excel وهو يكفينا.»",
         a_en="Excel is a good start, and we keep it where it helps — you can still export everything to Excel. The difference is that the system does the checking for you: it flags missing hours, expiring documents and unpaid invoices, keeps one version for everyone, and records who changed what. Most of our clients came from Excel when the team or the number of sites grew.",
         a_ar="برنامج Excel بداية جيدة، ونحافظ عليه حيث يفيد، إذ يمكنكم دائماً تصدير كل البيانات إلى Excel. الفرق أن النظام يقوم بالتدقيق عنكم: ينبّه إلى الساعات الناقصة والوثائق التي تقترب من الانتهاء والفواتير غير المدفوعة، ويحفظ نسخة واحدة للجميع، ويسجّل من غيّر ماذا. معظم عملائنا انتقلوا من Excel عندما كبر الفريق أو زاد عدد المواقع.",
         next_en="Ask: \"What happens when the person who keeps the sheet is on leave?\""),
    dict(q_en="\"Is our data safe?\"", q_ar="«هل بياناتنا آمنة؟»",
         a_en="Yes, and you stay in control of it. Each user signs in with their own account and sees only what their role allows. The system runs over a secure (HTTPS) connection with daily backups under the care plan. The data belongs to you: you can export it at any time, and the system can run on your own hosting if you prefer.",
         a_ar="نعم، وتبقى السيطرة عليها بأيديكم. يدخل كل مستخدم بحسابه الخاص ولا يرى إلا ما تسمح به صلاحياته. ويعمل النظام عبر اتصال آمن (HTTPS) مع نسخ احتياطية يومية ضمن خطة الرعاية. البيانات ملك لكم: يمكنكم تصديرها في أي وقت، ويمكن تشغيل النظام على استضافتكم الخاصة إن فضّلتم ذلك.",
         next_en="Confirm before saying it: backup schedule, where the server is, and whether an audit log exists in the system being sold."),
    dict(q_en="\"Does it work in Arabic?\"", q_ar="«هل يعمل باللغة العربية؟»",
         a_en="Yes. Every system and website we build is fully English and Arabic, with proper right-to-left screens. Each user chooses their language, and documents like payslips, invoices and certificates can be printed in either language or both.",
         a_ar="نعم. كل نظام وموقع نبنيه يعمل بالكامل بالعربية والإنجليزية، مع شاشات صحيحة من اليمين إلى اليسار. يختار كل مستخدم لغته، ويمكن طباعة المستندات مثل قسائم الرواتب والفواتير والشهادات بأيّ من اللغتين أو بكلتيهما.",
         next_en="Show the Arabic screen in the demo (QMS Arabic dashboard, Arabic payslip)."),
    dict(q_en="\"We already have a system.\"", q_ar="«لدينا نظام بالفعل.»",
         a_en="That's good — then you know what works and what doesn't. Many clients keep their accounting software and use us for the part it doesn't cover well, such as site timesheets, WPS payroll or a parent or customer app. We can also connect to what you have. Which part of your current system do you work around the most?",
         a_ar="هذا جيد، فأنتم تعرفون ما ينجح وما لا ينجح. كثير من عملائنا يحتفظون ببرنامج المحاسبة لديهم ويستخدموننا للجزء الذي لا يغطيه جيداً، مثل كشوف دوام المواقع أو رواتب نظام حماية الأجور أو تطبيق لأولياء الأمور أو العملاء. ويمكننا أيضاً الربط مع ما لديكم. ما الجزء من نظامكم الحالي الذي تضطرون فيه إلى حلول جانبية أكثر من غيره؟",
         next_en="Position as an add-on module or an API connection (API-LINK), not a replacement."),
    dict(q_en="\"Just send me the details.\"", q_ar="«أرسل لي التفاصيل فقط.»",
         a_en="Of course — I'll send a one-page flyer now. Since every company works a little differently, the most useful next step is a 20-minute look at your own process; then the proposal fits you instead of being general. A free 20-minute online demo on Microsoft Teams works well for this — reply with a day that suits you (Monday to Thursday) and our team will send the invite.",
         a_ar="بالتأكيد، سأرسل لكم نشرة من صفحة واحدة الآن. ولأن كل شركة تعمل بطريقة مختلفة قليلاً، فالخطوة الأنسب هي نظرة لمدة 20 دقيقة على طريقة عملكم، ليكون العرض مناسباً لكم لا عاماً. ويناسب ذلك عرض توضيحي مجاني عبر الإنترنت مدته 20 دقيقة على Microsoft Teams، أخبرونا بيوم يناسبكم (من الإثنين إلى الخميس) وسيرسل لكم فريقنا الدعوة.",
         next_en="Send the matching service flyer (item 12) and offer two concrete times. Timesheet / payroll segments: send the AI timesheet reading buyer Q&A sheet (item 20bi, EN or AR PDF) as well. Nurseries: send the nursery buyer Q&A sheet (item 20bk, EN or AR PDF). Schools & training centres: send the schools & training centres buyer Q&A sheet (item 20bz, EN or AR PDF). Websites, business portals and other custom systems: send the websites & portals buyer Q&A sheet (item 20bo, EN or AR PDF). Business portals: send the industry's portal flyer (items 20bq–20bt, 20cc, 20dc, 20de, 20dg: P1–P17) or, for an industry without one, the portal flyers overview sheet. Company websites: send the industry's website flyer (items 20bw, 20co, 20da: W1–W14) or the website flyers overview sheet (14 industries). Websites and portals, when they ask how it works or how long it takes: add the How a project works sheet (item 20ce, EN or AR PDF)."),
    dict(q_en="\"How does it work, and how long does it take?\"", q_ar="«كيف يسير العمل، وكم يستغرق؟»",
         a_en="In simple steps, all in writing. After a free 20-minute online demo on Microsoft Teams, you get a written quote within 24 hours: scope, timeline and a fixed price, paid in stages. Then we build it with you: you send your logo, photos and services, and we write the English and Arabic text together. A one-page website is ready for review within a week once we have your material, a company website takes 2–4 weeks depending on size, and a business portal usually a few weeks, built in stages so you test each stage as it lands. I can send you a two-page sheet that shows every step.",
         a_ar="بخطوات بسيطة، وكلها مكتوبة. بعد عرض توضيحي مجاني عبر الإنترنت مدته 20 دقيقة على Microsoft Teams، تحصلون على عرض سعر مكتوب خلال 24 ساعة: نطاق العمل والجدول الزمني وسعر ثابت يُدفع على مراحل. ثم نبني معكم: ترسلون شعاركم وصوركم وخدماتكم، ونكتب معكم النصوص بالعربية والإنجليزية. يكون موقع الصفحة الواحدة جاهزاً للمراجعة خلال أسبوع بعد استلام المواد، ويستغرق موقع الشركة من أسبوعين إلى أربعة أسابيع حسب حجمه، أما بوابة الأعمال فتستغرق عادةً بضعة أسابيع، وتُبنى على مراحل تختبرون كل مرحلة منها فور جاهزيتها. ويمكنني أن أرسل لكم ورقة من صفحتين توضّح كل خطوة.",
         next_en="Send the How a project works sheet (item 20ce, Global-Link-How-a-Project-Works-EN.pdf / -AR.pdf, their language), with the websites & portals buyer Q&A sheet (item 20bo) if they have not had it; then ask for a day (Monday to Thursday) for the demo. The timings must match the proposal you send."),
    dict(q_en="\"Not now — maybe next quarter.\"", q_ar="«ليس الآن، ربما في الربع القادم.»",
         a_en="Understood. Systems like this usually take a few weeks to set up, so if you'd like it running by then, it helps to see the demo now and plan calmly. If not, I'll note it and get back to you in the month you prefer — which month suits you?",
         a_ar="مفهوم. إعداد مثل هذه الأنظمة يستغرق عادةً بضعة أسابيع، فإذا رغبتم أن يكون جاهزاً بحلول ذلك الوقت، فمن المفيد مشاهدة العرض الآن والتخطيط بهدوء. وإن لم يكن ذلك مناسباً، سأدوّن ذلك وأتواصل معكم في الشهر الذي تفضّلونه. أيّ شهر يناسبكم؟",
         next_en="Log the month in the xlsx (reply / next step) and set a reminder."),
    dict(q_en="\"I need to check with the owner / manager.\"", q_ar="«يجب أن أراجع المالك / المدير.»",
         a_en="Of course. To make it easy for you, I can send a one-page summary you can forward, or we can do a short call together with them — whichever is easier. What do you think matters most to them?",
         a_ar="بالتأكيد. ولتسهيل الأمر عليكم، يمكنني أن أرسل ملخصاً من صفحة واحدة لتحويله إليه، أو نرتّب مكالمة قصيرة معه، أيّهما أسهل. برأيكم، ما الأهم بالنسبة له؟",
         next_en="Get the decision-maker into the day-2 call of sequence B."),
    dict(q_en="\"What about support after the system is live?\"", q_ar="«ماذا عن الدعم بعد تشغيل النظام؟»",
         a_en="Support is part of the plan from day one: bug fixes are free after go-live, and the monthly care plan covers hosting, daily backups, security updates and support. You talk to the same team that built your system, and you can see it working every day at our clients' offices.",
         a_ar="الدعم جزء من الخطة منذ اليوم الأول: إصلاح الأخطاء مجاني بعد التشغيل، وتغطي خطة الرعاية الشهرية الاستضافة والنسخ الاحتياطي اليومي والتحديثات الأمنية والدعم. وتتعاملون مع الفريق نفسه الذي بنى نظامكم، ويمكنكم رؤيته يعمل يومياً لدى عملائنا.",
         next_en="Use the free-fix period and care plan exactly as written in the proposal template."),
    dict(q_en="\"Can we see it working at a real company?\"", q_ar="«هل يمكننا رؤيته يعمل لدى شركة حقيقية؟»",
         a_en="Yes. In the demo I show the same systems our clients use every day, filled with sample data so no client's real information is on screen, and where a client has agreed, I can arrange a short reference call with them.",
         a_ar="نعم. في العرض التوضيحي أُريكم الأنظمة نفسها التي يستخدمها عملاؤنا يومياً، ببيانات نموذجية حتى لا تظهر أي معلومات حقيقية لعملائنا، وحيث يوافق العميل، يمكنني ترتيب مكالمة قصيرة معه للاستفسار.",
         next_en="Only offer reference calls from clients who have agreed (Abrar to confirm which)."),
]

# ---------------------------------------------------------------- discovery questions
DISC = [
    ("About the business", [
        ("How many staff do you have, and across how many sites or branches?", "كم عدد موظفيكم، وفي كم موقعاً أو فرعاً؟"),
        ("Which part of the work takes your team the most time each month?", "ما الجزء من العمل الذي يستغرق معظم وقت فريقكم كل شهر؟"),
        ("Who does this work today, and how many hours does it take?", "من يقوم بهذا العمل اليوم، وكم ساعة يستغرق؟"),
    ]),
    ("How it works today", [
        ("What do you use today — Excel, paper, another system?", "ماذا تستخدمون اليوم: Excel أم الورق أم نظاماً آخر؟"),
        ("What went wrong last month that you'd like never to happen again?", "ما المشكلة التي حدثت الشهر الماضي ولا ترغبون في تكرارها أبداً؟"),
        ("Which documents do you receive on paper or as photos (timesheets, invoices, forms)?", "ما المستندات التي تصلكم ورقياً أو كصور (كشوف دوام، فواتير، نماذج)؟"),
        ("Do your staff or customers need to use it on their phones? In Arabic, English or both?", "هل يحتاج موظفوكم أو عملاؤكم إلى استخدامه على الهاتف؟ بالعربية أم الإنجليزية أم كلتيهما؟"),
    ]),
    ("Decision and timing", [
        ("Besides you, who will be part of the decision?", "إلى جانبكم، من سيشارك في اتخاذ القرار؟"),
        ("By when would you like this running, and why then?", "متى ترغبون أن يكون النظام جاهزاً، ولماذا في هذا الموعد؟"),
        ("Have you looked at other options? What did you like or not like?", "هل اطلعتم على خيارات أخرى؟ ما الذي أعجبكم أو لم يعجبكم؟"),
        ("Is there a budget set for this, or should I propose stages?", "هل هناك ميزانية محددة لهذا، أم أقترح عليكم مراحل؟"),
        ("If the demo shows what you need, what would the next step be on your side?", "إذا أظهر العرض ما تحتاجونه، فما الخطوة التالية من جهتكم؟"),
    ]),
]

# ---------------------------------------------------------------- demo call script (20 minutes)
SCRIPT = [
    ("0–2 min", "Open", "Thank them, confirm 20 minutes, and set the agenda: \"I'll ask a few questions about how you work, show you the parts that matter to you, and then we decide together if a proposal makes sense.\"",
     "شكراً لوقتكم. خلال 20 دقيقة سأطرح بعض الأسئلة عن طريقة عملكم، ثم أعرض الأجزاء التي تهمّكم، وبعدها نقرر معاً إن كان من المناسب إعداد عرض لكم."),
    ("2–7 min", "Discover", "Ask 4–5 discovery questions (below). Write down their words for the pain and the goal — you'll repeat them in the recap and the proposal.", ""),
    ("7–15 min", "Show", "Show only 3 screens that match their pain (see \"What to show\" per segment). Start with the result (payslip, parent app, invoice), then show how it gets there. Use their example: \"So your Musaffah site sends this on Sunday…\"", ""),
    ("15–18 min", "Questions", "\"What would stop this from working for you?\" Answer objections with the answers below. Never argue; ask a question back.", ""),
    ("18–20 min", "Next step", "Agree the next step and a date: \"I'll send the proposal by {date}. Can we book 15 minutes on {date+2} with you and {decision-maker} to go through it?\" Status → Proposal, start sequence B.",
     "سأرسل لكم العرض في موعد أقصاه {date}. هل نحجز 15 دقيقة يوم {date+2} معكم ومع صاحب القرار لمراجعته معاً؟"),
]
SCRIPT_PREP = [
    "Read the company's website and the notes column in the target list (5 minutes).",
    "Pick the segment's demo path below and open the screens before the call (sample screens with invented data only — never a live client screen).",
    "Have the matching flyer (item 12) and the proposal template code ready.",
    "Timesheet / payroll segments (contracting, manpower, cleaning, security, facility): open the payroll time calculator (Global-Link-Payroll-Time-Calculator.html, works offline, EN / AR) and reload it before sharing so it shows the example numbers. Put the hours-saved estimate in the recap; no AED value unless they give an office-hour cost. Attach the buyer Q&A sheet (Global-Link-AI-Timesheet-Reading-QA-EN.pdf / -AR.pdf, their language) to the recap.",
    "Nurseries: open the nursery admin time calculator (Global-Link-Nursery-Admin-Time-Calculator.html, works offline, EN / AR) and reload it before sharing so it shows the example numbers. Put the staff-hours-saved estimate in the recap; no AED value unless they give a staff-hour cost. Attach the nursery buyer Q&A sheet (Global-Link-Nursery-Platform-QA-EN.pdf / -AR.pdf, their language) to the recap.",
    "Schools & training centres: have the schools & training centres buyer Q&A sheet (Global-Link-Schools-and-Training-Centres-QA-EN.pdf / -AR.pdf, their language) ready and attach it to the recap, with the schools & training centres portal flyer P14 (Global-Link-Portal-Flyer-P14-schools-training.pdf, English front + Arabic back). Show the SAMPLE training-institute screens from the schools & training landing page (invented students); no real client screen. If they ask about a website (training centres, institutes): website flyer W13 (Global-Link-Website-Flyer-W13-training-centres.pdf, the Talewood Training Institute sample site) — on request, never as a second flyer on day 5.",
    "Accounting & audit firms: show the set-4 accounting sample screens (invented clients) and attach the accounting firms portal flyer P15 (Global-Link-Portal-Flyer-P15-accounting-firms.pdf, English front + Arabic back) to the recap. If they ask about a website: website flyer W14 (Global-Link-Website-Flyer-W14-accounting-tax-firms.pdf, the Quillmark Accounting & Tax sample site) — on request, never on day 5. Never describe their firm as a registered tax agent or audit firm on their behalf; that is their own licence to state.",
    "Law firms & legal consultants: show the set-5 law-firm sample screens (invented firm, clients and matters) and attach the law firms portal flyer P16 (Global-Link-Portal-Flyer-P16-law-firms.pdf, English front + Arabic back) to the recap. Practice management only: no legal advice, no court-system link, and never describe their firm's licence or rights of audience on their behalf.",
    "Recruitment agencies: show the set-5 recruitment sample screens (invented agency and candidates) and attach the recruitment agencies portal flyer P17 (Global-Link-Portal-Flyer-P17-recruitment-agencies.pdf, English front + Arabic back) to the recap. Mention that candidate consent is recorded and that the consultant checks every CV the AI reads. Never promise candidate numbers or visa / work-permit processing, and never describe their licence on their behalf. Manpower supply companies are a different segment (AI timesheet reading, no P17).",
    "Websites, business portals and other custom systems (all segments not listed above): have the websites & portals buyer Q&A sheet (Global-Link-Websites-and-Portals-QA-EN.pdf / -AR.pdf, their language) ready and attach it to the recap.",
    "Business-portal segments with their own flyer (clinics, real estate, AC & MEP, fit-out, car rental, garages, laundry, pest control, events, engineering, trading, security, schools & training centres, accounting & audit firms, law firms, recruitment agencies — the Attach column in \"What to show, per segment\"): have that industry's portal flyer (src/portal-flyers, EN front + AR back) ready and attach it to the recap; any other industry: the portal flyers overview sheet (Global-Link-Portal-Flyers-Overview-EN.pdf / -AR.pdf, their language).",
    "Company websites (sequence C enquiries, restaurants, IT partners, or any segment that asks about a website): have the industry's website flyer ready (src/website-flyers W1–W14, EN front + AR back: nurseries, contracting, clinics, real estate, restaurants, cleaning, salons, gyms, logistics, trading, IT, marine, training centres, accounting & tax firms) and attach it to the recap; any other industry: the website flyers overview sheet (Global-Link-Website-Flyers-Overview-EN.pdf / -AR.pdf, their language).",
    "Company websites and business portals: have the How a project works sheet (Global-Link-How-a-Project-Works-EN.pdf / -AR.pdf, their language) ready — it answers \"how does it work / how long does it take?\" and goes with the written quote.",
    "Microsoft Teams ready: camera and screen share tested, phone on silent, notifications off, a clean browser with no other client tabs (full checklist in the online demo kit).",
]

# ---------------------------------------------------------------- quote-to-close checklist
CLOSE = [
    ("Before the proposal", [
        "Pain, goal and decision-maker written down in their own words.",
        "Scope agreed as stage 1 + later stages (no \"everything at once\").",
        "Price taken from the price list (list price first; never below the floor; discounts only for a clear reason such as paying in full or a reference).",
        "Template chosen (item 5 codes) and placeholders filled: proposal no., date, valid until (14 days), client company and contact, VAT line.",
    ]),
    ("Sending the proposal", [
        "Send within 2 working days of the demo, as PDF, by email + a short WhatsApp that it has arrived.",
        "In the email: 3 points from their own words, the start option, and the valid-until date.",
        "Company websites and business portals: attach the How a project works sheet (item 20ce, their language) to the proposal email.",
        "Status → Proposal; day-0 of sequence B sent; next touch dated in the xlsx.",
    ]),
    ("Following up", [
        "Day 2: offer a 15-minute walk-through with the decision-maker.",
        "Day 5: answer the main concern; offer a reference call only from a client who has agreed.",
        "Day 10: ask for a decision with a real start slot. After that, one check-in per month at most.",
    ]),
    ("Closing", [
        "Written yes (email or WhatsApp) to the chosen option.",
        "Service agreement and first invoice sent the same day (payment stages as in the template) — sequence B \"On the written yes\" message.",
        "Company websites and business portals: attach the Project start checklist (item 20ch, their language) to that reply.",
        "First payment received → status Won → kick-off within 2 working days: websites / portals — Abrar tells the support team \"paid — book the kick-off\"; they book the Teams call from his calendar (website 30 min, portal / system 45 min) and send kick-invite (enquiry SOP v1.10 step 9; text in the delivery & hand-over kit v1.2).",
        "Collect content and access (logo, staff list template, sample documents) before the kick-off.",
    ]),
    ("After the win", [
        "Kick-off call (agenda: delivery & hand-over kit v1.2, part 0): agree the test-version date and the one person who signs off each stage; websites / portals: go through the Project start checklist — what arrived, what is still missing. Send kick-recap the same day; new requests outside the signed quote → a separate quote, never promised on the call.",
        "Hand over the test version, then run the agreed check (for payroll: one parallel month) before go-live.",
        "At go-live: care plan start date, support contact, and ask for a short quote or reference once they're happy.",
    ]),
]

REVIEW = [
    "v1.24 (29 Dec): day 5 for recruitment agencies also attaches the business-portal flyer P17 for recruitment agencies (item 20dg, A4, English front + Arabic back; set-5 sample screens, invented agency and candidates) after the two-sample-screens offer and the Q&A sheet line; the call prep (new recruitment line + the business-portal segment list) and the \"Just send me the details\" next move (P1–P17) name it; the Attach column / Attachments sheet list it. Recruitment agencies have no website flyer: an agency asking about a website gets the website flyers overview sheet. Manpower supply companies keep their own route (AI timesheet reading, no P17). Check once: recruitment day 5 now carries three items (screens offer, Q&A sheet, flyer), like law firms. Arabic flyer line built from the same checked pattern as the other 15 segments.",
    "v1.23 (29 Dec): day 5 for law firms also attaches the business-portal flyer P16 for law firms & legal consultants (item 20de, A4, English front + Arabic back; set-5 sample screens, invented firm, clients and matters) after the two-sample-screens offer and the Q&A sheet line; the call prep (new law-firm line + the business-portal segment list) and the \"Just send me the details\" next move (P1–P16) name it; the Attach column / Attachments sheet list it. Law firms have no website flyer: a firm asking about a website gets the website flyers overview sheet. Check once: law-firm day 5 now carries three items (screens offer, Q&A sheet, flyer), like accounting. Arabic flyer line built from the same checked pattern as the other 14 segments.",
    "v1.22 (29 Dec): day 5 for accounting & audit firms also attaches the business-portal flyer P15 for accounting, audit & tax firms (item 20dc, A4, English front + Arabic back; set-4 sample screens, invented firm and clients) after the two-sample-screens offer; the call prep, the business-portal segment list and the \"Just send me the details\" next move (P1–P15) name it; the Attach column / Attachments sheet list it. A firm asking about a website still gets W14 on request instead — never both flyers. Check once: day 5 for accounting firms now carries three items (screens offer, Q&A sheet, flyer), like trading and security — drop the flyer line there if it feels too long. Arabic flyer line built from the same checked pattern as the other 13 segments.",
    "v1.21 (29 Dec): website flyer W14 for accounting & tax firms (item 20da, A4, English front + Arabic back, sample site of the fictional Quillmark Accounting & Tax) — accounting & audit firms: \"on request, when they ask about a website\" in the Attach column / Attachments sheet and the call prep (day 5 unchanged: it offers the practice-system screens; a firm asking for a system gets no website flyer); sequence C day 2, the \"Just send me the details\" next move and the call prep now count W1–W14 and the 14-industry overview sheet. The flyer makes no audit-firm or registered-tax-agent claim for the client firm. No message text changed.",
    "v1.20 (27 Dec): website flyer W13 for training centres (item 20co, A4, English front + Arabic back, sample site of the fictional Talewood Training Institute) — schools & training centres: \"on request, when they ask about a website\" in the Attach column / Attachments sheet and the call prep (day 5 unchanged: it already carries the walk-through offer, the Q&A sheet and portal flyer P14); sequence C day 2, the \"Just send me the details\" next move and the call prep now count W1–W13 and the 13-industry overview sheet. No message text changed.",
    "v1.19 (27 Dec): the kick-off call (item 20ck) is now named in sequence B \"On the written yes\" (item 20cm) — WhatsApp EN + AR: \"Once the first payment is received, our team will book a short kick-off call with you on Microsoft Teams.\"; email: 30 minutes for a website, 45 for a business portal, Monday to Thursday, test-version date and the one approver agreed on the call (replaces \"we will confirm the kick-off date\"). Text identical to the online demo kit v1.15 accept-web. Arabic written and checked by Claude.",
    "v1.18 (27 Dec): the kick-off call (item 20ck, delivery & hand-over kit v1.2) in the close checklist — Closing: after the first payment the support team books the kick-off Teams call within 2 working days (website 30 min, portal / system 45 min) and sends kick-invite, as in the enquiry SOP v1.10 step 9; After the win: the kick-off follows the delivery kit agenda (part 0), kick-recap the same day, out-of-scope requests go to a separate quote. No message text changed. Check once: kick-off only after the first payment (not on the signature alone).",
    "v1.17 (26 Dec): the Project start checklist (item 20ch, 2 A4 pages, EN / AR: what we need from you, tick boxes, \"Needed to start\" / \"Can follow\", no passwords) goes to company-website and business-portal clients who said yes — new sequence B step \"On the written yes\" (WhatsApp EN + AR, email EN) with the service agreement and first invoice; the close checklist (Closing, After the win) and the Attach column (20 website / portal segments) name it. Check once: the agreement and invoice are ready to go out the same day, and for a portal the quote names the first stage.",
    "v1.16 (26 Dec): the How a project works sheet (item 20ce, 2 A4 pages, EN / AR: six steps, timings, what we need, always in writing) is used for company-website and business-portal prospects — new objection \"How does it work, and how long does it take?\" (EN + AR), sequence C day 5 attaches it, the proposal email (sequence B day 0) carries it for websites / portals, the call prep, the close checklist and the Attach column (20 website / portal segments) name it. Check once: the timings (one-page review within a week, company website 2–4 weeks, portals a few weeks) and \"first year of website updates free\" match the proposal you send.",
    "v1.15 (26 Dec): day 5 for schools & training centres also attaches the business-portal flyer P14 for schools & training centres (item 20cc, A4, English front + Arabic back); the call prep and the \"Just send me the details\" next move name it too; the Attach column / Attachments sheet list it. Day 5 for schools now carries three items (walk-through offer, Q&A sheet, flyer), like trading and security — drop the flyer line there if it feels too long. The flyer leaves paying online out, as the Q&A sheet does.",
    "v1.14 (25 Dec): day 5 for schools & training centres also attaches the schools & training centres buyer Q&A sheet (item 20bz, 2 A4 pages, EN / AR); the \"Just send me the details\" answer and the call prep use it too. No prices, no paying-online claim, no named regulator in the sheet. Check once (from 20bz): the sheet says enquiries from the website, calls and WhatsApp are kept in one place — confirm the enquiry list is part of the build you offer.",
    "v1.13 (25 Dec): company-website flyers per industry (item 20bw). Day 5 for restaurants & cafés attaches website flyer W5 and day 5 for IT companies attaches the website flyers overview (for their clients, partner angle); sequence C day 2 attaches the website flyer for their industry or the overview; call prep and the \"Just send me the details\" next move use them too. Nurseries, contracting, clinics, real estate, cleaning and trading have a website flyer \"on request\" in the Attach column (their day 5 stays on the main offer). Check once: restaurants day 5 now offers the AI invoice read and a website flyer — drop the flyer line if you prefer one topic per message.",
    "v1.12 (24 Dec): day 5 for the 12 segments that have their own business-portal flyer (clinics P1, real estate P2, AC & MEP P3, fit-out P4, car rental P5, garages P6, laundry P7, pest control P8, events P9, engineering P10, trading P12, security P13) also attaches that flyer (A4, English front + Arabic back; items 20bq / 20br / 20bt); the call prep and the \"Just send me the details\" next move use the flyer or, for other industries, the portal flyers overview sheet. New Attach column in \"What to show, per segment\". P11 logistics has no outreach segment yet (inbound enquiries / overview only). Check once: the trading and security day-5 messages now carry three items (AI offer, Q&A sheet or e-invoicing check, flyer) — drop the flyer line there if it feels too long.",
    "v1.11 (24 Dec): services first (Abrar, 23 Dec 21:34). Day 5 for the 18 segments whose offer is a custom business portal or a website (clinics, real estate, garages, fit-out, events, laundry, car rental, AC & MEP, pest control, pharmacies, printing, accounting, engineering, law, catering, recruitment, joinery, vet) also attaches the company websites & business portals buyer Q&A sheet (item 20bo, 2 A4 pages, EN / AR); sequence C day 2, the \"Just send me the details\" answer and the call prep use it too. No prices in the sheet (the AED 2,500 line stays only in sequence C day 0). Check once: the sheet's timings (one-page review within a week, larger sites 2–4 weeks, portals a few weeks) and free updates in the first year.",
    "v1.10 (23 Dec): day 5 for nurseries also attaches the nursery & school platform buyer Q&A sheet (item 20bk, 2 A4 pages, EN / AR); the \"Just send me the details\" answer and the nurseries call prep use it too. No prices, no trial offer, no online-payment claim, no product name in the sheet.",
    "v1.9 (23 Dec): day 5 for contracting, manpower, cleaning and security also attaches the AI timesheet reading buyer Q&A sheet (item 20bi, 2 A4 pages, EN / AR); the \"Just send me the details\" answer and the call prep use it too. Answers come from the verified landing-page wording; no prices, no accuracy %, no real figures.",
    "v1.8 (23 Dec): the nurseries demo path and the call prep use the nursery admin time calculator (item 20bf) — the nursery's own numbers on screen, estimate only, not a quote. The calculator is not on the website and shows no product name or prices.",
    "v1.7 (21 Dec): timesheet / payroll demo paths (contracting, manpower, cleaning) and the call prep use the payroll time calculator (item 20bd) — the client's own numbers on screen, estimate only, not a quote. The calculator is not on the website.",
    "Arabic text written and checked by Claude (formal MSA). Abrar to read the Arabic before first use.",
    "v1.6 (20 Dec): no booking link anywhere — demo asks read \"reply with a day that suits you (Monday to Thursday) and our team will send the invite\"; the Global Link support team schedules the Teams call (enquiry-to-meeting SOP). Sign-offs read \"Global Link team\" (rule 20 Dec: Abrar is never named in Global Link material); messages Abrar sends after a demo may still use \"I\".",
    "Data-safety answer: confirm the backup schedule, server location and whether the sold system has an audit log before stating them.",
    "\"Most one-page websites are ready within a week\" (sequence C) — confirm this is realistic for current workload.",
    "Referral fee for IT partners is not stated on purpose (10 % was only a suggestion).",
    "Reference calls: confirm which clients agree to take one (UEC, CKA Connect, Eastwinds…).",
    "E-invoicing: the trading day-5 message mentions it without dates; check the current UAE timeline before giving dates to a prospect.",
    "Payment stages, free-fix period and care plan follow the proposal templates (item 5), which are still waiting for Abrar's prices.",
    "v1.1 segments (sets 3-4): the day-5 offers promise sample screens from the set-3 / set-4 landing pages — confirm Global Link will build those features (fines & Salik matching, WhatsApp approvals, AMC → planned visits, online proof approval, client portal access log, pharmacy branch transfers) before sending, same as the landing-page review.",
    "v1.2 segments (set 5): the day-5 offers promise sample screens from the set-5 landing pages — confirm Global Link will build those features (drawing register + transmittals, law-firm client portal, production sheets from recipes + client headcount page, client shortlist links + AI CV reading, installation sign-off, WhatsApp vaccination reminders). Law firms: practice management only, no legal advice. Catering: no certification promised. Recruitment: candidate consent recorded.",
    "Pharmacies: keep the line that dispensing and e-prescriptions stay in the pharmacy's licensed system. Travel: ask prospects to cover passenger names before sending documents.",
]
