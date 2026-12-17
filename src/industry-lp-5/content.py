# -*- coding: utf-8 -*-
"""Copy for industry landing pages SET 5 (6 industries, English + Arabic) — phase 2 item 20ag, 16 Dec 2026.
Same rules as sets 1-4 (../industry-lp/content.py, whose COMMON blocks are reused): big-company tone, no small counts,
no client named (all screens are SAMPLE screens with invented companies and people, labelled), no prices
(systems = fixed quote after the demo). Arabic brand spelling: جلوبال لينك. Arabic wording follows the 20u-20ab glossary
(«(نموذج)» for sample screens, «إكسل», «أنظمة لإدارة العمليات», «التغيّب عن المواعيد»)."""
import importlib.util, os
_spec = importlib.util.spec_from_file_location('c1', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'industry-lp', 'content.py'))
_c1 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_c1)
COMMON = _c1.COMMON
OFFER_EN = 'Business systems trusted across the UAE and Saudi Arabia'
OFFER_AR = 'أنظمة أعمال موثوقة في الإمارات والسعودية'

P = {}

# ---------------------------------------------------------------- engineering & design consultancies
P['engineering-consultancies'] = dict(
 hero=('eng.jpg', 'eng-ph.jpg'), og='eng.jpg',
 shots=[('eng.jpg', 0), ('eng-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Projects, timesheets & fees', 'Drawing register & transmittals', 'Site inspections app', 'Company website', 'Not sure yet'],
 needs_ar=['المشاريع وسجلات الوقت والأتعاب', 'سجل المخططات ومذكرات الإرسال', 'تطبيق التفتيش الميداني', 'موقع الشركة', 'لست متأكداً بعد'],
 en=dict(
  title='Project management software for engineering consultancies, UAE | Global Link',
  desc='Projects and stages, timesheets per project, a drawing register with revisions and transmittals, site inspections on the phone and fees by stage for UAE engineering consultancies.',
  tag='Engineering & design consultancies', h1='Every hour on a project, <em>every drawing on its latest revision.</em>',
  lead='Projects and stages, timesheets against every project, a drawing register with revisions and transmittals, site inspections and RFIs from the phone, and fees invoiced by stage, in one bilingual system built for UAE engineering and design consultancies.',
  offer=OFFER_EN,
  pain=[('Hours not tracked per project', 'Engineers fill timesheets at month end, so nobody knows which projects run over budget.'),
        ('Wrong revision on site', 'Drawings travel by email and WhatsApp, and the contractor builds from an old revision.'),
        ('Stage invoices sent late', 'Design stages finish, but the invoice waits until someone notices.')],
  mods=[('Projects & stages', 'Every project with client, stages, team, budget hours and fee.'), ('Timesheets', 'Hours per project and stage, entered daily from the office or on the phone.'),
        ('Drawing register', 'Every drawing with its revisions, status and the transmittal it was issued with.'), ('Site inspections', 'Inspection reports with photos, findings and actions, written on the phone on site.'),
        ('RFIs & approvals', 'Requests for information and authority submissions tracked to the answer.'), ('Fees & invoicing', 'Fees by stage or percentage, invoices with VAT and what is still to bill.')],
  caps=['Projects: hours against budget (sample)', 'Site inspection report on the phone (sample)', 'Staff attendance (sample)'],
  faq=[('Can it hold our ISO 9001 records too?', 'Yes. Document control, non-conformities and audits can sit in the same system as your projects.')],
  wa_text='Hello Global Link, I would like a demo of the system for engineering consultancies.'),
 ar=dict(
  title='برنامج إدارة المشاريع للمكاتب الاستشارية الهندسية في الإمارات | جلوبال لينك',
  desc='المشاريع ومراحلها، وسجلات الوقت لكل مشروع، وسجل المخططات بإصداراتها، والتفتيش الميداني على الهاتف، والأتعاب حسب المرحلة للمكاتب الاستشارية الهندسية في الإمارات.',
  tag='المكاتب الاستشارية الهندسية ومكاتب التصميم', h1='كل ساعة على مشروعها، <em>وكل مخطط بآخر إصدار.</em>',
  lead='المشاريع ومراحلها، وسجلات الوقت لكل مشروع، وسجل المخططات بإصداراتها ومذكرات الإرسال، والتفتيش الميداني وطلبات الاستيضاح من الهاتف، والأتعاب المفوترة حسب المرحلة، في نظام واحد ثنائي اللغة مصمم للمكاتب الاستشارية الهندسية ومكاتب التصميم في الإمارات.',
  offer=OFFER_AR,
  pain=[('ساعات لا تُسجَّل لكل مشروع', 'يملأ المهندسون سجلات الوقت في نهاية الشهر، فلا أحد يعرف أي المشاريع تجاوزت ميزانيتها.'),
        ('إصدار قديم في الموقع', 'تتنقل المخططات عبر البريد وواتساب، فينفّذ المقاول من إصدار قديم.'),
        ('تأخر فواتير المراحل', 'تنتهي مراحل التصميم، لكن الفاتورة تنتظر حتى ينتبه لها أحد.')],
  mods=[('المشاريع والمراحل', 'كل مشروع بعميله ومراحله وفريقه وساعاته المقدّرة وأتعابه.'), ('سجلات الوقت', 'الساعات لكل مشروع ومرحلة، تُسجَّل يومياً من المكتب أو من الهاتف.'),
        ('سجل المخططات', 'كل مخطط بإصداراته وحالته ومذكرة الإرسال التي صدر بها.'), ('التفتيش الميداني', 'تقارير تفتيش بالصور والملاحظات والإجراءات، تُكتب على الهاتف في الموقع.'),
        ('الاستيضاحات والاعتمادات', 'متابعة طلبات الاستيضاح وطلبات الاعتماد لدى الجهات المختصة حتى ورود الرد.'), ('الأتعاب والفوترة', 'الأتعاب حسب المرحلة أو كنسبة مئوية، وفواتير ضريبية، والمبالغ المتبقية للفوترة.')],
  caps=['المشاريع: الساعات مقابل الميزانية (نموذج)', 'تقرير تفتيش ميداني على الهاتف (نموذج)', 'حضور الموظفين (نموذج)'],
  faq=[('هل يمكن أن يضم النظام سجلات الأيزو 9001 أيضاً؟', 'نعم. يمكن إدارة ضبط الوثائق وحالات عدم المطابقة والتدقيقات في النظام نفسه مع مشاريعك.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي للنظام الخاص بالمكاتب الاستشارية الهندسية.'))

# ---------------------------------------------------------------- law firms & legal consultants
P['law-firms'] = dict(
 hero=('legal.jpg', 'legal-ph.jpg'), og='legal.jpg',
 shots=[('legal.jpg', 0), ('legal-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Matters & hearing dates', 'Timesheets & billing', 'Client portal & documents', 'Firm website', 'Not sure yet'],
 needs_ar=['القضايا ومواعيد الجلسات', 'سجلات الوقت والفوترة', 'بوابة العملاء والمستندات', 'موقع المكتب', 'لست متأكداً بعد'],
 en=dict(
  title='Practice management software for law firms, UAE | Global Link',
  desc='Matters and clients, hearing dates and deadlines with reminders, documents per matter, timesheets, billing and a client portal for UAE law firms and legal consultants.',
  tag='Law firms & legal consultants', h1='Every hearing on the calendar, <em>every hour on the invoice.</em>',
  lead='Matters and clients, hearing dates and deadlines with reminders, every document filed under its matter, timesheets from the office or court, invoices and retainers, and a secure client portal, in one bilingual system built for UAE law firms and legal consultants.',
  offer=OFFER_EN,
  pain=[('Dates kept in diaries', 'Hearing dates and deadlines sit in personal diaries, and one missed date is one too many.'),
        ('Hours never billed', 'Calls, drafting and court time go unrecorded, so invoices show less than the work done.'),
        ('Clients asking for updates', 'Clients call to ask what happened at the last hearing, and lawyers stop work to answer.')],
  mods=[('Matters & clients', 'Every matter with client, opponent, court, case number, lawyers and status.'), ('Hearings & deadlines', 'A shared calendar of hearings and deadlines with reminders to the team.'),
        ('Documents', 'Pleadings, contracts and correspondence filed under each matter, with access by role.'), ('Timesheets', 'Time per matter from the office, court or phone, with a short note.'),
        ('Billing & retainers', 'Fixed fees, hourly billing and retainers, invoices with VAT and statements.'), ('Client portal', 'Clients see hearing outcomes, documents and invoices on their own secure page.')],
  caps=['Matters and next hearings (sample)', 'Lawyer app: time entry after a hearing (sample)', 'Staff attendance (sample)'],
  faq=[('Who can see a matter?', 'Only the people you assign. Every opened document is logged, and data stays on your own server or cloud account.')],
  wa_text='Hello Global Link, I would like a demo of the system for law firms.'),
 ar=dict(
  title='برنامج إدارة مكاتب المحاماة في الإمارات | جلوبال لينك',
  desc='القضايا والعملاء، ومواعيد الجلسات والمهل مع تذكيرات، ومستندات كل قضية، وسجلات الوقت والفوترة، وبوابة للعملاء لمكاتب المحاماة والاستشارات القانونية في الإمارات.',
  tag='مكاتب المحاماة والاستشارات القانونية', h1='كل جلسة في التقويم، <em>وكل ساعة في الفاتورة.</em>',
  lead='القضايا والعملاء، ومواعيد الجلسات والمهل مع تذكيرات، وكل مستند محفوظ في ملف قضيته، وسجلات الوقت من المكتب أو المحكمة، والفواتير والأتعاب المقدمة، وبوابة آمنة للعملاء، في نظام واحد ثنائي اللغة مصمم لمكاتب المحاماة والاستشارات القانونية في الإمارات.',
  offer=OFFER_AR,
  pain=[('مواعيد في المفكرات', 'مواعيد الجلسات والمهل في مفكرات شخصية، وتفويت موعد واحد أكثر مما يُحتمل.'),
        ('ساعات لا تُفوتَر', 'المكالمات والصياغة ووقت المحكمة لا تُسجَّل، فتظهر الفواتير أقل من العمل المنجز.'),
        ('عملاء يسألون عن المستجدات', 'يتصل العملاء ليسألوا عما جرى في الجلسة الأخيرة، فيتوقف المحامون عن العمل للرد.')],
  mods=[('القضايا والعملاء', 'كل قضية بالموكّل والخصم والمحكمة ورقم الدعوى والمحامين والحالة.'), ('الجلسات والمهل', 'تقويم مشترك للجلسات والمهل مع تذكيرات للفريق.'),
        ('المستندات', 'المذكرات والعقود والمراسلات محفوظة في ملف كل قضية، مع صلاحيات حسب الدور.'), ('سجلات الوقت', 'الوقت لكل قضية من المكتب أو المحكمة أو الهاتف، مع ملاحظة قصيرة.'),
        ('الفوترة والأتعاب المقدمة', 'أتعاب ثابتة أو بالساعة أو مقدمة، وفواتير ضريبية وكشوف حساب.'), ('بوابة العملاء', 'يرى العملاء نتائج الجلسات والمستندات والفواتير على صفحتهم الآمنة.')],
  caps=['القضايا والجلسات القادمة (نموذج)', 'تطبيق المحامي: تسجيل الوقت بعد الجلسة (نموذج)', 'حضور الموظفين (نموذج)'],
  faq=[('من يستطيع رؤية القضية؟', 'لا يراها إلا من تحددهم أنت. ويُسجَّل فتح كل مستند، وتبقى البيانات على خادمك الخاص أو حسابك السحابي.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي للنظام الخاص بمكاتب المحاماة.'))

# ---------------------------------------------------------------- catering & central kitchens
P['catering'] = dict(
 hero=('catering.jpg', 'catering-ph.jpg'), og='catering.jpg',
 shots=[('catering.jpg', 0), ('catering-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Orders & production planning', 'Stock, purchasing & expiry', 'Delivery app & food safety checks', 'Company website', 'Not sure yet'],
 needs_ar=['الطلبات وتخطيط الإنتاج', 'المخزون والمشتريات وتواريخ الانتهاء', 'تطبيق التوصيل وفحوصات سلامة الغذاء', 'موقع الشركة', 'لست متأكداً بعد'],
 en=dict(
  title='Catering & central kitchen management software, UAE | Global Link',
  desc='Contract orders and event menus, production sheets from recipes, stock by batch and expiry, a driver app, food safety checklists and invoicing for UAE catering companies and central kitchens.',
  tag='Catering & central kitchens', h1='Every meal planned, <em>every delivery on time.</em>',
  lead='Daily contract orders and event menus, production sheets worked out from your recipes, stock by batch and expiry, purchasing, delivery runs with a driver app and proof of delivery, temperature and hygiene checklists, and monthly invoices, in one bilingual system built for UAE catering companies and central kitchens.',
  offer=OFFER_EN,
  pain=[('Quantities by guesswork', 'Headcounts change every morning, and the kitchen works out quantities on paper.'),
        ('Stock that expires', 'Nobody sees which batches expire first, so food is thrown away and orders are placed twice.'),
        ('Checks on paper', 'Temperature and hygiene logs are filled in by hand and hard to find when an inspector asks.')],
  mods=[('Orders & menus', 'Daily orders from contract clients and event menus with headcounts and delivery times.'), ('Production planning', 'Recipes turned into production sheets and ingredient lists for every shift.'),
        ('Stock & expiry', 'Every ingredient by batch and expiry, with stock in each store and kitchen.'), ('Purchasing', 'Suggested orders from production plans and minimum levels, and supplier prices.'),
        ('Delivery app', 'Drivers see their run, record delivery temperature and get the client\'s signature.'), ('Food safety checklists', 'Temperature, cleaning and receiving checks on a tablet, stored with date, time and name.')],
  caps=['Production plan for tomorrow (sample)', 'Driver app: delivery with temperature check (sample)', 'Kitchen staff attendance (sample)'],
  faq=[('Can contract clients change their headcount online?', 'Yes. Each client can get a page to confirm or change tomorrow\'s numbers before your cut-off time.')],
  wa_text='Hello Global Link, I would like a demo of the catering and central kitchen system.'),
 ar=dict(
  title='برنامج إدارة شركات التموين والمطابخ المركزية في الإمارات | جلوبال لينك',
  desc='طلبات العقود وقوائم طعام المناسبات، وكشوف الإنتاج من الوصفات، والمخزون حسب الدفعة وتاريخ الانتهاء، وتطبيق للسائقين، وفحوصات سلامة الغذاء، والفوترة لشركات التموين في الإمارات.',
  tag='التموين والمطابخ المركزية', h1='كل وجبة مخطَّط لها، <em>وكل طلب يُسلَّم في موعده.</em>',
  lead='الطلبات اليومية لعملاء العقود وقوائم طعام المناسبات، وكشوف إنتاج تُحسب من وصفاتك، والمخزون حسب الدفعة وتاريخ الانتهاء، والمشتريات، ومسارات التوصيل مع تطبيق للسائقين وإثبات التسليم، وقوائم فحص الحرارة والنظافة، والفواتير الشهرية، في نظام واحد ثنائي اللغة مصمم لشركات التموين والمطابخ المركزية في الإمارات.',
  offer=OFFER_AR,
  pain=[('كميات بالتقدير', 'تتغير أعداد الوجبات كل صباح، ويحسب المطبخ الكميات على الورق.'),
        ('مخزون تنتهي صلاحيته', 'لا أحد يرى أي الدفعات تنتهي أولاً، فيُهدر الطعام وتتكرر الطلبات.'),
        ('فحوصات على الورق', 'سجلات الحرارة والنظافة تُكتب باليد، ويصعب العثور عليها عندما يطلبها المفتش.')],
  mods=[('الطلبات وقوائم الطعام', 'الطلبات اليومية من عملاء العقود وقوائم طعام المناسبات بالأعداد ومواعيد التوصيل.'), ('تخطيط الإنتاج', 'تتحول الوصفات إلى كشوف إنتاج وقوائم مكونات لكل وردية.'),
        ('المخزون وتواريخ الانتهاء', 'كل مكوّن حسب الدفعة وتاريخ الانتهاء، مع المخزون في كل مستودع ومطبخ.'), ('المشتريات', 'طلبات شراء مقترحة من خطط الإنتاج والحد الأدنى للمخزون، مع أسعار الموردين.'),
        ('تطبيق التوصيل', 'يرى السائق مساره، ويسجّل حرارة الطعام عند التسليم، ويحصل على توقيع العميل.'), ('قوائم فحص سلامة الغذاء', 'فحوصات الحرارة والتنظيف والاستلام على جهاز لوحي، محفوظة بالتاريخ والوقت والاسم.')],
  caps=['خطة إنتاج الغد (نموذج)', 'تطبيق السائق: التسليم مع فحص الحرارة (نموذج)', 'حضور موظفي المطبخ (نموذج)'],
  faq=[('هل يستطيع عملاء العقود تعديل أعدادهم عبر الإنترنت؟', 'نعم. يمكن أن يحصل كل عميل على صفحة يؤكد فيها أعداد الغد أو يعدّلها قبل الموعد النهائي الذي تحدده.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي لنظام التموين والمطابخ المركزية.'))

# ---------------------------------------------------------------- recruitment agencies
P['recruitment-agencies'] = dict(
 hero=('recruit.jpg', 'recruit-ph.jpg'), og='recruit.jpg',
 shots=[('recruit.jpg', 0), ('recruit-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Jobs, candidates & shortlists', 'AI reading of CVs', 'Placements, fees & invoicing', 'Company website', 'Not sure yet'],
 needs_ar=['الوظائف والمرشحون والقوائم المختصرة', 'قراءة السير الذاتية بالذكاء الاصطناعي', 'التعيينات والرسوم والفوترة', 'موقع الشركة', 'لست متأكداً بعد'],
 en=dict(
  title='Recruitment agency software, UAE | Global Link',
  desc='Client job orders, a candidate database with CVs read by AI, shortlists shared with clients, interviews, offers, joining documents and placement invoicing for UAE recruitment agencies.',
  tag='Recruitment agencies', h1='Every CV searchable, <em>every placement invoiced.</em>',
  lead='Job orders from your clients, a candidate database where AI reads each CV into a clean record, shortlists clients review online, interviews and offers, a checklist of joining documents, and placement fees invoiced on time, in one bilingual system built for UAE recruitment agencies.',
  offer=OFFER_EN,
  pain=[('CVs lost in inboxes', 'Thousands of CVs sit in email and WhatsApp, and the right candidate is never found twice.'),
        ('Shortlists by email', 'Clients get spreadsheets and attachments, and their feedback arrives in five places.'),
        ('Fees forgotten', 'Candidates join, but the placement invoice or replacement period is not followed up.')],
  mods=[('Job orders', 'Every vacancy with client, requirements, salary range, deadline and consultant.'), ('Candidates & AI CV reading', 'Upload a CV and AI fills in name, experience, skills and languages for you to check.'),
        ('Shortlists', 'Clients open a secure link, see the shortlist and reply with interview or reject.'), ('Interviews & offers', 'Interview times, feedback and offers tracked for every candidate.'),
        ('Joining documents', 'A checklist of documents and steps until the candidate starts work.'), ('Fees & invoicing', 'Placement fees, replacement periods and invoices with VAT.')],
  caps=['Open jobs and shortlists (sample)', 'Client shortlist on the phone (sample)', 'Consultant attendance (sample)'],
  faq=[('Do candidates agree to their data being stored?', 'The system records each candidate\'s consent and lets you delete a record on request.')],
  wa_text='Hello Global Link, I would like a demo of the recruitment agency system.'),
 ar=dict(
  title='برنامج إدارة مكاتب التوظيف في الإمارات | جلوبال لينك',
  desc='طلبات التوظيف، وقاعدة بيانات المرشحين مع قراءة السير الذاتية بالذكاء الاصطناعي، وقوائم مختصرة يراجعها العملاء، والمقابلات والعروض، وفوترة التعيينات لمكاتب التوظيف في الإمارات.',
  tag='مكاتب التوظيف', h1='كل سيرة ذاتية في متناول البحث، <em>وكل تعيين بفاتورته.</em>',
  lead='طلبات التوظيف من عملائك، وقاعدة بيانات للمرشحين يقرأ فيها الذكاء الاصطناعي كل سيرة ذاتية ويحوّلها إلى سجل منظم، وقوائم مختصرة يراجعها العملاء عبر الإنترنت، والمقابلات والعروض، وقائمة بمستندات الالتحاق، ورسوم التعيين المفوترة في موعدها، في نظام واحد ثنائي اللغة مصمم لمكاتب التوظيف في الإمارات.',
  offer=OFFER_AR,
  pain=[('سير ذاتية ضائعة في البريد', 'آلاف السير الذاتية في البريد وواتساب، ولا يُعثر على المرشح المناسب مرة أخرى.'),
        ('قوائم مختصرة بالبريد', 'يتلقى العملاء جداول ومرفقات، وتصل ملاحظاتهم من أماكن متفرقة.'),
        ('رسوم منسية', 'يلتحق المرشح بالعمل، لكن لا تُتابَع فاتورة التعيين أو فترة الاستبدال.')],
  mods=[('طلبات التوظيف', 'كل وظيفة شاغرة بعميلها ومتطلباتها ونطاق راتبها وموعدها النهائي والمستشار المسؤول.'), ('المرشحون وقراءة السير الذاتية', 'ارفع السيرة الذاتية ليملأ الذكاء الاصطناعي الاسم والخبرة والمهارات واللغات، ثم تراجعها أنت.'),
        ('القوائم المختصرة', 'يفتح العميل رابطاً آمناً، ويرى القائمة المختصرة، ويرد بطلب مقابلة أو بالرفض.'), ('المقابلات والعروض', 'مواعيد المقابلات والملاحظات والعروض لكل مرشح.'),
        ('مستندات الالتحاق', 'قائمة بالمستندات والخطوات حتى يبدأ المرشح العمل.'), ('الرسوم والفوترة', 'رسوم التعيين وفترات الاستبدال وفواتير ضريبية.')],
  caps=['الوظائف المفتوحة والقوائم المختصرة (نموذج)', 'القائمة المختصرة للعميل على الهاتف (نموذج)', 'حضور المستشارين (نموذج)'],
  faq=[('هل يوافق المرشحون على حفظ بياناتهم؟', 'يسجّل النظام موافقة كل مرشح، ويتيح لك حذف السجل عند الطلب.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي لنظام مكاتب التوظيف.'))

# ---------------------------------------------------------------- furniture & joinery workshops
P['furniture-joinery'] = dict(
 hero=('joinery.jpg', 'joinery-ph.jpg'), og='joinery.jpg',
 shots=[('joinery.jpg', 0), ('joinery-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Quotes & production orders', 'Materials & cutting lists', 'Delivery & installation app', 'Company website', 'Not sure yet'],
 needs_ar=['عروض الأسعار وأوامر الإنتاج', 'المواد وقوائم القص', 'تطبيق التوصيل والتركيب', 'موقع الشركة', 'لست متأكداً بعد'],
 en=dict(
  title='Furniture & joinery workshop management software, UAE | Global Link',
  desc='Quotes from drawings, production orders by workshop stage, cutting lists, an installation app with photos and sign-off, job costing and advance payments for UAE furniture and joinery firms.',
  tag='Furniture & joinery', h1='Every order through the workshop, <em>every job costed.</em>',
  lead='Quotes worked out from drawings, production orders that move through cutting, assembly, finishing and quality check, materials and cutting lists, a delivery and installation app with photos and the client\'s sign-off, job costing and invoices with advance payments, in one bilingual system built for UAE furniture and joinery companies.',
  offer=OFFER_EN,
  pain=[('Nobody knows where an order is', 'Clients call for their kitchen or wardrobes, and the office walks to the workshop to check.'),
        ('Materials run out mid-job', 'Board, edging and fittings are ordered late, and production stops.'),
        ('Jobs priced below cost', 'Material, labour hours and installation are never added up per job.')],
  mods=[('Quotes', 'Quotes from drawings with materials, sizes, finishes and installation, ready in minutes.'), ('Production orders', 'Every order through cutting, assembly, finishing and quality check, by workshop stage.'),
        ('Materials & cutting lists', 'Board and fittings per job, cutting lists, stock and purchase orders.'), ('Delivery & installation', 'The install team gets address, drawings and photos, and the client signs on the phone.'),
        ('Job costing', 'Materials, labour hours and installation against the quoted price.'), ('Invoices & advances', 'Advance payments, stage payments and invoices with VAT.')],
  caps=['Production board by workshop stage (sample)', 'Installation app: photos and client sign-off (sample)', 'Workshop staff attendance (sample)'],
  faq=[('Can clients approve drawings before production?', 'Yes. Clients approve or comment on drawings online, and production starts only after approval.')],
  wa_text='Hello Global Link, I would like a demo of the furniture and joinery system.'),
 ar=dict(
  title='برنامج إدارة ورش الأثاث والنجارة في الإمارات | جلوبال لينك',
  desc='عروض الأسعار من المخططات، وأوامر الإنتاج حسب مراحل الورشة، وقوائم القص، وتطبيق التركيب بالصور واعتماد العميل، وتكلفة كل عمل، والدفعات المقدمة لشركات الأثاث والنجارة في الإمارات.',
  tag='الأثاث والنجارة', h1='كل طلب يمر عبر الورشة، <em>وكل عمل محسوبة تكلفته.</em>',
  lead='عروض أسعار تُحسب من المخططات، وأوامر إنتاج تمر بالقص والتجميع والتشطيب وفحص الجودة، والمواد وقوائم القص، وتطبيق للتوصيل والتركيب بالصور واعتماد العميل، وتكلفة كل عمل، والفواتير مع الدفعات المقدمة، في نظام واحد ثنائي اللغة مصمم لشركات الأثاث والنجارة في الإمارات.',
  offer=OFFER_AR,
  pain=[('لا أحد يعرف أين وصل الطلب', 'يتصل العميل ليسأل عن مطبخه أو خزائنه، فيذهب موظف المكتب إلى الورشة ليتحقق.'),
        ('مواد تنفد في منتصف العمل', 'تُطلب الألواح والحواف والإكسسوارات متأخرة، فيتوقف الإنتاج.'),
        ('أعمال مسعّرة بأقل من تكلفتها', 'لا تُجمع تكلفة المواد وساعات العمل والتركيب لكل عمل.')],
  mods=[('عروض الأسعار', 'عروض أسعار من المخططات بالمواد والمقاسات والتشطيب والتركيب، جاهزة في دقائق.'), ('أوامر الإنتاج', 'كل طلب يمر بالقص والتجميع والتشطيب وفحص الجودة، حسب مرحلة الورشة.'),
        ('المواد وقوائم القص', 'الألواح والإكسسوارات لكل عمل، وقوائم القص، والمخزون وأوامر الشراء.'), ('التوصيل والتركيب', 'يحصل فريق التركيب على العنوان والمخططات والصور، ويوقّع العميل على الهاتف.'),
        ('تكلفة الأعمال', 'المواد وساعات العمل والتركيب مقارنة بالسعر المعروض.'), ('الفواتير والدفعات المقدمة', 'الدفعات المقدمة ودفعات المراحل وفواتير ضريبية.')],
  caps=['لوحة الإنتاج حسب مرحلة الورشة (نموذج)', 'تطبيق التركيب: الصور واعتماد العميل (نموذج)', 'حضور موظفي الورشة (نموذج)'],
  faq=[('هل يستطيع العملاء اعتماد المخططات قبل الإنتاج؟', 'نعم. يعتمد العملاء المخططات أو يعلّقون عليها عبر الإنترنت، ولا يبدأ الإنتاج إلا بعد الاعتماد.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي لنظام الأثاث والنجارة.'))

# ---------------------------------------------------------------- veterinary clinics & pet care
P['veterinary-clinics'] = dict(
 hero=('vet.jpg', 'vet-ph.jpg'), og='vet.jpg',
 shots=[('vet.jpg', 0), ('vet-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Appointments & reminders', 'Pet records & treatments', 'Grooming & boarding bookings', 'Clinic website', 'Not sure yet'],
 needs_ar=['المواعيد والتذكيرات', 'سجلات الحيوانات والعلاجات', 'حجوزات العناية والإيواء', 'موقع العيادة', 'لست متأكداً بعد'],
 en=dict(
  title='Veterinary clinic management software, UAE | Global Link',
  desc='Appointments, pet and owner records, vaccination reminders on WhatsApp, treatments and medicine stock, grooming and boarding bookings and invoicing for UAE veterinary clinics and pet care centres.',
  tag='Veterinary clinics & pet care', h1='Every pet\'s history in one place, <em>every vaccination on time.</em>',
  lead='Appointments, pet and owner records with full treatment history, vaccination reminders on WhatsApp, medicine and supplies stock by batch and expiry, grooming and boarding bookings, and invoices with VAT, in one bilingual system built for UAE veterinary clinics and pet care centres.',
  offer=OFFER_EN,
  pain=[('Vaccinations forgotten', 'Owners miss booster dates because reminders depend on someone remembering to call.'),
        ('History on paper cards', 'Past treatments and allergies are hard to find when a pet comes in as an emergency.'),
        ('Medicines expire on the shelf', 'Stock and expiry dates are counted by hand, and some items are lost.')],
  mods=[('Appointments', 'Bookings by vet, room and service, online or by phone, with fewer no-shows.'), ('Pets & owners', 'Every pet with species, breed, weight, allergies, microchip and full history.'),
        ('Vaccination reminders', 'Booster and check-up reminders sent on WhatsApp automatically.'), ('Treatments & notes', 'Examination notes, treatments, lab results and photos for every visit.'),
        ('Medicine & supplies stock', 'Stock by batch and expiry, issued against every visit.'), ('Grooming, boarding & invoices', 'Grooming and boarding bookings, and invoices with VAT.')],
  caps=['Today\'s appointments (sample)', 'Owner\'s phone: pet record and reminders (sample)', 'Clinic staff attendance (sample)'],
  faq=[('Can owners book online?', 'Yes. Owners can book from your website or WhatsApp link, and the slot appears in the clinic calendar.')],
  wa_text='Hello Global Link, I would like a demo of the veterinary clinic system.'),
 ar=dict(
  title='برنامج إدارة العيادات البيطرية في الإمارات | جلوبال لينك',
  desc='المواعيد، وسجلات الحيوانات الأليفة وأصحابها، وتذكيرات التطعيم عبر واتساب، والعلاجات ومخزون الأدوية، وحجوزات العناية والإيواء، والفوترة للعيادات البيطرية ومراكز رعاية الحيوانات الأليفة في الإمارات.',
  tag='العيادات البيطرية ورعاية الحيوانات الأليفة', h1='السجل الكامل لكل حيوان أليف في مكان واحد، <em>وكل تطعيم في موعده.</em>',
  lead='المواعيد، وسجلات الحيوانات الأليفة وأصحابها مع تاريخ علاجها الكامل، وتذكيرات التطعيم عبر واتساب، ومخزون الأدوية والمستلزمات حسب الدفعة وتاريخ الانتهاء، وحجوزات العناية والإيواء، وفواتير ضريبية، في نظام واحد ثنائي اللغة مصمم للعيادات البيطرية ومراكز رعاية الحيوانات الأليفة في الإمارات.',
  offer=OFFER_AR,
  pain=[('تطعيمات منسية', 'يفوّت أصحاب الحيوانات مواعيد الجرعات المعززة لأن التذكير يعتمد على أن يتذكر أحد الموظفين الاتصال بهم.'),
        ('تاريخ على بطاقات ورقية', 'يصعب العثور على العلاجات السابقة والحساسية عندما يصل الحيوان في حالة طارئة.'),
        ('أدوية تنتهي صلاحيتها على الرف', 'يُعدّ المخزون وتواريخ الانتهاء يدوياً، فتضيع بعض الأصناف.')],
  mods=[('المواعيد', 'حجوزات حسب الطبيب والغرفة والخدمة، عبر الإنترنت أو الهاتف، مع تغيّب أقل عن المواعيد.'), ('الحيوانات وأصحابها', 'كل حيوان أليف بنوعه وسلالته ووزنه وحساسيته ورقم شريحته الإلكترونية وتاريخه الكامل.'),
        ('تذكيرات التطعيم', 'تُرسل تذكيرات الجرعات المعززة والفحوصات تلقائياً عبر واتساب.'), ('العلاجات والملاحظات', 'ملاحظات الفحص والعلاجات ونتائج المختبر والصور لكل زيارة.'),
        ('مخزون الأدوية والمستلزمات', 'المخزون حسب الدفعة وتاريخ الانتهاء، ويُخصم ما يُصرف في كل زيارة.'), ('العناية والإيواء والفواتير', 'حجوزات العناية والإيواء، وفواتير ضريبية.')],
  caps=['مواعيد اليوم (نموذج)', 'هاتف المالك: سجل الحيوان والتذكيرات (نموذج)', 'حضور موظفي العيادة (نموذج)'],
  faq=[('هل يستطيع أصحاب الحيوانات الحجز عبر الإنترنت؟', 'نعم. يحجز أصحاب الحيوانات من موقعك أو رابط واتساب، ويظهر الموعد في تقويم العيادة.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي لنظام العيادات البيطرية.'))

ORDER = ['engineering-consultancies', 'law-firms', 'catering', 'recruitment-agencies', 'furniture-joinery', 'veterinary-clinics']
