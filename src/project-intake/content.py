"""Project start checklist — what we need from you (EN + AR). Item 20ch, 26 Dec 2026.

Why: next-run idea logged by 20cg ("a one-page 'what we need from you' intake checklist EN + AR for website / portal
projects after the client says yes"). Services first (Abrar, 23 Dec 21:34). The "How a project works" sheet (20ce)
lists what we need in six words; this sheet is the tick-box list the client fills in after they accept the quote,
so the build can start without a long back-and-forth.

Wording rules:
- Website items come from the starter one-page kit client intake (src/starter-onepage/INTAKE.md, items 1–13, the
  "needed to start" ones marked) and the 20ce sheet ("what we need from you"). Portal items come from the 20ce sheet
  (forms, Excel sheets and lists you use today; built in stages, you test each stage; one training session per team,
  EN + AR), the websites & portals Q&A (start with the part that saves the most time; each user sees only what their
  role allows; data stays yours) and the delivery & hand-over kit ground rules (src/delivery-kit: one named person
  on the client side signs off each stage; lists imported from our Excel template and checked with the client).
  Nothing new is claimed.
- Passwords: never in chat, WhatsApp or email (INTAKE.md): Global Link sets hosting up, or the client adds us as a
  user. No ID numbers, no bank details, no salaries asked for on this sheet: staff / client lists go into our Excel
  template, sent by email.
- No prices, payment stages or percentages, no timings beyond the 20ce sheet, no trial, no product names, no client
  names (this sheet is for a client who already said yes), no person named, no "founder" (standing rule 20 Dec),
  brand "Global Link" only (no legal name). No photos of people; no screens needed.
- Contact: info@global-link.ae and WhatsApp (QR opens WhatsApp with a ready line). Not a demo CTA: the client has
  already had the demo.
"""
WA = '971505242292'
WA_SHOW = '+971 50 524 2292'
SITE = 'global-link.ae'
EMAIL = 'info@global-link.ae'
NAME = 'Global-Link-Project-Start-Checklist'

