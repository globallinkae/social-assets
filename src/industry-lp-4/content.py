# -*- coding: utf-8 -*-
"""Copy for industry landing pages SET 4 (6 industries, English + Arabic).
Same rules as sets 1 and 2 (../industry-lp/content.py, whose COMMON blocks are reused): big-company tone, no small counts,
no client named (all screens are SAMPLE screens with invented companies and people, labelled), no prices
(systems = fixed quote after the demo). Arabic brand spelling: جلوبال لينك."""
import importlib.util, os
_spec = importlib.util.spec_from_file_location('c1', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'industry-lp', 'content.py'))
_c1 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_c1)
COMMON = _c1.COMMON
OFFER_EN = 'Business systems trusted across the UAE and Saudi Arabia'
OFFER_AR = 'أنظمة أعمال موثوقة في الإمارات والسعودية'

P = {}

# ---------------------------------------------------------------- AC & MEP maintenance
P['ac-mep-maintenance'] = dict(
 hero=('acmep.jpg', 'acmep-ph.jpg'), og='acmep.jpg',
 shots=[('acmep.jpg', 0), ('acmep-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Work orders & technician app', 'AMC contracts & PPM', 'Spare parts & vans', 'Company website', 'Not sure yet'],
 needs_ar=['أوامر العمل وتطبيق الفنيين', 'عقود الصيانة السنوية والصيانة الوقائية', 'قطع الغيار ومخزون السيارات', 'موقع الشركة', 'لست متأكداً بعد'],
 en=dict(
  title='AC & MEP maintenance management software, UAE | Global Link',
  desc='Work orders, AMC contracts with automatic PPM visits, a technician app with photos and customer signature, spare parts and invoicing for UAE AC, MEP and technical maintenance companies.',
  tag='AC, MEP & technical maintenance', h1='Every call answered, <em>every AMC visit on time.</em>',
  lead='Work orders from call to invoice, AMC contracts that create their own PPM visits, a technician app with before-and-after photos and the customer\'s signature, spare parts on every van and VAT invoices, in one bilingual system built for UAE maintenance companies.',
  offer=OFFER_EN,
  pain=[('Calls lost in WhatsApp', 'Breakdown calls arrive on five phones, and nobody knows which job is still open.'),
        ('PPM visits forgotten', 'AMC visits are tracked in Excel, so some buildings get missed until the customer complains.'),
        ('Jobs done, never billed', 'Parts and extra work used on site never reach the invoice.')],
  mods=[('Work orders', 'Every call logged with customer, site, asset and priority, and sent to the right technician.'), ('AMC & PPM', 'Contracts with their visit schedule; PPM work orders created automatically every month.'),
        ('Technician app', 'Job details, check-in on site, photos before and after, checklist and customer signature on the phone.'), ('Assets & history', 'Every AC unit, chiller, pump and panel with its full service history.'),
        ('Spare parts & vans', 'Stock in the store and on each van, parts issued against each work order.'), ('Invoices & renewals', 'Invoices with VAT straight from completed jobs, and AMC renewal reminders.')],
  caps=['Work orders across all teams (sample)', 'Technician app: photos and customer signature (sample)', 'Technician attendance and hours (sample)'],
  faq=[('Can building owners see their own jobs?', 'Yes. Each customer can get a portal page with open jobs, visit reports and invoices for their buildings.')],
  wa_text='Hello Global Link, I would like a demo of the AC and MEP maintenance system.'),
 ar=dict(
  title='برنامج إدارة صيانة التكييف والأعمال الكهروميكانيكية في الإمارات | جلوبال لينك',
  desc='أوامر العمل، وعقود الصيانة السنوية مع زيارات وقائية تلقائية، وتطبيق للفنيين بالصور وتوقيع العميل، وقطع الغيار والفوترة لشركات صيانة التكييف والأعمال الكهروميكانيكية في الإمارات.',
  tag='صيانة التكييف والأعمال الكهروميكانيكية', h1='كل بلاغ له رد، <em>وكل زيارة صيانة في موعدها.</em>',
  lead='أوامر العمل من البلاغ حتى الفاتورة، وعقود صيانة سنوية تُنشئ زياراتها الوقائية تلقائياً، وتطبيق للفنيين بصور قبل العمل وبعده وتوقيع العميل، وقطع الغيار في كل سيارة، وفواتير ضريبية، في نظام واحد ثنائي اللغة مصمم لشركات الصيانة في الإمارات.',
  offer=OFFER_AR,
  pain=[('بلاغات تضيع في واتساب', 'تصل بلاغات الأعطال إلى أكثر من هاتف، ولا أحد يعرف أي عمل ما زال مفتوحاً.'),
        ('زيارات وقائية منسية', 'تُتابَع زيارات العقود في Excel، فتُنسى بعض المباني حتى يشتكي العميل.'),
        ('أعمال منجزة بلا فاتورة', 'القطع والأعمال الإضافية في الموقع لا تصل إلى الفاتورة.')],
  mods=[('أوامر العمل', 'كل بلاغ يُسجَّل بالعميل والموقع والجهاز والأولوية، ويُرسل إلى الفني المناسب.'), ('العقود والصيانة الوقائية', 'العقود بجدول زياراتها، وأوامر الصيانة الوقائية تُنشأ تلقائياً كل شهر.'),
        ('تطبيق الفنيين', 'تفاصيل العمل، وتسجيل الوصول في الموقع، وصور قبل وبعد، وقائمة فحص وتوقيع العميل على الهاتف.'), ('الأجهزة وسجلها', 'كل وحدة تكييف ومبرّد ومضخة ولوحة كهربائية مع سجل صيانتها الكامل.'),
        ('قطع الغيار والسيارات', 'المخزون في المستودع وفي كل سيارة، وصرف القطع على كل أمر عمل.'), ('الفواتير والتجديد', 'فواتير ضريبية مباشرة من الأعمال المنجزة، وتذكير بتجديد العقود.')],
  caps=['أوامر العمل لكل الفرق (تجريبي)', 'تطبيق الفني: الصور وتوقيع العميل (تجريبي)', 'حضور الفنيين وساعات العمل (تجريبي)'],
  faq=[('هل يستطيع ملاك المباني رؤية أعمالهم؟', 'نعم. يمكن أن يحصل كل عميل على صفحة خاصة فيها الأعمال المفتوحة وتقارير الزيارات والفواتير لمبانيه.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي لنظام صيانة التكييف والأعمال الكهروميكانيكية.'))

# ---------------------------------------------------------------- pest control
P['pest-control'] = dict(
 hero=('pest.jpg', 'pest-ph.jpg'), og='pest.jpg',
 shots=[('pest.jpg', 0), ('pest-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Jobs & technician app', 'Contracts & service reports', 'Chemical stock & records', 'Company website', 'Not sure yet'],
 needs_ar=['المهام وتطبيق الفنيين', 'العقود وتقارير الخدمة', 'مخزون المبيدات وسجلاتها', 'موقع الشركة', 'لست متأكداً بعد'],
 en=dict(
  title='Pest control management software, UAE | Global Link',
  desc='Jobs and contract visits, a technician app, service reports sent after every visit, chemical stock and usage records, follow-ups and invoicing for UAE pest control companies.',
  tag='Pest control', h1='Every visit reported, <em>every chemical recorded.</em>',
  lead='One-off jobs and contract visits, a technician app with photos and bait-station checks, a service report emailed after every visit, chemical stock and usage records, follow-ups and VAT invoices, in one bilingual system built for UAE pest control companies.',
  offer=OFFER_EN,
  pain=[('Reports written by hand', 'Restaurants and warehouses need a report for every visit, and the office types them up at night.'),
        ('Chemical records scattered', 'Which product, which batch, how much and where is hard to show when an inspector asks.'),
        ('Follow-ups missed', 'Second treatments and contract visits slip, and the customer calls back unhappy.')],
  mods=[('Jobs & scheduling', 'One-off jobs and contract visits planned by team, area and time slot.'), ('Technician app', 'Job details, photos, bait-station checks and customer signature on the phone.'),
        ('Service reports', 'A clear report with treatment, products, findings and photos, emailed when the visit ends.'), ('Chemicals & stock', 'Products, batches and quantities used on each job, and stock per van.'),
        ('Contracts & follow-ups', 'Monthly and quarterly contracts, automatic follow-up visits and renewal reminders.'), ('Invoices', 'Invoices with VAT from completed jobs, and monthly statements for contract customers.')],
  caps=['Jobs across all teams this week (sample)', 'Technician app: bait-station check (sample)', 'Technician attendance (sample)'],
  faq=[('Can the reports carry our logo and licence details?', 'Yes. Service reports use your logo, company details and the wording you need for inspections.')],
  wa_text='Hello Global Link, I would like a demo of the pest control system.'),
 ar=dict(
  title='برنامج إدارة شركات مكافحة الآفات في الإمارات | جلوبال لينك',
  desc='المهام وزيارات العقود، وتطبيق للفنيين، وتقارير خدمة تُرسل بعد كل زيارة، ومخزون المبيدات وسجلات استخدامها، والمتابعات والفوترة لشركات مكافحة الآفات في الإمارات.',
  tag='مكافحة الآفات', h1='تقرير لكل زيارة، <em>وسجل لكل مبيد.</em>',
  lead='المهام لمرة واحدة وزيارات العقود، وتطبيق للفنيين بالصور وفحص محطات الطُعم، وتقرير خدمة يُرسل بالبريد بعد كل زيارة، ومخزون المبيدات وسجلات استخدامها، والمتابعات والفواتير الضريبية، في نظام واحد ثنائي اللغة مصمم لشركات مكافحة الآفات في الإمارات.',
  offer=OFFER_AR,
  pain=[('تقارير مكتوبة باليد', 'المطاعم والمستودعات تحتاج تقريراً لكل زيارة، والمكتب يكتبها في آخر الليل.'),
        ('سجلات المبيدات متفرقة', 'يصعب إظهار المادة المستخدمة ورقم التشغيلة والكمية والمكان عندما يسأل المفتش.'),
        ('متابعات فائتة', 'تتأخر المعالجات الثانية وزيارات العقود، فيعود العميل غاضباً.')],
  mods=[('المهام والجدولة', 'مهام لمرة واحدة وزيارات عقود تُخطط حسب الفريق والمنطقة والموعد.'), ('تطبيق الفنيين', 'تفاصيل المهمة والصور وفحص محطات الطُعم وتوقيع العميل على الهاتف.'),
        ('تقارير الخدمة', 'تقرير واضح بالمعالجة والمواد والملاحظات والصور، يُرسل بالبريد فور انتهاء الزيارة.'), ('المبيدات والمخزون', 'المواد والتشغيلات والكميات المستخدمة في كل مهمة، والمخزون في كل سيارة.'),
        ('العقود والمتابعات', 'عقود شهرية وربع سنوية، وزيارات متابعة تلقائية، وتذكير بالتجديد.'), ('الفواتير', 'فواتير ضريبية من المهام المنجزة، وكشوف شهرية لعملاء العقود.')],
  caps=['مهام كل الفرق هذا الأسبوع (تجريبي)', 'تطبيق الفني: فحص محطات الطُعم (تجريبي)', 'حضور الفنيين (تجريبي)'],
  faq=[('هل يمكن أن تحمل التقارير شعارنا وبيانات الترخيص؟', 'نعم. تقارير الخدمة تحمل شعارك وبيانات شركتك والصياغة التي تحتاجها للتفتيش.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي لنظام مكافحة الآفات.'))

# ---------------------------------------------------------------- travel agencies
P['travel-agencies'] = dict(
 hero=('travel.jpg', 'travel-ph.jpg'), og='travel.jpg',
 shots=[('travel.jpg', 0), ('travel-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Bookings & customer records', 'Corporate travel accounts', 'Visa processing', 'Website with packages', 'Not sure yet'],
 needs_ar=['الحجوزات وسجلات العملاء', 'حسابات سفر الشركات', 'معاملات التأشيرات', 'موقع بالباقات السياحية', 'لست متأكداً بعد'],
 en=dict(
  title='Travel agency management software, UAE | Global Link',
  desc='Enquiries, bookings and customer records, visa tracking, supplier costs and margin, payments and corporate accounts for UAE travel agencies, in English and Arabic.',
  tag='Travel agencies', h1='Every enquiry followed up, <em>every booking paid in full.</em>',
  lead='Enquiries and quotes, bookings with flights, hotels and packages, visa tracking, supplier costs and margin per booking, payments and balances, and corporate travel accounts, in one bilingual system built for UAE travel agencies.',
  offer=OFFER_EN,
  pain=[('Enquiries that go cold', 'Quotes are sent on WhatsApp and nobody follows up before the customer books elsewhere.'),
        ('Margin nobody can see', 'Supplier costs sit in emails, so profit per booking is a guess.'),
        ('Balances chased by memory', 'Deposits, balances and visa documents are tracked in notebooks and spreadsheets.')],
  mods=[('Enquiries & quotes', 'Every enquiry with source, agent and follow-up date, turned into a quote in one click.'), ('Bookings', 'Flights, hotels, transfers and packages in one booking, with documents attached.'),
        ('Visas', 'Visa applications with documents, status and appointment dates for every traveller.'), ('Suppliers & margin', 'Supplier cost, selling price and margin on every booking.'),
        ('Payments & balances', 'Deposits, balances and payment reminders, with receipts and invoices with VAT.'), ('Corporate accounts', 'Company travel policies, approvals and one monthly statement.')],
  caps=['Bookings and departures (sample)', 'Customer page: trip and e-tickets (sample)', 'Agent attendance (sample)'],
  faq=[('Can customers see their trip on the phone?', 'Yes. Each booking can have a customer page with the itinerary, tickets, vouchers and payments.')],
  wa_text='Hello Global Link, I would like a demo of the travel agency system.'),
 ar=dict(
  title='برنامج إدارة وكالات السفر والسياحة في الإمارات | جلوبال لينك',
  desc='الاستفسارات والحجوزات وسجلات العملاء، ومتابعة التأشيرات، وتكاليف الموردين والهامش، والمدفوعات وحسابات الشركات لوكالات السفر في الإمارات، بالعربية والإنجليزية.',
  tag='وكالات السفر والسياحة', h1='كل استفسار له متابعة، <em>وكل حجز مدفوع بالكامل.</em>',
  lead='الاستفسارات وعروض الأسعار، والحجوزات بالطيران والفنادق والباقات، ومتابعة التأشيرات، وتكاليف الموردين والهامش لكل حجز، والمدفوعات والأرصدة، وحسابات سفر الشركات، في نظام واحد ثنائي اللغة مصمم لوكالات السفر في الإمارات.',
  offer=OFFER_AR,
  pain=[('استفسارات تبرد', 'تُرسل العروض عبر واتساب ولا يتابعها أحد قبل أن يحجز العميل من مكان آخر.'),
        ('هامش لا يراه أحد', 'تكاليف الموردين في رسائل البريد، فيبقى ربح كل حجز مجرد تخمين.'),
        ('أرصدة تُتابع من الذاكرة', 'الدفعات المقدمة والأرصدة ومستندات التأشيرات في دفاتر وجداول متفرقة.')],
  mods=[('الاستفسارات والعروض', 'كل استفسار بمصدره والموظف وموعد المتابعة، ويتحول إلى عرض سعر بنقرة واحدة.'), ('الحجوزات', 'الطيران والفنادق والتنقلات والباقات في حجز واحد مع المستندات.'),
        ('التأشيرات', 'طلبات التأشيرة بالمستندات والحالة ومواعيد المقابلات لكل مسافر.'), ('الموردون والهامش', 'تكلفة المورد وسعر البيع والهامش في كل حجز.'),
        ('المدفوعات والأرصدة', 'الدفعات المقدمة والأرصدة وتذكيرات الدفع، مع الإيصالات والفواتير الضريبية.'), ('حسابات الشركات', 'سياسات سفر الشركات والموافقات وكشف حساب شهري واحد.')],
  caps=['الحجوزات والرحلات القادمة (تجريبي)', 'صفحة العميل: الرحلة والتذاكر (تجريبي)', 'حضور الموظفين (تجريبي)'],
  faq=[('هل يرى العملاء رحلتهم على الهاتف؟', 'نعم. يمكن أن يكون لكل حجز صفحة للعميل فيها برنامج الرحلة والتذاكر والقسائم والمدفوعات.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي لنظام وكالات السفر.'))

# ---------------------------------------------------------------- pharmacies
P['pharmacies'] = dict(
 hero=('pharmacy.jpg', 'pharmacy-ph.jpg'), og='pharmacy.jpg',
 shots=[('pharmacy.jpg', 0), ('pharmacy-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['One pharmacy', 'Several branches', 'Stock, expiry & purchasing', 'Delivery orders & website', 'Not sure yet'],
 needs_ar=['صيدلية واحدة', 'عدة فروع', 'المخزون والصلاحية والمشتريات', 'طلبات التوصيل والموقع', 'لست متأكداً بعد'],
 en=dict(
  title='Pharmacy stock & branch management software, UAE | Global Link',
  desc='Stock by batch and expiry, purchasing, branch transfers, sales with VAT, insurance claim tracking and WhatsApp delivery orders for UAE pharmacies and pharmacy groups.',
  tag='Pharmacies', h1='The right stock on every shelf, <em>nothing lost to expiry.</em>',
  lead='Stock by batch and expiry date, suggested purchase orders, transfers between branches, sales with VAT, insurance claim tracking and WhatsApp delivery orders, in one bilingual system for UAE pharmacies and pharmacy groups. Works alongside the licensed dispensing and e-prescription systems you already use.',
  offer=OFFER_EN,
  pain=[('Stock lost to expiry', 'Items expire at the back of the shelf because nobody saw the date in time.'),
        ('Branches out of balance', 'One branch runs out while another has boxes of the same item.'),
        ('Claims rejected late', 'Rejected insurance claims are found weeks later, when it is hard to fix them.')],
  mods=[('Stock & expiry', 'Every item by batch and expiry, with alerts 30, 60 and 90 days ahead.'), ('Purchasing', 'Suggested orders from sales and minimum levels, supplier orders and receiving with a scanner.'),
        ('Branches & transfers', 'Stock across all branches, transfers requested and received in the system.'), ('Sales & VAT', 'Counter sales with barcodes, VAT receipts and daily cash-up per branch.'),
        ('Insurance claims', 'Claims tracked from submission to payment, with rejections flagged for action.'), ('Delivery orders', 'Orders from WhatsApp and the website, packed, delivered and paid.')],
  caps=['Stock and expiry across branches (sample)', 'Branch app: alerts and orders (sample)', 'Pharmacist and staff attendance (sample)'],
  faq=[('Does it replace our licensed pharmacy system?', 'No. Dispensing and e-prescriptions stay in the licensed system you use today. Global Link adds stock, purchasing, branches, delivery orders and reports around it, and can link to it where an interface is available.')],
  wa_text='Hello Global Link, I would like a demo of the pharmacy stock and branch system.'),
 ar=dict(
  title='برنامج إدارة مخزون وفروع الصيدليات في الإمارات | جلوبال لينك',
  desc='المخزون حسب التشغيلة وتاريخ الصلاحية، والمشتريات، والتحويل بين الفروع، والمبيعات مع ضريبة القيمة المضافة، ومتابعة مطالبات التأمين وطلبات التوصيل عبر واتساب للصيدليات في الإمارات.',
  tag='الصيدليات', h1='المخزون المناسب على كل رف، <em>ولا خسارة بسبب انتهاء الصلاحية.</em>',
  lead='المخزون حسب التشغيلة وتاريخ الصلاحية، واقتراح أوامر الشراء، والتحويل بين الفروع، والمبيعات مع ضريبة القيمة المضافة، ومتابعة مطالبات التأمين، وطلبات التوصيل عبر واتساب، في نظام واحد ثنائي اللغة للصيدليات ومجموعات الصيدليات في الإمارات. يعمل إلى جانب أنظمة الصرف والوصفات الإلكترونية المرخّصة التي تستخدمها حالياً.',
  offer=OFFER_AR,
  pain=[('مخزون يضيع بانتهاء الصلاحية', 'تنتهي صلاحية الأصناف في آخر الرف لأن أحداً لم يرَ التاريخ في الوقت المناسب.'),
        ('فروع غير متوازنة', 'ينفد صنف في فرع بينما يوجد منه الكثير في فرع آخر.'),
        ('مطالبات تُرفض متأخرة', 'تُكتشف مطالبات التأمين المرفوضة بعد أسابيع، حين يصعب تصحيحها.')],
  mods=[('المخزون والصلاحية', 'كل صنف حسب التشغيلة وتاريخ الصلاحية، مع تنبيهات قبل 30 و60 و90 يوماً.'), ('المشتريات', 'أوامر شراء مقترحة من المبيعات والحد الأدنى، وطلبات الموردين والاستلام بالماسح.'),
        ('الفروع والتحويلات', 'المخزون في كل الفروع، وطلب التحويلات واستلامها في النظام.'), ('المبيعات والضريبة', 'بيع بالباركود، وإيصالات ضريبية، وإقفال يومي للصندوق في كل فرع.'),
        ('مطالبات التأمين', 'متابعة المطالبات من الإرسال حتى الدفع، مع إبراز المرفوض منها لمعالجته.'), ('طلبات التوصيل', 'طلبات من واتساب والموقع، تُجهّز وتُوصل ويُدفع ثمنها.')],
  caps=['المخزون والصلاحية في كل الفروع (تجريبي)', 'تطبيق الفرع: التنبيهات والطلبات (تجريبي)', 'حضور الصيادلة والموظفين (تجريبي)'],
  faq=[('هل يحل محل نظام الصيدلية المرخّص لدينا؟', 'لا. يبقى صرف الأدوية والوصفات الإلكترونية في النظام المرخّص الذي تستخدمه اليوم، وتضيف جلوبال لينك حوله المخزون والمشتريات والفروع وطلبات التوصيل والتقارير، ويمكن ربطه به عند توفر واجهة ربط.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي لنظام مخزون وفروع الصيدليات.'))

# ---------------------------------------------------------------- printing & signage
P['printing-signage'] = dict(
 hero=('print.jpg', 'print-ph.jpg'), og='print.jpg',
 shots=[('print.jpg', 0), ('print-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Quotes & job tracking', 'Artwork approvals', 'Production & installation', 'Company website & portfolio', 'Not sure yet'],
 needs_ar=['عروض الأسعار ومتابعة الأعمال', 'اعتماد التصاميم', 'الإنتاج والتركيب', 'موقع الشركة ومعرض الأعمال', 'لست متأكداً بعد'],
 en=dict(
  title='Printing & signage job management software, UAE | Global Link',
  desc='Quotes, job tracking, online artwork approvals, production board, installation app and job costing for UAE printing presses, signage and branding companies.',
  tag='Printing, signage & branding', h1='Every proof approved, <em>every job costed.</em>',
  lead='Quotes in minutes, job tracking from artwork to installation, online proof approvals, a production board for every machine, an installation app with photos and sign-off, and the real cost of every job, in one bilingual system for UAE printing and signage companies.',
  offer=OFFER_EN,
  pain=[('Approvals lost in email', 'Proofs go back and forth on email and WhatsApp, and the wrong version gets printed.'),
        ('Quotes take too long', 'Pricing a sign or a print run means a call to production every time.'),
        ('Jobs that lose money', 'Material, machine time and installation are never added up, so some jobs run at a loss.')],
  mods=[('Quotes', 'Price lists for materials, sizes, finishing and installation, turned into a quote in minutes.'), ('Artwork approvals', 'Clients approve or comment on proofs online, and every version is kept.'),
        ('Production board', 'Every job by machine and stage: prepress, printing, finishing, ready.'), ('Installation app', 'Install teams get the address, photos and drawings, and the client signs off on the phone.'),
        ('Job costing', 'Material, machine time, labour and installation against the quoted price.'), ('Invoices', 'Invoices with VAT from finished jobs, with deposits and balances.')],
  caps=['Production board for all jobs (sample)', 'Install app: photos and client sign-off (sample)', 'Production staff attendance (sample)'],
  faq=[('Can clients upload their own artwork?', 'Yes. Clients upload files to their job page, and your designers see them with the job details.')],
  wa_text='Hello Global Link, I would like a demo of the printing and signage system.'),
 ar=dict(
  title='برنامج إدارة أعمال المطابع واللوحات الإعلانية في الإمارات | جلوبال لينك',
  desc='عروض الأسعار، ومتابعة الأعمال، واعتماد التصاميم عبر الإنترنت، ولوحة الإنتاج، وتطبيق التركيب، وتكلفة كل عمل للمطابع وشركات اللوحات الإعلانية والهوية التجارية في الإمارات.',
  tag='الطباعة واللوحات الإعلانية', h1='كل تصميم معتمد، <em>وكل عمل محسوبة تكلفته.</em>',
  lead='عروض أسعار في دقائق، ومتابعة الأعمال من التصميم حتى التركيب، واعتماد النماذج عبر الإنترنت، ولوحة إنتاج لكل آلة، وتطبيق للتركيب بالصور وتوقيع العميل، والتكلفة الفعلية لكل عمل، في نظام واحد ثنائي اللغة لشركات الطباعة واللوحات الإعلانية في الإمارات.',
  offer=OFFER_AR,
  pain=[('اعتمادات تضيع في البريد', 'تتنقل النماذج بين البريد وواتساب، فتُطبع النسخة الخطأ.'),
        ('عروض أسعار بطيئة', 'تسعير لوحة أو طلب طباعة يحتاج اتصالاً بقسم الإنتاج في كل مرة.'),
        ('أعمال تخسر', 'لا تُجمع تكلفة المواد ووقت الآلات والتركيب، فتُنفّذ بعض الأعمال بخسارة.')],
  mods=[('عروض الأسعار', 'قوائم أسعار للمواد والمقاسات والتشطيب والتركيب، تتحول إلى عرض سعر في دقائق.'), ('اعتماد التصاميم', 'يعتمد العميل النماذج أو يعلّق عليها عبر الإنترنت، مع حفظ كل نسخة.'),
        ('لوحة الإنتاج', 'كل عمل حسب الآلة والمرحلة: ما قبل الطباعة، الطباعة، التشطيب، جاهز.'), ('تطبيق التركيب', 'يحصل فريق التركيب على العنوان والصور والرسومات، ويوقّع العميل على الهاتف.'),
        ('تكلفة الأعمال', 'المواد ووقت الآلات والعمالة والتركيب مقارنة بالسعر المعروض.'), ('الفواتير', 'فواتير ضريبية من الأعمال المنجزة، مع الدفعات المقدمة والأرصدة.')],
  caps=['لوحة الإنتاج لكل الأعمال (تجريبي)', 'تطبيق التركيب: الصور وتوقيع العميل (تجريبي)', 'حضور موظفي الإنتاج (تجريبي)'],
  faq=[('هل يستطيع العملاء رفع تصاميمهم؟', 'نعم. يرفع العملاء الملفات إلى صفحة العمل، ويراها المصممون مع تفاصيل العمل.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي لنظام المطابع واللوحات الإعلانية.'))

# ---------------------------------------------------------------- accounting & audit firms
P['accounting-firms'] = dict(
 hero=('accounting.jpg', 'accounting-ph.jpg'), og='accounting.jpg',
 shots=[('accounting.jpg', 0), ('accounting-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Client deadlines (VAT, corporate tax)', 'Client document portal', 'Timesheets & fees', 'Firm website', 'Not sure yet'],
 needs_ar=['مواعيد العملاء (القيمة المضافة وضريبة الشركات)', 'بوابة مستندات العملاء', 'سجلات الوقت والأتعاب', 'موقع المكتب', 'لست متأكداً بعد'],
 en=dict(
  title='Practice management software for accounting & audit firms, UAE | Global Link',
  desc='Client and engagement records, VAT and corporate tax deadlines, a client document portal, timesheets, fees and invoicing for UAE accounting, audit and tax firms.',
  tag='Accounting, audit & tax firms', h1='Every deadline met, <em>every document in one place.</em>',
  lead='Clients and engagements, VAT, corporate tax and audit deadlines, a secure portal where clients upload their documents, timesheets against every engagement, and fees and invoicing, in one bilingual system built for UAE accounting, audit and tax firms.',
  offer=OFFER_EN,
  pain=[('Deadlines in spreadsheets', 'VAT and corporate tax dates for hundreds of clients sit in one spreadsheet that only one person understands.'),
        ('Chasing documents', 'Staff spend days asking clients for bank statements and invoices by email and WhatsApp.'),
        ('Fees below the time spent', 'Hours are not recorded per engagement, so nobody knows which clients are under-priced.')],
  mods=[('Clients & engagements', 'Every client with licence, TRN, services, partner and manager.'), ('Deadlines', 'VAT, corporate tax, audit and payroll deadlines created for every client, with reminders.'),
        ('Client portal', 'Clients upload documents to their own secure page and see what is still needed.'), ('Timesheets', 'Hours per engagement and task, from the office or on the phone.'),
        ('Fees & invoicing', 'Fixed or time-based fees, invoices with VAT and statements for every client.'), ('Workflow & review', 'Preparer, reviewer and partner sign-off on every return and report.')],
  caps=['Deadlines across all clients (sample)', 'Client portal: documents needed (sample)', 'Staff attendance (sample)'],
  faq=[('Where are client documents kept?', 'On your own server or cloud account, with access by role and a log of who opened what.')],
  wa_text='Hello Global Link, I would like a demo of the system for accounting and audit firms.'),
 ar=dict(
  title='برنامج إدارة مكاتب المحاسبة والتدقيق في الإمارات | جلوبال لينك',
  desc='سجلات العملاء والمهام، ومواعيد ضريبة القيمة المضافة وضريبة الشركات، وبوابة مستندات للعملاء، وسجلات الوقت والأتعاب والفوترة لمكاتب المحاسبة والتدقيق والضرائب في الإمارات.',
  tag='مكاتب المحاسبة والتدقيق والضرائب', h1='كل موعد يُحترم، <em>وكل مستند في مكان واحد.</em>',
  lead='العملاء والمهام، ومواعيد ضريبة القيمة المضافة وضريبة الشركات والتدقيق، وبوابة آمنة يرفع فيها العملاء مستنداتهم، وسجلات الوقت لكل مهمة، والأتعاب والفوترة، في نظام واحد ثنائي اللغة مصمم لمكاتب المحاسبة والتدقيق والضرائب في الإمارات.',
  offer=OFFER_AR,
  pain=[('مواعيد في جداول Excel', 'مواعيد ضريبة القيمة المضافة وضريبة الشركات لمئات العملاء في جدول واحد لا يفهمه إلا شخص واحد.'),
        ('ملاحقة المستندات', 'يقضي الموظفون أياماً في طلب كشوف البنوك والفواتير من العملاء عبر البريد وواتساب.'),
        ('أتعاب أقل من الوقت المبذول', 'لا تُسجل الساعات لكل مهمة، فلا أحد يعرف أي العملاء أسعارهم أقل من اللازم.')],
  mods=[('العملاء والمهام', 'كل عميل برخصته ورقمه الضريبي وخدماته والشريك والمدير المسؤول.'), ('المواعيد', 'مواعيد القيمة المضافة وضريبة الشركات والتدقيق والرواتب لكل عميل، مع تذكيرات.'),
        ('بوابة العملاء', 'يرفع العملاء مستنداتهم إلى صفحتهم الآمنة ويرون ما زال مطلوباً.'), ('سجلات الوقت', 'الساعات لكل مهمة وعمل، من المكتب أو من الهاتف.'),
        ('الأتعاب والفوترة', 'أتعاب ثابتة أو حسب الوقت، وفواتير ضريبية وكشوف حساب لكل عميل.'), ('سير العمل والمراجعة', 'اعتماد المُعِدّ والمراجع والشريك لكل إقرار وتقرير.')],
  caps=['المواعيد لكل العملاء (تجريبي)', 'بوابة العميل: المستندات المطلوبة (تجريبي)', 'حضور الموظفين (تجريبي)'],
  faq=[('أين تُحفظ مستندات العملاء؟', 'على خادمك الخاص أو حسابك السحابي، مع صلاحيات حسب الدور وسجل بمن فتح كل مستند.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي للنظام الخاص بمكاتب المحاسبة والتدقيق.'))

ORDER = ['ac-mep-maintenance', 'pest-control', 'travel-agencies', 'pharmacies', 'printing-signage', 'accounting-firms']
