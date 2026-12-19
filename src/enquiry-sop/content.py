"""P8 · Enquiry-to-meeting SOP content (EN procedure; client messages EN + AR).
Shared with the demo kit v1.1 (P6b): import MESSAGES / SLOT_GRID from here."""

V = 'v1.0'
DATE = '19 Dec 2026'
INFO = 'info@global-link.ae'
SIGN_EN = '{your_name} · Global Link team · info@global-link.ae · global-link.ae'
SIGN_AR = '{your_name} · فريق جلوبال لينك · info@global-link.ae · global-link.ae'

PURPOSE = ('Every enquiry gets a fast, friendly reply and, where it fits, a free 20-minute online demo on Microsoft Teams with '
           'Muhammad Abrar, booked by the Global Link team in a free slot of his calendar. Clients never book themselves. '
           'This procedure is for the Global Link support team member who looks after info@global-link.ae and Abrar\'s meetings.')

SOURCES = [
    ('Email', 'info@global-link.ae', 'All forms (website contact page and landing pages) send here. Direct emails too.'),
    ('Website / landing-page form', 'arrives in info@ as an email', 'Fields: name, company, phone, email, service, message; from landing pages v2.0 also "Preferred time" and "Meeting type".'),
    ('WhatsApp', 'Global Link business WhatsApp', 'Reply in WhatsApp; ask for an email address so the Teams invitation can be sent.'),
    ('Phone call', 'Global Link number', 'Note the details straight into the log, then follow the same steps.'),
    ('Referral / Abrar forwards', 'from Abrar', 'Abrar forwards a contact; treat it as a new enquiry (source "Referral").'),
]

TARGETS = [
    ('First reply', 'within 2 working hours of the enquiry arriving (your working hours)'),
    ('Teams invitation', 'the same day the client picks a time'),
    ('Update Abrar', 'as soon as the call is booked (one WhatsApp message to Abrar only)'),
    ('Log', 'every real enquiry, the same day (spam, job seekers and suppliers are not logged)'),
    ('Unanswered enquiry', 'one follow-up after 2 working days, then close as "Lost — no reply" after 7 days'),
]

STEPS = [
    ('1', 'Read', 'Open the enquiry. Check: is it a real client enquiry (not a job seeker, supplier or spam)? Which service? Which language did they write in? Is it an existing client with a support problem (then tell Abrar at once, do not book a demo)?'),
    ('2', 'Log it', 'Add a row in the enquiry log: date, source, name, company, need, status "New". Give it the next reference (ENQ-YYMMDD-NN).'),
    ('3', 'Reply and confirm the need', 'Send template T1 (or T5 at the weekend) in the client\'s language — Arabic if they wrote in Arabic. Ask the 2–3 qualifying questions. Status → "Replied".'),
    ('4', 'Qualify', 'From their answer, fill in the log: company, industry, emirate, size (children / staff), what they need first, online or office, who will join. You do not need every answer before offering times.'),
    ('5', 'Offer 2 slots', 'Check Abrar\'s calendar (rules below). Offer 2 free slots on 2 different days, Monday–Thursday, 10:00–15:00. Put both as "Tentative · hold" in the calendar so nobody else takes them.'),
    ('6', 'Send the Teams invitation', 'When they pick one: open the hold in Abrar\'s calendar, turn it into a Teams meeting from Abrar\'s calendar, add the client\'s email, paste the T2 text, send. Delete the other hold. Send T2 on WhatsApp too. Status → "Call booked".'),
    ('7', 'Update Abrar', 'Send the "Update Abrar" message (U1) in your direct WhatsApp chat with Abrar. Nothing in groups.'),
    ('8', 'Remind', 'The working day before the call (by 16:00), send T3. On the call day, check at 09:30 that the meeting is still in the calendar and not moved.'),
    ('9', 'After the call', 'If they did not join after 10 minutes: send T4 and offer 2 new slots. If the demo happened: status → "Demo done"; Abrar sends the recap and the proposal himself; you set the next-step date he gives you.'),
]

