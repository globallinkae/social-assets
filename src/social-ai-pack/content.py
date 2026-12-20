# Global Link · social drafts: AI reading of a paper timesheet pack (priority P3, 17 Dec 2026)
# 4 posts (LinkedIn + Instagram; 1 Arabic) + 1 reel (TikTok + Instagram, see src/social-v2/specs_b5.py).
# Based on the AI-reading points of the UEC portal v2.16.0 as written in claude/priority-queue-17dec.md.
# Rules: sample screens only (invented company and workers), no real figures, UEC only as "in daily use at UEC",
# cost line "runs on your own Claude API account, or we bill AI usage monthly" (no per-page price), no prices,
# big-company tone, no Al Falaj, no Urdu, Arabic checked by Claude. DRAFTS ONLY - not in plan.json, not in Buffer.

WA = '+971 50 524 2292'
SITE = 'global-link.ae'
CORE_IG = '#AbuDhabi #UAEBusiness #GlobalLinkAE'
COST_EN = 'AI reading runs on your own Claude API account — or we bill AI usage monthly.'

POSTS = [
dict(id='a1', pillar='Product screen', theme='AI pack', lang='en', layout='pack',
  tag='AI document reading', h='A month of paper timesheets. <em>Read with AI.</em>',
  sub='Upload the whole monthly pack — one page or hundreds. It is read page by page in the background, so nobody waits at the screen.',
  dev=[('stack', 'paper-stack.png'), ('laptop', 'pack-upload.jpg')],
  chips=['Handwritten &amp; bilingual sheets', 'Rotated pages', 'Days across or one row per date'],
  note='Sample screens · invented company and workers', foot='See it working · ' + SITE,
  alt='A stack of handwritten paper timesheets labelled "November · 186 pages" next to a laptop reading the pack page by page; headline "A month of paper timesheets. Read with AI."',
  ig=("A month of paper timesheets. One upload. 📄\n\n"
      "Scan the whole monthly pack — one page or hundreds — and upload it. The AI reads it page by page in the background, so nobody has to sit and wait:\n\n"
      "• handwritten and partly bilingual sheets\n• rotated pages\n• days across in columns, or one row per date\n"
      "• each day's total hours, with overtime split where the sheet has its own overtime column\n\n"
      "Your team only looks at what is flagged.\n\nSee it working — link in bio."),
  ig_tags=CORE_IG + ' #AI #Timesheets',
  li=("Most companies still type their monthly timesheets by hand. Hundreds of pages, every month.\n\n"
      "With Global Link's AI document reading, the scanned pack is uploaded once — one page or hundreds — and read page by page in the background. Nobody waits at the screen.\n\n"
      "It reads what real paperwork looks like:\n"
      "• handwritten and partly bilingual forms (for example Chinese / English)\n"
      "• rotated pages\n"
      "• both layouts: days across in columns, or one row per date\n"
      "• each day's total hours, splitting overtime only where the sheet has its own overtime column\n\n"
      "The same AI reading is in daily use at UEC.\n\n"
      "How many timesheet pages does your team type each month? https://global-link.ae"),
  li_tags='#AI #Payroll #Timesheets #UAE #DigitalTransformation'),

dict(id='a2', pillar='Product screen', theme='AI check', lang='en', layout='showcase',
  photo=None, tag='Checks its own work', h='When the hours don’t add up, <em>it reads the page again.</em>',
  sub='Every page is checked against the total written on the sheet. Cells it cannot read for sure are flagged for a person to confirm.',
  dev=[('laptop', 'pack-review.jpg'), ('phone', 'pack-phone.jpg')],
  chips=['Checked against the written total', 'Unclear cells flagged', 'Overtime forms counted once'],
  note='Sample screens · invented company and workers', foot='See it working · ' + SITE,
  alt='A laptop showing a flagged handwritten cell with the AI reading 9.5 hours that matches the written total, and a phone with "6 cells to confirm"; headline "When the hours don\'t add up, it reads the page again."',
  ig=("AI that checks its own work. ✅\n\n"
      "Every page is compared with the total written on the sheet. If the hours it read don't match, it reads the page again and keeps the read that matches.\n\n"
      "Anything it can't read for sure is flagged for a person — never guessed. Overtime forms are counted once as overtime, pages from another month are flagged, and names are matched by ID or name with close matches offered, never matched silently.\n\n"
      "See it working — link in bio."),
  ig_tags=CORE_IG + ' #AI #Payroll',
  li=("The question every finance team asks about AI: \"What if it reads it wrong?\"\n\n"
      "So the AI reading checks itself:\n"
      "• every page is compared with the total written on the sheet\n"
      "• if the hours don't match, it reads the page again and keeps the read that matches\n"
      "• cells it cannot read for sure are flagged for a person to confirm\n"
      "• overtime forms are counted once as overtime, never twice\n"
      "• pages from another month are flagged\n"
      "• people are matched by ID or name; close name matches are offered, never applied silently\n"
      "• new workers are added automatically, and their billing rate is never guessed\n\n"
      "Your team reviews the flagged cells, not the whole pack.\n\nhttps://global-link.ae"),
  li_tags='#AI #Payroll #Finance #UAE #Automation'),

dict(id='a3', pillar='How it works', theme='AI to payroll', lang='en', layout='steps',
  photo='finance-0023.jpg', tag='From paper to payslips', h='From a stack of paper <em>to payslips</em>',
  steps=[('Upload the pack', 'A scanned PDF — one page or hundreds.'),
         ('AI reads and checks', 'Against the written totals; unclear cells flagged for a person.'),
         ('Client sheet, then approval', 'A draft client sheet is filled in; the client approves it.'),
         ('Payroll, WPS file and payslips', 'Approved hours flow into payroll — and can be sent to QuickBooks Online.')],
  sub='Runs on your own Claude API account — or we bill AI usage monthly.',
  foot='WhatsApp ' + WA + ' · ' + SITE,
  alt='Office photo with the headline "From a stack of paper to payslips" and four steps: upload the pack, AI reads and checks, client sheet then approval, payroll, WPS file and payslips.',
  ig=("From a stack of paper to payslips — in four steps. 🧾\n\n"
      "1. Upload the scanned timesheet pack\n2. AI reads every page and checks it against the written totals\n"
      "3. A draft client sheet is filled in, and the client approves it\n4. Approved hours go to payroll, the WPS file and payslips — and can be sent to QuickBooks Online\n\n"
      + COST_EN + "\n\nRequest a free 20-minute online demo — link in bio."),
  ig_tags=CORE_IG + ' #PayrollUAE #WPS',
  li=("From a stack of paper timesheets to payslips, in four steps:\n\n"
      "1. Upload the scanned monthly pack — one page or hundreds.\n"
      "2. The AI reads every page in the background and checks it against the total written on the sheet. Unclear cells are flagged for a person.\n"
      "3. The hours fill a draft client sheet; the client approves it.\n"
      "4. Approved hours go to payroll, the WPS file and payslips — and invoices can be sent to QuickBooks Online.\n\n"
      "On cost: AI reading runs on your own Claude API account (you pay Anthropic directly and set your own spend limit), or Global Link bills the AI usage monthly. Your choice.\n\n"
      "Request a free 20-minute online demo on Microsoft Teams: https://global-link.ae — our team will confirm a time with you, Monday to Thursday."),
  li_tags='#Payroll #WPS #AI #UAE #SMEs'),

dict(id='a4', pillar='Arabic', theme='AI pack AR', lang='ar', layout='pack',
  tag='قراءة المستندات بالذكاء الاصطناعي', h='جداول دوام شهر كامل على الورق… <em>تُقرأ بالذكاء الاصطناعي</em>',
  sub='ارفع ملف جداول الدوام الشهري كاملاً، من صفحة واحدة إلى مئات الصفحات. تُقرأ الصفحات في الخلفية وتُطابَق مع المجموع المكتوب عليها.',
  dev=[('stack', 'paper-stack.png'), ('laptop', 'pack-upload.jpg')],
  chips=['جداول مكتوبة بخط اليد', 'مطابقة مع المجموع المكتوب', 'تنبيه للخانات غير الواضحة'],
  note='شاشات نموذجية · شركة وعمال افتراضيون', foot='واتساب ' + WA + ' · global-link.ae',
  alt='Arabic post: a stack of handwritten paper timesheets next to a laptop reading the monthly pack; headline "A whole month of paper timesheets… read with AI".',
  ig=("جداول دوام شهر كامل على الورق… تُقرأ بالذكاء الاصطناعي 📄\n\n"
      "ارفع ملف جداول الدوام الشهري الممسوح ضوئياً كاملاً، من صفحة واحدة إلى مئات الصفحات، ويقرؤه الذكاء الاصطناعي صفحةً صفحة في الخلفية:\n\n"
      "• جداول مكتوبة بخط اليد، وبعضها بلغتين\n• مطابقة كل صفحة مع المجموع المكتوب عليها، وإعادة القراءة عند عدم التطابق\n"
      "• تنبيه للخانات غير الواضحة ليؤكدها شخص\n• ثم كشف العميل وموافقته، فالرواتب وملف نظام حماية الأجور وقسائم الرواتب\n\n"
      "تعمل القراءة على حسابك الخاص في Claude API، أو نُضيف تكلفة الاستخدام إلى فاتورة شهرية منّا.\n\n"
      "اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة — الرابط في البايو."),
  ig_tags='#أبوظبي #الإمارات #ذكاء_اصطناعي #الرواتب #GlobalLinkAE',
  li=("A month of paper timesheets — read with AI.\nجداول دوام شهر كامل على الورق… تُقرأ بالذكاء الاصطناعي.\n\n"
      "• Whole monthly packs, read in the background · ملف الشهر كاملاً يُقرأ في الخلفية\n"
      "• Checked against the written total · مطابقة مع المجموع المكتوب على الجدول\n"
      "• Unclear cells flagged for a person · تنبيه للخانات غير الواضحة ليؤكدها شخص\n"
      "• Client approval, then payroll and WPS · موافقة العميل ثم الرواتب ونظام حماية الأجور\n\n"
      "Runs on your own Claude API account, or we bill AI usage monthly.\nتعمل على حسابك الخاص في Claude API، أو نُضيف تكلفة الاستخدام إلى فاتورة شهرية منّا.\n\n"
      "Screens shown are samples. https://global-link.ae"),
  li_tags='#AI #Payroll #UAE #Arabic'),
]
