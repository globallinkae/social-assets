# Global Link · P6 Online demo kit (v1.0, 19 Dec 2026) — all copy, EN + AR.
# Online meetings first (Microsoft Bookings + Microsoft Teams). No prices, no client figures, sample data only.
V = 'v1.0'
BOOKING = '{BOOKING_URL}'   # one constant: filled in once the real Microsoft Bookings link exists
SIG_EN = 'Muhammad Abrar · Global Link · +971 50 524 2292 · global-link.ae'
SIG_AR = 'محمد أبرار · جلوبال لينك · \u200e+971 50 524 2292\u200e · global-link.ae'
MAIL_SIG_EN = 'Kind regards,\nMuhammad Abrar\nGlobal Link International, Abu Dhabi\n+971 50 524 2292 · global-link.ae'
MAIL_SIG_AR = 'مع أطيب التحيات،\nمحمد أبرار\nجلوبال لينك إنترناشيونال، أبوظبي\n\u200e+971 50 524 2292\u200e · global-link.ae'

RULES = [
    'Every first meeting is a free 20-minute online demo on Microsoft Teams, booked through Microsoft Bookings. Visits only for signing, onboarding, or a serious buyer who asks.',
    'Show sample data only: demo sites, sample screens and invented companies. Never open a live client system, a client file or your inbox while sharing the screen.',
    'Approved client names may be said (UEC, CKA Connect, Eastwinds, LumiTech, Al Ain Community Center, Mr Cleaner, Digital Darsgah, Private office). No client figures, staff names or records.',
    'No prices on the call except "one-page websites from AED 2,500". Systems and the nursery platform get a written proposal within 24 hours.',
    'Speak in the language the client chose when booking. If they switch to Arabic, continue in Arabic.',
    'Every call ends with one agreed next step and a date: a trial start or a proposal within 24 hours.',
]

CHECKLIST = [
    ('30 minutes before', [
        'Read the booking answers (company, industry, number of children or staff, what they need) and the company website.',
        'Pick the script (nursery, AI reading + payroll, or website) and the 3–4 screens you will show.',
        'Open the demo tabs in a separate browser profile used only for demos (no client bookmarks, no saved passwords showing).',
        'Sample logins ready and tested (demo nursery / sample portal / demo websites). No real client login anywhere on screen.',
        'Intro deck open (5 screens, EN or AR to match the booking).',
    ]),
    ('10 minutes before', [
        'Teams: camera on and framed at eye level, light in front of you, plain background or Teams background blur.',
        'Microphone and speaker tested (Teams → Settings → Devices → Make a test call). Headset if the room echoes.',
        'Screen share tested: share the browser WINDOW, not the whole screen.',
        'Notifications off: Windows Focus / Do not disturb, Teams status "Do not disturb", phone on silent and face down, Outlook and WhatsApp Web closed.',
        'Close every tab and app with client data, email, chats or prices. Desktop clean.',
        'Water, notepad, and the proposal template code for this segment ready.',
    ]),
    ('On the call', [
        'Join 2 minutes early. Admit them from the lobby. Ask permission before recording (default: do not record).',
        'Share the intro deck first, then the demo tabs. Stop sharing before you open anything else.',
        'Write down their words for the pain, the goal and who decides.',
        'Agree the next step and a date before the 20 minutes end.',
    ]),
    ('Right after', [
        'Send the same-day thank-you + recap (WhatsApp and email) within 2 hours.',
        'Update the target-list row: status, date, next step.',
        'Proposal within 24 hours, or the trial set-up started.',
    ]),
]