SLOT_GRID = ['10:00', '10:45', '11:30', '12:15', '13:00', '13:45', '14:30']
CAL_RULES = [
    'Online meetings only Monday to Thursday, 10:00–15:00 (UAE time). The last slot starts at 14:30.',
    'Use the slot grid: 10:00 · 10:45 · 11:30 · 12:15 · 13:00 · 13:45 · 14:30. Each booking is a 30-minute block (20-minute demo + questions), so 15 minutes stay free between calls.',
    'Never book over, or move, anything already in Abrar\'s calendar. Office and physical meetings for other projects are always entered first and always win. A "Private", "Tentative" or "Busy" entry counts as taken.',
    'Leave 1 hour free before and after any meeting that is outside Abrar\'s office (travel time).',
    'Maximum 4 online demos a day. If a day already has 4, offer the next day.',
    'Friday: no meetings at all. Saturday and Sunday: no online meetings — Abrar handles WhatsApp and phone calls himself; you may book their online demo for Monday–Thursday.',
    'Offer slots from the next working day (not the same day unless Abrar says so), and on 2 different days.',
    'Hold the 2 offered slots as "Tentative · hold — {company}". Remove holds that were not chosen, and any hold without a reply after 2 working days.',
    'Time zone is always UAE time (GST, UTC+4). For a client abroad, write both times in the message.',
    'If Abrar adds, moves or cancels a meeting himself, his change wins. If a booked demo has to move, send T6 at once with 2 new slots.',
]

OUTLOOK_STEPS = [
    'Outlook → Calendar → open Abrar\'s shared calendar (it appears under "People\'s calendars" / "Shared calendars").',
    'Click the "Tentative · hold" entry the client chose (or a free slot) → in the meeting window check the "From" / organiser is Abrar\'s calendar.',
    'Title: Global Link · online demo · {company} ({need})',
    'Turn on "Teams meeting" (if it is not on already). Location fills in as Microsoft Teams meeting.',
    'Required attendee: the client\'s email (and anyone they asked to bring). Do not add other clients.',
    'Body: paste the T2 text in the client\'s language above the Teams joining details.',
    'Time: the 30-minute block. Show as: Busy. Reminder: 15 minutes. Category: "GL online demo" (create it once).',
    'Send. Copy the Teams join link from the sent invitation for the WhatsApp version of T2 and for the log.',
    'Use "Scheduling Assistant" before sending to see that Abrar is free for the full 30 minutes.',
]

VISIT_RULES = [
    'Never confirm an office visit yourself.',
    'Reply with T7, then ask Abrar in your direct chat (U3). Wait for his answer before replying with a date.',
    'Visits are mainly for signing, onboarding or a serious buyer who asks. An online demo first is normally the better offer.',
]

ESCALATE = [
    ('Price questions', 'Say Abrar will go through options and prices in the call. The only price you may give: one-page websites from AED 2,500.'),
    ('Discounts, contracts, payment, invoices', 'Never answer; tell Abrar.'),
    ('An existing client with a problem', 'Tell Abrar at once (U2 with "SUPPORT" in the first line). Do not book a demo.'),
    ('Big company or government body', 'Reply normally, then tell Abrar the same day before offering times — he may want a longer meeting.'),
    ('Office visit asked', 'Ask Abrar first (U3).'),
    ('Complaint, press, partner or reseller offers', 'Thank them, say Abrar will contact them, and tell Abrar.'),
    ('Job seekers, suppliers, spam', 'No demo. Job seekers: polite standard reply only if needed. Do not log spam.'),
]

PRIVACY = [
    'Client details live only in three places: the info@global-link.ae mailbox, the enquiry log and Abrar\'s calendar.',
    'No client data in WhatsApp groups. The "Update Abrar" message goes only in your direct chat with Abrar, with the fields in U1 and nothing more.',
    'If a client sends files on WhatsApp (staff lists, IDs, salary sheets, invoices), do not forward them: ask them to email info@ instead, and delete them from your phone.',
    'Do not keep client files or screenshots on a personal laptop or phone. Do not save client details in your personal contacts.',
    'Never mention one client\'s name or details to another client. In demos, only sample data is shown.',
    'The enquiry log is shared only between you and Abrar (OneDrive). Do not download copies.',
]

