# -*- coding: utf-8 -*-
"""Website demo set — content part F (v2.5, 28 Dec 2026, phase 2 item 20cz): accounting & tax firm (EN + AR).
The company, address, phone numbers and figures are FICTIONAL. No licence, registration or accreditation claims
(the firm prepares books and schedules FOR the client's auditor; it does not claim to be an audit firm or a registered
tax agent). Photos = AI-generated (Global Link Image Library), already in img/ and not used by any other demo site:
finance-0053 (hero, team at a table), finance-0018, finance-0024, finance-0067, finance-0012, familyoffice-0004 —
business wear, no national dress, hazy generic skylines. Left out: finance-0008 / 0009 and familyoffice-0008 / 0010 /
0011 / 0012 / 0032 (recognisable Dubai towers or marina in the window), familyoffice-0002 (tower close to a landmark)."""

ACCOUNTING = {
 'slug': 'quillmark-accounting', 'industry': ('Accounting & tax', 'محاسبة وضرائب'),
 'theme': dict(bg='#F7F6F1', surface='#FFFFFF', ink='#14221D', muted='#56635D', primary='#1F5B4A', primary_ink='#FFFFFF',
               accent='#C49A45', accent_text='#7D5B17', soft='#E7EFEA', soft2='#F5ECD9', line='#DFE4DD', dark='#14221D', radius='8px',
               head_en="'Lora'", body_en="'Manrope'", head_ar="'Amiri'", body_ar="'IBM Plex Sans Arabic'",
               head_weight='700', hero='full-left', upper=False),
 'fonts': [('Lora', 'lora', [500, 700], ['latin']), ('Manrope', 'manrope', [400, 600, 800], ['latin']),
           ('Amiri', 'amiri', [400, 700], ['arabic']), ('IBM Plex Sans Arabic', 'ibm-plex-sans-arabic', [400, 600, 700], ['arabic'])],
 'img': {'hero': 'finance-0053.jpg', 'team': 'finance-0018.jpg', 'tax': 'finance-0024.jpg', 'books': 'finance-0067.jpg',
         'meet': 'finance-0012.jpg', 'office': 'familyoffice-0004.jpg'},
 'icon': 'calc',
 'en': {
  'name': 'Quillmark Accounting & Tax', 'logo_sub': 'Accounting · Tax · Payroll',
  'nav': ['Home', 'Services', 'About us', 'Contact'],
  'title': 'Quillmark Accounting & Tax · Bookkeeping, VAT and payroll in Abu Dhabi',
  'desc': 'Monthly bookkeeping, VAT and corporate tax filing support, payroll and year-end accounts for small and growing companies in Abu Dhabi.',
  'home': {
   'kicker': 'Accounting firm · Abu Dhabi',
   'h1': 'Clear books, on-time filings and a team you can call',
   'lead': 'Monthly bookkeeping, VAT and corporate tax support, payroll and year-end accounts for small and growing companies — so you always know where your business stands.',
   'cta1': 'Book a free consultation', 'cta2': 'Our services',
   'facts': [('Monthly reports', 'Profit, cash and VAT at a glance'), ('Fixed monthly fee', 'Agreed in writing'), ('One named accountant', 'Who knows your business'), ('English & Arabic', 'Reports and meetings')],
   'intro_h': 'How we help', 'intro_p': 'The finance work every company needs, done properly every month.',
   'cards': [('Bookkeeping & accounts', 'Sales, purchases, bank and petty cash recorded and reconciled every month.', 'books'),
             ('VAT & corporate tax', 'Registration, returns and records kept ready for any query.', 'tax'),
             ('Advice when it matters', 'Budgets, cash flow and a clear answer before big decisions.', 'meet')],
   'split_h': 'Your monthly finance team, without the overhead', 'split_p': 'Send us your invoices, receipts and bank statements each month. We record everything, reconcile your accounts and send a short report you can read in five minutes.',
   'split_list': ['Secure upload for invoices and receipts', 'Bank and supplier accounts reconciled', 'VAT figures ready before each return is due', 'A short call each month to go through the numbers'], 'split_img': 'team',
   'gallery': ['office', 'team', 'books', 'meet'],
   'band_h': 'Not sure what your company needs?', 'band_p': 'Tell us about your business and we will suggest the right monthly package.', 'band_cta': 'Talk to an accountant'},
  'special': {
   'h1': 'Services', 'lead': 'Choose one service or a monthly package. Every engagement starts with a free consultation and a fixed fee in writing.',
   'items': [
    {'t': 'Bookkeeping & monthly accounts', 'meta': 'For companies of every size', 'd': 'Sales and purchase invoices, bank, cash and petty cash recorded in your accounting software, accounts reconciled and a monthly profit and loss, balance sheet and cash report.', 'img': 'books', 'tags': ['Monthly reports', 'Cloud software', 'Catch-up work']},
    {'t': 'VAT & corporate tax', 'meta': 'Registration, returns and records', 'd': 'VAT and corporate tax registration, VAT returns prepared from your books, corporate tax calculations at year-end and records kept ready for any query from the authority.', 'img': 'tax', 'tags': ['VAT returns', 'Corporate tax', 'Records ready']},
    {'t': 'Year-end accounts & audit support', 'meta': 'Ready for your auditor', 'd': 'Year-end closing, financial statements and the schedules your auditor asks for, prepared from clean monthly books so the audit runs smoothly.', 'img': 'team', 'tags': ['Financial statements', 'Audit schedules', 'Year-end closing']},
    {'t': 'Payroll & advisory', 'meta': 'Monthly payroll and CFO support', 'd': 'Monthly salaries, payslips and end-of-service calculations, plus budgets, cash-flow forecasts and a review meeting with the owner every quarter.', 'img': 'meet', 'tags': ['Payslips', 'End of service', 'Cash-flow forecasts']}],
   'extra_h': 'Every client gets', 'extra': ['One named accountant', 'A fixed monthly fee in writing', 'Monthly report in English or Arabic', 'Reminders before every filing date']},
  'about': {
   'h1': 'About Quillmark', 'lead': 'Accountants for owners who want clear numbers.',
   'story': ['Quillmark started by keeping the books for a handful of local trading companies and grew into a full accounting and tax practice for small and growing businesses.',
             'We work the same way for every client: clean books every month, filings prepared before they are due, and plain answers to the owner\'s questions.'],
   'img': 'office',
   'values': [('Accuracy first', 'Every account reconciled, every month.'), ('Always on time', 'Filings prepared well before their due dates.'), ('Plain answers', 'Reports and advice without jargon, in English or Arabic.')],
   'steps': [('Free consultation', 'We learn how your business works.'), ('Fixed proposal', 'Scope and monthly fee in writing.'), ('Set-up', 'Software, bank feeds and opening balances.'), ('Monthly reports', 'Books, filings and a short review call.')]},
  'contact': {'h1': 'Contact us', 'lead': 'Tell us about your company and what you need. An accountant replies the same working day to arrange a free consultation.',
   'address': 'Office 704, Building 9, Electra Street, Abu Dhabi', 'hours': [('Monday – Thursday', '8:30 – 17:30'), ('Friday', '8:30 – 12:30'), ('Saturday', 'By appointment'), ('Sunday', 'Closed')],
   'topics': ['Bookkeeping', 'VAT or corporate tax', 'Year-end accounts', 'Payroll', 'Other question']},
 },
 'ar': {
  'name': 'كويلمارك للمحاسبة والضرائب', 'logo_sub': 'محاسبة · ضرائب · رواتب',
  'nav': ['الرئيسية', 'الخدمات', 'من نحن', 'تواصل معنا'],
  'title': 'كويلمارك للمحاسبة والضرائب · مسك الدفاتر وضريبة القيمة المضافة والرواتب في أبوظبي',
  'desc': 'مسك دفاتر شهري ودعم في إقرارات ضريبة القيمة المضافة وضريبة الشركات والرواتب والحسابات الختامية للشركات الصغيرة والنامية في أبوظبي.',
  'home': {
   'kicker': 'مكتب محاسبة · أبوظبي',
   'h1': 'دفاتر واضحة وإقرارات في موعدها وفريق تتواصل معه متى احتجت',
   'lead': 'مسك دفاتر شهري ودعم في ضريبة القيمة المضافة وضريبة الشركات والرواتب والحسابات الختامية للشركات الصغيرة والنامية، لتعرف دائماً أين يقف عملك.',
   'cta1': 'احجز استشارة مجانية', 'cta2': 'خدماتنا',
   'facts': [('تقارير شهرية', 'الأرباح والسيولة والضريبة في لمحة'), ('رسوم شهرية ثابتة', 'متفق عليها كتابياً'), ('محاسب مسؤول باسمه', 'يعرف تفاصيل عملك'), ('العربية والإنجليزية', 'في التقارير والاجتماعات')],
   'intro_h': 'كيف نساعدك', 'intro_p': 'الأعمال المالية التي تحتاجها كل شركة، تُنجز بإتقان كل شهر.',
   'cards': [('مسك الدفاتر والحسابات', 'تسجيل المبيعات والمشتريات والبنك والمصروفات النثرية ومطابقتها كل شهر.', 'books'),
             ('ضريبة القيمة المضافة وضريبة الشركات', 'التسجيل والإقرارات وسجلات جاهزة لأي استفسار.', 'tax'),
             ('مشورة عند الحاجة', 'الموازنات والتدفق النقدي وإجابة واضحة قبل القرارات الكبيرة.', 'meet')],
   'split_h': 'فريقك المالي الشهري، دون تكاليف التوظيف', 'split_p': 'أرسل إلينا فواتيرك وإيصالاتك وكشوف حسابك البنكي كل شهر. نسجّل كل شيء ونطابق حساباتك ونرسل إليك تقريراً قصيراً تقرؤه في خمس دقائق.',
   'split_list': ['رفع آمن للفواتير والإيصالات', 'مطابقة حسابات البنك والموردين', 'أرقام الضريبة جاهزة قبل موعد كل إقرار', 'مكالمة قصيرة كل شهر لمراجعة الأرقام'], 'split_img': 'team',
   'gallery': ['office', 'team', 'books', 'meet'],
   'band_h': 'لست متأكداً مما تحتاجه شركتك؟', 'band_p': 'أخبرنا عن عملك وسنقترح عليك الباقة الشهرية المناسبة.', 'band_cta': 'تحدّث مع محاسب'},
  'special': {
   'h1': 'الخدمات', 'lead': 'اختر خدمة واحدة أو باقة شهرية. يبدأ كل تعاقد باستشارة مجانية ورسوم ثابتة مكتوبة.',
   'items': [
    {'t': 'مسك الدفاتر والحسابات الشهرية', 'meta': 'للشركات بمختلف أحجامها', 'd': 'تسجيل فواتير المبيعات والمشتريات والبنك والنقد والمصروفات النثرية في برنامجك المحاسبي، ومطابقة الحسابات، وقائمة دخل وميزانية وتقرير سيولة كل شهر.', 'img': 'books', 'tags': ['تقارير شهرية', 'برامج سحابية', 'استكمال الدفاتر المتأخرة']},
    {'t': 'ضريبة القيمة المضافة وضريبة الشركات', 'meta': 'التسجيل والإقرارات والسجلات', 'd': 'التسجيل في ضريبة القيمة المضافة وضريبة الشركات، وإعداد إقرارات ضريبة القيمة المضافة من دفاترك، وحساب ضريبة الشركات في نهاية السنة، وسجلات جاهزة لأي استفسار من الجهة المختصة.', 'img': 'tax', 'tags': ['إقرارات ضريبة القيمة المضافة', 'ضريبة الشركات', 'سجلات جاهزة']},
    {'t': 'الحسابات الختامية ودعم التدقيق', 'meta': 'جاهزة لمدقق حساباتك', 'd': 'إقفال نهاية السنة والقوائم المالية والجداول التي يطلبها مدقق حساباتك، تُعدّ من دفاتر شهرية منظّمة ليسير التدقيق بسلاسة.', 'img': 'team', 'tags': ['القوائم المالية', 'جداول التدقيق', 'إقفال نهاية السنة']},
    {'t': 'الرواتب والاستشارات', 'meta': 'رواتب شهرية ودعم مالي للإدارة', 'd': 'الرواتب الشهرية وكشوف الرواتب وحساب مكافأة نهاية الخدمة، إلى جانب الموازنات وتوقعات التدفق النقدي واجتماع مراجعة مع صاحب العمل كل ربع سنة.', 'img': 'meet', 'tags': ['كشوف الرواتب', 'مكافأة نهاية الخدمة', 'توقعات التدفق النقدي']}],
   'extra_h': 'يحصل كل عميل على', 'extra': ['محاسب مسؤول باسمه', 'رسوم شهرية ثابتة مكتوبة', 'تقرير شهري بالعربية أو الإنجليزية', 'تذكير قبل كل موعد إقرار']},
  'about': {
   'h1': 'عن كويلمارك', 'lead': 'محاسبون لأصحاب الأعمال الذين يريدون أرقاماً واضحة.',
   'story': ['بدأت كويلمارك بمسك دفاتر عدد من الشركات التجارية المحلية، ثم نمت لتصبح مكتباً متكاملاً للمحاسبة والضرائب يخدم الشركات الصغيرة والنامية.',
             'نعمل بالطريقة نفسها مع كل عميل: دفاتر منظّمة كل شهر، وإقرارات تُعدّ قبل مواعيدها، وإجابات واضحة على أسئلة صاحب العمل.'],
   'img': 'office',
   'values': [('الدقة أولاً', 'مطابقة كل حساب، كل شهر.'), ('في الموعد دائماً', 'إعداد الإقرارات قبل مواعيدها بوقت كافٍ.'), ('إجابات واضحة', 'تقارير ومشورة دون مصطلحات معقّدة، بالعربية أو الإنجليزية.')],
   'steps': [('استشارة مجانية', 'نتعرّف على طريقة عمل شركتك.'), ('عرض ثابت', 'نطاق العمل والرسوم الشهرية كتابياً.'), ('التجهيز', 'البرنامج وربط البنك والأرصدة الافتتاحية.'), ('تقارير شهرية', 'الدفاتر والإقرارات ومكالمة مراجعة قصيرة.')]},
  'contact': {'h1': 'تواصل معنا', 'lead': 'أخبرنا عن شركتك وما تحتاجه، ويردّ عليك أحد محاسبينا في يوم العمل نفسه لترتيب استشارة مجانية.',
   'address': 'مكتب 704، مبنى 9، شارع إلكترا، أبوظبي', 'hours': [('الإثنين – الخميس', '8:30 – 17:30'), ('الجمعة', '8:30 – 12:30'), ('السبت', 'بموعد مسبق'), ('الأحد', 'مغلق')],
   'topics': ['مسك الدفاتر', 'ضريبة القيمة المضافة أو ضريبة الشركات', 'الحسابات الختامية', 'الرواتب', 'سؤال آخر']},
 },
}