# ---------------------------------------------------------------- 20-minute scripts
SCRIPTS = [
  dict(code='nursery', en='Nursery & school platform', ar='منصة الحضانات والمدارس',
       who='Nursery owners, managers and admin heads (UAE first: Abu Dhabi, then Dubai and the other emirates; also academies and tuition centres).',
       tabs=['Intro deck (5 screens)', 'Sample nursery portal: "Today at a glance" (classes, children in, daily reports, fees)',
             'Parent app on a phone frame: today\'s report, photo, fees', 'Class tablet: sign-in with a teacher pin, attendance, daily log',
             'Staff & payroll sample screens (leave, payslip, WPS file)', 'Demo nursery with invented families, once it is ready (Stage 1)'],
       pain_en=[
           '"Before I show anything, tell me how a normal morning works today: how do children get signed in, and how do parents hear about their child\'s day?"',
           '"Where does it take the most time: daily reports, parent messages, fees and reminders, or staff and payroll?"',
           '"What do parents complain about most?"'],
       pain_ar=[
           '«قبل أن أعرض أي شيء، حدّثوني عن صباح عادي لديكم: كيف يُسجَّل حضور الأطفال، وكيف يعرف أولياء الأمور ما حدث مع أطفالهم خلال اليوم؟»',
           '«أين يذهب معظم الوقت: التقارير اليومية، أم رسائل أولياء الأمور، أم الرسوم والتذكيرات، أم الموظفون والرواتب؟»',
           '«ما أكثر ما يشتكي منه أولياء الأمور؟»'],
       show=[
           ('2–5', 'Discover', 'Number of children and classes, current tools (paper, WhatsApp groups, Excel, another app), authority (ADEK, KHDA, other), who decides.'),
           ('5–8', 'Parent app first (the result)', 'Phone frame: "Great day!" card, lunch and nap, a class photo, a message, the fee due. Say: "This is what every parent sees by 5 pm, without one WhatsApp group."'),
           ('8–11', 'How it gets there', 'Class tablet: teacher signs in with a pin, marks attendance, adds meals, naps and a photo in a few taps. The daily report builds itself.'),
           ('11–13', 'Office view', 'Today at a glance: children in, reports sent, fees overdue. Fee reminders go out on their own; invoices and receipts in English and Arabic.'),
           ('13–14', 'Staff, if relevant', 'Leave, staff attendance, payslips and the WPS file in the same platform (Staff, HR & payroll module).'),
           ('14–17', 'Questions and objections', 'Ask: "What would stop this from working in your nursery?" Use the answers below.'),
           ('17–20', 'Close', 'Agree the trial or the proposal, the date, and who joins the next call.'),
       ],
       objections=[
           ('"Our parents already use WhatsApp."', '«أولياء الأمور يستخدمون واتساب بالفعل.»',
            'That is exactly why the app feels familiar: photos and messages, but private to each family, with the daily report, fees and forms in one place. Staff stop sharing personal numbers, and the nursery keeps a record.',
            'ولهذا يبدو التطبيق مألوفاً لهم: صور ورسائل، لكنها خاصة بكل أسرة، مع التقرير اليومي والرسوم والنماذج في مكان واحد. ولا يضطر الموظفون إلى مشاركة أرقامهم الشخصية، وتحتفظ الحضانة بسجل كامل.'),
           ('"Is the children\'s data safe?"', '«هل بيانات الأطفال آمنة؟»',
            'Each nursery sees only its own data, every user has their own sign-in, parents see only their own child, and the nursery can export its data at any time. We will confirm hosting and backups in writing in the proposal.',
            'كل حضانة لا ترى إلا بياناتها، ولكل مستخدم حسابه الخاص، ولا يرى ولي الأمر إلا طفله، ويمكن للحضانة تصدير بياناتها في أي وقت. وسنؤكد تفاصيل الاستضافة والنسخ الاحتياطي كتابياً في العرض.'),
           ('"Does it follow ADEK / KHDA / EYFS?"', '«هل يتوافق مع متطلبات دائرة التعليم والمعرفة أو هيئة المعرفة أو منهج EYFS؟»',
            'The platform was built and is used in a UAE nursery with EYFS learning journals and ADEK-style records. The curriculum and authority are settings per nursery, so a Dubai nursery switches to KHDA.',
            'بُنيت المنصة وتُستخدم في حضانة داخل الإمارات، مع سجلات التعلّم وفق منهج EYFS وسجلات بأسلوب دائرة التعليم والمعرفة. والمنهج والجهة المشرفة إعدادات خاصة بكل حضانة، فتختار حضانة دبي هيئة المعرفة.'),
           ('"Our teachers are not good with technology."', '«معلماتنا لسن متمرّسات في التقنية.»',
            'The class tablet is built for that: a pin, big buttons, a few taps per child. Training takes about 45 minutes per group, and we stay with you in the first week.',
            'جهاز الصف اللوحي مصمم لهذا الغرض: رمز دخول، وأزرار كبيرة، وبضع نقرات لكل طفل. يستغرق التدريب نحو 45 دقيقة لكل مجموعة، ونبقى معكم خلال الأسبوع الأول.'),
           ('"How much is it?"', '«كم التكلفة؟»',
            'It is a monthly subscription per enrolled child, with modules you choose, so a small nursery pays less than a large one. I will send the exact figure for your nursery in writing within 24 hours.',
            'هو اشتراك شهري حسب عدد الأطفال المسجلين، مع وحدات تختارونها، فتدفع الحضانة الصغيرة أقل من الكبيرة. وسأرسل لكم المبلغ الدقيق لحضانتكم كتابياً خلال 24 ساعة.'),
       ],
       proof='CKA Connect is the nursery platform Global Link built and runs for a UAE nursery. Name it; show no CKA screen and quote no CKA figures.',
       close_en='"Shall we do this: I send you a written proposal for {children} children with the modules you liked within 24 hours, and we book 15 minutes on {date} with you and {decision_maker} to go through it? If you prefer to try it first, I set up a trial with your nursery name and logo."',
       close_ar='«ما رأيكم أن نتفق على التالي: أرسل لكم خلال 24 ساعة عرضاً مكتوباً لعدد {children} طفلاً مع الوحدات التي أعجبتكم، ونحجز 15 دقيقة يوم {date} معكم ومع {decision_maker} لمراجعته؟ وإن فضّلتم التجربة أولاً، أجهّز لكم نسخة تجريبية باسم حضانتكم وشعارها.»',
       note='The trial with their own name and logo depends on Stage 1 (settings-based branding + demo nursery), which waits for Abrar\'s Go Ahead. Until then, close on the proposal.'),

  dict(code='ai-payroll', en='AI document reading & payroll', ar='قراءة المستندات بالذكاء الاصطناعي والرواتب',
       who='Owners, HR / payroll and finance heads at contracting, manpower, cleaning, security and facility companies; any business that receives timesheets, invoices or forms on paper or as photos.',
       tabs=['Intro deck (5 screens)', 'AI reading demo with the invented sample sheets (contracting site, cleaning weekly, manpower client sheet)',
             'Sample timesheet screen: "Timesheets · Week 49", AI-read rows and the flagged line', 'Sample payroll by client + "Create WPS file"',
             'Bilingual payslip on a phone frame', 'HR overview: document expiry alerts'],
       pain_en=[
           '"How do hours reach payroll today? Paper sheets, photos on WhatsApp, Excel?"',
           '"How many people and how many days does it take each month to type them in and check them?"',
           '"What went wrong last month: a missing day, overtime paid twice, a WPS file rejected?"'],
       pain_ar=[
           '«كيف تصل ساعات العمل إلى قسم الرواتب اليوم؟ كشوف ورقية، أم صور عبر واتساب، أم ملفات Excel؟»',
           '«كم شخصاً وكم يوماً يستغرق إدخالها ومراجعتها كل شهر؟»',
           '«ما الخطأ الذي حدث الشهر الماضي: يوم ناقص، أم عمل إضافي دُفع مرتين، أم ملف حماية أجور رُفض؟»'],
       show=[
           ('2–5', 'Discover', 'Workers and sites, how sheets arrive, payroll day, client invoicing by hours (manpower), who signs off.'),
           ('5–9', 'The AI reading (the result)', 'Upload a sample handwritten sheet. Show what the AI reads: name, ID, in / out, hours, overtime. Point at the flags: over 10 hours, unclear cell, missing day. Say: "A person confirms only the flagged lines."'),
           ('9–12', 'Into payroll', 'Approved hours flow into the payroll run and, for manpower, the client sheet and invoice hours. No retyping.'),
           ('12–14', 'WPS and payslip', '"Create WPS file", then the bilingual payslip on the phone. Mention document expiry alerts (visa, Emirates ID, labour card) on the HR overview.'),
           ('14–17', 'Questions and objections', '"What would stop this from working for you?"'),
           ('17–20', 'Close', 'Offer the free test on one of their own sheets, and the proposal within 24 hours.'),
       ],
       objections=[
           ('"Can AI really read our handwriting?"', '«هل يستطيع الذكاء الاصطناعي قراءة خط اليد لدينا فعلاً؟»',
            'Let us test it on your own sheet: send one photo (cover the names if you like) and you get the result the same day. Anything the AI is not sure about is flagged for a person, never guessed.',
            'لنختبره على كشفكم أنتم: أرسلوا صورة واحدة (يمكنكم إخفاء الأسماء) وتصلكم النتيجة في اليوم نفسه. وكل ما لا يتأكد منه الذكاء الاصطناعي يُعلَّم لمراجعة شخص، ولا يُخمَّن أبداً.'),
           ('"We use Excel and it works."', '«نستخدم Excel وهو يكفينا.»',
            'Keep Excel for what it does well; everything exports to it. The difference is the checking: missing hours, overtime over the limit and expiring documents are flagged before payroll, and there is one version for everyone.',
            'احتفظوا بـ Excel لما يتقنه، فكل البيانات تُصدَّر إليه. الفرق في التدقيق: الساعات الناقصة والعمل الإضافي فوق الحد والوثائق التي تقترب من الانتهاء تُكتشف قبل الرواتب، مع نسخة واحدة للجميع.'),
           ('"Is our payroll data safe?"', '«هل بيانات الرواتب لدينا آمنة؟»',
            'Each user has their own sign-in and sees only what their role allows; the connection is encrypted and the data is yours to export at any time. Uploaded sheets are used only to read your hours.',
            'لكل مستخدم حسابه الخاص ولا يرى إلا ما تسمح به صلاحياته، والاتصال مشفّر، والبيانات ملك لكم وتصدّرونها متى شئتم. والكشوف المرفوعة تُستخدم فقط لقراءة ساعاتكم.'),
           ('"We already have an HR system."', '«لدينا نظام موارد بشرية بالفعل.»',
            'Then we can sit next to it: the AI reading and the client sheets feed your current payroll, or we replace only the part you work around today.',
            'إذن يمكننا العمل إلى جانبه: تُغذّي القراءة الآلية وكشوف العملاء نظام الرواتب الحالي لديكم، أو نستبدل فقط الجزء الذي تضطرون اليوم إلى حلول جانبية فيه.'),
           ('"How much is it?"', '«كم التكلفة؟»',
            'It depends on the number of workers and which parts you need. The price is fixed in writing before we start and paid in stages. You will have it within 24 hours.',
            'يعتمد ذلك على عدد العمال والأجزاء التي تحتاجونها. والسعر ثابت ومكتوب قبل البدء ويُدفع على مراحل، وسيصلكم خلال 24 ساعة.'),
       ],
       proof='This is the flow in daily use at UEC. Say "in daily use at UEC"; show no UEC screen and quote no UEC figures (headcount, payroll time).',
       close_en='"Two things for this week: send me one of your own timesheets today and I will send back what the AI reads from it, and within 24 hours I will send a proposal for {workers} workers starting with {first_stage}. Can we book 15 minutes on {date} with {decision_maker} to go through both?"',
       close_ar='«أمران لهذا الأسبوع: أرسلوا لي اليوم أحد كشوف الدوام لديكم وسأعيد لكم ما يقرؤه الذكاء الاصطناعي منه، وخلال 24 ساعة أرسل لكم عرضاً لعدد {workers} عاملاً يبدأ بـ{first_stage}. هل نحجز 15 دقيقة يوم {date} مع {decision_maker} لمراجعة الأمرين؟»',
       note='The public AI reading demo is not uploaded yet (needs Go Ahead + API key). On the call, run the demo locally or show the labelled sample results.'),

  dict(code='website', en='Business website', ar='الموقع الإلكتروني للشركات',
       who='Owners and marketing leads of small and mid-sized UAE companies; inbound website enquiries from ads, forms and WhatsApp. Side service: keep it short and close fast.',
       tabs=['Intro deck (5 screens)', 'Website demo gallery: demo.global-link.ae/websites (fictional companies, EN + AR)',
             'The demo closest to their industry, desktop and phone width', 'Their current website (if any), opened by them or from the booking answer'],
       pain_en=[
           '"Tell me about the business: what do you sell and who are your best customers?"',
           '"Do you have a website today? What do you not like about it, or what stopped you from having one?"',
           '"When someone finds you on Google, what should they do next: call, WhatsApp, book, or send an enquiry?"'],
       pain_ar=[
           '«حدّثوني عن نشاطكم: ماذا تبيعون ومن هم أفضل عملائكم؟»',
           '«هل لديكم موقع اليوم؟ ما الذي لا يعجبكم فيه، أو ما الذي منعكم من إنشاء موقع؟»',
           '«عندما يجدكم أحد على Google، ما الخطوة التي تريدونها منه: الاتصال، أم واتساب، أم الحجز، أم إرسال استفسار؟»'],
       show=[
           ('2–5', 'Discover', 'Business, current site, the one action a visitor should take, languages, photos and logo available, deadline.'),
           ('5–9', 'Two demo sites (the result)', 'Open the gallery and the closest demo. Switch EN ↔ AR to show the proper right-to-left version. Resize to phone width.'),
           ('9–12', 'What every website includes', 'WhatsApp and call buttons, enquiry form, Google Maps, fast loading, Google-friendly pages, English and Arabic, free updates in the first year.'),
           ('12–14', 'How it works', 'Logo, photos (or professional images), services list and contact details from them; we write the English and Arabic text with them; a test link to review; then live.'),
           ('14–17', 'Questions and objections', '"What would stop you from starting this week?"'),
           ('17–20', 'Close', 'Pick the style, agree the pages, quote within 24 hours (or on the call for a one-page website).'),
       ],
       objections=[
           ('"I can make one myself with a website builder."', '«أستطيع إنشاء موقع بنفسي عبر أداة جاهزة.»',
            'You can, and some owners do. What we add is the Arabic version done properly, the text written for your customers, Google-friendly pages and someone to call when something needs changing.',
            'هذا ممكن، وبعض أصحاب الأعمال يفعلون ذلك. وما نضيفه هو نسخة عربية صحيحة، ونصوص مكتوبة لعملائكم، وصفحات ملائمة لمحركات البحث، وشخص تتصلون به عندما يحتاج أي شيء إلى تعديل.'),
           ('"We get customers from Instagram, not a website."', '«عملاؤنا يأتون من إنستغرام وليس من الموقع.»',
            'Good, keep that. The website is where Instagram and Google send people who want to check you before they call: services, location, reviews and one tap to WhatsApp.',
            'هذا جيد، فاستمروا عليه. والموقع هو المكان الذي يُرسل إليه إنستغرام وGoogle من يريد التأكد منكم قبل الاتصال: الخدمات والموقع والتقييمات، ونقرة واحدة إلى واتساب.'),
           ('"How long does it take?"', '«كم يستغرق إنجازه؟»',
            'Once we have your logo, photos and services, most one-page websites are ready for review within a week; larger sites are scheduled in the proposal.',
            'بعد استلام الشعار والصور والخدمات، تكون معظم مواقع الصفحة الواحدة جاهزة للمراجعة خلال أسبوع، أما المواقع الأكبر فيُحدَّد موعدها في العرض.'),
           ('"How much?"', '«كم السعر؟»',
            'One-page websites start from AED 2,500, in English and Arabic. For more pages I send a fixed quote within 24 hours.',
            'تبدأ مواقع الصفحة الواحدة من 2,500 درهم، بالعربية والإنجليزية. ولعدد صفحات أكبر أرسل لكم عرض سعر ثابتاً خلال 24 ساعة.'),
       ],
       proof='Websites Global Link built and that may be named: LumiTech and Al Ain Community Center. Show their public home pages only if they ask for a real example.',
       close_en='"Which of the two styles do you prefer? Then I will send the quote for {pages} today, and once you approve it we start with your logo and photos. Shall I put you down for a start on {date}?"',
       close_ar='«أيّ الأسلوبين تفضّلون؟ بناءً عليه أرسل لكم اليوم عرض السعر لـ{pages}، وبعد موافقتكم نبدأ بالشعار والصور. هل أحجز لكم موعد بدء يوم {date}؟»',
       note='Websites are a side service for the next six months: keep the call short and do not discount to win it.'),
]