DAILY = [
    ('Start of day', 'Check info@, WhatsApp and missed calls. Reply to everything new (T1 / T5). Check today\'s and tomorrow\'s demos are still in the calendar.'),
    ('Midday', 'Check info@ and WhatsApp again. Turn chosen slots into Teams invitations. Remove expired holds.'),
    ('Before you finish', 'Send T3 reminders for the next working day. Follow up enquiries with no reply after 2 working days. Update every status in the log.'),
    ('Every Thursday', 'Send Abrar the next week\'s demo list (U4): day, time, company, need.'),
]

STATUSES = [
    ('New', 'Enquiry received, not answered yet'),
    ('Replied', 'First reply sent, waiting for their answer'),
    ('Call booked', 'Teams invitation sent and accepted (or not declined)'),
    ('Demo done', 'The call happened; Abrar sends recap and proposal'),
    ('Proposal', 'Abrar has sent a proposal'),
    ('Won', 'The client signed or paid'),
    ('Lost', 'No reply after 7 days, not a fit, or they said no (write why in Notes)'),
]
SOURCE_LIST = ['Website form', 'Landing page form', 'WhatsApp', 'Email info@', 'Phone', 'Referral', 'Other']
NEED_LIST = ['Nursery platform', 'AI document reading + payroll', 'HR & payroll', 'Business website', 'One-page website', 'Other system', 'Not clear yet']
MEETING_LIST = ['Online demo (Teams)', 'Phone call', 'Office visit (ask Abrar)']
EMIRATES = ['Abu Dhabi', 'Al Ain', 'Dubai', 'Sharjah', 'Ajman', 'Ras Al Khaimah', 'Fujairah', 'Umm Al Quwain', 'Outside UAE']

# Qualifying question by need (line 2 of T1)
SIZE_Q = [
    ('Nursery platform', 'How many children and branches do you have, roughly?', 'كم عدد الأطفال والفروع لديكم تقريباً؟'),
    ('AI reading + payroll / HR & payroll', 'How many staff do you have, roughly, and do you pay through WPS?', 'كم عدد الموظفين لديكم تقريباً، وهل تُصرف الرواتب عبر نظام حماية الأجور؟'),
    ('Website', 'Do you have a website today? If yes, please share the link.', 'هل لديكم موقع إلكتروني حالياً؟ إن وُجد، يُرجى مشاركة الرابط.'),
    ('Not clear yet', 'Which part of your work would you like to make easier first?', 'ما الجزء من عملكم الذي تودّون تسهيله أولاً؟'),
]

