# -*- coding: utf-8 -*-
"""Global Link · delivery & hand-over kit — all copy (EN + AR).
For business websites and systems (after the sale: test version → go-live → first 60 days).
Internal drafts. Nothing here is sent by the scheduled run; Abrar / the team send each message themselves.
No prices, no passwords, no client names, no number of change rounds (taken from each client's own proposal)."""

VERSION = 'v1.2 (26 Dec 2026)'

PLACEHOLDERS = {
    'client_contact': 'first name of the client contact',
    'company': 'client company name',
    'domain': 'website domain, e.g. example.ae',
    'portal_url': 'system address, e.g. portal.example.ae',
    'test_url': 'address of the test version',
    'test_until': 'last day of the test / parallel period',
    'golive_date': 'agreed go-live date',
    'training_date': 'date and time of the training session',
    'admin_name': 'client administrator who creates staff accounts',
    'bugfix_until': 'go-live date + 60 days',
    'renewal_date': 'hosting / domain renewal date',
    'form_destination': 'where enquiries arrive (email address or WhatsApp)',
    'system': 'filled per system (see the system table)',
    'staff_name': 'first name of the staff member (welcome texts)',
    'point1': 'first open point', 'point2': 'second open point',
    'kickoff_date': 'day and time of the kick-off call (Mon–Thu 10:00–15:00 Dubai)',
    'signoff_name': 'name of the client person who approves each stage',
    'missing_items': 'items still missing from the Project start checklist, with dates',
    'test_date': 'agreed date of the first test link (or first portal stage)',
}

RULES = [
    "Send every message yourself, from the Global Link WhatsApp or email, only after the step it describes is really done and tested.",
    "Never write a password, PIN or sign-in link that opens an account in WhatsApp or email. Each person sets their own password at first sign-in, or the client's administrator gives sign-in details in person.",
    "Reply in the client's language. Use the English or the Arabic version — not both in one message unless the client mixes languages.",
    "Fill every {placeholder}; delete any line that is not true for this client (for example no Google Business Profile, no PHP form, no parent app).",
    "Scope, rounds of changes, payment stages and the free period come from the client's own signed proposal — never promise more in a hand-over message.",
    "One named person on the client side signs off each stage (test version, go-live). Write their name in the checklist.",
    "After 12:00 change \"Good morning\" / «صباح الخير» to \"Good afternoon\" / «مساء الخير».",
]

# ---------------------------------------------------------------- products
PRODUCTS = [
    dict(key='web', en='Business website', ar='موقع الشركة الإلكتروني', tpl='WEB-BUSINESS / WEB-ARABIC / WEB-REDESIGN / WEB-SHOP'),
    dict(key='hr', en='HR & payroll with WPS', ar='الموارد البشرية والرواتب مع نظام حماية الأجور', tpl='SYS-HR'),
    dict(key='ops', en='Operations portal', ar='بوابة إدارة العمليات', tpl='SYS-OPS'),
    dict(key='qms', en='ISO 9001 quality portal', ar='بوابة إدارة الجودة ISO 9001', tpl='SYS-QMS'),
    dict(key='nur', en='Nursery platform', ar='منصة الحضانات', tpl='SYS-NURSERY'),
    dict(key='ai', en='AI document reading', ar='قراءة المستندات بالذكاء الاصطناعي', tpl='AI-DOC'),
]

