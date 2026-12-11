# -*- coding: utf-8 -*-
"""Copy for industry landing pages SET 3 (6 industries, English + Arabic).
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

# ---------------------------------------------------------------- auto garages & workshops
P['auto-garages'] = dict(
 hero=('garage.jpg', 'garage-ph.jpg'), og='garage.jpg',
 shots=[('garage.jpg', 0), ('garage-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['One workshop', '2 – 3 branches', 'Fleet maintenance for companies', 'Parts & stock only', 'Not sure yet'],
 needs_ar=['ورشة واحدة', '2 – 3 فروع', 'صيانة أساطيل الشركات', 'قطع الغيار والمخزون فقط', 'لست متأكداً بعد'],
 en=dict(
  title='Garage & auto workshop management software, UAE | Global Link',
  desc='Digital job cards, customer approvals on WhatsApp, parts and stock, VAT invoices and service reminders for UAE garages, car service centres and fleet workshops.',
  tag='Garages & auto workshops', h1='Every car in the bay, <em>every job on the card.</em>',
  lead='Digital job cards with photos, customer approvals on WhatsApp, technician hours, parts and stock, VAT invoices in English and Arabic and automatic service reminders, in one system built for UAE garages and workshops.',
  offer=OFFER_EN,
  pain=[('Paper job cards', 'Cards get greasy, lost or half-filled, and the invoice misses the extra work.'),
        ('Approvals by phone call', 'The car waits in the bay while reception tries to reach the owner about extra repairs.'),
        ('Parts that disappear', 'Parts are issued with no job number, and stock never matches the shelf.')],
  mods=[('Job cards', 'Check-in with photos and mileage, work lines, technician and bay, on a tablet or phone.'), ('Customer approvals', 'Extra work sent as photos and a quote on WhatsApp; the customer approves with one tap.'),
        ('Parts & stock', 'Parts issued against each job, supplier orders, minimum levels and returns.'), ('Technician hours', 'Clock-on per job, productive hours and commission for every technician.'),
        ('Invoices & VAT', 'Job cards become tax invoices with VAT in English and Arabic, cash or credit accounts.'), ('Service reminders', 'Reminders by date or mileage bring customers back for their next service.')],
  caps=['Job cards across all bays (sample)', 'Customer phone: approve extra work (sample)', 'Technician attendance and hours (sample)'],
  faq=[('Can fleet customers get monthly statements?', 'Yes. Company accounts get one statement per month with every vehicle, job and invoice listed.')],
  wa_text='Hello Global Link, I would like a demo of the garage and workshop system.'),
 ar=dict(
  title='برنامج إدارة الكراجات وورش السيارات في الإمارات | جلوبال لينك',
  desc='بطاقات عمل رقمية، وموافقات العملاء عبر واتساب، وقطع الغيار والمخزون، وفواتير ضريبية وتذكيرات الصيانة للكراجات ومراكز خدمة السيارات وورش الأساطيل في الإمارات.',
  tag='الكراجات وورش السيارات', h1='كل سيارة في الورشة، <em>وكل عمل على البطاقة.</em>',
  lead='بطاقات عمل رقمية بالصور، وموافقات العملاء عبر واتساب، وساعات الفنيين، وقطع الغيار والمخزون، وفواتير ضريبية بالعربية والإنجليزية، وتذكيرات صيانة تلقائية، في نظام واحد مصمم للكراجات والورش في الإمارات.',
  offer=OFFER_AR,
  pain=[('بطاقات عمل ورقية', 'البطاقات تتسخ أو تضيع أو تُملأ ناقصة، والفاتورة لا تشمل الأعمال الإضافية.'),
        ('الموافقات عبر الهاتف', 'السيارة تنتظر في الورشة بينما يحاول الاستقبال الوصول إلى المالك بشأن إصلاحات إضافية.'),
        ('قطع غيار تختفي', 'تُصرف القطع دون رقم عمل، والمخزون في النظام لا يطابق الرفوف أبداً.')],
  mods=[('بطاقات العمل', 'استلام السيارة بالصور وعدّاد المسافة، وبنود العمل والفني ومكان الإصلاح، على جهاز لوحي أو هاتف.'), ('موافقات العملاء', 'تُرسل الأعمال الإضافية بالصور وعرض السعر عبر واتساب، ويوافق العميل بلمسة واحدة.'),
        ('قطع الغيار والمخزون', 'صرف القطع على كل عمل، وطلبات الموردين، والحد الأدنى للمخزون والمرتجعات.'), ('ساعات الفنيين', 'تسجيل الوقت لكل عمل، والساعات المنتجة والعمولة لكل فني.'),
        ('الفواتير والضريبة', 'تتحول بطاقات العمل إلى فواتير ضريبية بالعربية والإنجليزية، نقداً أو على الحساب.'), ('تذكيرات الصيانة', 'تذكيرات حسب التاريخ أو المسافة تعيد العملاء لموعد الصيانة التالي.')],
  caps=['بطاقات العمل في كل أماكن الإصلاح (تجريبي)', 'هاتف العميل: الموافقة على الأعمال الإضافية (تجريبي)', 'حضور الفنيين وساعات العمل (تجريبي)'],
  faq=[('هل يحصل عملاء الأساطيل على كشف حساب شهري؟', 'نعم. تحصل حسابات الشركات على كشف واحد كل شهر يضم كل مركبة وكل عمل وكل فاتورة.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي لنظام الكراجات والورش.'))

# ---------------------------------------------------------------- interior fit-out
P['interior-fitout'] = dict(
 hero=('fitout.jpg', 'fitout-ph.jpg'), og='fitout.jpg',
 shots=[('fitout.jpg', 0), ('fitout-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Projects & site diary', 'BOQ, variations & billing', 'Snagging & handover', 'Company website & portfolio', 'Not sure yet'],
 needs_ar=['المشاريع ويومية الموقع', 'جداول الكميات والتغييرات والفوترة', 'الملاحظات والتسليم', 'موقع الشركة ومعرض الأعمال', 'لست متأكداً بعد'],
 en=dict(
  title='Interior fit-out project management software, UAE | Global Link',
  desc='Projects, BOQ and variations, site diary with photos, snag lists, purchasing and progress billing for UAE interior fit-out and joinery companies, in English and Arabic.',
  tag='Interior fit-out & joinery', h1='Hand over on time, <em>with every variation paid.</em>',
  lead='Projects and programmes, BOQ and variations, a site diary with photos, snag lists from the phone, purchasing and progress billing, in one bilingual system built for UAE fit-out and joinery companies.',
  offer=OFFER_EN,
  pain=[('Variations never billed', 'Extra work agreed on site by phone, then forgotten when the final invoice goes out.'),
        ('Snag lists on paper', 'Handover walks produce pages of notes, photos in WhatsApp groups and arguments about what was fixed.'),
        ('No view across projects', 'Management sees how a project went only after it is finished.')],
  mods=[('Projects & programme', 'Every project with its stages, site lead, handover date and progress.'), ('BOQ & variations', 'BOQ lines, variations priced and approved by the client before work starts.'),
        ('Site diary', 'Daily manpower, work done, deliveries and photos written on the phone on site.'), ('Snagging & handover', 'Snags with photo, location and trade, closed with an after photo and signed off.'),
        ('Purchasing', 'Material requests, purchase orders and deliveries against each project.'), ('Progress billing', 'Progress invoices and retention with VAT, and margin per project.')],
  caps=['All fit-out projects at a glance (sample)', 'Site app: snag list at handover (sample)', 'Site team attendance (sample)'],
  faq=[('Can the client see progress?', 'Yes, if you want. Clients can get a read-only view or a weekly PDF report with photos and progress.')],
  wa_text='Hello Global Link, I would like a demo of the system for interior fit-out companies.'),
 ar=dict(
  title='برنامج إدارة مشاريع التشطيبات الداخلية في الإمارات | جلوبال لينك',
  desc='المشاريع، وجداول الكميات والتغييرات، ويومية الموقع بالصور، وقوائم الملاحظات، والمشتريات وفواتير الإنجاز لشركات التشطيبات الداخلية والنجارة في الإمارات، بالعربية والإنجليزية.',
  tag='التشطيبات الداخلية والنجارة', h1='سلّم في الموعد، <em>واحصل على قيمة كل تغيير.</em>',
  lead='المشاريع والبرامج الزمنية، وجداول الكميات والتغييرات، ويومية الموقع بالصور، وقوائم الملاحظات من الهاتف، والمشتريات وفواتير الإنجاز، في نظام واحد ثنائي اللغة مصمم لشركات التشطيبات والنجارة في الإمارات.',
  offer=OFFER_AR,
  pain=[('تغييرات لا تُفوتَر', 'أعمال إضافية يُتفق عليها في الموقع بالهاتف، ثم تُنسى عند إصدار الفاتورة النهائية.'),
        ('قوائم الملاحظات على الورق', 'جولات التسليم تنتج صفحات من الملاحظات، وصوراً في مجموعات واتساب، وخلافاً حول ما تم إصلاحه.'),
        ('لا رؤية شاملة للمشاريع', 'الإدارة لا تعرف كيف سار المشروع إلا بعد انتهائه.')],
  mods=[('المشاريع والبرنامج الزمني', 'كل مشروع بمراحله ومسؤول الموقع وموعد التسليم ونسبة الإنجاز.'), ('جداول الكميات والتغييرات', 'بنود جدول الكميات، وتغييرات مسعّرة يعتمدها العميل قبل بدء العمل.'),
        ('يومية الموقع', 'العمالة اليومية والأعمال المنجزة والتوريدات والصور تُسجّل على الهاتف في الموقع.'), ('الملاحظات والتسليم', 'ملاحظات بالصورة والموقع والتخصص، تُغلق بصورة بعد الإصلاح وتوقيع.'),
        ('المشتريات', 'طلبات المواد وأوامر الشراء والتوريدات لكل مشروع.'), ('فواتير الإنجاز', 'فواتير الإنجاز والمحتجزات مع ضريبة القيمة المضافة، وهامش الربح لكل مشروع.')],
  caps=['كل مشاريع التشطيبات بنظرة واحدة (تجريبي)', 'تطبيق الموقع: قائمة الملاحظات عند التسليم (تجريبي)', 'حضور فريق الموقع (تجريبي)'],
  faq=[('هل يستطيع العميل متابعة الإنجاز؟', 'نعم، إن رغبت. يمكن أن يحصل العميل على صفحة للاطلاع فقط أو تقرير PDF أسبوعي بالصور ونسبة الإنجاز.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي للنظام الخاص بشركات التشطيبات الداخلية.'))

# ---------------------------------------------------------------- events & exhibitions
P['events'] = dict(
 hero=('events.jpg', 'events-ph.jpg'), og='events.jpg',
 shots=[('events.jpg', 0), ('events-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Events & run sheets', 'Quotes & budgets', 'Crew & freelancers', 'Equipment & warehouse', 'Not sure yet'],
 needs_ar=['الفعاليات وجداول التشغيل', 'عروض الأسعار والميزانيات', 'الطاقم والمستقلون', 'المعدات والمستودع', 'لست متأكداً بعد'],
 en=dict(
  title='Event & exhibition company management software, UAE | Global Link',
  desc='Quotes and budgets, run sheets, crew shifts and a crew app, supplier orders, equipment tracking and invoicing for UAE event, production and exhibition companies.',
  tag='Events, production & exhibitions', h1='Every event on budget, <em>every crew on cue.</em>',
  lead='Quotes and budgets, run sheets, crew and freelancer shifts with a crew app, supplier orders, equipment out and back, and invoicing, in one bilingual system for event, production and exhibition companies.',
  offer=OFFER_EN,
  pain=[('Budgets in a dozen spreadsheets', 'Each producer keeps a different file, and the real margin is known weeks after the event.'),
        ('Crew by WhatsApp group', 'Call times, venues and changes are lost in busy chats the night before.'),
        ('Equipment that does not come back', 'Cables, screens and furniture go out for an event and nobody checks them back in.')],
  mods=[('Quotes & budgets', 'Quotes from your rate card, budget vs actual and margin for every event.'), ('Run sheets', 'Timings, cues and contacts shared with crew, client and suppliers.'),
        ('Crew & freelancers', 'Shifts, call times, check-in on site and hours for staff and freelancers.'), ('Suppliers', 'Purchase orders, confirmations and supplier invoices per event.'),
        ('Equipment', 'Warehouse stock, packing lists, items out and back, damage and repairs.'), ('Invoicing', 'Deposits, final invoices with VAT and statements per client.')],
  caps=['Upcoming events across producers (sample)', 'Crew app: call time and run sheet (sample)', 'Crew shifts and attendance (sample)'],
  faq=[('Can freelancers use the crew app?', 'Yes. Freelancers get the same app for their shifts, call times and check-in, with access only to their own events.')],
  wa_text='Hello Global Link, I would like a demo of the system for event and exhibition companies.'),
 ar=dict(
  title='برنامج إدارة شركات الفعاليات والمعارض في الإمارات | جلوبال لينك',
  desc='عروض الأسعار والميزانيات، وجداول التشغيل، ومناوبات الطاقم وتطبيق للطاقم، وطلبات الموردين، وتتبع المعدات والفوترة لشركات الفعاليات والإنتاج والمعارض في الإمارات.',
  tag='الفعاليات والإنتاج والمعارض', h1='كل فعالية ضمن الميزانية، <em>وكل فريق في موعده.</em>',
  lead='عروض الأسعار والميزانيات، وجداول التشغيل، ومناوبات الطاقم والمستقلين مع تطبيق للطاقم، وطلبات الموردين، وخروج المعدات وعودتها، والفوترة، في نظام واحد ثنائي اللغة لشركات الفعاليات والإنتاج والمعارض.',
  offer=OFFER_AR,
  pain=[('ميزانيات في عشرات الجداول', 'لكل منتج ملف مختلف، وهامش الربح الحقيقي لا يُعرف إلا بعد الفعالية بأسابيع.'),
        ('الطاقم عبر مجموعات واتساب', 'مواعيد الحضور والمواقع والتغييرات تضيع في محادثات مزدحمة في الليلة السابقة.'),
        ('معدات لا تعود', 'الكابلات والشاشات والأثاث تخرج للفعالية ولا أحد يتحقق من عودتها.')],
  mods=[('عروض الأسعار والميزانيات', 'عروض أسعار من قائمة أسعارك، والميزانية مقابل الفعلي وهامش الربح لكل فعالية.'), ('جداول التشغيل', 'التوقيتات والإشارات وجهات الاتصال تُشارك مع الطاقم والعميل والموردين.'),
        ('الطاقم والمستقلون', 'المناوبات ومواعيد الحضور وتسجيل الوصول في الموقع والساعات للموظفين والمستقلين.'), ('الموردون', 'أوامر الشراء والتأكيدات وفواتير الموردين لكل فعالية.'),
        ('المعدات', 'مخزون المستودع وقوائم التحميل وخروج المعدات وعودتها والأضرار والإصلاحات.'), ('الفوترة', 'الدفعات المقدمة والفواتير النهائية مع ضريبة القيمة المضافة وكشوف الحساب لكل عميل.')],
  caps=['الفعاليات القادمة لكل المنتجين (تجريبي)', 'تطبيق الطاقم: موعد الحضور وجدول التشغيل (تجريبي)', 'مناوبات الطاقم والحضور (تجريبي)'],
  faq=[('هل يمكن للمستقلين استخدام تطبيق الطاقم؟', 'نعم. يحصل المستقلون على التطبيق نفسه لمناوباتهم ومواعيد حضورهم وتسجيل الوصول، مع صلاحية لفعالياتهم فقط.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي للنظام الخاص بشركات الفعاليات والمعارض.'))

# ---------------------------------------------------------------- security services
P['security-services'] = dict(
 hero=('security.jpg', 'security-ph.jpg'), og='security.jpg',
 shots=[('security.jpg', 0), ('security-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Guard roster & attendance', 'Patrols & incidents', 'Licences & documents', 'Payroll with WPS', 'Not sure yet'],
 needs_ar=['جدول الحراس والحضور', 'الدوريات والحوادث', 'التراخيص والمستندات', 'الرواتب مع نظام حماية الأجور', 'لست متأكداً بعد'],
 en=dict(
  title='Security guard company software: roster, patrols & payroll, UAE | Global Link',
  desc='Guard rosters, phone check-in at the site, patrol checkpoints, incident reports, licence alerts and payroll with WPS for UAE security service companies, in English and Arabic.',
  tag='Security guarding services', h1='Every post covered, <em>every patrol proven.</em>',
  lead='Guard rosters across all your sites, check-in by phone at the post, patrol checkpoints, incident reports with photos, licence alerts and payroll with WPS, in one bilingual system for security service companies.',
  offer=OFFER_EN,
  pain=[('Empty posts at night', 'A guard does not turn up and the supervisor finds out when the client calls.'),
        ('Patrols on paper', 'Logbooks say the round was done; nobody can show when or where.'),
        ('Licences and payroll by hand', 'Guard licences expire unnoticed, and overtime across sites is added up by hand every month.')],
  mods=[('Roster', 'Shifts by site and post, leave and relief guards, filled from one screen.'), ('Phone check-in', 'Guards check in at the site by phone with location; late or missing posts raise an alert.'),
        ('Patrols', 'QR or NFC checkpoints scanned on each round, with time and place recorded.'), ('Incidents', 'Incident reports with photos and notes, sent to the supervisor and the client.'),
        ('Licences & documents', 'Guard licences, visas, IDs and training with expiry alerts.'), ('Payroll with WPS', 'Hours and overtime from check-ins become payroll and the WPS file.')],
  caps=['Tonight\'s roster across all sites (sample)', 'Guard app: patrol checkpoints (sample)', 'Guard attendance and hours (sample)'],
  faq=[('Can clients see reports for their own site?', 'Yes. Each client can get a portal or a daily PDF with attendance, patrols and incidents for their sites only.')],
  wa_text='Hello Global Link, I would like a demo of the system for security service companies.'),
 ar=dict(
  title='برنامج لشركات الحراسة الأمنية: الجداول والدوريات والرواتب في الإمارات | جلوبال لينك',
  desc='جداول الحراس، وتسجيل الحضور بالهاتف في الموقع، ونقاط الدوريات، وتقارير الحوادث، وتنبيهات التراخيص، والرواتب مع نظام حماية الأجور لشركات الخدمات الأمنية في الإمارات، بالعربية والإنجليزية.',
  tag='خدمات الحراسة الأمنية', h1='كل موقع مغطّى، <em>وكل دورية موثّقة.</em>',
  lead='جداول الحراس في كل مواقعك، وتسجيل الحضور بالهاتف في نقطة الحراسة، ونقاط الدوريات، وتقارير الحوادث بالصور، وتنبيهات التراخيص، والرواتب مع نظام حماية الأجور، في نظام واحد ثنائي اللغة لشركات الخدمات الأمنية.',
  offer=OFFER_AR,
  pain=[('نقاط حراسة فارغة ليلاً', 'لا يحضر الحارس، ويعلم المشرف بذلك عندما يتصل العميل.'),
        ('دوريات على الورق', 'السجل يقول إن الجولة تمت، ولا أحد يستطيع إثبات متى أو أين.'),
        ('التراخيص والرواتب يدوياً', 'تنتهي تراخيص الحراس دون أن يلاحظ أحد، ويُجمع العمل الإضافي في المواقع يدوياً كل شهر.')],
  mods=[('جدول المناوبات', 'المناوبات حسب الموقع ونقطة الحراسة، والإجازات والحراس البدلاء، من شاشة واحدة.'), ('الحضور بالهاتف', 'يسجّل الحارس حضوره في الموقع بالهاتف مع الموقع الجغرافي، والتأخر أو الغياب يُطلق تنبيهاً.'),
        ('الدوريات', 'نقاط تفتيش QR أو NFC تُمسح في كل جولة، مع تسجيل الوقت والمكان.'), ('الحوادث', 'تقارير الحوادث بالصور والملاحظات، تُرسل إلى المشرف والعميل.'),
        ('التراخيص والمستندات', 'تراخيص الحراس والإقامات والهويات والتدريب مع تنبيهات انتهاء الصلاحية.'), ('الرواتب مع حماية الأجور', 'الساعات والعمل الإضافي من سجلات الحضور تتحول إلى رواتب وملف نظام حماية الأجور.')],
  caps=['جدول الليلة في كل المواقع (تجريبي)', 'تطبيق الحارس: نقاط الدورية (تجريبي)', 'حضور الحراس وساعات العمل (تجريبي)'],
  faq=[('هل يستطيع العملاء رؤية تقارير مواقعهم؟', 'نعم. يمكن أن يحصل كل عميل على بوابة أو تقرير PDF يومي بالحضور والدوريات والحوادث لمواقعه فقط.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي للنظام الخاص بشركات الخدمات الأمنية.'))

# ---------------------------------------------------------------- laundry & dry cleaning
P['laundry'] = dict(
 hero=('laundry.jpg', 'laundry-ph.jpg'), og='laundry.jpg',
 shots=[('laundry.jpg', 0), ('laundry-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['One shop', 'Several branches + plant', 'Hotel & company linen', 'Pickup & delivery app', 'Not sure yet'],
 needs_ar=['محل واحد', 'عدة فروع ومغسلة مركزية', 'بياضات الفنادق والشركات', 'تطبيق الاستلام والتوصيل', 'لست متأكداً بعد'],
 en=dict(
  title='Laundry & dry cleaning management software and app, UAE | Global Link',
  desc='Orders and tagging, pickup and delivery with a driver app, WhatsApp ready messages, monthly plans and corporate linen billing for UAE laundries and dry cleaners.',
  tag='Laundry & dry cleaning', h1='From the counter to the doorstep, <em>nothing goes missing.</em>',
  lead='Orders and item tagging, pickup and delivery with a driver app, WhatsApp messages when orders are ready, monthly plans and corporate linen billing, in one bilingual system for laundries and dry cleaners.',
  offer=OFFER_EN,
  pain=[('Lost and mixed-up items', 'A shirt goes to the plant and comes back to the wrong branch, or not at all.'),
        ('"Is my order ready?"', 'Customers call the shop all day, and the counter checks the racks by hand.'),
        ('Hotel and company accounts', 'Kilos and pieces for corporate customers counted on paper and billed late.')],
  mods=[('Orders & tags', 'Every item tagged at the counter and tracked through wash, press and packing.'), ('Pickup & delivery', 'Customers book a slot; drivers see their route and confirm on the phone.'),
        ('WhatsApp updates', 'Ready, out-for-delivery and receipt messages sent automatically.'), ('Price list & plans', 'Per piece or per kilo, express charges, monthly plans and wallets.'),
        ('Corporate linen', 'Hotel, clinic and restaurant linen by weight or piece, with monthly invoices.'), ('Branches & plant', 'Orders moved between branches and the central plant with clear status.')],
  caps=['Today\'s orders across branches (sample)', 'Customer app: order ready, book delivery (sample)', 'Staff attendance and shifts (sample)'],
  faq=[('Can customers order from their phone?', 'Yes. Customers book pickups, see their orders and pay from a simple app or a WhatsApp link.')],
  wa_text='Hello Global Link, I would like a demo of the laundry and dry cleaning system.'),
 ar=dict(
  title='برنامج وتطبيق لإدارة المغاسل والتنظيف الجاف في الإمارات | جلوبال لينك',
  desc='الطلبات ووسم القطع، والاستلام والتوصيل مع تطبيق للسائق، ورسائل واتساب عند الجاهزية، والاشتراكات الشهرية وفوترة بياضات الشركات للمغاسل ومحلات التنظيف الجاف في الإمارات.',
  tag='المغاسل والتنظيف الجاف', h1='من الكاونتر إلى باب العميل، <em>لا شيء يضيع.</em>',
  lead='الطلبات ووسم القطع، والاستلام والتوصيل مع تطبيق للسائق، ورسائل واتساب عند جاهزية الطلب، والاشتراكات الشهرية وفوترة بياضات الشركات، في نظام واحد ثنائي اللغة للمغاسل ومحلات التنظيف الجاف.',
  offer=OFFER_AR,
  pain=[('قطع ضائعة أو مختلطة', 'قميص يذهب إلى المغسلة المركزية ويعود إلى فرع آخر، أو لا يعود أبداً.'),
        ('"هل طلبي جاهز؟"', 'العملاء يتصلون بالمحل طوال اليوم، والموظف يبحث في الرفوف يدوياً.'),
        ('حسابات الفنادق والشركات', 'الكيلوغرامات والقطع لعملاء الشركات تُعد على الورق وتُفوتر متأخرة.')],
  mods=[('الطلبات والوسم', 'كل قطعة تُوسم عند الكاونتر وتُتابع خلال الغسيل والكي والتغليف.'), ('الاستلام والتوصيل', 'يحجز العميل موعداً، ويرى السائق مساره ويؤكد التسليم على الهاتف.'),
        ('تحديثات واتساب', 'رسائل الجاهزية والخروج للتوصيل والإيصال تُرسل تلقائياً.'), ('قائمة الأسعار والاشتراكات', 'بالقطعة أو بالكيلو، ورسوم الخدمة السريعة، والاشتراكات الشهرية والمحافظ.'),
        ('بياضات الشركات', 'بياضات الفنادق والعيادات والمطاعم بالوزن أو بالقطعة، مع فواتير شهرية.'), ('الفروع والمغسلة المركزية', 'نقل الطلبات بين الفروع والمغسلة المركزية مع حالة واضحة.')],
  caps=['طلبات اليوم في كل الفروع (تجريبي)', 'تطبيق العميل: الطلب جاهز وحجز التوصيل (تجريبي)', 'حضور الموظفين والمناوبات (تجريبي)'],
  faq=[('هل يستطيع العملاء الطلب من هواتفهم؟', 'نعم. يحجز العملاء الاستلام ويتابعون طلباتهم ويدفعون من تطبيق بسيط أو رابط واتساب.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي لنظام المغاسل والتنظيف الجاف.'))

# ---------------------------------------------------------------- car rental
P['car-rental'] = dict(
 hero=('carrental.jpg', 'carrental-ph.jpg'), og='carrental.jpg',
 shots=[('carrental.jpg', 0), ('carrental-ph.jpg', 1), ('rota.jpg', 2)],
 proof=None,
 needs_en=['Daily & weekly rentals', 'Monthly & corporate leasing', 'Fleet & maintenance', 'Booking website', 'Not sure yet'],
 needs_ar=['التأجير اليومي والأسبوعي', 'التأجير الشهري وللشركات', 'الأسطول والصيانة', 'موقع للحجز', 'لست متأكداً بعد'],
 en=dict(
  title='Car rental & fleet leasing management software, UAE | Global Link',
  desc='Bookings and contracts, check-out and return photos, traffic fines and Salik matched to contracts, fleet maintenance, deposits and invoicing for UAE car rental and leasing companies.',
  tag='Car rental & leasing', h1='Every car accounted for, <em>every fine charged back.</em>',
  lead='Bookings and rental contracts, check-out and return with photos on the phone, traffic fines and Salik matched to the right contract, fleet maintenance, deposits and invoicing, in one bilingual system for car rental and leasing companies.',
  offer=OFFER_EN,
  pain=[('Fines found months later', 'Traffic fines and Salik arrive long after the car is back, and nobody knows which customer had it.'),
        ('Damage disputes', 'Scratches nobody can prove were there before, because check-out photos are on someone\'s phone.'),
        ('Service dates missed', 'Cars stay on rent past their service and registration dates.')],
  mods=[('Bookings & contracts', 'Daily, weekly, monthly and corporate contracts with digital signature.'), ('Check-out & return', 'Photos from every angle, fuel and kilometres on the phone, compared at return.'),
        ('Fines & Salik', 'Fines and toll trips matched to the contract by date and plate, then charged.'), ('Fleet & maintenance', 'Service by kilometres or date, registration and insurance alerts, cost per car.'),
        ('Deposits & invoices', 'Deposits held and released, extensions and tax invoices with VAT.'), ('Booking website', 'A bilingual website where customers choose a car and send a booking.')],
  caps=['Fleet status across branches (sample)', 'Branch app: return check with photos (sample)', 'Branch staff attendance (sample)'],
  faq=[('Can corporate customers get one monthly invoice?', 'Yes. Company accounts get one invoice per month with every car, contract, fine and Salik trip listed.')],
  wa_text='Hello Global Link, I would like a demo of the car rental and leasing system.'),
 ar=dict(
  title='برنامج إدارة تأجير السيارات وتأجير الأساطيل في الإمارات | جلوبال لينك',
  desc='الحجوزات والعقود، وصور التسليم والاستلام، ومطابقة المخالفات المرورية وسالك مع العقود، وصيانة الأسطول، والتأمينات والفوترة لشركات تأجير السيارات في الإمارات.',
  tag='تأجير السيارات والأساطيل', h1='كل سيارة معروف مكانها، <em>وكل مخالفة محمّلة على صاحبها.</em>',
  lead='الحجوزات وعقود الإيجار، والتسليم والاستلام بالصور على الهاتف، ومطابقة المخالفات المرورية وسالك مع العقد الصحيح، وصيانة الأسطول، والتأمينات والفوترة، في نظام واحد ثنائي اللغة لشركات تأجير السيارات.',
  offer=OFFER_AR,
  pain=[('مخالفات تُكتشف بعد أشهر', 'المخالفات المرورية ورسوم سالك تصل بعد عودة السيارة بوقت طويل، ولا أحد يعرف أي عميل كانت معه.'),
        ('خلافات حول الأضرار', 'خدوش لا يمكن إثبات وجودها من قبل، لأن صور التسليم على هاتف أحد الموظفين.'),
        ('مواعيد صيانة فائتة', 'سيارات تبقى مؤجرة بعد مواعيد صيانتها وتجديد تسجيلها.')],
  mods=[('الحجوزات والعقود', 'عقود يومية وأسبوعية وشهرية وللشركات مع توقيع رقمي.'), ('التسليم والاستلام', 'صور من كل الزوايا والوقود والكيلومترات على الهاتف، تُقارن عند الإرجاع.'),
        ('المخالفات وسالك', 'تُطابق المخالفات ورحلات سالك مع العقد حسب التاريخ ورقم اللوحة، ثم تُحمَّل على العميل.'), ('الأسطول والصيانة', 'الصيانة حسب الكيلومترات أو التاريخ، وتنبيهات التسجيل والتأمين، والتكلفة لكل سيارة.'),
        ('التأمينات والفواتير', 'حجز التأمينات وإعادتها، والتمديدات والفواتير الضريبية.'), ('موقع الحجز', 'موقع ثنائي اللغة يختار فيه العميل السيارة ويرسل طلب الحجز.')],
  caps=['حالة الأسطول في كل الفروع (تجريبي)', 'تطبيق الفرع: فحص الإرجاع بالصور (تجريبي)', 'حضور موظفي الفروع (تجريبي)'],
  faq=[('هل يحصل عملاء الشركات على فاتورة شهرية واحدة؟', 'نعم. تحصل حسابات الشركات على فاتورة واحدة كل شهر تضم كل سيارة وعقد ومخالفة ورحلة سالك.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي لنظام تأجير السيارات.'))

ORDER = ['auto-garages', 'interior-fitout', 'events', 'security-services', 'laundry', 'car-rental']