# ---------------------------------------------------------------- client messages (EN + AR)
# Each: code, name EN, name AR, when, subject EN, subject AR, text EN, text AR. Same text for WhatsApp and email
# (email: start with "Dear {name}," and end with the email signature instead of the one-line sign-off).
MESSAGES = [
    dict(code='T1', en='First reply · confirm the need · offer 2 times', ar='الرد الأول · تأكيد الطلب · اقتراح موعدين',
         when='Within 2 working hours of a new enquiry (Monday–Thursday, and Friday if you work).',
         subj_en='Your enquiry to Global Link — free 20-minute online demo', subj_ar='استفساركم لدى جلوبال لينك — عرض توضيحي مجاني عبر الإنترنت لمدة 20 دقيقة',
         en_text='Hello {name},\n\nThank you for contacting Global Link about {need}. I\'m {your_name} from the Global Link team.\n\nSo we can prepare the right demo for you, could you tell me:\n1. Your company name and what it does\n2. {size_question}\n3. What you would most like the system to do first\n\nWe\'d be glad to show you a free 20-minute online demo on Microsoft Teams with Muhammad Abrar. Two times we can offer (UAE time):\n• {slot_1}\n• {slot_2}\n\nJust reply with the one that suits you and I\'ll send the Teams invitation. If neither works, tell me a day from Monday to Thursday that suits you.\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nشكراً لتواصلكم مع جلوبال لينك بخصوص {need}. معكم {your_name} من فريق جلوبال لينك.\n\nحتى نجهّز لكم العرض المناسب، هل يمكنكم إخبارنا:\n1. اسم شركتكم وطبيعة نشاطها\n2. {size_question}\n3. ما أكثر ما تودّون أن يقوم به النظام أولاً\n\nيسعدنا أن نقدّم لكم عرضاً توضيحياً مجانياً عبر الإنترنت مدته 20 دقيقة على Microsoft Teams مع الأستاذ محمد أبرار. يمكننا أن نقترح أحد الموعدين التاليين (بتوقيت الإمارات):\n• {slot_1}\n• {slot_2}\n\nيكفي الرد بالموعد المناسب لكم وسأرسل لكم دعوة Teams. وإن لم يناسبكم أيٌّ منهما، أخبرونا بيوم يناسبكم من الإثنين إلى الخميس.\n\n' + SIGN_AR),
    dict(code='T2', en='Meeting confirmation with the Teams link', ar='تأكيد الموعد مع رابط Teams',
         when='When the client picks a time: in the body of the Outlook/Teams invitation, and the same text on WhatsApp.',
         subj_en='Confirmed: Global Link online demo · {day} {date} at {time}', subj_ar='تأكيد: العرض التوضيحي من جلوبال لينك · {day} {date} الساعة {time}',
         en_text='Hello {name},\n\nThank you — your free 20-minute online demo with Muhammad Abrar is confirmed:\n{day} {date} at {time} (UAE time), on Microsoft Teams.\n\nJoin here: {teams_link}\n\nThe invitation is also in your email. You don\'t need to install anything: the link opens in your browser. Feel free to invite a colleague who would use the system.\n\nIf the time no longer suits you, just reply and we\'ll find another.\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nشكراً لكم، تم تأكيد العرض التوضيحي المجاني عبر الإنترنت لمدة 20 دقيقة مع الأستاذ محمد أبرار:\n{day} {date} الساعة {time} (بتوقيت الإمارات)، على Microsoft Teams.\n\nرابط الانضمام: {teams_link}\n\nستجدون الدعوة أيضاً في بريدكم الإلكتروني. لا حاجة لتثبيت أي برنامج، فالرابط يعمل من المتصفح مباشرة. ويسعدنا انضمام أي زميل سيستخدم النظام.\n\nوإن لم يعد الموعد مناسباً، يكفي الرد على هذه الرسالة وسنحدد موعداً آخر.\n\n' + SIGN_AR),
    dict(code='T3', en='Reminder the day before', ar='تذكير قبل يوم من الموعد',
         when='The working day before the call, by 16:00. For a Monday call, send it on Thursday.',
         subj_en='Reminder: Global Link online demo {day} at {time}', subj_ar='تذكير: العرض التوضيحي من جلوبال لينك يوم {day} الساعة {time}',
         en_text='Hello {name},\n\nA quick reminder of your 20-minute online demo with Global Link on {day} {date} at {time} (UAE time), on Microsoft Teams:\n{teams_link}\n\nSee you then. If anything changes, just reply here.\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nنذكّركم بموعد العرض التوضيحي عبر الإنترنت مع جلوبال لينك (20 دقيقة) يوم {day} {date} الساعة {time} (بتوقيت الإمارات)، على Microsoft Teams:\n{teams_link}\n\nنتطلع للقائكم. وإن تغيّر أي شيء، يكفي الرد هنا.\n\n' + SIGN_AR),
    dict(code='T4', en='No-show · shall we pick another time?', ar='عدم الحضور · هل نحدد موعداً آخر؟',
         when='10 minutes after the start time if nobody joined. Offer 2 new slots (hold them in the calendar).',
         subj_en='Shall we pick another time?', subj_ar='هل نحدد موعداً آخر؟',
         en_text='Hello {name},\n\nWe were ready for our call at {time} today but couldn\'t connect — no problem at all, we know days get busy.\n\nShall we pick another time? We can offer (UAE time):\n• {slot_1}\n• {slot_2}\n\nJust reply with the one that suits you.\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nكنّا على استعداد لاتصالنا اليوم الساعة {time} لكن لم نتمكن من التواصل، ولا بأس إطلاقاً، فنحن نعلم أن الأيام تزدحم أحياناً.\n\nهل نحدد موعداً آخر؟ يمكننا أن نقترح (بتوقيت الإمارات):\n• {slot_1}\n• {slot_2}\n\nيكفي الرد بالموعد المناسب لكم.\n\n' + SIGN_AR),
    dict(code='T5', en='Saturday / Sunday reply', ar='الرد يومي السبت والأحد',
         when='Enquiries on Saturday or Sunday. Then send U2 to Abrar straight away so he can call or WhatsApp them that day.',
         subj_en='Thank you for contacting Global Link', subj_ar='شكراً لتواصلكم مع جلوبال لينك',
         en_text='Hello {name},\n\nThank you for contacting Global Link. Muhammad Abrar will call you or message you on WhatsApp today.\n\nOur online demos run Monday to Thursday. If you\'d like one, we can offer (UAE time):\n• {slot_1}\n• {slot_2}\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nشكراً لتواصلكم مع جلوبال لينك. سيتصل بكم الأستاذ محمد أبرار أو يراسلكم عبر واتساب اليوم.\n\nتُعقد عروضنا التوضيحية عبر الإنترنت من الإثنين إلى الخميس. وإن رغبتم في عرض، يمكننا أن نقترح (بتوقيت الإمارات):\n• {slot_1}\n• {slot_2}\n\n' + SIGN_AR),
    dict(code='T6', en='We need to move the call', ar='نحتاج إلى تغيير الموعد',
         when='When Abrar has to move a booked demo, or the client asks to move it. Move the same meeting in Outlook (do not create a new one).',
         subj_en='New time for our online demo', subj_ar='موعد جديد للعرض التوضيحي',
         en_text='Hello {name},\n\nWe\'re sorry — we need to move our online demo on {day} at {time}. Could one of these times suit you instead (UAE time)?\n• {slot_1}\n• {slot_2}\n\nOnce you choose, I\'ll update the Teams invitation. Thank you for your understanding.\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nنعتذر منكم، نحتاج إلى تغيير موعد العرض التوضيحي المحدد يوم {day} الساعة {time}. هل يناسبكم أحد الموعدين التاليين بدلاً منه (بتوقيت الإمارات)؟\n• {slot_1}\n• {slot_2}\n\nبعد اختياركم سأقوم بتحديث دعوة Teams. شكراً لتفهّمكم.\n\n' + SIGN_AR),
    dict(code='T7', en='Office visit asked', ar='طلب زيارة إلى المكتب',
         when='When the client asks for a visit. Then ask Abrar (U3). Never confirm a visit yourself.',
         subj_en='Your visit request', subj_ar='طلب الزيارة',
         en_text='Hello {name},\n\nThank you. I\'ll check Muhammad Abrar\'s schedule for a visit and come back to you today with a time.\n\nMany clients find a 20-minute online demo first is quicker — if that suits you, we can offer {slot_1} or {slot_2} (UAE time).\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nشكراً لكم. سأراجع جدول الأستاذ محمد أبرار بخصوص الزيارة وأعود إليكم اليوم بموعد.\n\nويجد كثير من عملائنا أن البدء بعرض توضيحي عبر الإنترنت مدته 20 دقيقة أسرع، فإن كان ذلك مناسباً لكم يمكننا أن نقترح {slot_1} أو {slot_2} (بتوقيت الإمارات).\n\n' + SIGN_AR),
    dict(code='T8', en='Follow-up · no reply after 2 working days', ar='متابعة · لا رد بعد يومي عمل',
         when='Once, 2 working days after T1 with no answer. After 7 days with no answer: status "Lost — no reply".',
         subj_en='Your Global Link enquiry', subj_ar='استفساركم لدى جلوبال لينك',
         en_text='Hello {name},\n\nJust following up on your enquiry about {need}. Would a free 20-minute online demo on Microsoft Teams be useful? Reply with a day from Monday to Thursday that suits you and our team will send the invitation.\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nنتابع معكم استفساركم بخصوص {need}. هل يفيدكم عرض توضيحي مجاني عبر الإنترنت مدته 20 دقيقة على Microsoft Teams؟ أخبرونا بيوم يناسبكم من الإثنين إلى الخميس وسيرسل لكم فريقنا الدعوة.\n\n' + SIGN_AR),
]