# ---------------------------------------------------------------- kick-off call (v1.2, 26 Dec 2026, item 20ck)
# The step between the written yes (online demo kit accept-web + Project start checklist, src/project-intake) and the
# build. Wording reuses the checklist, the "How a project works" sheet (src/project-steps) and the ground rules above.
KICK_PREP = [
    "Signed agreement and first payment as written in the proposal (Abrar confirms). Status Won in the enquiry log.",
    "Project start checklist sent with the acceptance (demo kit message accept-web); what arrived and what is missing logged in the client's project folder.",
    "Teams invitation from the shared calendar, Monday–Thursday 10:00–15:00 Dubai (enquiry SOP slot grid): 30 minutes for a company website, 45 minutes for a business portal or system. Send kick-invite.",
    "Open before the call: the signed quote (scope), the checklist with ticks, the demo-set websites or the portal sample screens, the client's project folder.",
    "Camera and screen share tested, notifications off, no other client's data on screen.",
]
KICK_AGENDA = [
    ('web', 'Company website · 30 minutes', [
        ('0–3', 'Welcome and roles', "Who is on the call. Name the one person who approves each stage, and a backup."),
        ('3–10', 'Project start checklist', "Line by line: what arrived, what is missing. A date for every \"Needed to start\" item still open."),
        ('10–16', 'Pages and languages', "Confirm the pages, sections and English / Arabic from the signed quote. Anything new goes on a list for a separate quote — never promised on the call."),
        ('16–21', 'Style', "Two or three demo-set websites they like; colours; their photos or professional images we suggest."),
        ('21–25', 'Domain, hosting and form', "Who holds the domain. We set hosting up, or they add us as a user — no passwords on the call, in chat or email. Where enquiries from the form go."),
        ('25–30', 'Dates and next step', "Date of the first test link; changes come back in one list on WhatsApp; go-live after their written \"Approved\". Recap message today."),
    ]),
    ('sys', 'Business portal or system · 45 minutes', [
        ('0–5', 'Welcome and roles', "Who is on the call. Name the one person who approves each stage, a backup, and the administrator who will create staff accounts."),
        ('5–15', 'Their work today', "For the first stage only: they share the forms and Excel sheets they use now. Sample rows or hidden columns — no salaries, ID or bank numbers on screen."),
        ('15–22', 'First stage scope', "What the signed quote puts in the first stage and what comes later. New ideas go on a list for later quotes — never promised on the call."),
        ('22–30', 'Roles and accounts', "Who signs in and what each role sees and does. Accounts are created with them on a later call; each person sets their own password."),
        ('30–36', 'Lists', "Our Excel template: which lists, who fills them, by when. We import them and check them with the client."),
        ('36–41', 'Training and test', "Teams to train (one short online session per team, English and Arabic); the test period as written in the proposal."),
        ('41–45', 'Dates and next step', "Date of the test version (or first stage). Recap message today."),
    ]),
]
KICK_AFTER = [
    "Send kick-recap the same day (their language).",
    "Website / system checklist: tick \"Kick-off call held\" and write the name of the person who approves each stage.",
    "Missing \"Needed to start\" items: log them with dates; if nothing has arrived after 2 working days, one polite reminder.",
    "New requests outside the signed quote: list them for Abrar (separate quote). Nothing is added to the scope on the call.",
    "Put the test-link date in the Global Link calendar.",
]
KICK_MSG = [
    dict(id='kick-invite', day='After the first payment', goal='Kick-off call on Teams + what to send before it',
         en="""Hello {client_contact},

Thank you for confirming. To start the {company} project, we would like a short kick-off call on Microsoft Teams on {kickoff_date}. The invitation will reach you by email.

Before the call, if you can:
- Send the items marked "Needed to start" on the Project start checklist
- Ask the person who will approve each stage to join

On the call we agree what has arrived, what is still missing and the date of your first test link.

Thank you,
Global Link""",
         ar="""مرحباً {client_contact}،

شكراً لتأكيدكم. لبدء مشروع {company}، نودّ عقد مكالمة انطلاق قصيرة عبر Microsoft Teams في {kickoff_date}، وستصلكم الدعوة بالبريد الإلكتروني.

قبل المكالمة، إن أمكن:
- إرسال البنود المعلَّمة بـ«مطلوب للبدء» في قائمة ما نحتاجه للبدء
- دعوة الشخص الذي سيعتمد كل مرحلة إلى حضور المكالمة

خلال المكالمة نتفق على ما وصلنا، وما لا يزال ناقصاً، وموعد أول رابط تجريبي.

شكراً لكم،
جلوبال لينك"""),
    dict(id='kick-recap', day='Kick-off day', goal='What we agreed: approver, missing items, first test link',
         en="""Hello {client_contact},

Thank you for your time today. What we agreed:
- Approves each stage on your side: {signoff_name}
- Still needed from you: {missing_items}
- Your first test link: {test_date}

Open points: {point1}; {point2}.

Please send the missing items by email to info@global-link.ae or here on WhatsApp. Please never send passwords in chat, WhatsApp or email.

Thank you,
Global Link""",
         ar="""مرحباً {client_contact}،

شكراً لوقتكم اليوم. ما اتفقنا عليه:
- الشخص الذي يعتمد كل مرحلة من جهتكم: {signoff_name}
- ما نحتاجه منكم بعد: {missing_items}
- أول رابط تجريبي: {test_date}

نقاط مفتوحة: {point1}، {point2}.

نرجو إرسال البنود الناقصة بالبريد الإلكتروني إلى ⁦info@global-link.ae⁩ أو هنا عبر واتساب، ونرجو عدم إرسال كلمات المرور في المحادثات أو واتساب أو البريد الإلكتروني.

شكراً لكم،
جلوبال لينك"""),
]

