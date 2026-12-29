# Global Link · P6 Online demo kit (v1.20, 29 Dec 2026 — business-portal flyer P17 recruitment agencies (item 20dg) in the P range, SOP v1.15; v1.19, 29 Dec 2026 — business-portal flyer P16 law firms & legal consultants (item 20de) in the P range, SOP v1.14; v1.18, 29 Dec 2026 — business-portal flyer P15 accounting, audit & tax firms (item 20dc) in the P range, SOP v1.13; v1.17, 29 Dec 2026 — website flyer W14 accounting & tax firms (item 20da) in the W range, SOP v1.12; v1.16, 27 Dec 2026 — website flyer W13 training centres (item 20co) in the W range, SOP v1.11; v1.15, 27 Dec 2026 — kick-off call (item 20ck) named in the written-yes message accept-web, EN + AR; v1.14, 26 Dec 2026 — Project start checklist (item 20ch) in a new acceptance message accept-web for websites / portals; v1.13, 26 Dec 2026 — How a project works sheet (item 20ce) in the website & portal checklist, script, close and a new proposal message for websites / portals; v1.12, 26 Dec 2026 — schools & training centres portal flyer P14 in the schools checklist line, close and recap thanks-school; v1.11, 25 Dec 2026 — schools & training centres buyer Q&A sheet in the nursery & school checklist, close and a schools recap version; v1.10, 25 Dec 2026 — company-website flyers (W1–W12 + overview) in the website checklist, close and two website recap versions; v1.9, 24 Dec 2026 — business-portal flyers (P1–P13 + overview) in the website & portal checklist, close and two portal recap versions; v1.8, 24 Dec 2026 — websites & business portals buyer Q&A sheet in the website script, checklist and a third recap version; services first; v1.7, 23 Dec 2026 — two same-day recap versions that carry the buyer Q&A sheet line, EN + AR; v1.6, 23 Dec 2026 — nursery & school platform buyer Q&A sheet in the nursery script, checklist and recap; v1.5, 23 Dec 2026 — AI timesheet reading buyer Q&A sheet in the ai-payroll script, checklist and recap; v1.4, 23 Dec 2026 — nursery admin time calculator in the nursery script; v1.3, 21 Dec 2026 — payroll time calculator in the ai-payroll script; v1.2, 20 Dec 2026 — name sweep: Global Link team sign-off; v1.1, 19 Dec 2026) — all copy, EN + AR.
# Online meetings first: the Global Link support team schedules every demo (private Bookings link or Teams invitation from Abrar's calendar); clients never see a public booking page. No prices, no client figures, sample data only.
V = 'v1.20'
import os, importlib.util
_spec = importlib.util.spec_from_file_location('sop_content', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'enquiry-sop', 'content.py'))
_sop = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_sop)  # P8 SOP: staff messages, LINK = {PRIVATE_BOOKING_LINK}
LINK = _sop.LINK   # private Bookings link: only in staff messages to confirmed enquiries, never on the website, flyers or first-contact messages
CTA_EN = 'Request a free 20-minute online demo (Microsoft Teams) — our team will confirm a time with you, Monday to Thursday.'
SIG_EN = 'Global Link team · +971 50 524 2292 · global-link.ae'
SIG_AR = 'فريق جلوبال لينك · \u200e+971 50 524 2292\u200e · global-link.ae'
MAIL_SIG_EN = 'Kind regards,\nGlobal Link team\nGlobal Link Technology Solutions, Abu Dhabi\n+971 50 524 2292 · info@global-link.ae · global-link.ae'
MAIL_SIG_AR = 'مع أطيب التحيات،\nفريق جلوبال لينك\nجلوبال لينك لحلول تقنية المعلومات، أبوظبي\n\u200e+971 50 524 2292\u200e · info@global-link.ae · global-link.ae'
# v1.13 (26 Dec 2026, item 20cg): How a project works sheet (item 20ce, src/project-steps/dist) — same files and line as
# the sales follow-up kit v1.16 (HOW_EN / HOW_LINE_EN / HOW_LINE_AR) and the enquiry SOP v1.8 (HOW_SHEET).
HOW_EN, HOW_AR = 'Global-Link-How-a-Project-Works-EN.pdf', 'Global-Link-How-a-Project-Works-AR.pdf'
HOW_LINE_EN = "I'm also attaching a two-page sheet that shows how a project works with us, step by step, and how long each step usually takes."
HOW_LINE_AR = 'وأرفق لكم أيضاً ورقة من صفحتين توضّح كيف يسير المشروع معنا خطوة بخطوة، وكم تستغرق كل خطوة عادةً.'
# v1.14 (26 Dec 2026, item 20cj): Project start checklist "what we need from you" (item 20ch, src/project-intake/dist) —
# same files and line as the sales follow-up kit v1.17 (START_EN / START_LINE_EN / START_LINE_AR, sequence B "On the written yes")
# and the enquiry SOP v1.9 (START_SHEET / START-ADD).
START_EN, START_AR = 'Global-Link-Project-Start-Checklist-EN.pdf', 'Global-Link-Project-Start-Checklist-AR.pdf'
START_LINE_EN = "I'm also attaching a two-page checklist of what we need from you to start: tick what you can send and send it in one email or WhatsApp. Items marked \"Needed to start\" let us begin; the rest can follow while we build."
START_LINE_AR = 'وأرفق لكم أيضاً قائمة من صفحتين بما نحتاجه منكم للبدء: ضعوا علامة على ما يمكنكم إرساله، وأرسلوه في بريد إلكتروني واحد أو عبر واتساب. البنود المعلَّمة بـ«مطلوب للبدء» تتيح لنا أن نبدأ، والباقي يمكن أن يصل أثناء التنفيذ.'

# v1.15 (27 Dec 2026, item 20cm): kick-off call (delivery & hand-over kit v1.2 part 0, enquiry SOP v1.10 step 9) named in the
# written-yes message — identical to the sales follow-up kit v1.19 sequence B "On the written yes" (KICK_WA_* / KICK_MAIL_*).
KICK_WA_EN = 'Once the first payment is received, our team will book a short kick-off call with you on Microsoft Teams.'
KICK_WA_AR = 'وبعد استلام الدفعة الأولى، سيحجز فريقنا معكم مكالمة انطلاق قصيرة عبر Microsoft Teams.'
KICK_MAIL_EN = 'Once the first payment is received, our team will book a short kick-off call with you on Microsoft Teams (30 minutes for a website, 45 minutes for a business portal), Monday to Thursday. On the call we agree the date of the test version and the one person on your side who approves each stage.'
KICK_MAIL_AR = 'وبعد استلام الدفعة الأولى، سيحجز فريقنا معكم مكالمة انطلاق قصيرة عبر Microsoft Teams (30 دقيقة للموقع الإلكتروني، و45 دقيقة لبوابة الأعمال)، من الإثنين إلى الخميس. ونتفق خلالها على موعد النسخة التجريبية والشخص الواحد من جهتكم الذي يعتمد كل مرحلة.'