# ---------------------------------------------------------------- messages to Abrar (EN, direct WhatsApp chat only)
ABRAR_MSGS = [
    ('U1', 'Call booked', 'NEW ENQUIRY · CALL BOOKED\nRef: {ref}\nName: {name} ({role})\nCompany: {company} · {industry} · {emirate}\nNeed: {need} · size: {size}\nSource: {source} · language: {EN/AR}\nDemo: {day} {date} {time} · Teams link: {teams_link}\nNotes: {notes}'),
    ('U2', 'New enquiry, no time yet / weekend call / support', 'NEW ENQUIRY · {NO TIME YET / PLEASE CALL TODAY / SUPPORT}\nRef: {ref}\nName: {name} · phone: {phone}\nCompany: {company} · {industry}\nNeed: {need}\nNotes: {notes}'),
    ('U3', 'Visit request — please decide', 'VISIT REQUEST · PLEASE DECIDE\nRef: {ref}\nName: {name} · Company: {company} ({emirate})\nNeed: {need}\nThey asked for: {their_days_or_times}\nOnline demo offered as well: {yes/no}'),
    ('U4', 'Next week\'s demos (Thursday)', 'DEMOS NEXT WEEK\nMon {date}: {time} {company} — {need}\nTue {date}: …\nWed {date}: …\nThu {date}: …\nOpen enquiries waiting for a reply: {count}'),
]

