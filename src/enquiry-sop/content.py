"""P8 · Enquiry-to-meeting SOP content (EN procedure; client messages EN + AR).
Shared with the demo kit v1.1 (P6b): import MESSAGES / SLOT_GRID from here."""

V = 'v1.15'
DATE = '29 Dec 2026'
INFO = 'info@global-link.ae'
SIGN_EN = 'Global Link support team · info@global-link.ae · global-link.ae'
SIGN_AR = 'فريق الدعم في جلوبال لينك · info@global-link.ae · global-link.ae'
LINK = '{PRIVATE_BOOKING_LINK}'  # private Microsoft Bookings page: ONLY in staff messages to confirmed enquiries, never on the website, flyers or first-contact messages

PURPOSE = ('Every enquiry gets a fast, friendly reply and, where it fits, a free 20-minute online demo on Microsoft Teams, in a free slot of '
           'Abrar\'s calendar (internal: clients only ever see "Global Link team"). The enquiry form already asks the qualifying questions, so the Global Link '
           'support team confirms and schedules. Route A: a private Microsoft Bookings link that only shows Abrar\'s free slots. '
           'Route B (fallback): offer 2 slots and send the Teams invitation from his shared calendar. Clients never see a public booking page.')

SOURCES = [
    ('Website / landing-page form', 'arrives in info@ as one email', 'Already answers: name, company, industry, number of children or staff, what they need, online demo or office visit, preferred day/time (Mon–Thu 10:00–15:00), mobile/WhatsApp, email. No need to ask again.'),
    ('Email', 'info@global-link.ae', 'Direct emails. Ask the short qualifying questions (T1c).'),
    ('WhatsApp', 'Global Link business WhatsApp', 'Reply in WhatsApp (T1c); ask for an email address so the Teams invitation can be sent.'),
    ('Referral / Abrar forwards', 'from Abrar', 'Treat it as a new enquiry (source "Referral").'),
    ('Phone calls', 'Abrar\'s mobile', 'Handled by Abrar himself. If he asks you to book a demo after a call, follow the same steps.'),
]

TARGETS = [
    ('First reply', 'within 2 working hours of the enquiry arriving (Monday–Thursday working hours)'),
    ('Meeting in the calendar', 'Route A: as soon as the client picks a time in Bookings (automatic). Route B: the same day the client picks a time.'),
    ('Abrar informed', 'automatic: the meeting appears in his Outlook calendar and his phone notifies him. Message him only for office visits, urgent or unusual enquiries, and a written yes that reached you instead of him (U3).'),
    ('Log', 'every real enquiry, the same day (spam, job seekers and suppliers are not logged)'),
    ('Unanswered enquiry', 'one follow-up (T8) after 2 working days, then "Lost — no reply" after 7 days'),
]

STEPS = [
    ('1', 'Read', 'Open the enquiry. Form enquiries already carry the answers. Check: real client (not a job seeker, supplier or spam)? Which service? Online demo or office visit? Which language? An existing client with a problem → tell Abrar at once, no demo.'),
    ('2', 'Log it', 'Add a row in the enquiry log with the form details. Status "New". Next reference ENQ-YYMMDD-NN.'),
    ('3', 'Reply and confirm', 'In the client\'s language (Arabic if they wrote in Arabic). Form enquiry → T1 (Route A, Bookings link) or T1b (Route B, 2 slots near their preferred time). WhatsApp / email without the form → T1c (short qualifying questions + link or slots). Saturday/Sunday → T5 only. Need = AI document reading + payroll, Nursery platform, a training centre / institute / school system, or a company website / business portal → add the Q&A sheet line (QA-ADD) and send that product\'s two-page Q&A sheet in their language (training centres and schools: the schools & training centres sheet, not the nursery sheet). Business portal for one of the 14 flyer industries → also add FLYER-ADD and send that industry\'s one-page portal flyer (any other industry: FLYER-ADD-O + the portal flyers overview sheet in their language). Company website for one of the 12 website-flyer industries → add WEB-FLYER-ADD and send that industry\'s one-page website flyer (any other industry: WEB-FLYER-ADD-O + the website flyers overview sheet in their language). Asked for "details / a brochure first" → T9. Company website or business portal enquiry that asks how it works, how long it takes or what happens after the demo (since v1.8) → also add HOW-ADD and send the two-page How a project works sheet in their language. Status → "Replied".'),
    ('4A', 'Route A · Bookings (first choice)', 'The private link shows only Abrar\'s free slots Mon–Thu 10:00–15:00. When the client picks one, Bookings creates the Teams link, sends their confirmation and reminders, and puts the meeting in Abrar\'s calendar. You get a notification: check the entry, status → "Call booked".'),
    ('4B', 'Route B · manual (fallback)', 'Check Abrar\'s calendar (rules below). Offer 2 free slots on 2 different days and hold them as "Tentative · hold — {company}". When they pick one: turn the hold into a Teams meeting from Abrar\'s calendar, add the client\'s email, paste the T2 text, send; delete the other hold; send T2 on WhatsApp too. Status → "Call booked".'),
    ('5', 'Office visit asked', 'Never confirm a visit yourself. Send T7, ask Abrar (U1), wait for his answer.'),
    ('6', 'Remind', 'Route A: Bookings sends reminders. Route B: send T3 the working day before (by 16:00). On the call day, check at 09:30 that the meeting is still there.'),
    ('7', 'After the call', 'Nobody joined after 10 minutes → T4. Demo happened → status "Demo done"; Abrar sends the recap and the proposal himself (company websites and business portals: the proposal email carries the How a project works sheet, since v1.8); set the next-step date he gives you.'),
    ('8', 'After a written yes (since v1.9)', 'A yes that reaches info@ or the WhatsApp line instead of Abrar → thank them in one line ("Thank you, we have passed this to the team; you will receive the agreement shortly."), forward it to Abrar the same working hour (U3) and set status "Proposal" → next step "agreement + invoice". Never send the agreement, the invoice, prices or payment terms yourself. Abrar sends the agreement, the first invoice and — for company websites and business portals — the Project start checklist (online demo kit message accept-web). Later, when the client asks what we need or sends only part of it, reply with START-ADD and attach the checklist again (rules below). Status "Won" only when Abrar confirms the first payment — then step 9.'),
    ('9', 'Kick-off call (since v1.10)', 'Company websites and business portals only, and only after Abrar confirms the first payment (status "Won"; he tells you "paid — book the kick-off"). Book a kick-off Teams call from Abrar\'s shared calendar (never through Bookings — the private link is for 20-minute demos only): 30 minutes for a company website, 45 minutes for a business portal or system, Monday–Thursday on the slot grid (rules below). Send kick-invite (EN or AR, below) on WhatsApp and the same text in the Teams invitation. Abrar runs the call and sends the recap (delivery kit message kick-recap). In the log: Next step "Kick-off" with its date, Notes "Kick-off booked {date}"; after the call put the test-link date Abrar gives you in his calendar.'),
]

SLOT_GRID = ['10:00', '10:45', '11:30', '12:15', '13:00', '13:45', '14:30']
CAL_RULES = [
    'Online meetings only Monday to Thursday, 10:00–15:00 (UAE time). The last slot starts at 14:30.',
    'Use the slot grid: 10:00 · 10:45 · 11:30 · 12:15 · 13:00 · 13:45 · 14:30. Each booking is a 30-minute block (20-minute demo + questions), so 15 minutes stay free between calls.',
    'Never book over, or move, anything already in Abrar\'s calendar. Office and physical meetings for other projects are always entered first and always win. A "Private", "Tentative" or "Busy" entry counts as taken.',
    'Leave 1 hour free before and after any meeting that is outside Abrar\'s office (travel time). For Route A, outside meetings are entered in the calendar with the travel time included, so Bookings hides those slots too.',
    'Maximum 4 online demos a day. Check each morning: if a day already has 4, block the rest of that day\'s window ("Busy — demo limit") so Bookings stops offering it.',
    'Friday: no meetings at all. Saturday and Sunday: no online meetings; you answer WhatsApp only (T5) and book the demo for Monday–Thursday. Phone calls to Abrar\'s mobile are his own.',
    'Offer slots from the next working day (not the same day unless Abrar says so), and on 2 different days.',
    'Route B only: hold the 2 offered slots as "Tentative · hold — {company}". Remove holds that were not chosen, and any hold without a reply after 2 working days.',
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
    'Reply with T7, then ask Abrar in your direct chat (U1). Wait for his answer before replying with a date.',
    'Visits are mainly for signing, onboarding or a serious buyer who asks. An online demo first is normally the better offer.',
]

