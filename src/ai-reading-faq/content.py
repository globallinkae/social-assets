"""AI timesheet reading & payroll — buyer questions answered (EN + AR). Item 20bi, 23 Dec 2026.

Wording rules:
- Every product statement is taken from the verified wording of the ai-payroll landing page v1.8+
  (src/ads-month1/lp.py, from portal v2.16.0 via claude/priority-queue-17dec.md) or the 17 Dec cost-model decision.
  Nothing new is claimed (no set-up time, no accuracy %, no page counts, no prices).
- No real figures or data; UEC only as "in daily use at UEC"; screens are samples with invented workers.
- CTA = request flow (19 Dec 22:06 / 22:09): "Request a free 20-minute online demo (Microsoft Teams)" +
  "Our team will confirm a time with you, Monday to Thursday." No booking link.
- No person named, no "founder" (standing rule 20 Dec). Brand "Global Link" only, no legal name.
"""
WA = '971505242292'
WA_SHOW = '+971 50 524 2292'
SITE = 'global-link.ae'
EMAIL = 'info@global-link.ae'

T = {
 'en': dict(
  lbl='AI document reading · HR & payroll',
  tag='For HR, payroll and operations managers',
  h1='AI timesheet reading &amp; payroll: <em>straight answers.</em>',
  lead='The questions companies ask us before they stop typing handwritten timesheets, answered in plain words.',
  cap='Sample screen: a monthly timesheet pack read by AI, with matched, re-read and flagged pages (invented workers).',
  cap2='Sample screen: client sheets built from the AI-read pack, waiting for client approval before payroll (invented data).',
  qa=[
   ('What do we send in?', 'The whole month’s scanned timesheet pack as one PDF, from one page to hundreds, or supervisors snap sheets on a phone. It is read page by page in the background, so nobody waits at the screen, and you see when it is done.'),
   ('Which sheets can it read?', 'Handwriting, forms partly in two languages, rotated pages, and both layouts: days across in columns or one row per date. It reads each day’s total hours, and overtime where the sheet has its own overtime column.'),
   ('How do we know the hours are right?', 'Every page is checked against the total written on it. When the hours read do not add up to that total, the page is read again and the read that matches is kept. Pages from another month are flagged.'),
   ('What if the writing is very messy?', 'Very messy writing can be misread, so the system never guesses silently. Cells it cannot read for sure are flagged for a person to confirm. Your team only checks what is flagged.'),
   ('When do the hours reach payroll?', 'Hours read by AI go to the client sheet as a draft. Only once the client approves do they flow to payroll, the WPS file and payslips.'),
   ('How is overtime handled?', 'Overtime forms and applications are read as overtime and never double-counted with the timesheet.'),
   ('Names that do not match, or new workers?', 'People are matched by ID or name, with close name matches offered, never matched silently. New workers are added automatically; their billing rate is never guessed.'),
   ('What happens after approval?', 'Payroll with allowances, overtime and deductions, then the WPS SIF file for the bank in one click, bilingual payslips approved with a PIN before release, and client timesheets and invoices that can be sent to QuickBooks Online.'),
   ('What does the AI reading cost to run?', 'It runs on your own Claude API account: you pay Anthropic directly for what you use and set your own spend limit. Or we bill AI usage monthly. This is pay-as-you-go API usage, not a Claude.ai subscription. Your proposal sets out the option you choose.'),
   ('Where do our records stay?', 'The records stay in your own portal; this is written into your agreement. To read a page, its image is sent to the Claude API and the result comes back into your portal.'),
   ('Only timesheets?', 'No. The same AI reads almost any handwritten, scanned or photographed document and turns it into records in your portal: attendance sheets, job cards and daily reports, delivery notes, invoices and receipts, application and HR forms, inspection checklists.'),
   ('Is it in real use?', 'Yes. AI timesheet reading is in daily use at UEC, a UAE manpower and contracting client. The screens we show are samples with invented workers.'),
   ('How do we see it on our own sheets?', 'Request a free 20-minute online demo on Microsoft Teams. Before the demo, send us one real timesheet page on WhatsApp and we will show you the result. You can cover names and ID numbers first.'),
  ],
  cta_h='Request a free 20-minute online demo (Microsoft Teams)',
  cta_p='Our team will confirm a time with you, Monday to Thursday.',
  qr='Scan to request on WhatsApp',
  wa_l='WhatsApp', web_l='Website', mail_l='Email',
  foot='Global Link · Abu Dhabi, UAE · All screens in this document are samples with invented data.',
  wa_text='Hello Global Link, I would like a free 20-minute online demo of AI reading for our monthly timesheet pack.',
  title='AI timesheet reading & payroll: straight answers | Global Link',
 ),
 'ar': dict(
  lbl='قراءة المستندات بالذكاء الاصطناعي · الموارد البشرية والرواتب',
  tag='لمديري الموارد البشرية والرواتب والعمليات',
  h1='قراءة جداول الدوام بالذكاء الاصطناعي والرواتب: <em>إجابات واضحة.</em>',
  lead='الأسئلة التي تطرحها علينا الشركات قبل أن تتوقف عن إدخال جداول الدوام المكتوبة بخط اليد، مع إجابات بكلمات بسيطة.',
  cap='شاشة نموذجية: ملف جداول دوام شهري قرأه الذكاء الاصطناعي، مع الصفحات المطابقة والمُعاد قراءتها والمميَّزة للمراجعة (عمال افتراضيون).',
  cap2='شاشة نموذجية: كشوف العملاء المُعدّة من الملف الذي قرأه الذكاء الاصطناعي، بانتظار اعتماد العميل قبل الرواتب (بيانات افتراضية).',
  qa=[
   ('ماذا نرسل؟', 'ملف جداول الدوام الشهري الممسوح ضوئياً كاملاً في ملف PDF واحد، من صفحة واحدة إلى مئات الصفحات، أو يصوّر المشرفون الجداول بالهاتف. تتم القراءة صفحةً صفحة في الخلفية، فلا ينتظر أحد أمام الشاشة، وترى متى تنتهي القراءة.'),
   ('ما الجداول التي يمكنه قراءتها؟', 'خط اليد، ونماذج بعضها بلغتين، وصفحات ممسوحة باتجاه خاطئ، وكلا التنسيقين: الأيام في أعمدة أو سطر لكل تاريخ. يقرأ إجمالي ساعات كل يوم، والعمل الإضافي حيث يوجد له عمود خاص في الجدول.'),
   ('كيف نتأكد من صحة الساعات؟', 'تُطابَق كل صفحة مع المجموع المكتوب عليها. وعندما لا يطابق مجموع الساعات المقروءة ذلك المجموع، تُقرأ الصفحة مرة أخرى وتُعتمد القراءة المطابقة. وتُميَّز الصفحات التي تخص شهراً آخر.'),
   ('ماذا لو كان الخط غير واضح جداً؟', 'الخط غير الواضح جداً قد يُقرأ بشكل خاطئ، لذلك لا يخمّن النظام بصمت: الخانات التي لا يمكن قراءتها بثقة تُميَّز ليؤكدها شخص. ولا يراجع فريقك إلا ما يُميَّز للمراجعة.'),
   ('متى تصل الساعات إلى الرواتب؟', 'تنتقل الساعات المقروءة بالذكاء الاصطناعي إلى كشف العميل كمسودة، ولا تنتقل إلى الرواتب وملف نظام حماية الأجور وقسائم الرواتب إلا بعد اعتماد العميل.'),
   ('كيف يُحتسب العمل الإضافي؟', 'تُقرأ نماذج العمل الإضافي وطلباته كعمل إضافي، ولا تُحتسب مرتين مع جدول الدوام.'),
   ('الأسماء غير المتطابقة والعمال الجدد؟', 'يُطابَق الأشخاص بالرقم الوظيفي أو الاسم مع اقتراح الأسماء القريبة، ولا تتم أي مطابقة دون تأكيد. ويُضاف العمال الجدد تلقائياً، ولا يُخمَّن سعر الفوترة الخاص بهم أبداً.'),
   ('ماذا يحدث بعد الاعتماد؟', 'الرواتب مع البدلات والعمل الإضافي والخصومات، ثم ملف SIF لنظام حماية الأجور للبنك بنقرة واحدة، وقسائم رواتب بالعربية والإنجليزية تُعتمد برمز PIN قبل إصدارها، وجداول دوام وفواتير للعملاء يمكن إرسالها إلى QuickBooks Online.'),
   ('ما تكلفة تشغيل القراءة بالذكاء الاصطناعي؟', 'تعمل على حسابك الخاص في Claude API: تدفع لشركة Anthropic مباشرة مقابل ما تستخدمه وتحدد سقف الإنفاق بنفسك. أو نُضيف تكلفة استخدام الذكاء الاصطناعي إلى فاتورة شهرية منّا. وهو استخدام للواجهة البرمجية يُدفع حسب الاستهلاك، وليس اشتراكاً في Claude.ai. ويوضّح عرض السعر الخيار الذي تختاره.'),
   ('أين تبقى سجلاتنا؟', 'تبقى السجلات في بوابتك الخاصة، وهذا منصوص عليه في اتفاقيتك. ولقراءة الصفحة تُرسَل صورتها إلى Claude API، وتعود النتيجة إلى بوابتك.'),
   ('هل يقتصر على جداول الدوام؟', 'لا. يقرأ الذكاء الاصطناعي نفسه أغلب المستندات المكتوبة بخط اليد أو الممسوحة ضوئياً أو المصوّرة، ويحوّلها إلى سجلات في بوابتك: كشوف الحضور، وبطاقات العمل والتقارير اليومية، وإشعارات التسليم، والفواتير والإيصالات، ونماذج الطلبات والموارد البشرية، وقوائم الفحص.'),
   ('هل يُستخدم فعلياً؟', 'نعم. قراءة جداول الدوام بالذكاء الاصطناعي تُستخدم يومياً لدى UEC، أحد عملائنا في توريد العمالة والمقاولات في الإمارات. والشاشات التي نعرضها نموذجية ببيانات عمال افتراضيين.'),
   ('كيف نراه على جداولنا؟', 'اطلب عرضاً توضيحياً مجانياً لمدة 20 دقيقة على Microsoft Teams. أرسل لنا قبل العرض صفحة حقيقية واحدة من جداول الدوام على واتساب وسنريك النتيجة، ويمكنك إخفاء الأسماء والأرقام قبل الإرسال.'),
  ],
  cta_h='اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة (Microsoft Teams)',
  cta_p='سيؤكد فريقنا الموعد معك، من الإثنين إلى الخميس.',
  qr='امسح الرمز للطلب عبر واتساب',
  wa_l='واتساب', web_l='الموقع', mail_l='البريد',
  foot='جلوبال لينك · أبوظبي، الإمارات · جميع الشاشات في هذا المستند نموذجية ببيانات افتراضية.',
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي مجاني لمدة 20 دقيقة لقراءة ملف جداول الدوام الشهري بالذكاء الاصطناعي.',
  title='قراءة جداول الدوام بالذكاء الاصطناعي والرواتب: إجابات واضحة | جلوبال لينك',
 ),
}
SPLIT = 8   # questions on page 1; the rest on page 2