# ---------------------------------------------------------------- website messages
WEB_MSG = [
    dict(id='web-review', day='Before go-live', goal='Site ready for the client\'s final check',
         en="""Good morning {client_contact},

The new {company} website is ready for your final check: https://{test_url}

Please look at every page on your phone and on a computer, in English and Arabic, and send us any changes in one list on WhatsApp. When everything is right, reply "Approved" and we will put it live on {domain} on {golive_date}.

Thank you,
Global Link""",
         ar="""صباح الخير {client_contact}،

الموقع الجديد لشركة {company} جاهز لمراجعتكم النهائية: https://{test_url}

نرجو تصفّح جميع الصفحات من الهاتف ومن الكمبيوتر، باللغتين العربية والإنجليزية، وإرسال التعديلات المطلوبة في قائمة واحدة عبر واتساب. وعندما يكون كل شيء صحيحاً، يكفي الرد بكلمة «موافق»، وسنطلق الموقع على {domain} في {golive_date}.

شكراً لكم،
جلوبال لينك"""),
    dict(id='web-live', day='Go-live day', goal='Hand-over: what is live and how to ask for changes',
         en="""Good morning {client_contact},

Your new website is live: https://{domain}

What is included:
- English and Arabic pages, made for phones first
- WhatsApp button, click-to-call, Google Map and enquiry forms ({form_destination})
- Set up for Google: page titles and descriptions, sitemap submitted to Google Search Console, Google Analytics
- Secure https connection and daily backups

Changes: updates in the first year are free. Send us the new text or photos on WhatsApp and tell us what to change; we confirm when it is done.

Renewals: hosting and the domain {domain} renew on {renewal_date}.

Please send one test enquiry from the website form and press the WhatsApp button once from your own phone, and tell us if anything looks wrong.

Thank you for choosing Global Link.""",
         ar="""صباح الخير {client_contact}،

موقعكم الجديد يعمل الآن: https://{domain}

ما يشمله الموقع:
- صفحات باللغتين العربية والإنجليزية، مصمَّمة للهاتف أولاً
- زر واتساب، واتصال بنقرة واحدة، وخريطة جوجل، ونماذج للاستفسارات ({form_destination})
- تهيئة للظهور في جوجل: عناوين الصفحات وأوصافها، وإرسال خريطة الموقع إلى Google Search Console، وربط Google Analytics
- اتصال آمن عبر https ونسخ احتياطية يومية

التعديلات: التحديثات مجانية خلال السنة الأولى. أرسلوا لنا النص أو الصور الجديدة عبر واتساب مع توضيح المطلوب، وسنؤكد لكم عند الانتهاء.

التجديد: يحين موعد تجديد الاستضافة والنطاق {domain} في {renewal_date}.

نرجو إرسال استفسار تجريبي واحد من نموذج الموقع، والضغط على زر واتساب مرة واحدة من هاتفكم، وإبلاغنا إن بدا لكم أي شيء غير صحيح.

شكراً لاختياركم جلوبال لينك."""),
    dict(id='web-d7', day='Day 7', goal='Check enquiries arrive; offer the Google Business Profile tip',
         en="""Good morning {client_contact},

A quick check one week after launch: are the website enquiries and WhatsApp messages reaching you?

One tip: add the website address to your Google Business Profile (Google Maps listing) so people who find you on the map can open the site directly.

Global Link""",
         ar="""صباح الخير {client_contact}،

متابعة سريعة بعد أسبوع من إطلاق الموقع: هل تصلكم الاستفسارات ورسائل واتساب من الموقع؟

نصيحة واحدة: أضيفوا عنوان الموقع إلى ملفكم التجاري في جوجل (Google Business Profile) حتى يتمكن من يجدكم على الخريطة من فتح الموقع مباشرة.

جلوبال لينك"""),
    dict(id='web-d30', day='Day 30', goal='First-month review + ask for a short review',
         en="""Good morning {client_contact},

Your website has now been live for a month. If you have new photos, projects or services, send them over and we will add them — updates in the first year are free.

If you are happy with the website, a short Google review for Global Link would help us a lot. Thank you!

Global Link""",
         ar="""صباح الخير {client_contact}،

مضى الآن شهر على إطلاق موقعكم. إن كانت لديكم صور أو مشاريع أو خدمات جديدة فأرسلوها لنا وسنضيفها، فالتحديثات مجانية خلال السنة الأولى.

وإن كنتم راضين عن الموقع، فسيساعدنا كثيراً تقييم قصير لجلوبال لينك على جوجل. شكراً لكم!

جلوبال لينك"""),
]