ESCALATE = [
    ('Price questions', 'Say Abrar will go through options and prices in the call. The only price you may give: one-page websites from AED 2,500.'),
    ('Discounts, contracts, payment, invoices', 'Never answer; tell Abrar.'),
    ('An existing client with a problem', 'Tell Abrar at once (U2, first line "SUPPORT"). Do not book a demo.'),
    ('Big company or government body', 'Reply normally, then tell Abrar the same day before offering times — he may want a longer meeting.'),
    ('Office visit asked', 'Ask Abrar first (U1).'),
    ('Complaint, press, partner or reseller offers', 'Thank them, say Abrar will contact them, and tell Abrar.'),
    ('Job seekers, suppliers, spam', 'No demo. Job seekers: polite standard reply only if needed. Do not log spam.'),
]

PRIVACY = [
    'Client details live only in three places: the info@global-link.ae mailbox, the enquiry log and Abrar\'s calendar.',
    'No client data in WhatsApp groups. Messages to Abrar (U1, U2) go only in your direct chat with him, with those fields and nothing more.',
    'The private Bookings link is sent only to confirmed enquiries. Never post it on the website, social media, flyers or first-contact messages.',
    'If a client sends files on WhatsApp (staff lists, IDs, salary sheets, invoices), do not forward them: ask them to email info@ instead, and delete them from your phone.',
    'Do not keep client files or screenshots on a personal laptop or phone. Do not save client details in your personal contacts.',
    'Never mention one client\'s name or details to another client. In demos, only sample data is shown.',
    'The enquiry log is shared only between you and Abrar (OneDrive). Do not download copies.',
]

DAILY = [
    ('Start of day', 'Check info@, WhatsApp and Bookings notifications. Reply to everything new. Check today\'s and tomorrow\'s demos are still in the calendar and no day has more than 4.'),
    ('Midday', 'Check info@ and WhatsApp again. Route B: turn chosen slots into Teams invitations; remove expired holds.'),
    ('Before you finish', 'Route B: send T3 reminders for the next working day. Send T8 to enquiries with no reply after 2 working days. Update every status in the log.'),
    ('Saturday / Sunday', 'WhatsApp only: reply with T5, log the enquiry, and on Monday send T1 / T1b / T1c.'),
]