SCRIPT_OPEN_EN = '"Thank you for booking. We have 20 minutes. I will ask a few questions about how you work, show you only the parts that matter to you, and at the end we decide together whether a trial or a proposal makes sense. Everything you will see uses sample data, so no client\'s real information is on screen. Before we start, let me show you who we are in one minute."'
SCRIPT_OPEN_AR = '«شكراً لحجزكم هذا الموعد. أمامنا 20 دقيقة: سأطرح بعض الأسئلة عن طريقة عملكم، ثم أعرض الأجزاء التي تهمّكم فقط، وفي النهاية نقرر معاً إن كانت التجربة أو العرض المكتوب مناسباً لكم. كل ما ستشاهدونه ببيانات نموذجية، فلا تظهر أي معلومات حقيقية لعملائنا. وقبل أن نبدأ، دعوني أعرّفكم بنا في دقيقة واحدة.»'

# ---------------------------------------------------------------- messages
# placeholders: {name} {company} {service} {date} {time} {day} {goal} {what} {next_step} {proposal_date} {BOOKING_URL}
MESSAGES = [
  dict(key='confirm', en='Booking confirmation', ar='تأكيد الحجز',
       when='Sent automatically by Microsoft Bookings (email, with the Teams link and calendar file). The WhatsApp version is sent by hand right after the booking arrives.',
       wa_en=f"""Hello {{name}}, thank you for booking a free 20-minute online demo with Global Link.

📅 {{day}} {{date}} at {{time}} (UAE time)
💻 Microsoft Teams: the link is in your confirmation email. You can join from a browser, no app needed.

To make the 20 minutes useful, reply with one line on what you would like to see. Need another time? Reschedule here: {BOOKING}

{SIG_EN}""",
       wa_ar=f"""مرحباً {{name}}، شكراً لحجزكم عرضاً توضيحياً مجانياً عبر الإنترنت مدته 20 دقيقة مع جلوبال لينك.

📅 {{day}} {{date}} الساعة {{time}} (بتوقيت الإمارات)
💻 Microsoft Teams: رابط الاجتماع في رسالة التأكيد على بريدكم الإلكتروني، ويمكنكم الدخول من المتصفح دون تنزيل أي تطبيق.

ولتكون الدقائق العشرون مفيدة، أرسلوا لنا سطراً واحداً عمّا تودّون مشاهدته. وإن احتجتم إلى موعد آخر، يمكنكم تغييره من هنا: {BOOKING}

{SIG_AR}""",
       mail_subj_en='Confirmed: your 20-minute Global Link demo on {date} at {time}',
       mail_subj_ar='تأكيد: عرضكم التوضيحي مع جلوبال لينك يوم {date} الساعة {time}',
       mail_en=f"""Dear {{name}},

Thank you for booking a free 20-minute online demo of our {{service}}.

Date: {{day}} {{date}}, {{time}} (UAE time)
Where: Microsoft Teams (join link below; a browser is enough, no app needed)

In the call we will ask a few questions about how {{company}} works today, show you only the parts that matter to you using sample data, and agree together whether a trial or a written proposal makes sense.

If the time no longer suits you, you can reschedule or cancel here: {BOOKING}

{MAIL_SIG_EN}""",
       mail_ar=f"""السادة {{name}} المحترمون،

شكراً لحجزكم عرضاً توضيحياً مجانياً عبر الإنترنت مدته 20 دقيقة لـ{{service}}.

التاريخ: {{day}} {{date}}، الساعة {{time}} (بتوقيت الإمارات)
المكان: Microsoft Teams (رابط الاجتماع أدناه، ويكفي المتصفح دون تنزيل أي تطبيق)

خلال الاجتماع سنطرح بعض الأسئلة عن طريقة العمل الحالية في {{company}}، ونعرض الأجزاء التي تهمّكم فقط باستخدام بيانات نموذجية، ثم نتفق معاً إن كانت التجربة أو العرض المكتوب مناسباً لكم.

وإن لم يعد الموعد مناسباً، يمكنكم تغييره أو إلغاؤه من هنا: {BOOKING}

{MAIL_SIG_AR}"""),
  dict(key='noshow', en='No-show: shall we pick another time?', ar='لم يحضر: هل نختار موعداً آخر؟',
       when='10–15 minutes after the start time if nobody joined. One message only; no second chase that day.',
       wa_en=f"""Hello {{name}}, I'm on the Teams call for our 20-minute demo and wanted to check you're OK. No problem at all if the day got busy. Shall we pick another time? You can choose one that suits you here: {BOOKING}

{SIG_EN}""",
       wa_ar=f"""مرحباً {{name}}، أنا الآن في اجتماع Teams الخاص بعرضنا التوضيحي ومدته 20 دقيقة، وأردت الاطمئنان عليكم. لا مشكلة أبداً إن كان اليوم مزدحماً. هل نختار موعداً آخر؟ يمكنكم اختيار الوقت المناسب لكم من هنا: {BOOKING}

{SIG_AR}""",
       mail_subj_en='Shall we pick another time for your Global Link demo?',
       mail_subj_ar='هل نختار موعداً آخر لعرضكم التوضيحي مع جلوبال لينك؟',
       mail_en=f"""Dear {{name}},

I was on the Teams call for our 20-minute demo today at {{time}} and understand that days get busy. Would you like to pick another time? You can choose any slot that suits you here: {BOOKING}

If it's easier, reply with a day and I'll send a new invitation.

{MAIL_SIG_EN}""",
       mail_ar=f"""السادة {{name}} المحترمون،

كنت في اجتماع Teams الخاص بعرضنا التوضيحي اليوم الساعة {{time}}، وأتفهّم أن الأيام قد تكون مزدحمة. هل تودّون اختيار موعد آخر؟ يمكنكم اختيار أي وقت يناسبكم من هنا: {BOOKING}

وإن كان أسهل لكم، أرسلوا لي اليوم المناسب وسأرسل دعوة جديدة.

{MAIL_SIG_AR}"""),
  dict(key='thanks', en='Same-day thank-you + recap + next step', ar='شكر في اليوم نفسه + ملخص + الخطوة التالية',
       when='Within 2 hours of the call, WhatsApp and email. Use their own words for the goal.',
       wa_en=f"""Hello {{name}}, thank you for your time today. A short recap:
• Your main goal: {{goal}}
• What we showed: {{what}}
• Next step: {{next_step}} by {{proposal_date}}.

If I missed anything, just reply here.
{SIG_EN}""",
       wa_ar=f"""مرحباً {{name}}، شكراً لوقتكم اليوم. وهذا ملخص قصير:
• هدفكم الرئيسي: {{goal}}
• ما عرضناه: {{what}}
• الخطوة التالية: {{next_step}} في موعد أقصاه {{proposal_date}}.

إن فاتني أي شيء، يكفي الرد هنا.
{SIG_AR}""",
       mail_subj_en='Thank you, {name}: recap of today\'s demo and next step',
       mail_subj_ar='شكراً لكم: ملخص العرض التوضيحي اليوم والخطوة التالية',
       mail_en=f"""Dear {{name}},

Thank you for your time today. To recap what we agreed:

Your main goal: {{goal}}
What we showed: {{what}}
Next step: {{next_step}} by {{proposal_date}}.

If anyone else at {{company}} should see the demo, they can book their own 20 minutes here: {BOOKING}

{MAIL_SIG_EN}""",
       mail_ar=f"""السادة {{name}} المحترمون،

شكراً لوقتكم اليوم. وتلخيصاً لما اتفقنا عليه:

هدفكم الرئيسي: {{goal}}
ما عرضناه: {{what}}
الخطوة التالية: {{next_step}} في موعد أقصاه {{proposal_date}}.

وإن رغب أي شخص آخر في {{company}} في مشاهدة العرض، يمكنه حجز 20 دقيقة خاصة به من هنا: {BOOKING}

{MAIL_SIG_AR}"""),
  dict(key='fu2', en='Proposal follow-up · day 2', ar='متابعة العرض · اليوم الثاني',
       when='Two working days after the proposal was sent. Offer a short walk-through with whoever decides.',
       wa_en=f"""Hello {{name}}, did you get a chance to look at the proposal? If it helps, I can walk you and whoever else decides through it in 15 minutes on Teams. Pick a time here: {BOOKING}

{SIG_EN}""",
       wa_ar=f"""مرحباً {{name}}، هل سنحت لكم الفرصة للاطلاع على العرض؟ إن كان ذلك مفيداً، يمكنني شرحه في 15 دقيقة عبر Teams لكم ولمن سيشارك في القرار. اختاروا الوقت المناسب من هنا: {BOOKING}

{SIG_AR}""",
       mail_subj_en='Your Global Link proposal: a 15-minute walk-through?',
       mail_subj_ar='عرض جلوبال لينك: هل نراجعه معاً في 15 دقيقة؟',
       mail_en=f"""Dear {{name}},

I hope the proposal for {{service}} reached you well. If it would help, I can go through it in 15 minutes on Teams with you and anyone else who will be part of the decision, and answer questions on scope, timeline and payment stages.

You can pick a time here: {BOOKING}

{MAIL_SIG_EN}""",
       mail_ar=f"""السادة {{name}} المحترمون،

أرجو أن يكون العرض الخاص بـ{{service}} قد وصلكم. وإن كان ذلك مفيداً، يمكنني مراجعته معكم في 15 دقيقة عبر Teams، بحضور كل من سيشارك في القرار، والإجابة عن الأسئلة المتعلقة بنطاق العمل والجدول الزمني ومراحل الدفع.

يمكنكم اختيار الوقت المناسب من هنا: {BOOKING}

{MAIL_SIG_AR}"""),
  dict(key='fu5', en='Proposal follow-up · day 5', ar='متابعة العرض · اليوم الخامس',
       when='Five working days after the proposal. Answer the likely concern before they raise it; give a real reason to decide.',
       wa_en=f"""Hello {{name}}, one question companies often ask at this stage is {{concern}}. Short answer: {{answer}}

The proposal is valid until {{valid_until}}. If you'd like to go ahead, reply "yes" and I'll send the agreement and a start date. If the timing isn't right, just tell me and I'll check back later.
{SIG_EN}""",
       wa_ar=f"""مرحباً {{name}}، من الأسئلة التي تطرحها الشركات عادةً في هذه المرحلة: {{concern}}. والإجابة باختصار: {{answer}}

العرض ساري حتى {{valid_until}}. وإن رغبتم في البدء، يكفي الرد بكلمة «نعم» وسأرسل لكم الاتفاقية وموعد البدء. وإن لم يكن التوقيت مناسباً، أخبروني وسأتواصل معكم لاحقاً.
{SIG_AR}""",
       mail_subj_en='{company}: one common question, and a start date',
       mail_subj_ar='{company}: سؤال شائع وموعد البدء',
       mail_en=f"""Dear {{name}},

One question companies often ask at this stage is {{concern}}. Short answer: {{answer}}

The proposal for {{service}} is valid until {{valid_until}}. If you'd like to go ahead, reply to confirm and I'll send the service agreement and a start date. If the timing isn't right, just let me know and I'll check back later. No pressure.

{MAIL_SIG_EN}""",
       mail_ar=f"""السادة {{name}} المحترمون،

من الأسئلة التي تطرحها الشركات عادةً في هذه المرحلة: {{concern}}. والإجابة باختصار: {{answer}}

العرض الخاص بـ{{service}} ساري حتى {{valid_until}}. وإن رغبتم في البدء، يكفي الرد بالموافقة وسأرسل لكم اتفاقية الخدمة وموعد البدء. وإن لم يكن التوقيت مناسباً، أخبروني وسأتواصل معكم لاحقاً، دون أي ضغط.

{MAIL_SIG_AR}"""),
]