WEB_CHECK = [
    ("Start (kick-off)", [
        "Kick-off call held (30 min, see the kick-off agenda); the person who approves each stage named: ______",
        "kick-recap sent the same day; missing \"Needed to start\" items logged with dates.",
    ]),
    ("Before the client's final check", [
        "Every page EN + AR on a phone (390 px) and a computer: no overflow, no lorem ipsum, no placeholder phone / email, no broken images.",
        "Arabic read in full by Claude; brand spelled جلوبال لينك; numbers and phone numbers read left-to-right.",
        "Forms: empty form is refused, a filled form arrives at {form_destination}; WhatsApp button opens the right number with the pre-filled text.",
        "Page titles and descriptions EN + AR; one H1 per page; image alt text; favicon; 404 page.",
        "Privacy and terms pages present (the proposal lists them).",
    ]),
    ("Go-live day", [
        "Client's written \"Approved\" saved (WhatsApp screenshot or email) — name of the person who approved: ______",
        "Domain points to the hosting; https works on both example.ae and www.example.ae; http redirects to https.",
        "Test site is noindex; the live site is NOT noindex (check robots.txt and the meta robots tag).",
        "sitemap.xml submitted in Google Search Console; Google Analytics shows a live visit.",
        "Daily off-server backup and uptime monitoring switched on (as written in the proposal).",
        "Send one real enquiry through every form on the live site and check it arrives.",
        "Send the go-live message (web-live).",
    ]),
    ("First 30 days", [
        "Day 7 message; fix anything reported within 2 working days and confirm.",
        "Day 30 message; add the site to the Global Link portfolio only if the client agrees to be named.",
        "Renewal dates in the Global Link calendar (hosting, domain, ssl if not automatic).",
        "Second payment / final invoice as written in the proposal.",
    ]),
]