STATUSES = [
    ('New', 'Enquiry received, not answered yet'),
    ('Replied', 'First reply sent, waiting for their answer'),
    ('Call booked', 'Teams invitation sent and accepted (or not declined)'),
    ('Demo done', 'The call happened; Abrar sends recap and proposal'),
    ('Proposal', 'Abrar has sent a proposal'),
    ('Won', 'The client signed and Abrar confirmed the first payment; for websites / portals book the kick-off (step 9)'),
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

# ---------------------------------------------------------------- v1.2: buyer Q&A sheets (items 20bi / 20bk)
# Two-page sheets, EN + AR, no prices. Same files and topic wording as the online demo kit v1.7 recap (src/online-demo-kit/content.py QA_SHEETS).
QA_SHEETS = [
    dict(need='AI document reading + payroll', also='HR & payroll, when they mention paper timesheets or attendance sheets',
         file_en='Global-Link-AI-Timesheet-Reading-QA-EN.pdf', file_ar='Global-Link-AI-Timesheet-Reading-QA-AR.pdf',
         topic_en='the questions companies ask us most about AI timesheet reading',
         topic_ar='أكثر الأسئلة التي تطرحها علينا الشركات حول قراءة كشوف الدوام بالذكاء الاصطناعي'),
    dict(need='Nursery platform', also='nurseries and early-years centres (training centres, institutes and schools: the schools & training centres sheet below, since v1.6)',
         file_en='Global-Link-Nursery-Platform-QA-EN.pdf', file_ar='Global-Link-Nursery-Platform-QA-AR.pdf',
         topic_en='the questions nursery owners ask us most about the platform',
         topic_ar='أكثر الأسئلة التي يطرحها علينا أصحاب الحضانات حول المنصة'),
    dict(need='Company website or business portal (v1.3)', also='a new or redesigned website, a one-page website, or a custom portal / system for daily operations (not the nursery platform or AI reading)',
         file_en='Global-Link-Websites-and-Portals-QA-EN.pdf', file_ar='Global-Link-Websites-and-Portals-QA-AR.pdf',
         topic_en='the questions company owners ask us most about websites and business portals',
         topic_ar='أكثر الأسئلة التي يطرحها علينا أصحاب الشركات حول المواقع الإلكترونية وبوابات الأعمال'),
    # v1.6 (25 Dec 2026, item 20cb): schools & training centres sheet (item 20bz, src/schools-faq/dist). Topic wording identical
    # to the sales follow-up kit v1.14 day 5 and the online demo kit v1.11 recap thanks-school.
    dict(need='Schools & training centres (v1.6)', also='training centres, institutes, language / test-prep centres and private schools asking about enrolment, attendance, fees, certificates or a student app (Need in the log: "Other system" or "Not clear yet" — read the industry)',
         file_en='Global-Link-Schools-and-Training-Centres-QA-EN.pdf', file_ar='Global-Link-Schools-and-Training-Centres-QA-AR.pdf',
         topic_en='the questions training centres and schools ask us most before they move enrolment, attendance, fees and certificates into one system',
         topic_ar='أكثر الأسئلة التي تطرحها علينا مراكز التدريب والمدارس قبل نقل التسجيل والحضور والرسوم والشهادات إلى نظام واحد'),
]
QA_RULES = [
    'Four Q&A sheets (since v1.6): AI document reading + payroll, the nursery platform, company websites & business portals (services first, Abrar 23 Dec), and schools & training centres (training centres, institutes and schools — nurseries keep the nursery sheet). HR & payroll without paper timesheets: no sheet — use T1 / T1b / T1c as they are. One sheet per reply: pick the one that matches the need in the form or message.',
    'Send the sheet in the language the client wrote in (EN or AR file). Email: attach the PDF. WhatsApp: send the PDF as a document straight after the message.',
    'The Q&A sheet (and one flyer: a portal flyer for a business-portal enquiry since v1.4, a website flyer for a website enquiry since v1.5 — tables below) are the only attachments staff send before a call (plus the How a project works sheet, since v1.8, only when a website / portal client asks how it works or how long it takes — table below): no price list, proposal, client screens or other files (Abrar sends proposals after the demo).',
    'Use the files from OneDrive "Work 2026-12 phase 2/20bi AI reading buyer QA sheet/" and "/20bk Nursery platform buyer QA sheet/" and "/20bo Websites and portals buyer QA sheet/" and "/20bz Schools and training centres buyer QA sheet/" — always the newest version there.',
    'Log it: in the enquiry log Notes write "QA sheet sent (EN/AR)".',
]
# Add-on line for T1 / T1b / T1c: put it after the "Thank you …" paragraph (form enquiries) or before the demo offer (T1c).
QA_ADD = dict(code='QA-ADD', en='Add-on line · Q&A sheet (for T1, T1b, T1c)', ar='سطر إضافي · ورقة الأسئلة (لرسائل الرد الأولى)',
    when='Only when the need is AI document reading + payroll, the nursery platform, a training centre / school system, or a company website / business portal. Insert it after the first "Thank you …" paragraph of T1 / T1b (in T1c: before the demo offer). {qa_topic} = the topic for that product (table above).',
    en_text='We are also sending you a two-page sheet with straight answers to {qa_topic}, so you and your colleagues can read them before the call.',
    ar_text='ونرسل لكم أيضاً ورقة من صفحتين تجيب بوضوح عن {qa_topic}، لتطّلعوا عليها أنتم وزملاؤكم قبل الاتصال.')

# ---------------------------------------------------------------- v1.4: business-portal flyers (items 20bq / 20br / 20bt, src/portal-flyers/dist)
# One A4 flyer per industry (English front, Arabic back) + an overview sheet (one page, EN or AR file) for every other industry.
# Same files as the sales follow-up kit v1.12 (src/sales-kit/content.py PORTAL_FLYERS). Shared with the online demo kit v1.9.
PORTAL_FLYERS = [  # (number, industry EN, industry AR, file)
    ('P1', 'Clinics', 'العيادات', 'Global-Link-Portal-Flyer-P1-clinics.pdf'),
    ('P2', 'Real estate & property management', 'العقارات وإدارة الأملاك', 'Global-Link-Portal-Flyer-P2-real-estate.pdf'),
    ('P3', 'AC & MEP maintenance', 'صيانة التكييف والأعمال الكهروميكانيكية', 'Global-Link-Portal-Flyer-P3-ac-mep-maintenance.pdf'),
    ('P4', 'Interior fit-out', 'التشطيبات الداخلية', 'Global-Link-Portal-Flyer-P4-interior-fitout.pdf'),
    ('P5', 'Car rental', 'تأجير السيارات', 'Global-Link-Portal-Flyer-P5-car-rental.pdf'),
    ('P6', 'Garages & auto workshops', 'ورش السيارات', 'Global-Link-Portal-Flyer-P6-auto-garages.pdf'),
    ('P7', 'Laundry', 'المغاسل', 'Global-Link-Portal-Flyer-P7-laundry.pdf'),
    ('P8', 'Pest control', 'مكافحة الآفات', 'Global-Link-Portal-Flyer-P8-pest-control.pdf'),
    ('P9', 'Events & exhibitions', 'الفعاليات والمعارض', 'Global-Link-Portal-Flyer-P9-events.pdf'),
    ('P10', 'Engineering consultancies', 'المكاتب الهندسية الاستشارية', 'Global-Link-Portal-Flyer-P10-engineering-consultancies.pdf'),
    ('P11', 'Logistics & transport', 'الخدمات اللوجستية والنقل', 'Global-Link-Portal-Flyer-P11-logistics.pdf'),
    ('P12', 'Trading & distribution', 'التجارة والتوزيع', 'Global-Link-Portal-Flyer-P12-trading.pdf'),
    ('P13', 'Security guarding', 'الحراسة الأمنية', 'Global-Link-Portal-Flyer-P13-security-services.pdf'),
    # v1.7 (26 Dec 2026, item 20cd): P14 schools & training centres (item 20cc), same file as sales kit v1.15 day 5.
    ('P14', 'Schools & training centres', 'المدارس ومراكز التدريب', 'Global-Link-Portal-Flyer-P14-schools-training.pdf'),
    # v1.13 (29 Dec 2026, item 20dd): P15 accounting, audit & tax firms (item 20dc), same file as sales kit v1.22 day 5.
    ('P15', 'Accounting, audit & tax firms', 'مكاتب المحاسبة والتدقيق والضرائب', 'Global-Link-Portal-Flyer-P15-accounting-firms.pdf'),
    # v1.14 (29 Dec 2026, item 20df): P16 law firms & legal consultants (item 20de), same file as sales kit v1.23 day 5.
    ('P16', 'Law firms & legal consultants', 'مكاتب المحاماة والاستشارات القانونية', 'Global-Link-Portal-Flyer-P16-law-firms.pdf'),
    # v1.15 (29 Dec 2026, item 20dh): P17 recruitment agencies (item 20dg), same file as sales kit v1.24 day 5.
    ('P17', 'Recruitment agencies', 'مكاتب التوظيف', 'Global-Link-Portal-Flyer-P17-recruitment-agencies.pdf'),
]
PORTAL_OVERVIEW_EN, PORTAL_OVERVIEW_AR = 'Global-Link-Portal-Flyers-Overview-EN.pdf', 'Global-Link-Portal-Flyers-Overview-AR.pdf'
FLYER_RULES = [
    'Only for a business-portal enquiry (a custom portal / system for daily operations). Not for a website-only enquiry, the nursery platform or AI reading.',
    'Industry in the table → send that industry\'s flyer (one A4 page: English on the front, Arabic on the back) and use FLYER-ADD. Any other industry → send the overview sheet in their language (EN or AR file) and use FLYER-ADD-O.',
    'Training centres, institutes and private schools asking for a system (enrolment, attendance, fees, certificates) — since v1.7: send flyer P14 together with the schools & training centres Q&A sheet (not the websites & portals sheet), FLYER-ADD as usual. Nurseries: the nursery Q&A sheet only, no portal flyer.',
    'Send it with the websites & portals Q&A sheet (QA-ADD or T9): Q&A sheet first, flyer second. Email: attach both PDFs. WhatsApp: send both PDFs as documents straight after the message.',
    'Law firms and legal consultants asking for a system (matters, hearing dates, timesheets, billing, client portal) — since v1.14: send flyer P16 with the websites & portals Q&A sheet, FLYER-ADD as usual. A law firm asking only for a website gets the website flyers overview sheet (there is no law-firm website flyer), never both. Practice management only: never promise legal advice, a court-system link or anything about their licence; that is theirs to state.',
    'Recruitment agencies asking for a system (job orders, CV reading, client shortlists, interviews, placement fees) — since v1.15: send flyer P17 with the websites & portals Q&A sheet, FLYER-ADD as usual. A recruitment agency asking only for a website gets the website flyers overview sheet (there is no recruitment website flyer), never both. Manpower supply companies (own workers on client sites, timesheets and payroll) are not recruitment agencies: they keep the AI timesheet reading route, no P17. Never promise candidate numbers, visa or work-permit processing, or anything about their licence; that is theirs to state.',
    'Use the files from OneDrive "Work 2026-12 phase 2/20bq Business portal flyers per industry/" (P1–P13), "/20cc Portal flyer schools and training centres/" (P14), "/20dc Portal flyer accounting firms/" (P15), "/20de Portal flyer law firms/" (P16) and "/20dg Portal flyer recruitment agencies/" (P17 and the overview sheet v6, 17 industries — the overviews in 20bq / 20bt / 20cc / 20dc / 20de are old) — always the newest version there.',
    'Log it: in the enquiry log Notes write "Portal flyer P… sent" (or "Portal overview sent").',
]
# ---------------------------------------------------------------- v1.5: company-website flyers (item 20bw, src/website-flyers/dist)
# One A4 flyer per industry (English front, Arabic back; screens from the fictional website demo set) + an overview sheet
# (W1–W13 since v1.11, item 20cp; W1–W14 since v1.12, item 20db; one page, EN or AR file). Same files as the sales follow-up kit v1.13 / v1.20 (src/sales-kit/content.py WEBSITE_FLYERS).
# Shared with the online demo kit v1.10.
WEBSITE_FLYERS = [  # (number, industry EN, industry AR, file)
    ('W1', 'Nurseries', 'الحضانات', 'Global-Link-Website-Flyer-W1-nurseries.pdf'),
    ('W2', 'Contracting', 'شركات المقاولات', 'Global-Link-Website-Flyer-W2-contracting.pdf'),
    ('W3', 'Clinics', 'العيادات', 'Global-Link-Website-Flyer-W3-clinics.pdf'),
    ('W4', 'Real estate', 'شركات العقارات', 'Global-Link-Website-Flyer-W4-real-estate.pdf'),
    ('W5', 'Restaurants & cafés', 'المطاعم والمقاهي', 'Global-Link-Website-Flyer-W5-restaurants-cafes.pdf'),
    ('W6', 'Cleaning & facility services', 'شركات التنظيف وخدمات المرافق', 'Global-Link-Website-Flyer-W6-cleaning-facility-services.pdf'),
    ('W7', 'Salons & spas', 'الصالونات ومراكز السبا', 'Global-Link-Website-Flyer-W7-salon-spa.pdf'),
    ('W8', 'Gyms & fitness clubs', 'الأندية الرياضية', 'Global-Link-Website-Flyer-W8-gym-fitness.pdf'),
    ('W9', 'Logistics companies', 'شركات الخدمات اللوجستية', 'Global-Link-Website-Flyer-W9-logistics.pdf'),
    ('W10', 'Trading companies', 'الشركات التجارية', 'Global-Link-Website-Flyer-W10-trading.pdf'),
    ('W11', 'IT companies', 'شركات تقنية المعلومات', 'Global-Link-Website-Flyer-W11-it-companies.pdf'),
    ('W12', 'Marine services', 'شركات الخدمات البحرية', 'Global-Link-Website-Flyer-W12-marine-services.pdf'),
    # v1.11 (27 Dec 2026, item 20cp): W13 training centres (item 20co, Talewood Training Institute sample site), same file as sales kit v1.20.
    ('W13', 'Training centres', 'مراكز التدريب', 'Global-Link-Website-Flyer-W13-training-centres.pdf'),
    # v1.12 (29 Dec 2026, item 20db): W14 accounting & tax firms (item 20da, Quillmark Accounting & Tax sample site), same file as sales kit v1.21.
    ('W14', 'Accounting & tax firms', 'مكاتب المحاسبة والضرائب', 'Global-Link-Website-Flyer-W14-accounting-tax-firms.pdf'),
]
WEBSITE_OVERVIEW_EN, WEBSITE_OVERVIEW_AR = 'Global-Link-Website-Flyers-Overview-EN.pdf', 'Global-Link-Website-Flyers-Overview-AR.pdf'
WEB_FLYER_RULES = [
    'Only for a company-website enquiry (a new website or a redesign). A business-portal enquiry gets the portal flyer above instead; never send both flyers.',
    'Industry in the table → send that industry\'s website flyer (one A4 page: English on the front, Arabic on the back) and use WEB-FLYER-ADD. Any other industry → send the website flyers overview sheet in their language (EN or AR file) and use WEB-FLYER-ADD-O.',
    'The flyers show sample sites of fictional companies from the Global Link demo set. If a client asks, say so plainly: they are examples of our work style, not client sites.',
    'Send it with the websites & portals Q&A sheet (QA-ADD or T9): Q&A sheet first, flyer second. Email: attach both PDFs. WhatsApp: send both PDFs as documents straight after the message.',
    'Training centres, institutes and private schools: a WEBSITE enquiry gets W13 with the websites & portals Q&A sheet; a SYSTEM enquiry (enrolment, attendance, fees, certificates) gets portal flyer P14 with the schools & training centres Q&A sheet. Never both flyers.',
    'Accounting, bookkeeping and tax firms: a WEBSITE enquiry gets W14 with the websites & portals Q&A sheet; a SYSTEM enquiry (deadlines, client documents, timesheets) gets portal flyer P15 with the websites & portals Q&A sheet (since v1.13; before that the portal flyers overview). Never both flyers. Never call the client\'s firm a registered tax agent or audit firm in a reply; that is theirs to state.',
    'Use the files from OneDrive "Work 2026-12 phase 2/20bw Website flyers per industry/" (W1–W12), "/20co Website flyer training centres/" (W13) and "/20da Website flyer W14 accounting firms/" (W14 and the overview sheet with 14 industries — the overviews in 20bw and 20co are old) — always the newest version there.',
    'Log it: in the enquiry log Notes write "Website flyer W… sent" (or "Website overview sent").',
]
WEB_FLYER_ADD = dict(code='WEB-FLYER-ADD', en='Add-on line · industry website flyer (after QA-ADD, or in T9)', ar='سطر إضافي · نشرة الموقع الإلكتروني للقطاع',
    when='Company-website enquiry from one of the 14 industries in the website-flyer table. Put it straight after the QA-ADD line (T1 / T1b / T1c) or after the Q&A sheet sentence in T9.',
    en_text='We have also attached our one-page flyer on the company websites we build for your industry, with a sample site (English on one side, Arabic on the other).',
    ar_text='وأرفقنا أيضاً نشرة من صفحة واحدة عن المواقع الإلكترونية التي نبنيها لشركات قطاعكم، مع موقع نموذجي (بالإنجليزية على وجه وبالعربية على الوجه الآخر).')
WEB_FLYER_ADD_O = dict(code='WEB-FLYER-ADD-O', en='Add-on line · website flyers overview (other industries)', ar='سطر إضافي · صفحة المواقع الإلكترونية لمختلف القطاعات',
    when='Company-website enquiry from an industry NOT in the website-flyer table. Same place as WEB-FLYER-ADD. Send the overview sheet in their language.',
    en_text='We have also attached a one-page overview of the bilingual company websites we build for different industries, so you can see the style and what a website for your company could include.',
    ar_text='وأرفقنا أيضاً صفحة واحدة تعرض المواقع الإلكترونية ثنائية اللغة التي نبنيها للشركات في قطاعات مختلفة، لتروا أسلوبنا وما يمكن أن يتضمنه موقع شركتكم.')
FLYER_ADD = dict(code='FLYER-ADD', en='Add-on line · industry portal flyer (after QA-ADD, or in T9)', ar='سطر إضافي · نشرة بوابة الأعمال للقطاع',
    when='Business-portal enquiry from one of the 17 industries in the table (P14 schools & training centres since v1.7, P15 accounting, audit & tax firms since v1.13, P16 law firms & legal consultants since v1.14, P17 recruitment agencies since v1.15). Put it straight after the QA-ADD line (T1 / T1b / T1c) or after the Q&A sheet sentence in T9.',
    en_text='We have also attached our one-page flyer on the business portal we build for your industry (English on one side, Arabic on the other).',
    ar_text='وأرفقنا أيضاً نشرة من صفحة واحدة عن بوابة الأعمال التي نبنيها لقطاعكم (بالإنجليزية على وجه وبالعربية على الوجه الآخر).')
FLYER_ADD_O = dict(code='FLYER-ADD-O', en='Add-on line · portal flyers overview (other industries)', ar='سطر إضافي · صفحة بوابات الأعمال لمختلف القطاعات',
    when='Business-portal enquiry from an industry NOT in the table. Same place as FLYER-ADD. Send the overview sheet in their language.',
    en_text='We have also attached a one-page overview of the business portals we build for different industries, so you can see what a portal for your work could include.',
    ar_text='وأرفقنا أيضاً صفحة واحدة تعرض بوابات الأعمال التي نبنيها لمختلف القطاعات، لتروا ما يمكن أن تتضمنه بوابة تناسب عملكم.')

# ---------------------------------------------------------------- v1.8: "How a project works" sheet (item 20ce, src/project-steps/dist)
# Two A4 pages, EN / AR: six steps (enquiry → demo → written quote within 24 hours → build → review, training, go-live → support),
# how long it takes, what we need, always in writing. Same files and wording as the sales follow-up kit v1.16 and the online demo kit v1.13.
HOW_SHEET = dict(file_en='Global-Link-How-a-Project-Works-EN.pdf', file_ar='Global-Link-How-a-Project-Works-AR.pdf',
    folder='Work 2026-12 phase 2/20ce How a project works sheet/')
HOW_RULES = [
    'Only for company-website and business-portal enquiries (not the nursery platform, AI reading or HR & payroll on its own).',
    'Before the call: send it ONLY when the client asks how it works, how long it takes or what happens after the demo — add HOW-ADD after the Q&A sheet / flyer line (T1 / T1b / T1c) or after the Q&A sheet sentence in T9. Otherwise it is not sent before the call: Abrar attaches it to the proposal email after the demo.',
    'Order of attachments: Q&A sheet, flyer, then this sheet. Email: attach the PDF in their language. WhatsApp: send it as a document straight after the others.',
    'Timings: never write other timings in the message than the sheet shows (one-page website ready for review within a week once we have the material, company website 2–4 weeks, business portal a few weeks, in stages). No prices or payment percentages — the written quote comes from Abrar after the demo.',
    'Use the files from OneDrive "' + HOW_SHEET['folder'] + '" — always the newest version there. Log it: in the enquiry log Notes write "How-it-works sheet sent".',
]
HOW_ADD = dict(code='HOW-ADD', en='Add-on line · How a project works sheet (websites / portals, when they ask how it works)', ar='سطر إضافي · ورقة «كيف يسير المشروع»',
    when='Company-website or business-portal enquiry that asks how it works, how long it takes or what happens after the demo. Put it after the Q&A sheet / flyer line (T1 / T1b / T1c) or after the Q&A sheet sentence in T9. Attach ' + HOW_SHEET['file_en'] + ' or ' + HOW_SHEET['file_ar'] + ' (their language).',
    en_text='We have also attached a two-page sheet that shows how a project works with us, step by step, and how long each step usually takes.',
    ar_text='وأرفقنا أيضاً ورقة من صفحتين توضّح كيف يسير المشروع معنا خطوة بخطوة، وكم تستغرق كل خطوة عادةً.')

# ---------------------------------------------------------------- v1.9: Project start checklist (item 20ch, src/project-intake/dist)
# Two A4 pages, EN / AR, tick boxes: what we need from you to start (website 13 items, portal 8 items, "Needed to start" /
# "Can follow"), sending files safely, what happens next. Same files and wording as the sales follow-up kit v1.17
# (START_EN / START_AR, sequence B "On the written yes") and the online demo kit v1.14 (message accept-web).
START_SHEET = dict(file_en='Global-Link-Project-Start-Checklist-EN.pdf', file_ar='Global-Link-Project-Start-Checklist-AR.pdf',
    folder='Work 2026-12 phase 2/20ch Project start checklist/')
START_RULES = [
    'Only for company-website and business-portal clients who have accepted the quote in writing. Never before the call and never with the first reply: it is not a sales sheet.',
    'The first copy goes from Abrar with the agreement and the first invoice (demo kit message accept-web). Staff send it again only when the client asks what we need, or sends part of the material — add START-ADD to your reply and attach the PDF in their language.',
    'Material that arrives (logo, photos, texts, staff or item lists): thank them, save the files in the client\'s project folder Abrar names — never in WhatsApp groups or personal storage — and in the enquiry log Notes write "Start checklist: received … / still missing …".',
    'Passwords, ID numbers, bank details or salaries sent in chat or email: do not forward or copy them; ask the client to delete the message (and change a password they sent), and tell Abrar (U2). The checklist itself asks for no passwords: we set hosting up, or the client adds us as a user.',
    'No prices, payment stages, timings or start dates from staff — those come from Abrar (the quote and the agreement).',
    'Use the files from OneDrive "' + START_SHEET['folder'] + '" — always the newest version there.',
]
START_ADD = dict(code='START-ADD', en='Add-on line · Project start checklist (accepted website / portal clients)', ar='سطر إضافي · قائمة ما نحتاجه للبدء',
    when='Company-website or business-portal client who has accepted the quote and asks what we need, or sent only part of the material. Put it after your thank-you line; attach ' + START_SHEET['file_en'] + ' or ' + START_SHEET['file_ar'] + ' (their language).',
    en_text='We have attached again the two-page checklist of what we need from you to start: tick what you can send and send it in one email or WhatsApp. Items marked "Needed to start" let us begin; the rest can follow while we build. Please never send passwords in chat, WhatsApp or email.',
    ar_text='وأرفقنا لكم مرة أخرى القائمة المكوّنة من صفحتين بما نحتاجه منكم للبدء: ضعوا علامة على ما يمكنكم إرساله، وأرسلوه في بريد إلكتروني واحد أو عبر واتساب. البنود المعلَّمة بـ«مطلوب للبدء» تتيح لنا أن نبدأ، والباقي يمكن أن يصل أثناء التنفيذ. ونرجو عدم إرسال كلمات المرور في المحادثات أو واتساب أو البريد الإلكتروني.')

# ---------------------------------------------------------------- client messages (EN + AR)
# Each: code, name EN, name AR, when, subject EN, subject AR, text EN, text AR. Same text for WhatsApp and email
# (email: start with "Dear {name}," and end with the email signature instead of the one-line sign-off).
MESSAGES = [
    dict(code='T1', en='Form enquiry · confirm + private booking link (Route A)', ar='طلب عبر النموذج · تأكيد + رابط الحجز الخاص',
         when='First reply to a form enquiry, Monday–Thursday, within 2 working hours.',
         subj_en='Your Global Link enquiry — choose a time for your online demo', subj_ar='استفساركم لدى جلوبال لينك — اختاروا موعد العرض التوضيحي',
         en_text='Hello {name},\n\nThank you for your enquiry about {need} — we have all your details.\n\nPlease choose a time for your free 20-minute online demo with our team on Microsoft Teams here:\n' + LINK + '\n\nIt shows the free times, Monday to Thursday, 10:00–15:00 (UAE time). You will receive the Teams link and a reminder automatically. If none of the times suits you, just reply and we will find one.\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nشكراً لاستفساركم بخصوص {need}، وقد وصلتنا جميع بياناتكم.\n\nيُرجى اختيار موعد العرض التوضيحي المجاني عبر الإنترنت (20 دقيقة) مع فريقنا على Microsoft Teams من هنا:\n' + LINK + '\n\nيعرض الرابط المواعيد المتاحة من الإثنين إلى الخميس، من 10:00 إلى 15:00 (بتوقيت الإمارات). وستصلكم دعوة Teams وتذكير تلقائياً. وإن لم يناسبكم أي موعد، يكفي الرد على هذه الرسالة وسنحدد موعداً مناسباً.\n\n' + SIGN_AR),
    dict(code='T1b', en='Form enquiry · confirm + 2 times (Route B)', ar='طلب عبر النموذج · تأكيد + اقتراح موعدين',
         when='First reply to a form enquiry when Bookings is not used. Choose 2 slots close to the preferred time in the form.',
         subj_en='Your Global Link enquiry — free 20-minute online demo', subj_ar='استفساركم لدى جلوبال لينك — عرض توضيحي مجاني لمدة 20 دقيقة',
         en_text='Hello {name},\n\nThank you for your enquiry about {need} — we have all your details.\n\nWe would be glad to show you a free 20-minute online demo on Microsoft Teams. Two times we can offer (UAE time):\n• {slot_1}\n• {slot_2}\n\nJust reply with the one that suits you and we will send the Teams invitation.\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nشكراً لاستفساركم بخصوص {need}، وقد وصلتنا جميع بياناتكم.\n\nيسعدنا أن نقدّم لكم عرضاً توضيحياً مجانياً عبر الإنترنت مدته 20 دقيقة على Microsoft Teams. يمكننا أن نقترح أحد الموعدين التاليين (بتوقيت الإمارات):\n• {slot_1}\n• {slot_2}\n\nيكفي الرد بالموعد المناسب لكم وسنرسل لكم دعوة Teams.\n\n' + SIGN_AR),
    dict(code='T1c', en='WhatsApp / email enquiry (no form) · short questions', ar='استفسار عبر واتساب أو البريد (دون النموذج) · أسئلة قصيرة',
         when='First reply when the enquiry did not come through the form. Add the Bookings link (Route A) or 2 slots (Route B) at the end.',
         subj_en='Your enquiry to Global Link — free 20-minute online demo', subj_ar='استفساركم لدى جلوبال لينك — عرض توضيحي مجاني عبر الإنترنت لمدة 20 دقيقة',
         en_text='Hello {name},\n\nThank you for contacting Global Link about {need}.\n\nSo we can prepare the right demo for you, could you tell us:\n1. Your company name and what it does\n2. {size_question}\n3. What you would most like the system to do first\n4. Your email, for the Teams invitation\n\nWe would be glad to show you a free 20-minute online demo on Microsoft Teams. Choose a time here: ' + LINK + '\n(or: two times we can offer, UAE time: {slot_1} · {slot_2})\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nشكراً لتواصلكم مع جلوبال لينك بخصوص {need}.\n\nحتى نجهّز لكم العرض المناسب، هل يمكنكم إخبارنا:\n1. اسم شركتكم وطبيعة نشاطها\n2. {size_question}\n3. ما أكثر ما تودّون أن يقوم به النظام أولاً\n4. بريدكم الإلكتروني لإرسال دعوة Teams\n\nيسعدنا أن نقدّم لكم عرضاً توضيحياً مجانياً عبر الإنترنت مدته 20 دقيقة على Microsoft Teams. اختاروا الموعد المناسب من هنا: ' + LINK + '\n(أو: يمكننا أن نقترح أحد الموعدين بتوقيت الإمارات: {slot_1} · {slot_2})\n\n' + SIGN_AR),
    dict(code='T2', en='Meeting confirmation with the Teams link', ar='تأكيد الموعد مع رابط Teams',
         when='Route B: when the client picks a time, in the body of the Outlook/Teams invitation and the same text on WhatsApp. Route A: Bookings sends its own confirmation; this text can be its custom message.',
         subj_en='Confirmed: Global Link online demo · {day} {date} at {time}', subj_ar='تأكيد: العرض التوضيحي من جلوبال لينك · {day} {date} الساعة {time}',
         en_text='Hello {name},\n\nThank you — your free 20-minute online demo with Global Link is confirmed:\n{day} {date} at {time} (UAE time), on Microsoft Teams.\n\nJoin here: {teams_link}\n\nThe invitation is also in your email. You don\'t need to install anything: the link opens in your browser. Feel free to invite a colleague who would use the system.\n\nIf the time no longer suits you, just reply and we\'ll find another.\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nشكراً لكم، تم تأكيد العرض التوضيحي المجاني عبر الإنترنت لمدة 20 دقيقة مع جلوبال لينك:\n{day} {date} الساعة {time} (بتوقيت الإمارات)، على Microsoft Teams.\n\nرابط الانضمام: {teams_link}\n\nستجدون الدعوة أيضاً في بريدكم الإلكتروني. لا حاجة لتثبيت أي برنامج، فالرابط يعمل من المتصفح مباشرة. ويسعدنا انضمام أي زميل سيستخدم النظام.\n\nوإن لم يعد الموعد مناسباً، يكفي الرد على هذه الرسالة وسنحدد موعداً آخر.\n\n' + SIGN_AR),
    dict(code='T3', en='Reminder the day before', ar='تذكير قبل يوم من الموعد',
         when='Route B only (Bookings reminds automatically): the working day before the call, by 16:00. For a Monday call, send it on Thursday.',
         subj_en='Reminder: Global Link online demo {day} at {time}', subj_ar='تذكير: العرض التوضيحي من جلوبال لينك يوم {day} الساعة {time}',
         en_text='Hello {name},\n\nA quick reminder of your 20-minute online demo with Global Link on {day} {date} at {time} (UAE time), on Microsoft Teams:\n{teams_link}\n\nSee you then. If anything changes, just reply here.\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nنذكّركم بموعد العرض التوضيحي عبر الإنترنت مع جلوبال لينك (20 دقيقة) يوم {day} {date} الساعة {time} (بتوقيت الإمارات)، على Microsoft Teams:\n{teams_link}\n\nنتطلع للقائكم. وإن تغيّر أي شيء، يكفي الرد هنا.\n\n' + SIGN_AR),
    dict(code='T4', en='No-show · shall we pick another time?', ar='عدم الحضور · هل نحدد موعداً آخر؟',
         when='10 minutes after the start time if nobody joined. Route A: replace the two slot lines with the Bookings link.',
         subj_en='Shall we pick another time?', subj_ar='هل نحدد موعداً آخر؟',
         en_text='Hello {name},\n\nWe were ready for our call at {time} today but couldn\'t connect — no problem at all, we know days get busy.\n\nShall we pick another time? We can offer (UAE time):\n• {slot_1}\n• {slot_2}\n\nJust reply with the one that suits you.\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nكنّا على استعداد لاتصالنا اليوم الساعة {time} لكن لم نتمكن من التواصل، ولا بأس إطلاقاً، فنحن نعلم أن الأيام تزدحم أحياناً.\n\nهل نحدد موعداً آخر؟ يمكننا أن نقترح (بتوقيت الإمارات):\n• {slot_1}\n• {slot_2}\n\nيكفي الرد بالموعد المناسب لكم.\n\n' + SIGN_AR),
    dict(code='T5', en='Saturday / Sunday WhatsApp reply', ar='الرد عبر واتساب يومي السبت والأحد',
         when='Enquiries on Saturday or Sunday (WhatsApp only). No promise of a call: calls are Abrar\'s own. On Monday, send T1 / T1b / T1c.',
         subj_en='Thank you for contacting Global Link', subj_ar='شكراً لتواصلكم مع جلوبال لينك',
         en_text='Hello {name},\n\nThank you for contacting Global Link. Our online meetings run Monday to Thursday — we will confirm a time with you.\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nشكراً لتواصلكم مع جلوبال لينك. تُعقد اجتماعاتنا عبر الإنترنت من الإثنين إلى الخميس، وسنؤكد معكم الموعد المناسب.\n\n' + SIGN_AR),
    dict(code='T6', en='We need to move the call', ar='نحتاج إلى تغيير الموعد',
         when='When Abrar has to move a booked demo, or the client asks to move it. Move the same meeting in Outlook (do not create a new one).',
         subj_en='New time for our online demo', subj_ar='موعد جديد للعرض التوضيحي',
         en_text='Hello {name},\n\nWe\'re sorry — we need to move our online demo on {day} at {time}. Could one of these times suit you instead (UAE time)?\n• {slot_1}\n• {slot_2}\n\nOnce you choose, we\'ll update the Teams invitation. Thank you for your understanding.\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nنعتذر منكم، نحتاج إلى تغيير موعد العرض التوضيحي المحدد يوم {day} الساعة {time}. هل يناسبكم أحد الموعدين التاليين بدلاً منه (بتوقيت الإمارات)؟\n• {slot_1}\n• {slot_2}\n\nبعد اختياركم سنقوم بتحديث دعوة Teams. شكراً لتفهّمكم.\n\n' + SIGN_AR),
    dict(code='T7', en='Office visit asked', ar='طلب زيارة إلى المكتب',
         when='When the client asks for a visit (also when the form says "office visit"). Then ask Abrar (U1). Never confirm a visit yourself.',
         subj_en='Your visit request', subj_ar='طلب الزيارة',
         en_text='Hello {name},\n\nThank you. We\'ll check our team\'s schedule for a visit and come back to you with a time.\n\nMany clients find a 20-minute online demo first is quicker — if that suits you, we can offer {slot_1} or {slot_2} (UAE time).\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nشكراً لكم. سنراجع جدول فريقنا بخصوص الزيارة ونعود إليكم بموعد.\n\nويجد كثير من عملائنا أن البدء بعرض توضيحي عبر الإنترنت مدته 20 دقيقة أسرع، فإن كان ذلك مناسباً لكم يمكننا أن نقترح {slot_1} أو {slot_2} (بتوقيت الإمارات).\n\n' + SIGN_AR),
    dict(code='T8', en='Follow-up · no reply after 2 working days', ar='متابعة · لا رد بعد يومي عمل',
         when='Once, 2 working days after T1 with no answer. After 7 days with no answer: status "Lost — no reply".',
         subj_en='Your Global Link enquiry', subj_ar='استفساركم لدى جلوبال لينك',
         en_text='Hello {name},\n\nJust following up on your enquiry about {need}. Would a free 20-minute online demo on Microsoft Teams be useful? Reply with a day from Monday to Thursday that suits you and our team will send the invitation.\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nنتابع معكم استفساركم بخصوص {need}. هل يفيدكم عرض توضيحي مجاني عبر الإنترنت مدته 20 دقيقة على Microsoft Teams؟ أخبرونا بيوم يناسبكم من الإثنين إلى الخميس وسيرسل لكم فريقنا الدعوة.\n\n' + SIGN_AR),
    dict(code='T9', en='"Send me the details first" · Q&A sheet + demo offer', ar='«أرسلوا لي التفاصيل أولاً» · ورقة الأسئلة + عرض توضيحي',
         when='A WhatsApp or email enquiry about AI document reading + payroll, the nursery platform, a training centre / school system, or a company website / business portal that asks for details, a brochure or information before any call. Send the product\'s Q&A sheet with it (rules above); business portal: add FLYER-ADD (or FLYER-ADD-O) after the Q&A sheet sentence and attach the flyer too (v1.4); company website: add WEB-FLYER-ADD (or WEB-FLYER-ADD-O) the same way (v1.5); website / portal enquiry that asks how it works or how long it takes: add HOW-ADD and attach the How a project works sheet too (v1.8). Other products: T1c. No prices: if they ask for a price, say Abrar sends a written proposal after the demo.',
         subj_en='Your enquiry to Global Link — Q&A sheet and a free online demo', subj_ar='استفساركم لدى جلوبال لينك — ورقة الأسئلة وعرض توضيحي مجاني',
         en_text='Hello {name},\n\nThank you for contacting Global Link about {need}. We are sending you a two-page sheet with straight answers to {qa_topic}, so you and your colleagues can read them too.\n\nThe quickest way to see whether it fits your work is a free 20-minute online demo on Microsoft Teams, with sample data only. Choose a time here: ' + LINK + '\n(or: two times we can offer, UAE time: {slot_1} · {slot_2})\n\n' + SIGN_EN,
         ar_text='مرحباً {name}،\n\nشكراً لتواصلكم مع جلوبال لينك بخصوص {need}. نرسل لكم ورقة من صفحتين تجيب بوضوح عن {qa_topic}، لتطّلعوا عليها أنتم وزملاؤكم.\n\nوأسرع طريقة لمعرفة مدى ملاءمة ذلك لعملكم هي عرض توضيحي مجاني عبر الإنترنت مدته 20 دقيقة على Microsoft Teams، ببيانات نموذجية فقط. اختاروا الموعد المناسب من هنا: ' + LINK + '\n(أو: يمكننا أن نقترح أحد الموعدين بتوقيت الإمارات: {slot_1} · {slot_2})\n\n' + SIGN_AR),
]

# ---------------------------------------------------------------- messages to Abrar (EN, direct WhatsApp chat only)
ABRAR_MSGS = [
    ('U1', 'Visit request — please decide', 'VISIT REQUEST · PLEASE DECIDE\nRef: {ref}\nName: {name} · Company: {company} ({emirate})\nNeed: {need}\nThey asked for: {their_days_or_times}\nOnline demo offered as well: {yes/no}'),
    ('U2', 'Urgent or unusual enquiry / existing client', '{URGENT / UNUSUAL / SUPPORT}\nRef: {ref}\nName: {name} · mobile: {mobile}\nCompany: {company} · {industry}\nNeed: {need}\nWhy I\'m flagging it: {reason}'),
    ('U3', 'Written yes received — please send the agreement', 'CLIENT SAID YES · PLEASE SEND AGREEMENT + INVOICE\nRef: {ref}\nName: {name} · Company: {company}\nService / option they accepted: {service_option}\nHow: {email / WhatsApp}, {date_time}\nI replied: thank-you line only (no agreement, invoice or prices sent).'),
]
# Booked demos need no message: the meeting appears in Abrar's Outlook calendar and his phone notifies him.

# ---------------------------------------------------------------- v1.10: kick-off call (item 20ck, src/delivery-kit)
# The kick-off agenda and the messages kick-invite / kick-recap live in the delivery & hand-over kit v1.2. KICK_INVITE is
# imported from there so the staff text is identical (same EN + AR, same placeholders).
import importlib.util as _ilu, os as _os
_spec = _ilu.spec_from_file_location('gl_delivery_content', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'delivery-kit', 'content.py'))
_dk = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_dk)
KICK_INVITE = [m for m in _dk.KICK_MSG if m['id'] == 'kick-invite'][0]
KICK_INVITE = dict(code='kick-invite', en='Kick-off call invitation (after the first payment)', ar='دعوة مكالمة الانطلاق (بعد الدفعة الأولى)',
    when='Company-website or business-portal client, only after Abrar confirms the first payment. Fill {client_contact}, {company} and {kickoff_date} (e.g. "Tuesday 5 January, 10:00 (UAE time)" / «الثلاثاء 5 يناير، الساعة 10:00 بتوقيت الإمارات»). Same text on WhatsApp and in the Teams invitation. Signed "Global Link", as in the delivery kit.',
    subj_en='Kick-off call · {company} · Global Link', subj_ar='مكالمة الانطلاق · {company} · جلوبال لينك',
    en_text=KICK_INVITE['en'], ar_text=KICK_INVITE['ar'])
