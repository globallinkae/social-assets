#!/usr/bin/env python3
"""Ad copy for month 1. Checks Google RSA limits (headline <=30, description <=90) and writes ads/Global-Link-Ad-Copy-Month1.md"""
import os
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, 'Global-Link-Ad-Copy-Month1.md')  # 15 Dec: was D/../ (outside this folder)
URL = 'https://global-link.ae/lp/'
G = {
 'Campaign 1 · Websites (Search) · AED 1,500/month (~50/day)': dict(
  url=URL + 'websites.html?utm_source=google&utm_medium=cpc&utm_campaign=websites',
  url_ar=URL + 'websites-ar.html?utm_source=google&utm_medium=cpc&utm_campaign=websites-ar',
  h=['Website Design Abu Dhabi', 'Arabic & English Websites', 'Live In About Two Weeks', 'One-Page Sites From AED 2,500',
     'First Year Of Updates Free', 'Fast On Every Phone', 'Get A Free Quote Today', 'Business Websites UAE', 'Enquiries To Your WhatsApp',
     'Proper Right-To-Left Arabic', 'Trusted Across The UAE', 'Websites By Global Link', 'Look Established Online', 'Al Ain & Abu Dhabi Websites', 'Chat With Us On WhatsApp'],
  d=['Bilingual business websites, fast on every phone. Designed, built and live in ~2 weeks.',
     'One-page websites from AED 2,500. First year of updates free. Ask for a fixed quote.',
     'Proper Arabic, enquiry forms to your inbox and WhatsApp, Google Maps profile set up.',
     'Shopping centres, consultancies and tech brands trust Global Link. Get your free quote.'],
  h_ar=['تصميم مواقع في أبوظبي', 'مواقع بالعربية والإنجليزية', 'جاهز خلال أسبوعين تقريباً', 'موقع صفحة واحدة من 2500 درهم',
        'تحديثات مجانية للسنة الأولى', 'سريع على كل الهواتف', 'اطلب عرض سعر مجاني', 'مواقع شركات في الإمارات', 'الاستفسارات على واتساب', 'عربية سليمة من اليمين لليسار',
        'موثوق في الإمارات', 'مواقع من جلوبال لينك', 'تواصل معنا على واتساب', 'مواقع في العين وأبوظبي', 'حضور احترافي لشركتك'],
  d_ar=['مواقع شركات بلغتين، سريعة على كل الهواتف. تصميم وبناء وإطلاق خلال أسبوعين تقريباً.',
        'موقع صفحة واحدة من 2,500 درهم، وتحديثات مجانية للسنة الأولى. اطلب عرض سعر ثابت.',
        'عربية سليمة، ونماذج استفسار تصل إلى بريدك وواتساب، وإعداد ملفك على خرائط جوجل.',
        'مراكز تسوق وشركات استشارات وعلامات تقنية تثق بجلوبال لينك. اطلب عرض سعر مجاني.'],
  kw=['[website design abu dhabi]', '"website design abu dhabi"', '"web design company abu dhabi"', '"website design al ain"', '"website developer uae"',
      '"arabic english website"', '"bilingual website uae"', '"company website design uae"', '"business website uae"', '"website redesign uae"',
      '"تصميم مواقع ابوظبي"', '"تصميم موقع الكتروني"', '"شركة تصميم مواقع"', '"تصميم مواقع العين"'],
  neg=['free', 'course', 'training', 'jobs', 'job', 'salary', 'internship', 'template', 'wordpress theme', 'wix', 'godaddy', 'squarespace', 'how to', 'tutorial', 'freelance jobs', 'cv', 'pdf']),
 'Campaign 2 · AI document reading + HR & payroll (Search) · AED 1,000/month (~33/day)': dict(
  url=URL + 'ai-payroll.html?utm_source=google&utm_medium=cpc&utm_campaign=ai-payroll',
  url_ar=URL + 'ai-payroll-ar.html?utm_source=google&utm_medium=cpc&utm_campaign=ai-payroll-ar',
  h=['Stop Typing Timesheets', 'AI Reads Handwritten Sheets', 'Timesheets To Payroll Fast', 'Payroll Software UAE', 'WPS Payroll In One Click',
     'HR & Payroll For Site Teams', 'Request A Free Online Demo', 'Unclear Entries Flagged', 'Payslips In English & Arabic', 'Client Timesheets Automatic',
     'For Manpower & Contracting', 'Send Us A Sheet, See Result', 'Phone Check-In At Site', 'Built For UAE Companies', 'Global Link HR & Payroll'],
  d=['Upload photos of handwritten timesheets. AI fills timesheets, client sheets and payroll.',
     'Every page is checked against the total written on the sheet. In daily use in the UAE.',
     'Unclear entries are flagged for a person to check. Approved hours go straight to payroll.',
     'Phone check-in, WPS SIF file, bilingual payslips with PIN approval. English and Arabic.'],
  h_ar=['توقف عن إدخال جداول الدوام', 'الذكاء الاصطناعي يقرأ خط اليد', 'من جدول الدوام إلى الرواتب', 'برنامج رواتب في الإمارات', 'ملف نظام حماية الأجور بنقرة',
        'رواتب لفرق مواقع العمل', 'اطلب عرضاً توضيحياً مجانياً', 'تمييز الإدخالات غير الواضحة', 'قسائم رواتب بلغتين', 'كشوف العملاء تلقائياً',
        'لشركات العمالة والمقاولات', 'أرسل جدولاً وشاهد النتيجة', 'تسجيل الحضور بالهاتف', 'مصمم لشركات الإمارات', 'نظام رواتب جلوبال لينك'],
  d_ar=['ارفع صور جداول الدوام المكتوبة بخط اليد، فيعبّئ الذكاء الاصطناعي الدوام والرواتب.',
        'تُطابَق كل صفحة مع المجموع المكتوب عليها. يُستخدم يومياً في الإمارات.',
        'الإدخالات غير الواضحة تُميَّز ليراجعها شخص، والساعات المعتمدة تذهب مباشرة إلى الرواتب.',
        'تسجيل الحضور بالهاتف، وملف SIF لنظام حماية الأجور، وقسائم بلغتين تُعتمد برمز PIN.'],
  kw=['"timesheet software uae"', '"payroll software uae"', '"wps payroll software"', '"hr software abu dhabi"', '"payroll system uae"',
      '"manpower payroll software"', '"construction timesheet software"', '"handwritten timesheet"', '"timesheet ocr"', '"attendance system uae"',
      '"برنامج رواتب"', '"نظام حماية الأجور"', '"برنامج موارد بشرية"', '"نظام حضور وانصراف"'],
  neg=['free', 'excel template', 'template', 'jobs', 'job', 'salary calculator', 'course', 'training', 'download', 'crack', 'login', 'mohre login', 'ratibi card', 'how to'])}