# ---------------------------------------------------------------- intro deck (5 screens)
INTRO = {
 'en': dict(
   s1=dict(k='Who we are', h='Business systems, apps and websites, <em>built in the UAE</em>',
           p='Global Link is an Abu Dhabi software company. One team designs, builds, hosts and supports every system, in English and Arabic.',
           pts=[('Built for UAE work', 'WPS payroll, VAT invoices, visa and Emirates ID reminders, ADEK / KHDA nursery records.'),
                ('English and Arabic', 'Every screen, payslip and invoice in both languages, with proper right-to-left layout.'),
                ('Your data stays yours', 'Own sign-in per user, access by role, export at any time.')]),
   s2=dict(k='What we offer', h='Three products, one team',
           cards=[('Nursery & school platform', 'Parent app, class tablet, daily reports, fees, staff and payroll.', 'nursery'),
                  ('AI document reading & payroll', 'Handwritten timesheets and invoices read by AI, then payroll and the WPS file.', 'ai'),
                  ('Business websites', 'Fast English and Arabic websites with WhatsApp, maps and enquiry forms.', 'web')]),
   s3=dict(k='Trusted by', h='Systems and websites in daily use',
           clients=[('UEC', 'HR, payroll & AI timesheets'), ('CKA Connect', 'Nursery platform'), ('Eastwinds', 'Marine operations & quality portal'),
                    ('LumiTech', 'Company website'), ('Al Ain Community Center', 'Website'), ('Mr Cleaner', 'Business system'),
                    ('Digital Darsgah', 'Learning platform'), ('Private office', 'Secure office portal')],
           foot='Screens in this call use sample data. No client\'s real information is shown.'),
   s4=dict(k='How a project works', h='From this call to go-live',
           steps=[('1', 'Online demo', '20 minutes on Teams, today.'), ('2', 'Proposal or trial', 'In writing within 24 hours: scope, timeline, fixed price.'),
                  ('3', 'Set-up', 'Your logo, colours and data imported for you.'), ('4', 'Training & go-live', 'Short online sessions for each team.'),
                  ('5', 'Support', 'Hosting, backups, updates and one team to call.')]),
   s5=dict(k='Next step', h='Let\'s see if it fits <em>your</em> business',
           p='In the next 15 minutes: a few questions, the screens that matter to you, then one clear next step.',
           items=['A written proposal, or a trial set-up, within 24 hours', 'Questions any time on WhatsApp'],
           contact='Muhammad Abrar · +971 50 524 2292 · global-link.ae')),
 'ar': dict(
   s1=dict(k='من نحن', h='أنظمة أعمال وتطبيقات ومواقع إلكترونية، <em>صُنعت في الإمارات</em>',
           p='جلوبال لينك شركة برمجيات في أبوظبي. فريق واحد يصمم كل نظام ويبنيه ويستضيفه ويدعمه، بالعربية والإنجليزية.',
           pts=[('مصمَّمة لبيئة العمل في الإمارات', 'رواتب نظام حماية الأجور، والفواتير الضريبية، وتنبيهات الإقامة والهوية الإماراتية، وسجلات الحضانات وفق متطلبات الجهات التعليمية.'),
                ('بالعربية والإنجليزية', 'كل شاشة وقسيمة راتب وفاتورة باللغتين، مع اتجاه صحيح من اليمين إلى اليسار.'),
                ('بياناتكم ملك لكم', 'حساب خاص لكل مستخدم، وصلاحيات حسب الدور، وتصدير البيانات في أي وقت.')]),
   s2=dict(k='ما نقدّمه', h='ثلاثة منتجات وفريق واحد',
           cards=[('منصة الحضانات والمدارس', 'تطبيق أولياء الأمور، وجهاز الصف اللوحي، والتقارير اليومية، والرسوم، والموظفون والرواتب.', 'nursery'),
                  ('قراءة المستندات بالذكاء الاصطناعي والرواتب', 'قراءة كشوف الدوام والفواتير المكتوبة بخط اليد، ثم الرواتب وملف نظام حماية الأجور.', 'ai'),
                  ('المواقع الإلكترونية للشركات', 'مواقع سريعة بالعربية والإنجليزية مع واتساب والخرائط ونماذج الاستفسار.', 'web')]),
   s3=dict(k='عملاؤنا', h='أنظمة ومواقع قيد الاستخدام اليومي',
           clients=[('UEC', 'الموارد البشرية والرواتب وكشوف الدوام بالذكاء الاصطناعي'), ('CKA Connect', 'منصة الحضانة'), ('Eastwinds', 'بوابة العمليات البحرية والجودة'),
                    ('LumiTech', 'الموقع الإلكتروني للشركة'), ('مركز العين المجتمعي', 'الموقع الإلكتروني'), ('Mr Cleaner', 'نظام أعمال'),
                    ('Digital Darsgah', 'منصة تعليمية'), ('مكتب خاص', 'بوابة مكتب آمنة')],
           foot='الشاشات في هذا الاجتماع ببيانات نموذجية، ولا تُعرض أي معلومات حقيقية لعملائنا.'),
   s4=dict(k='كيف يسير المشروع', h='من هذا الاجتماع حتى التشغيل',
           steps=[('1', 'عرض توضيحي عبر الإنترنت', '20 دقيقة عبر Teams، اليوم.'), ('2', 'عرض مكتوب أو تجربة', 'خلال 24 ساعة: نطاق العمل والجدول الزمني والسعر الثابت.'),
                  ('3', 'الإعداد', 'نُدخل شعاركم وألوانكم وبياناتكم نيابةً عنكم.'), ('4', 'التدريب والتشغيل', 'جلسات قصيرة عبر الإنترنت لكل فريق.'),
                  ('5', 'الدعم', 'الاستضافة والنسخ الاحتياطي والتحديثات، وفريق واحد تتواصلون معه.')]),
   s5=dict(k='الخطوة التالية', h='لنرَ إن كان يناسب <em>أعمالكم</em>',
           p='في الدقائق الخمس عشرة القادمة: بعض الأسئلة، ثم الشاشات التي تهمّكم، ثم خطوة تالية واضحة.',
           items=['عرض مكتوب أو إعداد نسخة تجريبية خلال 24 ساعة', 'أسئلتكم في أي وقت عبر واتساب'],
           contact='محمد أبرار · +971 50 524 2292 · global-link.ae')),
}

REVIEW = [
    'Arabic written and checked by Claude (formal MSA). Abrar to read it once before first use.',
    f'{BOOKING} appears in the booking confirmation, no-show, thank-you and day-2 messages. Fill it in one pass once the Microsoft Bookings page exists (P8).',
    'Nursery close: the trial with the nursery\'s own name and logo needs Stage 1 (Go Ahead). Until then, close on the written proposal.',
    'Nursery data-safety answer: confirm hosting (AWS UAE or current) and the backup schedule before putting them in a proposal.',
    'AI reading: the public demo is not uploaded (Go Ahead + Claude API key). Show sample results or run it locally.',
    'Intro deck screen 3 lists all approved clients (17 Dec list). Remove any name a client later asks to hide.',
    '"Most one-page websites are ready for review within a week": confirm it fits the current workload.',
    'Legal name stays Global Link International LLC in email signatures until Abrar says to switch.',
]