# ---------------------------------------------------------------- system messages (shared)
SYS_MSG = [
    dict(id='sys-test', day='Test version handed over', goal='Test version + what to try + one sign-off person',
         en="""Good morning {client_contact},

The test version of your {system} is ready: https://{test_url}

What to do this week:
- Sign in with the accounts we created with you on the call
- Try your normal daily work with real examples (see the checklist we shared)
- Send us anything that is wrong or missing in one list on WhatsApp

The test period runs until {test_until}. Please confirm who on your side signs off the system before go-live.

Thank you,
Global Link""",
         ar="""صباح الخير {client_contact}،

النسخة التجريبية من {system} جاهزة: https://{test_url}

المطلوب هذا الأسبوع:
- تسجيل الدخول بالحسابات التي أنشأناها معكم خلال المكالمة
- تجربة عملكم اليومي المعتاد بأمثلة حقيقية (راجعوا قائمة التحقق التي شاركناها معكم)
- إرسال أي خطأ أو نقص في قائمة واحدة عبر واتساب

تستمر فترة التجربة حتى {test_until}. نرجو تأكيد اسم الشخص الذي سيعتمد النظام من جهتكم قبل التشغيل الفعلي.

شكراً لكم،
جلوبال لينك"""),
    dict(id='sys-golive', day='Go-live day', goal='Live address, who to contact, free bug-fix period',
         en="""Good morning {client_contact},

{company}'s {system} is now live: https://{portal_url}

- Your administrator {admin_name} creates and closes staff accounts; each person sets their own password the first time they sign in.
- Support: message us on WhatsApp +971 50 524 2292 with a screenshot of the screen and what you were doing.
- Bug fixes are free until {bugfix_until} (60 days after go-live). After that, support, backups and updates continue under your care plan.

Thank you for trusting Global Link with your daily work.""",
         ar="""صباح الخير {client_contact}،

تم تشغيل {system} لدى {company} رسمياً على العنوان: https://{portal_url}

- يتولى مسؤول النظام لديكم {admin_name} إنشاء حسابات الموظفين وإغلاقها، ويختار كل شخص كلمة المرور الخاصة به عند أول تسجيل دخول.
- الدعم: راسلونا عبر واتساب على ⁦+971 50 524 2292⁩ مع صورة للشاشة ووصف لما كنتم تقومون به.
- إصلاح الأخطاء مجاني حتى {bugfix_until} (60 يوماً من التشغيل الفعلي). وبعد ذلك يستمر الدعم والنسخ الاحتياطي والتحديثات ضمن خطة الرعاية الخاصة بكم.

شكراً لثقتكم بجلوبال لينك في إدارة عملكم اليومي."""),
    dict(id='sys-d7', day='Day 7', goal='First-week check',
         en="""Good morning {client_contact},

One week on the new system — how is it going for your team? If anything is slow, unclear or missing, send it to us in one list and we will go through it together.

Global Link""",
         ar="""صباح الخير {client_contact}،

مضى أسبوع على استخدام النظام الجديد، فكيف يجده فريق العمل لديكم؟ إن كان هناك ما هو بطيء أو غير واضح أو ناقص، فأرسلوه لنا في قائمة واحدة لنراجعه معاً.

جلوبال لينك"""),
    dict(id='sys-d50', day='Day 50', goal='Free bug-fix period ends soon; collect open points',
         en="""Good morning {client_contact},

A reminder: the free bug-fix period for your {system} ends on {bugfix_until}. If you have noticed anything that does not work as it should, please send it to us before then.

Open points on our list: {point1}; {point2}.

Global Link""",
         ar="""صباح الخير {client_contact}،

للتذكير: تنتهي في {bugfix_until} فترة الإصلاح المجاني للأخطاء الخاصة بـ{system}. إن لاحظتم أي شيء لا يعمل كما يجب، نرجو إرساله إلينا قبل هذا التاريخ.

النقاط المفتوحة في قائمتنا: {point1}؛ {point2}.

جلوبال لينك"""),
    dict(id='sys-report', day='Any time', goal='How to report a problem (send to the client admin once)',
         en="""How to report a problem to Global Link (WhatsApp +971 50 524 2292):
1. A screenshot of the screen
2. Your name and the time it happened
3. What you pressed just before
4. What you expected to happen

Please do not send passwords or full staff ID / bank numbers in the message.""",
         ar="""طريقة الإبلاغ عن مشكلة إلى جلوبال لينك (واتساب ⁦+971 50 524 2292⁩):
1. صورة للشاشة
2. اسمكم ووقت حدوث المشكلة
3. ما الذي ضغطتم عليه قبلها مباشرة
4. ما الذي كنتم تتوقعون حدوثه

نرجو عدم إرسال كلمات المرور أو أرقام هويات الموظفين أو أرقام الحسابات البنكية كاملةً في الرسالة."""),
]