M = {
 'Meta 1 · Websites · Click-to-WhatsApp · AED 1,000/month': dict(
  audience='UAE, ages 25–60, Abu Dhabi + Al Ain + Dubai; interests: small business, entrepreneurship, business owners, real estate, restaurants, clinics, retail; Arabic and English speakers. Placements: Instagram feed + reels, Facebook feed. Optimise for conversations (WhatsApp).',
  creative='Image/carousel: AACC website on laptop + phone, Eastwinds phone, LumiTech; or a 15-s website reel (to make Monday).',
  en=dict(primary='Your website is often the first thing a client sees. We build business websites in English and proper Arabic, fast on every phone, live in about two weeks.\n\n✔ One-page websites from AED 2,500\n✔ Enquiries straight to your WhatsApp\n✔ First year of updates free\n\nMessage us on WhatsApp for a free quote.', headline='Websites that look established', desc='English & Arabic · ~2 weeks', cta='Send WhatsApp message',
          greeting='Hello! Thanks for contacting Global Link. What kind of business is the website for, and do you already have a domain?'),
  ar=dict(primary='موقعك الإلكتروني هو غالباً أول ما يراه عميلك. نبني مواقع للشركات بالعربية السليمة والإنجليزية، سريعة على كل الهواتف، وجاهزة خلال أسبوعين تقريباً.\n\n✔ موقع من صفحة واحدة ابتداءً من 2,500 درهم\n✔ الاستفسارات تصلك مباشرة على واتساب\n✔ تحديثات مجانية للسنة الأولى\n\nراسلنا على واتساب للحصول على عرض سعر مجاني.', headline='مواقع تمنح شركتك حضوراً راسخاً', desc='عربي وإنجليزي · خلال أسبوعين', cta='إرسال رسالة واتساب',
          greeting='أهلاً بك! شكراً لتواصلك مع جلوبال لينك. ما نشاط شركتك الذي تريد الموقع له، وهل لديك اسم نطاق (دومين)؟')),
 'Meta 2 · AI document reading video + retargeting · AED 500/month': dict(
  audience='Video: UAE, 28–60, job titles/interests HR manager, payroll, operations manager, finance manager, construction, facility management, manpower/recruitment. Retargeting: website visitors 30 days + video viewers 50%+. Optimise for WhatsApp conversations or leads.',
  creative='Video: ad-ai-timesheets.mp4 (15.8 s, 9:16, voice-over + captions). Label as containing AI-generated elements only if required by Meta (the screens are product mock-ups with invented names; no AI people).',
  en=dict(primary='Still typing handwritten timesheets every week?\n\nSnap the sheet. AI reads the handwriting and fills the timesheet, the client sheet and the payroll hours. Anything unclear is flagged for your team to check.\n\nIn daily use at a UAE manpower company: whole monthly timesheet packs, every page checked against the total written on the sheet.\n\nSend us one of your sheets on WhatsApp and see the result.', headline='Stop typing handwritten timesheets', desc='AI reading → payroll · UAE', cta='Send WhatsApp message',
          greeting='Hello! Thanks for contacting Global Link. Send us a photo of one of your timesheets (you can hide names) and we will show you what the AI reads.'),
  ar=dict(primary='ما زلتم تُدخلون جداول الدوام المكتوبة بخط اليد كل أسبوع؟\n\nصوّروا الجدول، فيقرأ الذكاء الاصطناعي الخط ويعبّئ جدول الدوام وكشف العميل وساعات الرواتب. وأي إدخال غير واضح يُميَّز ليراجعه فريقكم.\n\nيُستخدم يومياً لدى شركة توريد عمالة في الإمارات: جداول الدوام الشهرية كاملةً، وكل صفحة تُطابَق مع المجموع المكتوب عليها.\n\nأرسلوا لنا أحد جداولكم على واتساب وشاهدوا النتيجة.', headline='توقف عن إدخال جداول الدوام يدوياً', desc='قراءة بالذكاء الاصطناعي ← الرواتب', cta='إرسال رسالة واتساب',
          greeting='أهلاً بك! شكراً لتواصلك مع جلوبال لينك. أرسل لنا صورة لأحد جداول الدوام (يمكنك إخفاء الأسماء) وسنريك ما يقرؤه الذكاء الاصطناعي.'))}

