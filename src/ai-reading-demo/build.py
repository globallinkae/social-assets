#!/usr/bin/env python3
"""Build the AI document reading demo pages (EN + AR) into demo/.
Upload the demo/ folder to public_html/ai-demo/ on global-link.ae (only after Abrar's Go Ahead)."""
import os, json, shutil, urllib.parse
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/demo'
os.makedirs(OUT + '/img', exist_ok=True)
shutil.copy(D + '/../ads-month1/lp/img/logo.png', OUT + '/img/logo.png')

WA = '971505242292'
GA = 'G-LHDRMET5RN'

T = {
 'en': dict(
  dir='ltr', file='index.html', other='ar.html', other_lbl='العربية',
  title='Live demo: AI reads a handwritten timesheet | Global Link',
  desc='Upload a photo of a handwritten timesheet and watch AI fill the names, times and hours in seconds. HR and payroll systems for UAE companies.',
  wa='WhatsApp us', tag='Live demo · AI document reading',
  h1='Watch AI read a <em>handwritten timesheet.</em>',
  lead='Take a photo of a site timesheet, or pick one of our samples. The AI reads every line, checks the hours and flags anything a person should confirm.',
  up_h='Upload a timesheet', up_s='Photo, scan or PDF · up to 8 MB', up_btn='Choose file', up_cam='Take a photo',
  or_s='Or try a sample sheet', s1='Contracting site', s2='Cleaning staff', s3='Manpower supply',
  priv='Please use a sample or a test sheet. Your file is read and then deleted; we do not keep it. AI can make mistakes, so in the real system a person approves every flagged line before payroll.',
  empty_h='Results appear here', empty=['The sheet is read line by line', 'Hours are checked against in and out times', 'Long shifts and unclear handwriting are flagged'],
  reading='Reading the sheet…', done='Read in', sec='s',
  k_rows='Lines read', k_hours='Total hours', k_check='To check', k_time='Read in',
  h_doc='Document', h_site='Site / project', h_period='Period', h_break='Break',
  cols=['Date', 'Name', 'ID', 'Location', 'In', 'Out', 'Hours', 'Status'],
  st_ok='AI read', st_check='Check',
  why=dict(missing='Missing name or time', mismatch='Hours do not match in/out ({calc} h)', long='Over 10 hours, confirm overtime', unclear='Handwriting unclear'),
  preview='Sample result. Live AI reading switches on soon.',
  csv='Download CSV', again='Read another sheet', cta_wa='Get this for my company',
  flag_note='{n} line(s) flagged for a person to confirm', flag_none='Nothing flagged. Ready for approval.',
  next_h='In the full system', next_s='The demo shows the reading step. In your Global Link portal the same result flows straight into your records.',
  next=[('Approve with a PIN', 'Supervisors confirm flagged lines on their phone, with a full audit log.'), ('Payroll and WPS', 'Approved hours become overtime, payroll and the WPS salary file.'), ('Client sheets and invoices', 'Hours per site turn into client timesheets and invoices.'), ('Any document', 'Delivery notes, job cards, forms and receipts can be read the same way.')],
  cta_h='Want to see it with your own sheets?', cta_s='Send us one of your real timesheets on WhatsApp and we will show you the result in a 20-minute call.',
  wa_text='Hello Global Link, I tried the AI timesheet demo and would like to see it with our own sheets.',
  errs=dict(no_file='Please choose a photo, scan or PDF.', too_big='The file is larger than 8 MB.', type='Please upload a JPG, PNG, WEBP or PDF file.',
   not_ready='Live AI reading is being switched on. Please try one of the sample sheets for now.',
   rate_ip='You have read several sheets already. Please try again in an hour, or message us on WhatsApp for a full demo.',
   rate_day='The demo is very busy today. Please message us on WhatsApp and we will read your sheet for you.',
   ai_busy='The AI service is busy. Please try again in a minute.', ai_error='The AI could not read this file right now. Please try again or use a sample sheet.',
   ai_unclear='The AI could not read this file. Please try a clearer photo.', pdf_pages='Please upload a PDF of up to 5 pages.',
   too_big_ai='This picture is too large to read. Please send a smaller photo or a screenshot of the sheet.'),
  err='Something went wrong. Please try again.', foot='AI document reading by Global Link · Abu Dhabi, UAE', names='Names on the sample sheets are invented.'),
 'ar': dict(
  dir='rtl', file='ar.html', other='index.html', other_lbl='English',
  title='عرض مباشر: الذكاء الاصطناعي يقرأ كشف دوام مكتوباً بخط اليد | جلوبال لينك',
  desc='ارفع صورة كشف دوام مكتوب بخط اليد وشاهد الذكاء الاصطناعي يملأ الأسماء والأوقات والساعات خلال ثوانٍ. أنظمة موارد بشرية ورواتب للشركات في الإمارات.',
  wa='راسلنا على واتساب', tag='عرض مباشر · قراءة المستندات بالذكاء الاصطناعي',
  h1='شاهد الذكاء الاصطناعي يقرأ <em>كشف دوام مكتوباً بخط اليد.</em>',
  lead='صوّر كشف الدوام في الموقع أو اختر أحد النماذج لدينا. يقرأ الذكاء الاصطناعي كل سطر ويتحقق من الساعات وينبّه إلى ما يحتاج إلى تأكيد من أحد الموظفين.',
  up_h='ارفع كشف دوام', up_s='صورة أو مسح ضوئي أو PDF · حتى 8 ميجابايت', up_btn='اختر ملفاً', up_cam='التقط صورة',
  or_s='أو جرّب أحد النماذج', s1='موقع مقاولات', s2='عمال نظافة', s3='توريد عمالة',
  priv='يُرجى استخدام نموذج أو كشف تجريبي. يُقرأ ملفك ثم يُحذف ولا نحتفظ به. قد يخطئ الذكاء الاصطناعي، لذلك يعتمد موظف مسؤول في النظام الفعلي كل سطر عليه تنبيه قبل احتساب الرواتب.',
  empty_h='تظهر النتائج هنا', empty=['يُقرأ الكشف سطراً سطراً', 'تُطابَق الساعات مع وقتي الحضور والانصراف', 'يُنبَّه إلى المناوبات الطويلة والخط غير الواضح'],
  reading='جارٍ قراءة الكشف…', done='تمت القراءة في', sec='ث',
  k_rows='الأسطر المقروءة', k_hours='إجمالي الساعات', k_check='للمراجعة', k_time='مدة القراءة',
  h_doc='المستند', h_site='الموقع / المشروع', h_period='الفترة', h_break='الاستراحة',
  cols=['التاريخ', 'الاسم', 'الرقم', 'الموقع', 'الحضور', 'الانصراف', 'الساعات', 'الحالة'],
  st_ok='قرأه الذكاء الاصطناعي', st_check='للمراجعة',
  why=dict(missing='الاسم أو الوقت غير موجود', mismatch='الساعات لا تطابق الحضور والانصراف ({calc} س)', long='أكثر من 10 ساعات، يُرجى تأكيد العمل الإضافي', unclear='الخط غير واضح'),
  preview='نتيجة نموذجية. تُفعَّل القراءة المباشرة بالذكاء الاصطناعي قريباً.',
  csv='تنزيل CSV', again='اقرأ كشفاً آخر', cta_wa='أريد هذا لشركتي',
  flag_note='{n} سطر عليه تنبيه بانتظار تأكيد موظف', flag_none='لا توجد تنبيهات. جاهز للاعتماد.',
  next_h='في النظام الكامل', next_s='يعرض هذا النموذج خطوة القراءة فقط. في بوابة جلوبال لينك الخاصة بك تنتقل النتيجة نفسها مباشرة إلى سجلاتك.',
  next=[('اعتماد برمز PIN', 'يؤكد المشرفون الأسطر التي عليها تنبيه من هواتفهم مع سجل تدقيق كامل.'), ('الرواتب ونظام حماية الأجور', 'تتحول الساعات المعتمدة إلى عمل إضافي ورواتب وملف حماية الأجور (WPS).'), ('كشوف العملاء والفواتير', 'تتحول ساعات كل موقع إلى كشوف دوام للعملاء وفواتير.'), ('أي مستند', 'يمكن قراءة مذكرات التسليم وبطاقات العمل والنماذج وإيصالات الدفع بالطريقة نفسها.')],
  cta_h='هل تريد تجربته على كشوفك الخاصة؟', cta_s='أرسل لنا أحد كشوف الدوام الفعلية لديك على واتساب وسنعرض لك النتيجة في مكالمة مدتها 20 دقيقة.',
  wa_text='مرحباً جلوبال لينك، جرّبت عرض قراءة كشوف الدوام بالذكاء الاصطناعي وأود رؤيته على كشوفنا.',
  errs=dict(no_file='يُرجى اختيار صورة أو مسح ضوئي أو ملف PDF.', too_big='حجم الملف أكبر من 8 ميجابايت.', type='يُرجى رفع ملف بصيغة JPG أو PNG أو WEBP أو PDF.',
   not_ready='يجري الآن تفعيل القراءة المباشرة بالذكاء الاصطناعي. يُرجى تجربة أحد النماذج حالياً.',
   rate_ip='لقد قرأت عدة كشوف بالفعل. يُرجى المحاولة بعد ساعة، أو راسلنا على واتساب لعرض كامل.',
   rate_day='العرض مزدحم جداً اليوم. راسلنا على واتساب وسنقرأ الكشف لك.',
   ai_busy='خدمة الذكاء الاصطناعي مشغولة الآن. يُرجى المحاولة بعد دقيقة.', ai_error='تعذّرت قراءة هذا الملف الآن. يُرجى المحاولة مرة أخرى أو تجربة أحد النماذج.',
   ai_unclear='تعذّرت قراءة هذا الملف. يُرجى تجربة صورة أوضح.', pdf_pages='يُرجى رفع ملف PDF من 5 صفحات كحد أقصى.',
   too_big_ai='الصورة كبيرة جداً للقراءة. يُرجى إرسال صورة أصغر أو لقطة شاشة للكشف.'),
  err='حدث خطأ. يُرجى المحاولة مرة أخرى.', foot='قراءة المستندات بالذكاء الاصطناعي من جلوبال لينك · أبوظبي، الإمارات', names='الأسماء في النماذج من نسج الخيال.'),
}

WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7c-2 0-4-.5-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8.9 3.9.8a3.2 3.2 0 0 0 2.1-1.5 2.6 2.6 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.4z"/></svg>'
UP_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 16V4m0 0-4 4m4-4 4 4M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/></svg>'

def build(lang):
    t = T[lang]; wa = f"https://wa.me/{WA}?text=" + urllib.parse.quote(t['wa_text'])
    samples = ''.join(f'<button type="button" class="smp" data-src="samples/ts-{i}.jpg"><img src="samples/ts-{i}-thumb.jpg" alt="" loading="lazy"><span>{t["s" + str(i)]}</span></button>' for i in (1, 2, 3))
    empty = ''.join(f'<li>{x}</li>' for x in t['empty'])
    nxt = ''.join(f'<div class="card"><div class="num">{i+1}</div><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(t['next']))
    js_t = {k: t[k] for k in ['reading', 'done', 'sec', 'cols', 'st_ok', 'st_check', 'why', 'preview', 'flag_note', 'flag_none', 'err', 'errs', 'h_doc', 'h_site', 'h_period', 'h_break', 'k_rows', 'k_hours', 'k_check', 'k_time']}
    return f"""<!doctype html>
<html lang="{lang}" dir="{t['dir']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title><meta name="description" content="{t['desc']}"><meta name="robots" content="index,follow">
<link rel="alternate" hreflang="en" href="https://global-link.ae/ai-demo/"><link rel="alternate" hreflang="ar" href="https://global-link.ae/ai-demo/ar.html">
<meta property="og:title" content="{t['title']}"><meta property="og:description" content="{t['desc']}"><meta property="og:image" content="https://global-link.ae/ai-demo/samples/ts-1.jpg">
<link rel="icon" href="img/logo.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="app.css?v=1.1">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA}');</script>
</head><body>
<header class="top"><div class="w"><a class="brand" href="https://global-link.ae/"><img src="img/logo.png" alt="">Global Link</a>
<nav><a class="lang" href="{t['other']}">{t['other_lbl']}</a><a class="btn wa sm" data-wa href="{wa}" target="_blank" rel="noopener">{WA_SVG}{t['wa']}</a></nav></div></header>
<section class="hero"><div class="w"><span class="tag">{t['tag']}</span><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p></div></section>
<section class="demo"><div class="w grid">
 <div class="panel in">
  <label class="drop" id="drop"><input type="file" id="file" accept="image/jpeg,image/png,image/webp,application/pdf" hidden>
   <span class="ic">{UP_SVG}</span><b>{t['up_h']}</b><small>{t['up_s']}</small>
   <span class="row"><span class="btn pr sm">{t['up_btn']}</span><span class="btn ol sm" id="cam">{t['up_cam']}</span></span></label>
  <input type="file" id="camfile" accept="image/*" capture="environment" hidden>
  <p class="or">{t['or_s']}</p><div class="smps">{samples}</div>
  <p class="priv">{t['priv']} {t['names']}</p>
 </div>
 <div class="panel out" id="out" aria-live="polite">
  <div class="empty" id="empty"><h3>{t['empty_h']}</h3><ul class="ck">{empty}</ul></div>
  <div class="work" id="work" hidden>
   <div class="pv"><div class="pvimg" id="pv"></div><div class="scan" id="scan"></div></div>
   <div class="res"><div class="stat" id="stat"></div><div class="hdr" id="hdr"></div><div class="kpis" id="kpis"></div>
    <div class="tbl"><table id="tbl"></table></div><p class="fl" id="fl"></p>
    <div class="acts" id="acts" hidden><button type="button" class="btn ol sm" id="csv">{t['csv']}</button><button type="button" class="btn ol sm" id="again">{t['again']}</button><a class="btn wa sm" data-wa href="{wa}" target="_blank" rel="noopener">{WA_SVG}{t['cta_wa']}</a></div>
   </div>
  </div>
 </div>
</div></section>
<section class="alt"><div class="w"><h2>{t['next_h']}</h2><p class="sub">{t['next_s']}</p><div class="g4">{nxt}</div></div></section>
<section class="cta"><div class="w"><div class="band"><div><h2>{t['cta_h']}</h2><p>{t['cta_s']}</p></div><a class="btn wa" data-wa href="{wa}" target="_blank" rel="noopener">{WA_SVG}{t['wa']}</a></div></div></section>
<footer><div class="w"><span>© 2026 Global Link · global-link.ae</span><span>{t['foot']}</span></div></footer>
<a class="float" data-wa href="{wa}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_SVG}</a>
<script>window.T={json.dumps(js_t, ensure_ascii=False)};</script>
<script src="app.js?v=1.1"></script>
</body></html>"""

for lang in T:
    open(f"{OUT}/{T[lang]['file']}", 'w').write(build(lang))
print('built', os.listdir(OUT))