# ---------------------------------------------------------------- per-system parts
# staff / user welcome message (sent by the CLIENT's administrator to their own staff — we give them the text)
SYS = [
    dict(key='hr', system_en='HR & payroll system', system_ar='نظام الموارد البشرية والرواتب',
         users_en='Staff (phone check-in)', users_ar='الموظفون (تسجيل الحضور بالهاتف)',
         welcome_en="""Hello {staff_name},

From {golive_date} you check in and out on your phone at the site: open https://{portal_url}, press "Check in" when you arrive and "Check out" when you leave. Your phone must be at the site (location on).

Your supervisor gives you your PIN in person. Never share your PIN.

Your payslip will also appear in the app each month.

{company} HR""",
         welcome_ar="""مرحباً {staff_name}،

ابتداءً من {golive_date} تسجّل حضورك وانصرافك من هاتفك في موقع العمل: افتح https://{portal_url}، واضغط «تسجيل الحضور» عند الوصول و«تسجيل الانصراف» عند المغادرة. يجب أن تكون في موقع العمل وأن تكون خدمة تحديد الموقع مفعّلة في هاتفك.

يسلّمك المشرف رمز PIN الخاص بك شخصياً. لا تشارك رمز PIN مع أي شخص.

وستظهر قسيمة راتبك أيضاً في التطبيق كل شهر.

الموارد البشرية في {company}""",
         train=[("Admin & HR (60 min)", ["Import the staff list from the Excel template; documents and expiry alerts", "Sites and the check-in area on the map; supervisor roles",
                                         "Timesheets, overtime rules, leave and adjustments", "Payroll run, approval with a PIN, WPS file, payslips"]),
                ("Site supervisors (20 min)", ["Phone check-in for the team; fixing a missed check-out", "Approving the day's hours"])],
         check=["Staff list imported and checked line by line against the client's last payroll (count, salaries, bank details).",
                "Check-in area set for every site and tested on site with a real phone.",
                "One parallel payroll month: the system's totals match the client's own payroll before go-live — differences explained in writing.",
                "First WPS SIF file tested with the client's bank before the first live salary transfer (the bank submits the file — we generate it).",
                "Payslips checked by HR for 3 staff (one with overtime, one with leave, one with a deduction)."]),
    dict(key='ops', system_en='operations portal', system_ar='بوابة إدارة العمليات',
         users_en='Field team (job app)', users_ar='فريق العمل الميداني (تطبيق المهام)',
         welcome_en="""Hello {staff_name},

From {golive_date} your jobs come to your phone: open https://{portal_url} to see today's jobs. On each job, add photos before and after, write a short note and ask the customer to sign on the screen.

Your sign-in details come from the office in person.

{company} operations""",
         welcome_ar="""مرحباً {staff_name}،

ابتداءً من {golive_date} تصلك المهام على هاتفك: افتح https://{portal_url} لترى مهام اليوم. في كل مهمة أضف صوراً قبل العمل وبعده، واكتب ملاحظة قصيرة، واطلب من العميل التوقيع على الشاشة.

يسلّمك المكتب بيانات تسجيل الدخول شخصياً.

قسم العمليات في {company}""",
         train=[("Office & managers (60 min)", ["Clients and sites; quote → job in one click", "Assigning jobs to the field team; job status board",
                                                "Invoices, receipts and statements; profit per job", "Contracts and renewals (AMC); equipment register"]),
                ("Field team (20 min)", ["Today's jobs, check-in, photos, notes", "Customer sign-off on the screen"])],
         check=["Clients, sites and price items imported from the Excel template and checked.",
                "Two weeks of trial use with real jobs before go-live (as in the proposal); open points closed or written down.",
                "Invoice and statement PDFs checked in English and Arabic (VAT line, TRN, QR check).",
                "Every field-team phone tested: sign-in, photos upload, customer signature."]),
    dict(key='qms', system_en='ISO 9001 quality portal', system_ar='بوابة إدارة الجودة ISO 9001',
         users_en='Staff (documents, reports, training records)', users_ar='الموظفون (المستندات والتقارير وسجلات التدريب)',
         welcome_en="""Hello {staff_name},

From {golive_date} our quality documents, forms and reports are in one place: https://{portal_url}

Always use the current version from the portal — printed copies are for reference only. Report a non-conformity or an improvement idea from the portal so it is followed up.

Your sign-in details come from the quality manager in person.

{company} quality team""",
         welcome_ar="""مرحباً {staff_name}،

ابتداءً من {golive_date} ستكون مستندات الجودة والنماذج والتقارير في مكان واحد: https://{portal_url}

استخدم دائماً النسخة الحالية من البوابة، فالنسخ المطبوعة للاطلاع فقط. وأبلغ عن أي حالة عدم مطابقة أو فكرة للتحسين من خلال البوابة حتى تتم متابعتها.

يسلّمك مدير الجودة بيانات تسجيل الدخول شخصياً.

فريق الجودة في {company}""",
         train=[("Quality manager (60 min)", ["Controlled documents, revisions and change requests", "Risk register, objectives, management of change",
                                              "Audit schedule, non-conformities and corrective actions (5-Why)", "Management review pack; read-only auditor access"]),
                ("Staff (20 min)", ["Finding the current version of a document", "Reporting a non-conformity or improvement"])],
         check=["The client's own manual, procedures and forms loaded with the right revision numbers.",
                "Read-only auditor account tested (can read, cannot change anything).",
                "One full cycle tested: non-conformity → corrective action → closed with evidence.",
                "We build the system; the certification body audits it — no certification promise in any message."]),
    dict(key='nur', system_en='nursery platform', system_ar='منصة الحضانة',
         users_en='Parents (parent app)', users_ar='أولياء الأمور (تطبيق أولياء الأمور)',
         welcome_en="""Dear parents,

From {golive_date} you can follow your child's day in our new parent app: open https://{portal_url} on your phone and add it to your home screen.

You will see daily reports (meals, nap, activities), news from the nursery and fees. The nursery gives you your child code and PIN privately — please do not share them.

{company}""",
         welcome_ar="""أولياء الأمور الكرام،

ابتداءً من {golive_date} يمكنكم متابعة يوم طفلكم عبر تطبيق أولياء الأمور الجديد: افتحوا https://{portal_url} من الهاتف وأضيفوه إلى الشاشة الرئيسية.

ستجدون التقارير اليومية (الوجبات والقيلولة والأنشطة) وأخبار الحضانة والرسوم. تسلّمكم الحضانة رمز الطفل ورمز PIN بشكل خاص، فنرجو عدم مشاركتهما.

{company}""",
         train=[("Office & manager (60 min)", ["Children, classes and places; care and allergy flags", "Term fee invoices and the fees-owed list",
                                              "Announcements to all parents or one class", "Teacher accounts without fee access"]),
                ("Teachers (20 min)", ["Daily register: arrived, collected by, absent", "Daily reports: meals, nap, mood, activities"])],
         check=["Go-live at the start of a month or term (as in the proposal).",
                "Allergy and care flags checked by the nursery for every child before parents are invited.",
                "Teacher role tested: cannot see fees.",
                "Parent codes and PINs handed over by the nursery privately — never by Global Link, never in a group chat.",
                "Children's data: role-based access, audit log and daily backups switched on; no child photo used in any Global Link marketing."]),
    dict(key='ai', system_en='AI document reading', system_ar='نظام قراءة المستندات بالذكاء الاصطناعي',
         users_en='Office team (upload & review)', users_ar='فريق المكتب (الرفع والمراجعة)',
         welcome_en="""Hello {staff_name},

From {golive_date} we upload handwritten and scanned documents at https://{portal_url} instead of typing them. AI reads each page; you check the highlighted entries and approve before anything is saved.

Tips: one page per photo, flat and in good light. Unclear entries are flagged — never guessed — so please check every flag.

{company}""",
         welcome_ar="""مرحباً {staff_name}،

ابتداءً من {golive_date} نرفع المستندات المكتوبة بخط اليد والممسوحة ضوئياً على https://{portal_url} بدلاً من كتابتها يدوياً. يقرأ الذكاء الاصطناعي كل صفحة، ثم تراجع الإدخالات المميَّزة وتعتمدها قبل حفظ أي شيء.

نصائح: صفحة واحدة في كل صورة، والورقة مستوية والإضاءة جيدة. تُميَّز الإدخالات غير الواضحة ولا تُخمَّن أبداً، فنرجو مراجعة كل إدخال مميَّز.

{company}""",
         train=[("Office team (45 min)", ["Uploading from phone and scanner; one page per photo", "Reviewing flagged entries and approving",
                                          "Where the results go (timesheets, payroll, client sheets, accounts); Excel export"])],
         check=["Tested on the client's own real documents (as in the proposal) — accuracy noted per document type.",
                "Review-and-approve step switched ON: nothing is saved without a person's approval.",
                "Upload storage choice agreed in writing (kept securely or deleted after reading).",
                "API spend limit set in the provider console by the client / Abrar (money — not by the team)."]),
]