err = []
L = ['# Global Link · Ad copy, month 1 (14 Dec 2026 → 10 Jan 2027)', '',
     'Ready to paste. Nothing is live. Budget AED 5,000 + VAT: Google websites 1,500 · Google AI/payroll 1,000 · Meta websites 1,000 · Meta AI video 500 · reserve 1,000.',
     'Stop-loss: pause any ad group with 0 leads after AED 500, or cost per lead above AED 300 (websites) / 500 (systems) for 7 days.', '',
     '## Google Ads setup (both campaigns)', '- Type: Search only (untick Display and Search partners). Location: United Arab Emirates, "Presence: people in or regularly in". Languages: English + Arabic.',
     '- Bidding: start "Maximize clicks" with max CPC AED 12 for the first 2 weeks, then switch to "Maximize conversions" once 15+ leads are recorded.',
     '- Conversions: import GA4 key event `generate_lead` (fires on form submit and WhatsApp click on the landing pages). Mark `generate_lead` as a key event in GA4 first.',
     '- Schedule: Sun–Fri 08:00–21:00, Sat 10:00–18:00 (UAE). Assets: sitelinks (Packages, Recent work, Free quote, WhatsApp), call asset +971 50 524 2292, callouts (English & Arabic · Live in ~2 weeks · First year updates free · UAE based).',
     '- Use separate ad groups for English and Arabic keywords; each points to its own language page.', '']
for name, c in G.items():
    for k in ('h', 'h_ar'):
        for x in c[k]:
            if len(x) > 30: err.append(f'headline>30 ({len(x)}): {x}')
    for k in ('d', 'd_ar'):
        for x in c[k]:
            if len(x) > 90: err.append(f'desc>90 ({len(x)}): {x}')
    L += [f'## {name}', f'Final URL (EN): {c["url"]}', f'Final URL (AR): {c["url_ar"]}', '', '### Headlines (EN, ≤30)'] + [f'- {x} ({len(x)})' for x in c['h']]
    L += ['', '### Descriptions (EN, ≤90)'] + [f'- {x} ({len(x)})' for x in c['d']]
    L += ['', '### Headlines (AR)'] + [f'- {x} ({len(x)})' for x in c['h_ar']] + ['', '### Descriptions (AR)'] + [f'- {x} ({len(x)})' for x in c['d_ar']]
    L += ['', '### Keywords (phrase/exact)'] + [f'- {x}' for x in c['kw']] + ['', '### Negative keywords'] + [', '.join(c['neg']), '']
for name, c in M.items():
    L += [f'## {name}', f'**Audience:** {c["audience"]}', '', f'**Creative:** {c["creative"]}', '']
    for lg, t in (('English', c['en']), ('Arabic', c['ar'])):
        L += [f'### {lg}', '**Primary text:**', '', t['primary'], '', f'**Headline:** {t["headline"]}', '', f'**Description:** {t["desc"]}', '', f'**Button:** {t["cta"]}', '', f'**WhatsApp greeting (auto-reply):** {t["greeting"]}', '']
L += ['## Tracking links for Meta', '- Websites: https://global-link.ae/lp/websites.html?utm_source=meta&utm_medium=paid&utm_campaign=websites',
      '- AI payroll: https://global-link.ae/lp/ai-payroll.html?utm_source=meta&utm_medium=paid&utm_campaign=ai-payroll', '']
open(OUT, 'w').write('\n'.join(L))
print('\n'.join(err) or 'all within limits')