KICK_FILE = 'Work 2026-12 phase 2/20ck Kick-off call agenda in delivery kit/Global-Link-Delivery-Handover-Kit-v1.2.pdf'
KICK_RULES = [
    'Only for company-website and business-portal clients, and only after Abrar confirms the first payment as written in the proposal (status "Won"). No payment confirmed → no kick-off, even if the client asks; say the team will confirm a time shortly and tell Abrar.',
    'Length: company website 30 minutes = one slot of the grid; business portal or system 45 minutes = two neighbouring slots (e.g. 10:00 + 10:45, so 15 minutes stay free before 11:30). A kick-off counts towards the 4 online meetings a day.',
    'Same calendar rules as demos: Monday–Thursday 10:00–15:00, never over an existing entry, outside meetings win, 1 hour travel gap. Offer the first free slot from the next working day, within 2 working days of the payment (as the sales follow-up kit close checklist says); if it does not suit the client, offer 2 new slots (as in T6).',
    'Always a Teams invitation from Abrar\'s shared calendar (Route B steps), title "Global Link kick-off — {company}", the client\'s contact and the person who approves each stage as attendees. Paste the kick-invite text into the invitation body and send the same text on WhatsApp.',
    'Before the call: tell Abrar what arrived from the Project start checklist and what is missing (from the log Notes) — one line in his direct chat, or in the meeting notes.',
    'Abrar runs the call (agenda in the delivery & hand-over kit v1.2, part 0) and sends kick-recap himself. Staff never discuss scope, prices, dates for the test link or go-live with the client.',
    'After the call: put the first test-link date Abrar gives you in his calendar ("Test link due — {company}"), and in the log set Next step "Test link" with that date. Missing "Needed to start" items: one polite reminder after 2 working days (START-ADD), then tell Abrar.',
]

