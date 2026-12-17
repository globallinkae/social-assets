# -*- coding: utf-8 -*-
"""Copy for industry landing page SET 6 (equipment & crane rental, English + Arabic) — priority P2, 17 Dec 2026.
Features from the HR / payroll portal v2.11-2.14 (crane timesheets read by AI, standard day / overtime / Friday /
public holiday / breakdown rules, operator overtime, handover & return custody record), described in plain words.
Same rules as sets 1-5 (../industry-lp/content.py, whose COMMON blocks are reused): no client named, sample screens
only (invented company), no prices (systems = fixed quote after the demo). Arabic brand spelling: جلوبال لينك.
Arabic wording follows the 20u-20al glossary («(نموذج)», «إكسل», «جداول الدوام» on the landing pages)."""
import importlib.util, os
_spec = importlib.util.spec_from_file_location('c1', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'industry-lp', 'content.py'))
_c1 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_c1)
COMMON = _c1.COMMON
OFFER_EN = 'Business systems trusted across the UAE and Saudi Arabia'
OFFER_AR = 'أنظمة أعمال موثوقة في الإمارات والسعودية'

P = {}
P['equipment-rental'] = dict(
 hero=('crane-ts.jpg', 'custody-ph.jpg'), og='crane-ts.jpg',
 shots=[('crane-ts.jpg', 0), ('custody-ph.jpg', 1), ('rental-inv.jpg', 2)],
 proof=None,
 needs_en=['AI timesheet reading & rental invoices', 'Handover & custody records', 'Operator payroll & overtime', 'Company website', 'Not sure yet'],
 needs_ar=['قراءة جداول الدوام بالذكاء الاصطناعي وفواتير التأجير', 'سجلات التسليم والعهدة', 'رواتب المشغّلين والعمل الإضافي', 'موقع الشركة', 'لست متأكداً بعد'],
 en=dict(
  title='Crane & equipment rental software, UAE | Global Link',
  desc='AI reads crane and equipment timesheets, applies overtime, Friday, holiday and breakdown rules, builds monthly rental invoices and records every handover with photos and signatures.',
  tag='Equipment & crane rental', h1='Every crane hour billed, <em>every handover on record.</em>',
  lead='AI reads your signed crane and equipment timesheets, applies each contract’s standard day, overtime, Friday, public holiday and breakdown rules, and builds the monthly rental invoice and the operator’s overtime. Handovers and returns are recorded on the phone with photos, signatures and location.',
  offer=OFFER_EN,
  pain=[('Timesheets typed by hand', 'Crane and equipment timesheets come back as signed paper or Word files, and someone types every day into Excel.'),
        ('Overtime and Fridays under-billed', 'Hours above the standard day, Fridays and holidays are easy to miss, and breakdown days are argued over at month end.'),
        ('No proof at handover', 'Old damage, missing items or the hour meter reading are disputed because nobody recorded them when the machine went out.')],
  mods=[('AI timesheet reading', 'Signed crane and equipment timesheets (PDF or Word) are read by AI. Anything unclear is flagged for a person to confirm.'),
        ('Rental rules per contract', 'A standard day, overtime above it, Friday and public holiday rates, and breakdown days that are not charged.'),
        ('Monthly rental invoices', 'Invoices built from the approved hours, every line shown, with VAT.'),
        ('Operator overtime', 'The operator gets the overtime that matches the billed hours, straight into payroll.'),
        ('Handover & return', 'Photos, existing damage, items handed over, hour meter, a bilingual custody letter, operator signature with thumb impression and photo, supervisor PIN and a witness.'),
        ('Proof that holds', 'Location and time on every handover, and a numbered PDF with a QR code to check it is genuine.')],
  caps=['Crane timesheet read by AI (sample)', 'Handover and custody record on the phone (sample)', 'Monthly rental invoice with overtime and breakdown days (sample)'],
  faq=[('Can we use our own rental terms?', 'Yes. The standard day, overtime, Friday and holiday rates and the breakdown rules are set per contract, and the operator’s overtime follows the same hours.')],
  wa_text='Hello Global Link, I would like a demo of the system for equipment and crane rental.'),
 ar=dict(
  title='برنامج تأجير الرافعات والمعدات في الإمارات | جلوبال لينك',
  desc='يقرأ الذكاء الاصطناعي جداول دوام الرافعات والمعدات، ويطبّق قواعد العمل الإضافي والجمعة والعطل وأيام الأعطال، ويُعدّ فواتير التأجير الشهرية ويوثّق كل تسليم بالصور والتواقيع.',
  tag='تأجير المعدات والرافعات', h1='كل ساعة رافعة مفوترة، <em>وكل تسليم موثَّق.</em>',
  lead='يقرأ الذكاء الاصطناعي جداول دوام الرافعات والمعدات الموقّعة، ويطبّق شروط كل عقد من اليوم القياسي والعمل الإضافي والجمعة والعطل الرسمية وأيام الأعطال، ثم يُعدّ فاتورة التأجير الشهرية والعمل الإضافي للمشغّل. ويُوثَّق التسليم والإرجاع على الهاتف بالصور والتواقيع والموقع الجغرافي.',
  offer=OFFER_AR,
  pain=[('جداول دوام تُدخَل يدوياً', 'تعود جداول دوام الرافعات والمعدات ورقاً موقّعاً أو ملفات وورد، فيُدخل أحد الموظفين كل يوم منها في إكسل.'),
        ('عمل إضافي وأيام جمعة لا تُفوتَر كاملة', 'يسهل أن تفوت الساعات التي تتجاوز اليوم القياسي وأيام الجمعة والعطل، ويُختلف على أيام الأعطال في نهاية الشهر.'),
        ('لا إثبات عند التسليم', 'يُختلف على الأضرار القديمة أو القطع الناقصة أو قراءة عدّاد الساعات، لأن أحداً لم يسجّلها عند خروج المعدة.')],
  mods=[('قراءة جداول الدوام بالذكاء الاصطناعي', 'تُقرأ جداول دوام الرافعات والمعدات الموقّعة (PDF أو وورد) بالذكاء الاصطناعي، وأي إدخال غير واضح يُميَّز ليؤكده شخص.'),
        ('شروط التأجير لكل عقد', 'اليوم القياسي، والعمل الإضافي بعده، وأسعار الجمعة والعطل الرسمية، وأيام الأعطال التي لا تُحتسب.'),
        ('فواتير تأجير شهرية', 'فواتير تُعدّ من الساعات المعتمدة، يظهر فيها كل بند، شاملة ضريبة القيمة المضافة.'),
        ('العمل الإضافي للمشغّل', 'يحصل المشغّل على العمل الإضافي المطابق للساعات المفوترة، مباشرة في الرواتب.'),
        ('التسليم والإرجاع', 'الصور والأضرار الموجودة مسبقاً والقطع المسلَّمة وعدّاد الساعات، وخطاب عهدة بلغتين، وتوقيع المشغّل مع بصمة الإبهام وصورته، ورمز PIN للمشرف وشاهد.'),
        ('إثبات يُعتمد عليه', 'الموقع الجغرافي والوقت في كل تسليم، وملف PDF مرقّم برمز QR للتحقق من صحته.')],
  caps=['جدول دوام رافعة قرأه الذكاء الاصطناعي (نموذج)', 'سجل التسليم والعهدة على الهاتف (نموذج)', 'فاتورة تأجير شهرية بالعمل الإضافي وأيام الأعطال (نموذج)'],
  faq=[('هل يمكن استخدام شروط التأجير الخاصة بنا؟', 'نعم. تُضبط مدة اليوم القياسي وأسعار العمل الإضافي والجمعة والعطل وقواعد أيام الأعطال لكل عقد، ويتبع العمل الإضافي للمشغّل الساعات نفسها.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي للنظام الخاص بتأجير المعدات والرافعات.'))

ORDER = ['equipment-rental']