RULES = [
    'Every first meeting is a free 20-minute online demo on Microsoft Teams, Monday–Thursday 10:00–15:00, scheduled by the Global Link support team (private Bookings link or Teams invitation from Abrar\'s calendar — see the enquiry-to-meeting SOP). No public booking page. Visits only for signing, onboarding, or a serious buyer who asks; Abrar decides them.',
    'Show sample data only: demo sites, sample screens and invented companies. Never open a live client system, a client file or your inbox while sharing the screen.',
    'Approved client names may be said (UEC, CKA Connect, Eastwinds, LumiTech, Al Ain Community Center, Mr Cleaner, Digital Darsgah, Private office). No client figures, staff names or records.',
    'No prices on the call except "one-page websites from AED 2,500". Systems and the nursery platform get a written proposal within 24 hours.',
    'Speak in the language the client used in their enquiry. If they switch to Arabic, continue in Arabic.',
    'Every call ends with one agreed next step and a date: a trial start or a proposal within 24 hours.',
]

CHECKLIST = [
    ('30 minutes before', [
        'Read the enquiry form answers (company, industry, number of children or staff, what they need, online or office) in info@ / the enquiry log, and the company website.',
        'Pick the script (nursery, AI reading + payroll, or website) and the 3–4 screens you will show.',
        'Open the demo tabs in a separate browser profile used only for demos (no client bookmarks, no saved passwords showing).',
        'Sample logins ready and tested (demo nursery / sample portal / demo websites). No real client login anywhere on screen.',
        'Intro deck open (5 screens, EN or AR to match the enquiry language).',
        'Nursery & school platform: nursery admin time calculator open (offline file, EN or AR), reloaded so it shows the example numbers, not the last nursery\'s; the nursery buyer Q&A sheet PDF (EN and AR) ready to attach to the recap. Training centres, institutes and schools: the schools & training centres Q&A sheet PDF (EN and AR) instead of the nursery sheet, plus the schools & training centres portal flyer P14 (one file, English front + Arabic back), and no calculator.',
        'Website or business portal: the websites & portals buyer Q&A sheet PDF (EN and AR) ready to attach to the recap. Business portal: also the industry\'s one-page portal flyer (P1–P17; accounting, audit & tax firms P15, law firms & legal consultants P16, recruitment agencies P17 — not manpower supply, English front + Arabic back) or, for any other industry, the portal flyers overview sheet in their language (table in the enquiry SOP v1.15). Company website: the industry\'s one-page website flyer (W1–W14; training centres W13, accounting & tax firms W14) or the website flyers overview sheet (table in the enquiry SOP v1.12) — one flyer only, never both. Both: the How a project works sheet PDF (EN and AR) ready for the proposal email.',
        'AI reading + payroll: payroll time calculator open (offline file, EN or AR), reloaded so it shows the example numbers, not the last client\'s; the buyer Q&A sheet PDF (EN and AR) ready to attach to the recap.',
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
        'Tell the support team the outcome so the enquiry log shows "Demo done" and the next-step date; update the target-list row if it came from a list.',
        'Proposal within 24 hours, or the trial set-up started.',
    ]),
]