SYS_CHECK_COMMON = [
    ("Before the test version", [
        "Kick-off call held (45 min, see the kick-off agenda); kick-recap sent; the one person who signs off each stage named: ______",
        "Client lists imported from the Excel template and checked with the client.",
        "Roles and accounts created with the client on a call — no passwords sent in writing.",
        "English and Arabic screens and PDFs read in full; brand spelled جلوبال لينك.",
    ]),
    ("Go-live day", [
        "Client's written sign-off of the test version saved — name: ______",
        "Test data removed or clearly separated; live address on https.",
        "Daily off-server backups and uptime monitoring switched on; first backup checked.",
        "Admin account handed to {admin_name}; Global Link support account listed in the user list.",
        "Training sessions held (see the agenda for this system); attendance noted.",
        "Send sys-golive to the client; give {admin_name} the staff / parent welcome text and the sys-report note.",
    ]),
    ("First 60 days", [
        "Day 7 check; open points written down with dates.",
        "Day 50 reminder (free bug-fix period ends {bugfix_until}).",
        "Care plan start date agreed and invoiced as written in the proposal.",
        "Ask for a short reference or quote only once the client is happy; name them in marketing only with written agreement.",
    ]),
]

REVIEW = [
    "Kick-off (v1.2): the invitation waits for the first payment, as the proposal stages say — change kick-invite's \"day\" if Abrar wants the call earlier. 30 / 45 minutes and the 2-working-day reminder are suggestions.",
    "Arabic written and checked by Claude (formal MSA, same wording as the sales kit and landing pages). Abrar to read the Arabic before first use.",
    "Security lines (daily off-server backups, uptime monitoring, audit log) repeat the proposal templates — confirm they are true for each server before sending.",
    "\"Bug fixes free for 60 days after go-live\" and \"website updates free in the first year\" come from the proposal templates (agreed 8 Dec) — change both here if the terms change.",
    "Rounds of changes are deliberately not mentioned (one vs two rounds for one-page sites is still open; business-website tiers differ).",
    "The staff / parent welcome texts are sent by the client's own administrator, not by Global Link.",
]