# ---------------------------------------------------------------- P9 appendix: Abrar's setup checklist
SETUP_NOTE = 'ON HOLD until Abrar arranges it after Tuesday 22 Dec (he talks to the support team member first). Document only — nothing has been changed in any account.'
SETUP = [
    ('Share the calendar (Abrar)', [
        'Outlook → Calendar → right-click "Calendar" → Sharing and permissions.',
        'Add the support team member\'s Global Link email → "Can edit", or "Delegate" if she should receive and answer meeting requests for you (choose: requests go to both of you).',
        'Mark personal entries "Private" — she sees only "Busy".',
    ]),
    ('Working hours (Abrar)', [
        'Settings → Calendar → Work hours and location → Monday–Thursday 10:00–15:00, time zone (UTC+04:00) Abu Dhabi, Muscat.',
        'If your hours for other projects are wider, keep them and rely on the Bookings availability (below) for the demo window instead.',
    ]),
    ('Teams on every meeting (Abrar)', [
        'Settings → Calendar → Events and invitations → turn on "Add online meeting to all meetings" → Microsoft Teams.',
    ]),
    ('Private Microsoft Bookings page (Route A)', [
        'Bookings → new shared booking page "Global Link online demo" → visibility: private / not listed (not on the website, not indexed).',
        'One service: "Global Link online demo", 20 minutes, online meeting = Teams, buffer 15 minutes after.',
        'Availability: Monday–Thursday 10:00–15:00 (UAE time); staff = Abrar, "events on Office 365 calendar affect availability" ON, so office meetings block slots.',
        'Add the support team member as Administrator. Confirmation and reminder emails ON (custom text: T2 / T3).',
        'Copy the page link → this is {PRIVATE_BOOKING_LINK}, used only in staff messages to confirmed enquiries.',
    ]),
    ('Categories (once)', [
        'Create "GL online demo" (purple) and "Tentative · hold" (grey) so demo blocks stand out from other projects.',
    ]),
    ('Website enquiries (to check)', [
        'cPanel → File Manager: check that contact.php (global-link.ae and /lp) sends to info@global-link.ae. Report only — no change without Abrar.',
        'The support team member can open info@global-link.ae (shared mailbox or delegate) and the business WhatsApp.',
    ]),
]