T = {
 'en': dict(
  lbl='Project start checklist',
  tag='Company websites &amp; business portals',
  h1='What we need from you <em>to start.</em>',
  lead='Thank you for choosing Global Link. Tick what you can send, and send it in one email or WhatsApp. Items marked <b>Needed to start</b> let us begin; the rest can follow while we build.',
  req='Needed to start', opt='Can follow',
  web_h='For your website',
  web_n='One-page website and company website',
  web=[
   (1, 'Company name exactly as on your trade licence, in English and Arabic'),
   (1, 'Type of business, in a few words'),
   (1, 'Phone, WhatsApp number and email to show on the website'),
   (1, 'Address or area, and opening hours'),
   (1, 'Logo (PNG or SVG). No logo yet? We write your company name as a wordmark'),
   (0, 'Photos of your place, team or work. No photos? We suggest professional images'),
   (0, 'Your main services, or confirm the ones in our draft'),
   (0, 'Three things your customers like about you'),
   (0, 'Domain name (the one you have, or the one to register) and the name of your hosting company, if you have one'),
   (0, 'Google Maps link of your location'),
   (0, 'Social media links'),
   (0, 'Colours you prefer, or "match the logo"'),
   (0, 'Contact form: send enquiries to WhatsApp or to email'),
  ],
  web_after='We write the English and Arabic text with you, send a test link to review and go live once you approve.',
  por_h='For your business portal',
  por_n='Built in stages: we start with the part that saves the most time',
  por=[
   (1, 'One person on your side who approves each stage (test version and go-live): name, mobile and email'),
   (1, 'The first stage you want: which part of your work to start with, as agreed in your quote'),
   (1, 'The forms, Excel sheets and lists you use today for that part'),
   (1, 'Your logo and brand colours'),
   (0, 'Who signs in, and what each role should see and do'),
   (0, 'Your lists (for example staff, clients, sites or services) in our Excel template: we import them and check them with you'),
   (0, 'The teams to train: one short online session for each team, in English and Arabic'),
   (0, 'The systems you keep using (for example your accounting software), if you want the portal to work with them'),
  ],
  por_after='You test each stage as it lands. Each user signs in with their own account and sees only what their role allows. The data belongs to you: export it at any time.',
  safe_h='Sending files safely',
  safe=['Send files by email to info@global-link.ae, or on WhatsApp for photos and short answers.',
        'Never send passwords in chat, WhatsApp or email. If hosting is needed, we set it up, or you add us as a user.',
        'Staff and client lists go in our Excel template by email, not in WhatsApp groups.'],
  notes='Notes',
  next_h='What happens next',
  next=['We confirm what we received and what is still missing.', 'We build and send a test link (or the first portal stage) to review.',
        'You approve, and we go live together.'],
  send_h='Send everything to',
  qr='Scan to send on WhatsApp',
  wa_l='WhatsApp', web_l='Website', mail_l='Email',
  foot='Global Link · Abu Dhabi, UAE · Your scope, timeline and price are in your written quote.',
  wa_text='Hello Global Link, here are the files and details for our project.',
  title='Project start checklist | Global Link',
 ),
 'ar': dict(
  lbl='قائمة بدء المشروع',
  tag='مواقع الشركات وبوابات الأعمال',
  h1='ما نحتاجه منكم <em>للبدء.</em>',
  lead='شكراً لاختياركم جلوبال لينك. ضعوا علامة على ما يمكنكم إرساله، وأرسلوه في بريد إلكتروني واحد أو عبر واتساب. البنود المعلَّمة بـ<b>مطلوب للبدء</b> تتيح لنا أن نبدأ، والباقي يمكن أن يصل أثناء التنفيذ.',
  req='مطلوب للبدء', opt='يمكن إرساله لاحقاً',
  web_h='لموقعكم الإلكتروني',
  web_n='موقع الصفحة الواحدة وموقع الشركة',
  web=[
   (1, 'اسم الشركة كما في الرخصة التجارية، بالعربية والإنجليزية'),
   (1, 'نوع النشاط، في كلمات قليلة'),
   (1, 'رقم الهاتف ورقم واتساب والبريد الإلكتروني الظاهرة في الموقع'),
   (1, 'العنوان أو المنطقة، وأوقات العمل'),
   (1, 'الشعار (PNG أو SVG). لا يوجد شعار بعد؟ نكتب اسم شركتكم كشعار نصي'),
   (0, 'صور للمكان أو الفريق أو الأعمال. لا توجد صور؟ نقترح عليكم صوراً احترافية'),
   (0, 'خدماتكم الرئيسية، أو تأكيد الخدمات الواردة في المسودة'),
   (0, 'ثلاث نقاط يحبها عملاؤكم فيكم'),
   (0, 'اسم النطاق (الحالي أو المطلوب تسجيله) واسم شركة الاستضافة إن وُجدت'),
   (0, 'رابط موقعكم على خرائط جوجل'),
   (0, 'روابط حسابات التواصل الاجتماعي'),
   (0, 'الألوان المفضلة، أو «مثل ألوان الشعار»'),
   (0, 'نموذج التواصل: إرسال الاستفسارات إلى واتساب أو إلى البريد الإلكتروني'),
  ],
  web_after='نكتب معكم النصوص بالعربية والإنجليزية، ونرسل رابطاً تجريبياً للمراجعة، ونطلق الموقع بعد موافقتكم.',
  por_h='لبوابة أعمالكم',
  por_n='تُبنى على مراحل: نبدأ بالجزء الذي يوفّر أكبر قدر من الوقت',
  por=[
   (1, 'شخص واحد من طرفكم يعتمد كل مرحلة (النسخة التجريبية والتشغيل): الاسم ورقم الهاتف المتحرك والبريد الإلكتروني'),
   (1, 'المرحلة الأولى التي تريدونها: أي جزء من عملكم نبدأ به، كما اتفقنا في عرض السعر'),
   (1, 'النماذج وجداول Excel والقوائم التي تستخدمونها اليوم لهذا الجزء'),
   (1, 'الشعار وألوان العلامة التجارية'),
   (0, 'من سيدخل إلى البوابة، وما الذي يراه ويقوم به كل دور'),
   (0, 'قوائمكم (مثل الموظفين أو العملاء أو المواقع أو الخدمات) في نموذج Excel الخاص بنا: نستوردها ونراجعها معكم'),
   (0, 'الفرق التي تحتاج إلى تدريب: جلسة قصيرة عبر الإنترنت لكل فريق، بالعربية والإنجليزية'),
   (0, 'الأنظمة التي ستواصلون استخدامها (مثل برنامج المحاسبة)، إن أردتم أن تعمل البوابة معها'),
  ],
  por_after='تختبرون كل مرحلة فور جاهزيتها. يدخل كل مستخدم بحسابه الخاص ولا يرى إلا ما تسمح به صلاحياته. والبيانات ملك لكم ويمكنكم تصديرها في أي وقت.',
  safe_h='إرسال الملفات بأمان',
  safe=['أرسلوا الملفات بالبريد الإلكتروني إلى info@global-link.ae، أو عبر واتساب للصور والإجابات القصيرة.',
        'لا ترسلوا كلمات المرور أبداً في المحادثات أو واتساب أو البريد الإلكتروني. إذا احتجتم إلى استضافة، نتولى إعدادها أو تضيفوننا كمستخدم.',
        'قوائم الموظفين والعملاء تُرسل في نموذج Excel الخاص بنا عبر البريد الإلكتروني، لا في مجموعات واتساب.'],
  notes='ملاحظات',
  next_h='الخطوات التالية',
  next=['نؤكد لكم ما استلمناه وما ينقص.', 'ننفذ العمل ونرسل رابطاً تجريبياً (أو المرحلة الأولى من البوابة) للمراجعة.',
        'تعتمدون العمل، ونطلقه معاً.'],
  send_h='أرسلوا كل شيء إلى',
  qr='امسح الرمز للإرسال عبر واتساب',
  wa_l='واتساب', web_l='الموقع', mail_l='البريد',
  foot='جلوبال لينك · أبوظبي، الإمارات · نطاق العمل والجدول الزمني والسعر مذكورة في عرض السعر المكتوب.',
  wa_text='مرحباً جلوبال لينك، هذه الملفات والبيانات الخاصة بمشروعنا.',
  title='قائمة بدء المشروع | جلوبال لينك',
 ),
}