# ---------------------------------------------------------------- 20-minute scripts
SCRIPTS = [
  dict(code='nursery', en='Nursery & school platform', ar='منصة الحضانات والمدارس',
       who='Nursery owners, managers and admin heads (UAE first: Abu Dhabi, then Dubai and the other emirates; also academies and tuition centres).',
       tabs=['Intro deck (5 screens)', 'Nursery admin time calculator (offline HTML, EN / AR button top right): Global-Link-Nursery-Admin-Time-Calculator.html', 'Sample nursery portal: "Today at a glance" (classes, children in, daily reports, fees)',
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
           ('2–5', 'Discover + their numbers', 'Number of children and classes, current tools (paper, WhatsApp groups, Excel, another app), authority (ADEK, KHDA, other), who decides. Share the nursery admin time calculator and type THEIR answers in with them (children, nursery days, minutes per daily report, notices, fee invoices, learning-journal observations, staff and payroll hours); leave the staff-hour cost empty unless they give it. Say: "This is an estimate from your own numbers, not a quote." Note the hours saved for the recap.'),
           ('5–8', 'Parent app first (the result)', 'Phone frame: "Great day!" card, lunch and nap, a class photo, a message, the fee due. Say: "This is what every parent sees by 5 pm, without one WhatsApp group."'),
           ('8–11', 'How it gets there', 'Class tablet: teacher signs in with a pin, marks attendance, adds meals, naps and a photo in a few taps. The daily report builds itself.'),
           ('11–13', 'Office view', 'Today at a glance: children in, reports sent, fees overdue. Fee reminders go out on their own; invoices and receipts in English and Arabic.'),
           ('13–14', 'Staff, if relevant', 'Leave, staff attendance, payslips and the WPS file in the same platform (Staff, HR & payroll module).'),
           ('14–17', 'Questions and objections', 'Ask: "What would stop this from working in your nursery?" Use the answers below.'),
           ('17–20', 'Close', 'Agree the trial or the proposal, the date, and who joins the next call. Say the two-page Q&A sheet (their language) comes with the recap, so the owner and the other managers can read the answers (training centres and schools: the schools & training centres sheet and portal flyer P14, recap thanks-school). Reload the calculator (back to the example numbers) before you stop sharing.'),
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
       tabs=['Intro deck (5 screens)', 'Payroll time calculator (offline HTML, EN / AR button top right): Global-Link-Payroll-Time-Calculator.html', 'AI reading demo with the invented sample sheets (contracting site, cleaning weekly, manpower client sheet)',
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
           ('2–5', 'Discover + their numbers', 'Workers and sites, how sheets arrive, payroll day, client invoicing by hours (manpower), who signs off. Share the payroll time calculator and type THEIR answers in with them (workers, sheets per month, minutes per sheet, documents, payroll hours); leave the office-hour cost empty unless they give it. Say: "This is an estimate from your own numbers, not a quote." Note the hours saved for the recap.'),
           ('5–9', 'The AI reading (the result)', 'Upload a sample handwritten sheet. Show what the AI reads: name, ID, in / out, hours, overtime. Point at the flags: over 10 hours, unclear cell, missing day. Say: "A person confirms only the flagged lines."'),
           ('9–12', 'Into payroll', 'Approved hours flow into the payroll run and, for manpower, the client sheet and invoice hours. No retyping.'),
           ('12–14', 'WPS and payslip', '"Create WPS file", then the bilingual payslip on the phone. Mention document expiry alerts (visa, Emirates ID, labour card) on the HR overview.'),
           ('14–17', 'Questions and objections', '"What would stop this from working for you?"'),
           ('17–20', 'Close', 'Offer the free test on one of their own sheets, and the proposal within 24 hours. Say the two-page Q&A sheet (their language) comes with the recap, so others at the company can read the answers. Reload the calculator (back to the example numbers) before you stop sharing.'),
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
       who='Owners and marketing leads of small and mid-sized UAE companies; inbound website and business-portal enquiries from ads, forms and WhatsApp. Lead offer since 23 Dec (services first): keep it short and close fast.',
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
           ('12–14', 'How it works', 'Logo, photos (or professional images), services list and contact details from them; we write the English and Arabic text with them; a test link to review; then live. Business portal: built in stages, they test each stage as it lands. The two-page How a project works sheet shows every step and goes with the quote.'),
           ('14–17', 'Questions and objections', '"What would stop you from starting this week?"'),
           ('17–20', 'Close', 'Pick the style, agree the pages, quote within 24 hours (or on the call for a one-page website). Say the two-page websites & portals Q&A sheet (their language) comes with the recap, so their partners or managers can read the answers. Business portal: say their industry\'s one-page portal flyer comes with it too (or the overview sheet). Company website: the same with their industry\'s website flyer (or the website flyers overview). Say the quote comes with a two-page sheet that shows how the project runs, step by step (proposal message proposal-web). On their written yes: agreement, first invoice and the two-page Project start checklist the same day (message accept-web); after the first payment our team books a short kick-off call on Teams (30 minutes for a website, 45 for a portal).'),
       ],
       objections=[
           ('"I can make one myself with a website builder."', '«أستطيع إنشاء موقع بنفسي عبر أداة جاهزة.»',
            'You can, and some owners do. What we add is the Arabic version done properly, the text written for your customers, Google-friendly pages and someone to call when something needs changing.',
            'هذا ممكن، وبعض أصحاب الأعمال يفعلون ذلك. وما نضيفه هو نسخة عربية صحيحة، ونصوص مكتوبة لعملائكم، وصفحات ملائمة لمحركات البحث، وشخص تتصلون به عندما يحتاج أي شيء إلى تعديل.'),
           ('"We get customers from Instagram, not a website."', '«عملاؤنا يأتون من إنستغرام وليس من الموقع.»',
            'Good, keep that. The website is where Instagram and Google send people who want to check you before they call: services, location, reviews and one tap to WhatsApp.',
            'هذا جيد، فاستمروا عليه. والموقع هو المكان الذي يُرسل إليه إنستغرام وGoogle من يريد التأكد منكم قبل الاتصال: الخدمات والموقع والتقييمات، ونقرة واحدة إلى واتساب.'),
           ('"How long does it take?"', '«كم يستغرق إنجازه؟»',
            'Once we have your logo, photos and services, most one-page websites are ready for review within a week; a company website takes 2–4 weeks depending on size, and a business portal usually a few weeks, built in stages. The exact schedule is in the proposal, with a two-page sheet that shows every step.',
            'بعد استلام الشعار والصور والخدمات، تكون معظم مواقع الصفحة الواحدة جاهزة للمراجعة خلال أسبوع، ويستغرق موقع الشركة من أسبوعين إلى أربعة أسابيع حسب حجمه، أما بوابة الأعمال فتستغرق عادةً بضعة أسابيع وتُبنى على مراحل. ويأتي الجدول الزمني الدقيق في العرض، مع ورقة من صفحتين توضّح كل خطوة.'),
           ('"How much?"', '«كم السعر؟»',
            'One-page websites start from AED 2,500, in English and Arabic. For more pages I send a fixed quote within 24 hours.',
            'تبدأ مواقع الصفحة الواحدة من 2,500 درهم، بالعربية والإنجليزية. ولعدد صفحات أكبر أرسل لكم عرض سعر ثابتاً خلال 24 ساعة.'),
       ],
       proof='Websites Global Link built and that may be named: LumiTech and Al Ain Community Center. Show their public home pages only if they ask for a real example.',
       close_en='"Which of the two styles do you prefer? Then I will send the quote for {pages} today, and once you approve it we start with your logo and photos. Shall I put you down for a start on {date}?"',
       close_ar='«أيّ الأسلوبين تفضّلون؟ بناءً عليه أرسل لكم اليوم عرض السعر لـ{pages}، وبعد موافقتكم نبدأ بالشعار والصور. هل أحجز لكم موعد بدء يوم {date}؟»',
       note='Services first (Abrar, 23 Dec 21:34): company websites, business portals and similar custom systems lead the marketing; the subscription products launch later. Keep the call short and do not discount to win it. For a business-portal enquiry, use this script with the portal sample screens and the websites & portals Q&A sheet; the written proposal follows within 24 hours.'),
]

SCRIPT_OPEN_EN = '"Thank you for making time today. We have 20 minutes. I will ask a few questions about how you work, show you only the parts that matter to you, and at the end we decide together whether a trial or a proposal makes sense. Everything you will see uses sample data, so no client\'s real information is on screen. Before we start, let me show you who we are in one minute."'
SCRIPT_OPEN_AR = '«شكراً لتخصيص هذا الوقت لنا. أمامنا 20 دقيقة: سأطرح بعض الأسئلة عن طريقة عملكم، ثم أعرض الأجزاء التي تهمّكم فقط، وفي النهاية نقرر معاً إن كانت التجربة أو العرض المكتوب مناسباً لكم. كل ما ستشاهدونه ببيانات نموذجية، فلا تظهر أي معلومات حقيقية لعملائنا. وقبل أن نبدأ، دعوني أعرّفكم بنا في دقيقة واحدة.»'

# ---------------------------------------------------------------- messages
# placeholders: {name} {company} {service} {need} {date} {time} {day} {slot_1} {slot_2} {teams_link} {goal} {what} {next_step} {proposal_date} {PRIVATE_BOOKING_LINK}
def _staff(code, key):
    m = next(x for x in _sop.MESSAGES if x['code'] == code)
    mail = lambda t, a, b: t.replace(a, b, 1)
    return dict(key=key, en=m['en'] + ' · support team', ar=m['ar'], when=m['when'], by='staff',
                wa_en=m['en_text'], wa_ar=m['ar_text'],
                mail_subj_en=m['subj_en'], mail_subj_ar=m['subj_ar'],
                mail_en=mail(m['en_text'], 'Hello {name},', 'Dear {name},'),
                mail_ar=mail(m['ar_text'], 'مرحباً {name}،', 'السادة {name} المحترمون،'))

# Before the call: sent by the Global Link support team (texts live in src/enquiry-sop/content.py).
# After the call: sent by Abrar himself.
MESSAGES = [
  _staff('T1', 'enquiry-link'), _staff('T1b', 'enquiry-slots'), _staff('T2', 'confirm'), _staff('T3', 'reminder'),
  _staff('T4', 'noshow'), _staff('T5', 'weekend'),
  dict(key='thanks', by='abrar', en='Same-day thank-you + recap + next step', ar='شكر في اليوم نفسه + ملخص + الخطوة التالية',
       when='Within 2 hours of the call, WhatsApp and email. Use their own words for the goal. AI reading + payroll: add the calculator result to {what}, e.g. "your estimate from your own numbers: about {hours} hours a month saved (an estimate, not a quote)". Nursery & school platform: the same with the nursery admin time calculator result ("about {hours} staff hours a month"). AI reading + payroll: attach the buyer Q&A sheet (Global-Link-AI-Timesheet-Reading-QA-EN.pdf or -AR.pdf, their language) to the email, or send the PDF after the WhatsApp recap. Nursery & school platform: attach the nursery buyer Q&A sheet (Global-Link-Nursery-Platform-QA-EN.pdf or -AR.pdf, their language) the same way; training centres, institutes and schools get the schools & training centres Q&A sheet instead (Global-Link-Schools-and-Training-Centres-QA-EN.pdf or -AR.pdf; since v1.11, recap thanks-school). Since v1.7 the recap versions right after this one already carry the Q&A sheet line: use them for those products (since v1.8 also websites & business portals), and this one when no sheet fits.',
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

If anyone else at {{company}} should see the demo, just reply and our team will arrange a time with them (Monday to Thursday).

{MAIL_SIG_EN}""",
       mail_ar=f"""السادة {{name}} المحترمون،

شكراً لوقتكم اليوم. وتلخيصاً لما اتفقنا عليه:

هدفكم الرئيسي: {{goal}}
ما عرضناه: {{what}}
الخطوة التالية: {{next_step}} في موعد أقصاه {{proposal_date}}.

وإن رغب أي شخص آخر في {{company}} في مشاهدة العرض، يكفي الرد وسيرتّب فريقنا معه موعداً مناسباً (من الإثنين إلى الخميس).

{MAIL_SIG_AR}"""),
  dict(key='proposal-web', by='abrar', en='Proposal sent · company website / business portal (with the How a project works sheet)', ar='إرسال العرض · موقع شركة / بوابة أعمال (مع ورقة «كيف يسير المشروع»)',
       when='Company websites and business portals only, when you send the proposal (within 2 working days of the demo). Email: attach the proposal PDF, then ' + HOW_EN + ' or ' + HOW_AR + ' (their language). WhatsApp: this short note, then the sheet as a document. Other products: send the proposal as before, without this sheet. The timings in the proposal must match the sheet.',
       wa_en=f"""Hello {{name}}, I've emailed you the proposal for {{service}}: scope, timeline, a fixed price and the payment stages. {HOW_LINE_EN} If anything is unclear, just reply here.

{SIG_EN}""",
       wa_ar=f"""مرحباً {{name}}، أرسلتُ إلى بريدكم الإلكتروني العرض الخاص بـ{{service}}، ويشمل نطاق العمل والجدول الزمني والسعر الثابت ومراحل الدفع. {HOW_LINE_AR} وإن كان أي شيء غير واضح، يكفي الرد هنا.

{SIG_AR}""",
       mail_subj_en='Your Global Link proposal — {service}',
       mail_subj_ar='عرض جلوبال لينك — {service}',
       mail_en=f"""Dear {{name}},

Thank you for your time on the demo. As promised, the proposal for {{service}} is attached. It covers the scope we discussed, the timeline, the payment stages and what is included after go-live.

{HOW_LINE_EN}

The proposal is valid until {{valid_until}}. I'm happy to walk your team through it on a short call (Monday to Thursday).

{MAIL_SIG_EN}""",
       mail_ar=f"""السادة {{name}} المحترمون،

شكراً لوقتكم خلال العرض التوضيحي. وكما وعدتُ، أرفقتُ لكم العرض الخاص بـ{{service}}، ويشمل نطاق العمل الذي ناقشناه والجدول الزمني ومراحل الدفع وما يتضمنه العمل بعد التشغيل.

{HOW_LINE_AR}

العرض ساري حتى {{valid_until}}. ويسعدني أن أشرحه لفريقكم في اتصال قصير (من الإثنين إلى الخميس).

{MAIL_SIG_AR}"""),
  dict(key='fu2', by='abrar', en='Proposal follow-up · day 2', ar='متابعة العرض · اليوم الثاني',
       when='Two working days after the proposal was sent. Offer a short walk-through with whoever decides.',
       wa_en=f"""Hello {{name}}, did you get a chance to look at the proposal? If it helps, I can walk you and whoever else decides through it in 15 minutes on Teams. Reply with a day from Monday to Thursday that suits you and our team will send the invitation.

{SIG_EN}""",
       wa_ar=f"""مرحباً {{name}}، هل سنحت لكم الفرصة للاطلاع على العرض؟ إن كان ذلك مفيداً، يمكنني شرحه في 15 دقيقة عبر Teams لكم ولمن سيشارك في القرار. أخبروني بيوم يناسبكم من الإثنين إلى الخميس وسيرسل لكم فريقنا الدعوة.

{SIG_AR}""",
       mail_subj_en='Your Global Link proposal: a 15-minute walk-through?',
       mail_subj_ar='عرض جلوبال لينك: هل نراجعه معاً في 15 دقيقة؟',
       mail_en=f"""Dear {{name}},

I hope the proposal for {{service}} reached you well. If it would help, I can go through it in 15 minutes on Teams with you and anyone else who will be part of the decision, and answer questions on scope, timeline and payment stages.

Reply with a day from Monday to Thursday that suits you and our team will send the Teams invitation.

{MAIL_SIG_EN}""",
       mail_ar=f"""السادة {{name}} المحترمون،

أرجو أن يكون العرض الخاص بـ{{service}} قد وصلكم. وإن كان ذلك مفيداً، يمكنني مراجعته معكم في 15 دقيقة عبر Teams، بحضور كل من سيشارك في القرار، والإجابة عن الأسئلة المتعلقة بنطاق العمل والجدول الزمني ومراحل الدفع.

أخبرونا بيوم يناسبكم من الإثنين إلى الخميس وسيرسل لكم فريقنا دعوة Teams.

{MAIL_SIG_AR}"""),
  dict(key='fu5', by='abrar', en='Proposal follow-up · day 5', ar='متابعة العرض · اليوم الخامس',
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
  dict(key='accept-web', by='abrar', en='Written yes · company website / business portal (agreement, first invoice, Project start checklist)', ar='الموافقة الكتابية · موقع شركة / بوابة أعمال (الاتفاقية والفاتورة الأولى وقائمة ما نحتاجه للبدء)',
       when='Company websites and business portals only, the same day the client accepts the quote in writing (to you, or forwarded by the support team with U3). Email: attach the service agreement and the first invoice (payment stages as in the quote), then ' + START_EN + ' or ' + START_AR + ' (their language). WhatsApp: this short note, then the checklist as a document. Other products: send the agreement and invoice as before, without the checklist. Status Won only when the first payment is received; then Abrar tells the support team "paid — book the kick-off" and they book the kick-off Teams call (enquiry SOP v1.10 step 9, message kick-invite; website 30 min, portal 45 min). Same text as the sales follow-up kit v1.19 sequence B "On the written yes".',
       wa_en=f"""Hello {{name}},

Thank you for choosing Global Link — we're glad to start on {{service}} for {{company}}. I'm sending the service agreement and the first invoice by email today. {START_LINE_EN} Please never send passwords in chat, WhatsApp or email. {KICK_WA_EN}

{SIG_EN}""",
       wa_ar=f"""مرحباً {{name}}،

شكراً لاختياركم جلوبال لينك، ويسعدنا أن نبدأ العمل على {{service}} لـ{{company}}. سأرسل لكم اتفاقية الخدمة والفاتورة الأولى بالبريد الإلكتروني اليوم. {START_LINE_AR} ونرجو عدم إرسال كلمات المرور في المحادثات أو واتساب أو البريد الإلكتروني. {KICK_WA_AR}

{SIG_AR}""",
       mail_subj_en='Welcome to Global Link — {service} for {company}',
       mail_subj_ar='مرحباً بكم في جلوبال لينك — {service} لـ{company}',
       mail_en=f"""Dear {{name}},

Thank you for choosing Global Link. Attached are the service agreement and the first invoice for {{service}}, with the payment stages as in your quote.

{START_LINE_EN} You can simply reply to this email with the files.

Please never send passwords by email or WhatsApp: if hosting is needed, we set it up, or you add us as a user.

{KICK_MAIL_EN}

{MAIL_SIG_EN}""",
       mail_ar=f"""السادة {{name}} المحترمون،

شكراً لاختياركم جلوبال لينك. مرفق لكم اتفاقية الخدمة والفاتورة الأولى الخاصة بـ{{service}}، بمراحل الدفع نفسها الواردة في عرض السعر.

{START_LINE_AR} ويمكنكم ببساطة الرد على هذا البريد مع الملفات.

ونرجو عدم إرسال كلمات المرور عبر البريد الإلكتروني أو واتساب: إن احتاج الأمر إلى استضافة فنحن نتولى إعدادها، أو تضيفوننا مستخدمين لديكم.

{KICK_MAIL_AR}

{MAIL_SIG_AR}"""),
]

# v1.7: same-day recap versions that carry the buyer Q&A sheet line (items 20bi / 20bk).
QA_SHEETS = [
  dict(key='thanks-ai', en='Same-day recap · AI reading + payroll (with the Q&A sheet)', ar='ملخص اليوم نفسه · قراءة المستندات بالذكاء الاصطناعي والرواتب (مع ورقة الأسئلة)',
       file_en='Global-Link-AI-Timesheet-Reading-QA-EN.pdf', file_ar='Global-Link-AI-Timesheet-Reading-QA-AR.pdf',
       topic_en='the questions companies ask us most about AI timesheet reading',
       topic_ar='أكثر الأسئلة التي تطرحها علينا الشركات حول قراءة كشوف الدوام بالذكاء الاصطناعي',
       who_en='your colleagues', who_ar='زملاؤكم'),
  dict(key='thanks-nursery', en='Same-day recap · nursery & school platform (with the Q&A sheet)', ar='ملخص اليوم نفسه · منصة الحضانات والمدارس (مع ورقة الأسئلة)',
       file_en='Global-Link-Nursery-Platform-QA-EN.pdf', file_ar='Global-Link-Nursery-Platform-QA-AR.pdf',
       topic_en='the questions nursery owners ask us most about the platform',
       topic_ar='أكثر الأسئلة التي يطرحها علينا أصحاب الحضانات حول المنصة',
       who_en='your colleagues', who_ar='زملاؤكم'),
  dict(key='thanks-web', en='Same-day recap · websites & business portals (with the Q&A sheet)', ar='ملخص اليوم نفسه · المواقع الإلكترونية وبوابات الأعمال (مع ورقة الأسئلة)',
       file_en='Global-Link-Websites-and-Portals-QA-EN.pdf', file_ar='Global-Link-Websites-and-Portals-QA-AR.pdf',
       topic_en='the questions company owners ask us most about websites and business portals',
       topic_ar='أكثر الأسئلة التي يطرحها علينا أصحاب الشركات حول المواقع الإلكترونية وبوابات الأعمال',
       who_en='your colleagues', who_ar='زملاؤكم', calc=False),
  # v1.11 (25 Dec 2026, item 20cb): schools & training centres buyer Q&A sheet (item 20bz, src/schools-faq/dist).
  # Topic wording identical to the sales follow-up kit v1.14 day-5 line (schools segment).
  dict(key='thanks-school', en='Same-day recap · schools & training centres (with the Q&A sheet)', ar='ملخص اليوم نفسه · المدارس ومراكز التدريب (مع ورقة الأسئلة)',
       file_en='Global-Link-Schools-and-Training-Centres-QA-EN.pdf', file_ar='Global-Link-Schools-and-Training-Centres-QA-AR.pdf',
       topic_en='the questions training centres and schools ask us most before they move enrolment, attendance, fees and certificates into one system',
       topic_ar='أكثر الأسئلة التي تطرحها علينا مراكز التدريب والمدارس قبل نقل التسجيل والحضور والرسوم والشهادات إلى نظام واحد',
       who_en='your colleagues', who_ar='زملاؤكم', calc=False),
]

def _with_sheet(q):
    t = MESSAGES[6]; assert t['key'] == 'thanks'
    wa_en = f"I'm sending a two-page sheet right after this message, with straight answers to {q['topic_en']}, so {q['who_en']} can read them too."
    wa_ar = f"وسأرسل لكم بعد هذه الرسالة مباشرةً ورقة من صفحتين تجيب بوضوح عن {q['topic_ar']}، ليطّلع عليها {q['who_ar']} أيضاً."
    ml_en = f"I have attached a two-page sheet with straight answers to {q['topic_en']}, so {q['who_en']} can read them too."
    ml_ar = f"وقد أرفقتُ لكم ورقة من صفحتين تجيب بوضوح عن {q['topic_ar']}، ليطّلع عليها {q['who_ar']} أيضاً."
    def ins(text, marker, line):
        assert text.count(marker) == 1, marker
        return text.replace(marker, line + '\n\n' + marker)
    return dict(key=q['key'], by='abrar', en=q['en'], ar=q['ar'],
        when=f"Same moment and rules as the recap above. Email: attach {q['file_en']} (English) or {q['file_ar']} (Arabic), their language. WhatsApp: send the same PDF as a document straight after the recap." + (" Put the calculator estimate in {what} as above." if q.get('calc', True) else " No calculator for this product."),
        wa_en=ins(t['wa_en'], 'If I missed anything', wa_en),
        wa_ar=ins(t['wa_ar'], 'إن فاتني أي شيء', wa_ar),
        mail_subj_en="Thank you, {name}: recap of today's demo, Q&A sheet and next step",
        mail_subj_ar='شكراً لكم: ملخص العرض التوضيحي اليوم وورقة الأسئلة والخطوة التالية',
        mail_en=ins(t['mail_en'], 'If anyone else at', ml_en),
        mail_ar=ins(t['mail_ar'], 'وإن رغب أي شخص آخر', ml_ar))

MESSAGES[7:7] = [_with_sheet(q) for q in QA_SHEETS]

# v1.9 (24 Dec 2026, item 20bv): two business-portal recap versions = the websites & portals recap + one line about the
# attached portal flyer (items 20bq / 20br / 20bt). Files and industry table: src/enquiry-sop/content.py PORTAL_FLYERS (SOP v1.4).
PORTAL_FLYERS, PORTAL_OVERVIEW_EN, PORTAL_OVERVIEW_AR = _sop.PORTAL_FLYERS, _sop.PORTAL_OVERVIEW_EN, _sop.PORTAL_OVERVIEW_AR
PORTAL_RECAPS = [
  dict(key='thanks-portal', en='Same-day recap · business portal, flyer industry (Q&A sheet + industry flyer)', ar='ملخص اليوم نفسه · بوابة أعمال لقطاع له نشرة (ورقة الأسئلة + نشرة القطاع)',
       files='the industry flyer from the table in the enquiry SOP v1.15 (Global-Link-Portal-Flyer-P1…P17-….pdf, one file: English front + Arabic back)',
       wa_en="I'm also sending our one-page flyer on the business portal we build for your industry (English on one side, Arabic on the other).",
       wa_ar='وسأرسل لكم أيضاً نشرة من صفحة واحدة عن بوابة الأعمال التي نبنيها لقطاعكم (بالإنجليزية على وجه وبالعربية على الوجه الآخر).',
       ml_en='I have also attached our one-page flyer on the business portal we build for your industry (English on one side, Arabic on the other).',
       ml_ar='وأرفقتُ أيضاً نشرة من صفحة واحدة عن بوابة الأعمال التي نبنيها لقطاعكم (بالإنجليزية على وجه وبالعربية على الوجه الآخر).'),
  dict(key='thanks-portal-o', en='Same-day recap · business portal, other industry (Q&A sheet + overview sheet)', ar='ملخص اليوم نفسه · بوابة أعمال لقطاع آخر (ورقة الأسئلة + صفحة بوابات الأعمال)',
       files=f'the portal flyers overview sheet in their language ({PORTAL_OVERVIEW_EN} or {PORTAL_OVERVIEW_AR})',
       wa_en="I'm also sending a one-page overview of the business portals we build for different industries, so you can see what a portal for your work could include.",
       wa_ar='وسأرسل لكم أيضاً صفحة واحدة تعرض بوابات الأعمال التي نبنيها لمختلف القطاعات، لتروا ما يمكن أن تتضمنه بوابة تناسب عملكم.',
       ml_en='I have also attached a one-page overview of the business portals we build for different industries, so you can see what a portal for your work could include.',
       ml_ar='وأرفقتُ أيضاً صفحة واحدة تعرض بوابات الأعمال التي نبنيها لمختلف القطاعات، لتروا ما يمكن أن تتضمنه بوابة تناسب عملكم.'),
]
def _with_flyer(r):
    i = [m['key'] for m in MESSAGES].index('thanks-web'); t = MESSAGES[i]
    def ins(text, marker, line):
        assert text.count(marker) == 1, marker
        return text.replace(marker, line + '\n\n' + marker)
    return dict(key=r['key'], by='abrar', en=r['en'], ar=r['ar'],
        when=f"Business-portal demos (services first). Same moment and rules as the websites & portals recap above, plus {r['files']}. Email: attach the Q&A sheet first, then the flyer. WhatsApp: send both PDFs as documents straight after the recap, Q&A sheet first. No calculator for this product.",
        wa_en=ins(t['wa_en'], 'If I missed anything', r['wa_en']),
        wa_ar=ins(t['wa_ar'], 'إن فاتني أي شيء', r['wa_ar']),
        mail_subj_en="Thank you, {name}: recap of today's demo, Q&A sheet, portal flyer and next step",
        mail_subj_ar='شكراً لكم: ملخص العرض التوضيحي اليوم وورقة الأسئلة ونشرة بوابة الأعمال والخطوة التالية',
        mail_en=ins(t['mail_en'], 'If anyone else at', r['ml_en']),
        mail_ar=ins(t['mail_ar'], 'وإن رغب أي شخص آخر', r['ml_ar']))
_i = [m['key'] for m in MESSAGES].index('thanks-web') + 1
MESSAGES[_i:_i] = [_with_flyer(r) for r in PORTAL_RECAPS]

# v1.10 (25 Dec 2026, item 20by): two company-website recap versions = the websites & portals recap + one line about the
# attached website flyer (item 20bw). Files and industry table: src/enquiry-sop/content.py WEBSITE_FLYERS (SOP v1.5).
WEBSITE_FLYERS, WEBSITE_OVERVIEW_EN, WEBSITE_OVERVIEW_AR = _sop.WEBSITE_FLYERS, _sop.WEBSITE_OVERVIEW_EN, _sop.WEBSITE_OVERVIEW_AR
WEB_RECAPS = [
  dict(key='thanks-web-w', en='Same-day recap · company website, flyer industry (Q&A sheet + industry website flyer)', ar='ملخص اليوم نفسه · موقع إلكتروني لقطاع له نشرة (ورقة الأسئلة + نشرة الموقع للقطاع)',
       files='the industry website flyer from the table in the enquiry SOP v1.12 (Global-Link-Website-Flyer-W1…W14-….pdf, one file: English front + Arabic back)',
       wa_en="I'm also sending our one-page flyer on the company websites we build for your industry, with a sample site (English on one side, Arabic on the other).",
       wa_ar='وسأرسل لكم أيضاً نشرة من صفحة واحدة عن المواقع الإلكترونية التي نبنيها لشركات قطاعكم، مع موقع نموذجي (بالإنجليزية على وجه وبالعربية على الوجه الآخر).',
       ml_en='I have also attached our one-page flyer on the company websites we build for your industry, with a sample site (English on one side, Arabic on the other).',
       ml_ar='وأرفقتُ أيضاً نشرة من صفحة واحدة عن المواقع الإلكترونية التي نبنيها لشركات قطاعكم، مع موقع نموذجي (بالإنجليزية على وجه وبالعربية على الوجه الآخر).'),
  dict(key='thanks-web-o', en='Same-day recap · company website, other industry (Q&A sheet + website flyers overview)', ar='ملخص اليوم نفسه · موقع إلكتروني لقطاع آخر (ورقة الأسئلة + صفحة المواقع الإلكترونية)',
       files=f'the website flyers overview sheet in their language ({WEBSITE_OVERVIEW_EN} or {WEBSITE_OVERVIEW_AR})',
       wa_en="I'm also sending a one-page overview of the bilingual company websites we build for different industries, so you can see the style and what a website for your company could include.",
       wa_ar='وسأرسل لكم أيضاً صفحة واحدة تعرض المواقع الإلكترونية ثنائية اللغة التي نبنيها للشركات في قطاعات مختلفة، لتروا أسلوبنا وما يمكن أن يتضمنه موقع شركتكم.',
       ml_en='I have also attached a one-page overview of the bilingual company websites we build for different industries, so you can see the style and what a website for your company could include.',
       ml_ar='وأرفقتُ أيضاً صفحة واحدة تعرض المواقع الإلكترونية ثنائية اللغة التي نبنيها للشركات في قطاعات مختلفة، لتروا أسلوبنا وما يمكن أن يتضمنه موقع شركتكم.'),
]
def _with_web_flyer(r):
    m = _with_flyer(r)
    m['when'] = m['when'].replace('Business-portal demos (services first).', 'Company-website demos (services first).')
    m['mail_subj_en'] = "Thank you, {name}: recap of today's demo, Q&A sheet, website flyer and next step"
    m['mail_subj_ar'] = 'شكراً لكم: ملخص العرض التوضيحي اليوم وورقة الأسئلة ونشرة الموقع الإلكتروني والخطوة التالية'
    return m
_i = [m['key'] for m in MESSAGES].index('thanks-portal-o') + 1
MESSAGES[_i:_i] = [_with_web_flyer(r) for r in WEB_RECAPS]

# v1.12 (26 Dec 2026, item 20cd): the schools recap also carries the schools & training centres portal flyer P14 (item 20cc,
# src/portal-flyers/dist, A4 English front + Arabic back) — same file as the enquiry SOP v1.7 table and sales kit v1.15 day 5.
SCHOOL_FLYER = dict(file=[f for n, _, _, f in _sop.PORTAL_FLYERS if n == 'P14'][0],
    wa_en="I'm also sending our one-page flyer on the system we build for training centres and schools (English on one side, Arabic on the other).",
    wa_ar='وسأرسل لكم أيضاً نشرة من صفحة واحدة عن النظام الذي نبنيه لمراكز التدريب والمدارس (بالإنجليزية على وجه وبالعربية على الوجه الآخر).',
    ml_en='I have also attached our one-page flyer on the system we build for training centres and schools (English on one side, Arabic on the other).',
    ml_ar='وأرفقتُ أيضاً نشرة من صفحة واحدة عن النظام الذي نبنيه لمراكز التدريب والمدارس (بالإنجليزية على وجه وبالعربية على الوجه الآخر).')
def _add_school_flyer(m):
    def ins(text, marker, line):
        assert text.count(marker) == 1, marker
        return text.replace(marker, line + '\n\n' + marker)
    m['en'] = 'Same-day recap · schools & training centres (Q&A sheet + portal flyer P14)'
    m['ar'] = 'ملخص اليوم نفسه · المدارس ومراكز التدريب (مع ورقة الأسئلة ونشرة القطاع)'
    m['when'] = m['when'].replace(' No calculator for this product.', f" Then the schools & training centres portal flyer {SCHOOL_FLYER['file']} (one file: English front + Arabic back) — email: attach it after the Q&A sheet; WhatsApp: send it as a second document. No calculator for this product.")
    m['wa_en'] = ins(m['wa_en'], 'If I missed anything', SCHOOL_FLYER['wa_en'])
    m['wa_ar'] = ins(m['wa_ar'], 'إن فاتني أي شيء', SCHOOL_FLYER['wa_ar'])
    m['mail_en'] = ins(m['mail_en'], 'If anyone else at', SCHOOL_FLYER['ml_en'])
    m['mail_ar'] = ins(m['mail_ar'], 'وإن رغب أي شخص آخر', SCHOOL_FLYER['ml_ar'])
    m['mail_subj_en'] = "Thank you, {name}: recap of today's demo, Q&A sheet, flyer and next step"
    m['mail_subj_ar'] = 'شكراً لكم: ملخص العرض التوضيحي اليوم وورقة الأسئلة والنشرة والخطوة التالية'
    return m
[_add_school_flyer(m) for m in MESSAGES if m['key'] == 'thanks-school']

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
           contact='Global Link team · +971 50 524 2292 · info@global-link.ae · global-link.ae')),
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
           contact='فريق جلوبال لينك · +971 50 524 2292 · info@global-link.ae · global-link.ae')),
}

REVIEW = [
    'v1.20 (29 Dec 2026, item 20dh): business-portal demos for recruitment agencies now have their own portal flyer P17 (item 20dg, A4, English front + Arabic back; set-5 sample screens, invented agency and candidates): pre-demo checklist and recap thanks-portal name P1–P17 and the enquiry SOP v1.15 table. Manpower supply companies keep the AI timesheet reading route (no P17). No candidate-number or visa / work-permit promises. No message text changed.',
    'v1.19 (29 Dec 2026, item 20df): business-portal demos for law firms and legal consultants now have their own portal flyer P16 (item 20de, A4, English front + Arabic back; set-5 sample screens, invented firm, clients and matters): pre-demo checklist and recap thanks-portal name P1–P16 and the enquiry SOP v1.14 table. Practice management only — no legal advice, no court-system link. No message text changed.',
    'v1.18 (29 Dec 2026, item 20dd): business-portal demos for accounting, audit and tax firms now have their own portal flyer P15 (item 20dc, A4, English front + Arabic back; set-4 sample screens, invented firm and clients): pre-demo checklist and recap thanks-portal name P1–P15 and the enquiry SOP v1.13 table (an accounting firm asking for a system now gets P15 instead of the overview; one asking for a website keeps W14 — never both flyers). No message text changed.',
    'v1.17 (29 Dec 2026, item 20db): company-website demos for accounting, bookkeeping and tax firms now have their own website flyer W14 (item 20da, A4, English front + Arabic back, sample site of the fictional Quillmark Accounting & Tax): pre-demo checklist and recap thanks-web-w name W1–W14 and the enquiry SOP v1.12 table; a firm asking for a system gets the portal flyers overview, never both. No message text changed.',
    'v1.16 (27 Dec 2026, item 20cp): company-website demos for training centres now have their own website flyer W13 (item 20co, A4, English front + Arabic back, sample site of the fictional Talewood Training Institute): pre-demo checklist and recap thanks-web-w name W1–W13 and the enquiry SOP v1.11 table; a training centre asking for a website gets W13 with recap thanks-web-w, one asking for a system keeps thanks-school (Q&A sheet + P14) — never both flyers. No message text changed.',
    'v1.15 (27 Dec 2026, item 20cm): the kick-off call (delivery & hand-over kit v1.2 part 0, item 20ck; enquiry SOP v1.10 step 9, item 20cl) is now named in the written-yes message accept-web — WhatsApp EN + AR one sentence ("our team will book a short kick-off call with you on Microsoft Teams" after the first payment), email EN + AR: 30 minutes for a website, 45 for a business portal, Monday to Thursday, test-version date and the one approver agreed on the call (replaces "we will confirm the kick-off date"); when line and website & portal script close say who books it. Text identical to the sales follow-up kit v1.19 sequence B "On the written yes". Arabic written and checked by Claude. Check once: the 30 / 45-minute lengths match how you want to run kick-offs.',
    'v1.14 (26 Dec 2026, item 20cj): the Project start checklist (item 20ch, 2 A4 pages, EN / AR: what we need from you, tick boxes, "Needed to start" / "Can follow", no passwords) goes to company-website and business-portal clients on their written yes — new Abrar message accept-web (WhatsApp + email, EN + AR, straight after fu5) with the service agreement and first invoice; website & portal script close says what happens on a yes. Same files and line as the sales follow-up kit v1.17 sequence B "On the written yes" and the enquiry SOP v1.9 (step 8, U3, START-ADD). Arabic written and checked by Claude. Check once: the agreement and invoice can go out the same day, and for a portal the quote names the first stage.',
    'v1.13 (26 Dec 2026, item 20cg): the How a project works sheet (item 20ce, 2 A4 pages, EN / AR: six steps, timings, what we need, always in writing; no prices) for company websites and business portals: pre-demo checklist website line, website & portal script ("How it works" step, close, "How long does it take?" answer now with the sheet\'s timings: company website 2–4 weeks, portal a few weeks in stages), and a new message proposal-web (WhatsApp + email, EN + AR) that sends the sheet with the proposal. Same file and line as the sales follow-up kit v1.16 and the enquiry SOP v1.8 (HOW-ADD). Arabic written and checked by Claude. Check once: the timings match the proposal you send.',
    'v1.12 (26 Dec 2026, item 20cd): training centres, institutes and schools also get the schools & training centres portal flyer P14 (item 20cc, A4, English front + Arabic back; paying online left out as in the Q&A sheet): pre-demo checklist nursery & school line (still one page), nursery & school script close, and the schools recap thanks-school now carries one more line (WhatsApp + email, EN + AR) and sends the flyer after the Q&A sheet. Portal flyer range P1–P14, table in the enquiry SOP v1.7; same file as the sales follow-up kit v1.15 day 5. Arabic written and checked by Claude.',
    'v1.11 (25 Dec 2026, item 20cb): training centres, institutes and schools now get their own two-page buyer Q&A sheet (item 20bz, A4, EN / AR, no prices, no paying-online claim, no named regulator) instead of the nursery sheet: pre-demo checklist (nursery & school line), nursery & school script close, new same-day recap version thanks-school (WhatsApp + email, EN + AR, no calculator). Topic wording identical to the sales follow-up kit v1.14 day 5 and the enquiry SOP v1.6. Check once (from 20bz): the sheet says enquiries from the website, calls and WhatsApp are kept in one place — confirm the enquiry list is part of the build you offer.',
    'v1.10 (25 Dec 2026, item 20by): company-website demos (services first) now send the industry\'s one-page website flyer (W1–W12, A4, English front + Arabic back, sample sites of fictional companies from the demo set; item 20bw) or, for any other industry, the website flyers overview sheet (EN or AR) with the recap: pre-demo checklist line, website script close, two new same-day recap versions (WhatsApp + email, EN + AR) built from the websites & portals recap with one extra line. One flyer per recap: portal OR website. Industry table and files shared with the enquiry SOP v1.5 and the sales follow-up kit v1.13. Arabic written and checked by Claude.',
    'v1.9 (24 Dec 2026, item 20bv): business-portal demos (services first) now send the industry\'s one-page portal flyer (P1–P13, A4, English front + Arabic back; items 20bq / 20br / 20bt) or, for any other industry, the portal flyers overview sheet (EN or AR) with the recap: pre-demo checklist line, website & portal script close, two new same-day recap versions (WhatsApp + email, EN + AR) built from the websites & portals recap with one extra line. Industry table and files shared with the enquiry SOP v1.4 and the sales follow-up kit v1.12. Arabic written and checked by Claude. Check once: two PDFs after a WhatsApp recap — fine, or send only the flyer on WhatsApp?',
    'v1.8 (24 Dec 2026): services first (Abrar, 23 Dec 21:34). The website script now covers business-portal enquiries too and uses the company websites & business portals buyer Q&A sheet (item 20bo, 2 A4 pages, EN / AR): ready in the pre-demo checklist, promised at the close, attached to a third same-day recap version (WhatsApp + email, EN + AR). No prices in the sheet; approved client names only. Check once before first use: the sheet\'s timings (one-page review within a week, larger sites 2–4 weeks, portals a few weeks) and free updates in the first year.',
    'v1.7 (23 Dec 2026): two same-day recap versions (WhatsApp + email, EN + AR) for AI reading + payroll and for the nursery & school platform carry one line about the attached two-page buyer Q&A sheet (items 20bi / 20bk), worded as in the sales kit day-5 message. Email: attach the PDF in their language; WhatsApp: send the PDF as a document straight after the recap. The general recap stays for websites. Arabic written and checked by Claude.',
    'v1.6 (23 Dec 2026): the nursery & school platform script uses the nursery buyer Q&A sheet (item 20bk, 2 A4 pages, EN / AR): ready in the pre-demo checklist, promised at the close, attached to the same-day recap. Its answers come only from the checked landing-page, flyer, calculator and demo-kit wording; no prices, no trial offer, no online-payment claim, no hosting location or backup schedule, no product name. Check once before first use: training "about 45 minutes per group" and "we stay with you in the first week".',
    'v1.5 (23 Dec 2026): the AI reading + payroll script uses the buyer Q&A sheet (item 20bi, 2 A4 pages, EN / AR): ready in the pre-demo checklist, promised at the close, attached to the same-day recap. Every answer in it comes from the verified landing-page wording; no prices, no accuracy %, no real figures. Two sentences are new (data flow to the Claude API, cover names first): read them once before first use.',
    'v1.4 (23 Dec 2026): the nursery & school platform script uses the nursery admin time calculator (item 20bf, offline HTML EN / AR) in minutes 2–5 — the nursery\'s own numbers on screen (daily reports, notices, fees, learning journals, staff and payroll), staff hours saved go into the recap. Estimate only, never a quote; no AED value unless the nursery gives a staff-hour cost. Pre-demo checklist: calculator open and reloaded. The calculator shows no product name, prices or online-payment claim and is NOT on the website (a public page needs Abrar\'s OK).',
    'v1.3 (21 Dec 2026): the AI reading + payroll script uses the payroll time calculator (item 20bd, offline HTML EN / AR) in minutes 2–5 — the client\'s own numbers on screen, hours saved go into the recap. Estimate only, never a quote; no AED value unless the client gives an office-hour cost. Pre-demo checklist: calculator open and reloaded. The calculator is NOT on the website (a public page needs Abrar\'s OK).',
    'v1.2 (20 Dec 2026, name sweep): every sign-off, email signature and intro screen 5 now reads "Global Link team" / «فريق جلوبال لينك» with info@global-link.ae (standing rule 20 Dec: never name Abrar or call anyone "founder" in Global Link material). The staff messages come from the P8 SOP v1.1.',
    'Arabic written and checked by Claude (formal MSA). Abrar to read it once before first use.',
    'v1.1 (22:06 / 22:09 / 22:12 changes): no public booking link anywhere. Before the call the support team sends the messages (enquiry reply, confirmation, reminder, no-show, weekend reply) from the P8 SOP; after the call Abrar sends the recap and follow-ups. {PRIVATE_BOOKING_LINK} appears only in the support team\'s enquiry reply (Route A) and works once the Bookings page is set up (on hold until after Tue 22 Dec); until then they use the 2-slot reply (Route B).',
    'Nursery close: the trial with the nursery\'s own name and logo needs Stage 1 (Go Ahead). Until then, close on the written proposal.',
    'Nursery data-safety answer: confirm hosting (AWS UAE or current) and the backup schedule before putting them in a proposal.',
    'AI reading: the public demo is not uploaded (Go Ahead + Claude API key). Show sample results or run it locally.',
    'Intro deck screen 3 lists all approved clients (17 Dec list). Remove any name a client later asks to hide.',
    '"Most one-page websites are ready for review within a week": confirm it fits the current workload.',
    'Legal name Global Link Technology Solutions L.L.C – S.P.C (licence CN-6932282) since 22 Dec 2026.',
]