REVIEW = [
    'v1.15 (29 Dec 2026, item 20dh): the business-portal flyer table gets P17 recruitment agencies (item 20dg, one A4 page, English front + Arabic back; set-5 sample screens, invented agency and candidates; no prices) — now 17 industries. New flyer rule: a recruitment agency asking for a SYSTEM gets P17 with the websites & portals Q&A sheet; one asking only for a website gets the website flyers overview (no recruitment website flyer), never both; manpower supply companies keep the AI timesheet reading route (no P17); no candidate-number, visa / work-permit or licence claims. FLYER-ADD covers 17 industries; OneDrive file rule names folder 20dg (P17 + overview v6; the overviews in 20bq / 20bt / 20cc / 20dc / 20de are old). Same file as the sales follow-up kit v1.24 day 5. No message text changed.',
    'v1.14 (29 Dec 2026, item 20df): the business-portal flyer table gets P16 law firms & legal consultants (item 20de, one A4 page, English front + Arabic back; set-5 sample screens, invented firm, clients and matters; no prices) — now 16 industries. New flyer rule: a law firm asking for a SYSTEM gets P16 with the websites & portals Q&A sheet; one asking only for a website gets the website flyers overview (no law-firm website flyer), never both; practice management only — no legal advice, court-system link or licence claim. FLYER-ADD covers 16 industries; OneDrive file rule names folder 20de (P16 + overview v5; the overviews in 20bq / 20bt / 20cc / 20dc are old). Same file as the sales follow-up kit v1.23 day 5. No message text changed.',
    'v1.13 (29 Dec 2026, item 20dd): the business-portal flyer table gets P15 accounting, audit & tax firms (item 20dc, one A4 page, English front + Arabic back; set-4 sample screens, invented firm and clients; no prices) — now 15 industries. The accounting rule changes: a firm asking for a SYSTEM (deadlines, client documents, timesheets) now gets P15 with the websites & portals Q&A sheet instead of the portal flyers overview; a WEBSITE enquiry still gets W14; never both flyers. FLYER-ADD covers 15 industries; OneDrive file rule names folder 20dc (P15 + overview v4; the overviews in 20bq / 20bt / 20cc are old). Same file as the sales follow-up kit v1.22 day 5. No message text changed.',
    'v1.12 (29 Dec 2026, item 20db): the website-flyer table gets W14 accounting & tax firms (item 20da, one A4 page, English front + Arabic back, sample site of the fictional Quillmark Accounting & Tax); new rule — an accounting, bookkeeping or tax firm asking for a WEBSITE gets W14 with the websites & portals Q&A sheet, one asking for a SYSTEM gets the portal flyers overview with the same sheet, never both; never call the client\'s firm a registered tax agent or audit firm; WEB-FLYER-ADD covers 14 industries; OneDrive file rule names folder 20da (W14 + the 14-industry overview; the overviews in 20bw / 20co are old). No message text changed.',
    'v1.11 (27 Dec 2026, item 20cp): the website-flyer table gets W13 training centres (item 20co, one A4 page, English front + Arabic back, sample site of the fictional Talewood Training Institute); new rule — a training centre / institute / private school asking for a WEBSITE gets W13 with the websites & portals Q&A sheet, one asking for a SYSTEM gets P14 with the schools & training centres sheet, never both; WEB-FLYER-ADD covers 13 industries; OneDrive file rule names folder 20co (W13 + the 13-industry overview; the overview in 20bw is old). No message text changed.',
    'v1.10 (27 Dec 2026, item 20cl): the kick-off call (delivery & hand-over kit v1.2, item 20ck) joins the procedure — new step 9 "Kick-off call": after Abrar confirms the first payment of a company-website or business-portal client, staff book a kick-off Teams call from his shared calendar (never through the private Bookings link): 30 minutes = one grid slot for a website, 45 minutes = two neighbouring slots for a portal / system, counted in the 4-a-day limit; staff send the delivery kit message kick-invite (EN + AR, text imported unchanged); Abrar runs the call and sends kick-recap; the test-link date goes into his calendar and the log. Status "Won" now means signed + first payment confirmed. Choices taken — check once: staff (not Abrar) send kick-invite; first free slot within 2 working days of the payment; one reminder for missing items after 2 working days.',
    'v1.9 (26 Dec 2026, item 20cj): the Project start checklist (item 20ch, 2 A4 pages, EN / AR: what we need from you, tick boxes, "Needed to start" / "Can follow", no passwords) — new step 8 "After a written yes" (staff thank in one line, forward the yes to Abrar with new message U3, never send the agreement, invoice or prices; status Won only when Abrar confirms the first payment), table + rules for the checklist (incoming material into the client\'s project folder, log what arrived / what is missing, passwords or ID / bank details sent by mistake → ask the client to delete, tell Abrar), add-on line START-ADD (EN + AR) when an accepted client asks what we need. The first copy goes from Abrar with the agreement (online demo kit v1.14 message accept-web; sales follow-up kit v1.17 sequence B "On the written yes"). Arabic written and checked by Claude. Check once: which folder staff should save client material in, and whether she may see invoices.',
    'v1.8 (26 Dec 2026, item 20cg): the How a project works sheet (item 20ce, 2 A4 pages, EN / AR: six steps, timings, what we need, always in writing; no prices) joins the staff replies for company-website and business-portal enquiries — new table + rules, add-on line HOW-ADD (EN + AR) after the Q&A sheet / flyer line or in T9, ONLY when the client asks how it works, how long it takes or what happens after the demo; step 3, T9 "when" line and the attachment rule updated; step 7: Abrar attaches the sheet to the proposal email for websites / portals. Same file and wording as the sales follow-up kit v1.16 and the online demo kit v1.13. Arabic written and checked by Claude. Check once: the timings on the sheet match the proposal you send.',
    'v1.7 (26 Dec 2026, item 20cd): the business-portal flyer table gets P14 schools & training centres (item 20cc, one A4 page, English front + Arabic back; paying online left out as in the Q&A sheet) — now 14 industries. New flyer rule: a training centre / institute / private school asking for a system gets flyer P14 together with the schools & training centres Q&A sheet (not the websites & portals sheet), FLYER-ADD as usual; nurseries keep the nursery sheet and get no portal flyer. FLYER-ADD "when" line updated. Same file as the sales follow-up kit v1.15 day 5 and the online demo kit v1.12 schools recap. Check once: a school enquiry now gets two PDFs (Q&A sheet + flyer), like other portal enquiries.',
    'v1.6 (25 Dec 2026, item 20cb): a fourth buyer Q&A sheet — schools & training centres (item 20bz, 2 A4 pages, EN / AR, no prices, no paying-online claim, no named regulator) — for training centres, institutes, language / test-prep centres and private schools: Q&A sheet table row, rules, step 3, QA-ADD and T9 "when" lines; the nursery sheet is now for nurseries only. Same topic wording as the sales follow-up kit v1.14 and the online demo kit v1.11 recap thanks-school. Check once (from 20bz): the sheet says enquiries from the website, calls and WhatsApp are kept in one place — confirm the enquiry list is part of the build you offer.',
    'v1.5 (25 Dec 2026, item 20by): services first — the 12 company-website flyers (item 20bw, W1–W12, one A4 page, English front + Arabic back, sample sites of fictional companies from the demo set) and the website flyers overview sheet (EN or AR) join the staff replies to website enquiries: new table by industry, add-on lines WEB-FLYER-ADD (industry flyer) and WEB-FLYER-ADD-O (overview) after QA-ADD or in T9, step 3 and the attachment rule updated; one flyer per reply (portal OR website). Same files as the sales follow-up kit v1.13 and the online demo kit v1.10 recap. Arabic written and checked by Claude.',
    'v1.4 (24 Dec 2026, item 20bv): services first — the 13 business-portal flyers (items 20bq / 20br / 20bt, one A4 page, English front + Arabic back) and the portal flyers overview sheet (EN or AR) join the staff replies: new table by industry, add-on lines FLYER-ADD (industry flyer) and FLYER-ADD-O (overview) after QA-ADD or in T9, step 3 and the attachment rule updated. Same files as the sales follow-up kit v1.12 and the online demo kit v1.9 recap. Check once: is two attachments before the call (Q&A sheet + flyer) too much for WhatsApp? If yes, send only the flyer by WhatsApp and both by email.',
    'v1.3 (24 Dec 2026): services first (Abrar, 23 Dec 21:34) — the company websites & business portals buyer Q&A sheet (item 20bo) joins the Q&A sheet table: QA-ADD and T9 now also apply to website and business-portal enquiries. Same files and topic wording as the online demo kit v1.8 recap and the sales follow-up kit v1.11. The sheet has no prices: if a client asks for a price, staff still say the written quote / proposal comes from Global Link after the demo.',
    'v1.2 (23 Dec 2026): buyer Q&A sheets (items 20bi / 20bk) in the staff replies — add-on line QA-ADD for T1 / T1b / T1c when the need is AI document reading + payroll or the nursery platform, and new T9 for "send me the details first" enquiries (sheet + demo offer, no prices). Same files and topic wording as the online demo kit v1.7 recap. Check: is the support team happy to send the sheet before the call, or only after the demo?',
    'v1.1 (20 Dec 2026, name sweep): client messages T1, T1b, T1c, T2 and T7 no longer name Abrar (standing rule 20 Dec: never name him in Global Link material) — they say "with our team" / «مع فريقنا» or "with Global Link". Internal steps for the support team still refer to his calendar.',
    'The support team member is unnamed in every message ("Global Link support team"). Give her name and email when ready.',
    'Route A (private Bookings link) is written as the first choice; it needs the setup in Appendix A, on hold until after Tuesday 22 Dec. Until then Route B (manual) applies.',
    'Is a 1-hour travel gap before and after outside meetings right? Is the 4-demos-a-day limit right?',
    'Slots from the next working day, never the same day unless you say so — right?',
    'Which WhatsApp number does she use — the Global Link business number?',
    'Who checks that contact.php sends to info@ (Appendix A)?',
]