# ---------------------------------------------------------------- P9 appendix: Abrar's setup checklist
SETUP = [
    ('Share the calendar (Abrar)', [
        'Outlook on the web or new Outlook → Calendar → right-click "Calendar" → Sharing and permissions.',
        'Add the support team member\'s Global Link email → permission "Can edit" (or "Delegate" if you want her to receive and answer meeting requests for you).',
        'Delegate option: choose that meeting requests go to both of you, so you still see every invitation.',
        'Private appointments stay private: mark personal entries "Private" — she sees only "Busy".',
    ]),
    ('Working hours (Abrar)', [
        'Settings → Calendar → View (or "Work hours and location") → set the online-meeting window Monday–Thursday 10:00–15:00, time zone (UTC+04:00) Abu Dhabi, Muscat.',
        'If your office hours for other projects are wider, keep your normal hours there and instead add a recurring "Online demo window" Mon–Thu 10:00–15:00 shown as Free; the SOP rules still apply.',
    ]),
    ('Teams on every meeting (Abrar)', [
        'Settings → Calendar → Events and invitations → turn on "Add online meeting to all meetings" → provider Microsoft Teams.',
        'Teams → Settings → Meetings: let people outside the company join without waiting in the lobby only if you prefer; the default lobby is fine (you admit them).',
    ]),
    ('Categories (once)', [
        'Create the category "GL online demo" (purple) and "Tentative · hold" (grey) so demo blocks stand out from other projects.',
    ]),
    ('Optional · Microsoft Bookings (staff only)', [
        'Only if useful later: a Bookings page set to "Private" (not listed, not on any website), service "Online demo · 20 min", staff Abrar, buffer 15 min, availability Mon–Thu 10:00–15:00, used by the support team member to book. Not needed for this SOP.',
    ]),
    ('Website enquiries (to check)', [
        'Check in cPanel → File Manager that contact.php (global-link.ae and /lp) sends to info@global-link.ae (look for the "to" address). Report only — no change without Abrar.',
        'Check the support team member can open info@global-link.ae (shared mailbox or delegate) and the business WhatsApp.',
    ]),
]

REVIEW = [
    'Name of the support team member and the email she will use, for the signature ({your_name}).',
    'Is a 1-hour travel gap before and after outside meetings right? Is the 4-demos-a-day limit right?',
    'May she book same-day demos when you are free, or always from the next working day?',
    'Does she work on Fridays? (The SOP says reply on Friday but offer Monday–Thursday slots.)',
    'Which WhatsApp number does she use to reply — the Global Link business number?',
    'Who checks that contact.php sends to info@ (appendix A)?',
]
