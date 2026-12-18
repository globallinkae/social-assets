#!/usr/bin/env python3
"""Item 20ar (18 Dec 2026): SAMPLE ISO 9001 quality-portal screens for flyer 06 (EN dashboard + AR audit plan).
They replace the blurred REAL Eastwinds QMS screens (qms-compliance.jpg, qms-ar-dashboard.jpg) under the
17 Dec rule "screens use sample data only". Every company, role and figure is INVENTED.
Output: img/qms-sample.jpg, img/qms-sample-ar.jpg   Run: python3 shots_qms.py   (needs Playwright)"""
import os, subprocess
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/img'
LP = os.path.join(D, '..', 'industry-lp')
src = open(LP + '/shots.py', encoding='utf-8').read()
exec(src[:src.index('for name, html in S.items():')].replace("OUT = D + '/img'; ", ''))   # BASE, LAP, lap(), T
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/img'
FONTS = os.path.abspath(os.path.join(D, '..', 'website-demos', 'fonts'))

def note(txt, side):
    return f'<div style="position:absolute;{side}:18px;bottom:10px;font-size:12px;color:#8A93AB">{txt}</div>'

def with_note(html, txt, side='right'):
    return html.replace('</body>', note(txt, side) + '</body>').replace('<body>', '<body style="position:relative">')

S = {}
S['qms-sample'] = with_note(lap('Sample Engineering Services', ['Dashboard', 'Documents', 'Risks', 'Objectives', 'Audits', 'NCRs & actions', 'Suppliers', 'Training', 'Management review'], 'NCRs & actions',
  'ISO 9001 · Corrective actions', 'New NCR', [('Controlled documents', '148', ''), ('Open NCRs', '6', 'a'), ('Actions overdue', '1', 'r'), ('Internal audits done', '9 of 12', 'g')],
  'Non-conformities and actions', 'Root cause with 5-Why on every NCR', ['Ref', 'Finding', 'Clause', 'Owner', 'Due', 'Status'],
  [(['NCR-031', '<b>Calibration record missing</b>', '7.1.5', 'QA engineer', '22 Dec', T('Action open', 'w')], 0),
   (['NCR-030', '<b>Supplier certificate expired</b>', '8.4', 'Procurement', '19 Dec', T('Overdue', 'x')], 1),
   (['NCR-029', '<b>Training record not signed</b>', '7.2', 'HR officer', '28 Dec', T('Action open', 'w')], 0),
   (['NCR-027', '<b>Old form revision in use</b>', '7.5.3', 'Document controller', '10 Dec', T('Verified', 'ok')], 0),
   (['NCR-026', '<b>Client complaint · late delivery</b>', '9.1.2', 'Operations', '05 Dec', T('Closed', 'ok')], 0),
   (['NCR-025', '<b>Risk review not recorded</b>', '6.1', 'Quality manager', '28 Nov', T('Closed', 'ok')], 0),
   (['NCR-024', '<b>Objective target not measured</b>', '6.2', 'Site manager', '20 Nov', T('Closed', 'ok')], 0),
   (['NCR-023', '<b>Change made without approval</b>', '6.3', 'Projects', '14 Nov', T('Closed', 'ok')], 0)],
  'Management review pack ready as PDF · auditor has read-only access', 'Open review pack'),
  'Sample screen · invented data')

AR_CSS = f"""@font-face{{font-family:Plex;src:url(file://{FONTS}/ibm-plex-sans-arabic-arabic-400-normal.woff2)}}
@font-face{{font-family:Plex;font-weight:600;src:url(file://{FONTS}/ibm-plex-sans-arabic-arabic-600-normal.woff2)}}
@font-face{{font-family:Plex;font-weight:700;src:url(file://{FONTS}/ibm-plex-sans-arabic-arabic-700-normal.woff2)}}
html{{direction:rtl}}body{{font-family:Plex,Inter,sans-serif}}th{{text-align:right}}"""
ar = lap('شركة نموذجية للخدمات الهندسية', ['لوحة المتابعة', 'المستندات', 'المخاطر', 'الأهداف', 'التدقيق', 'عدم المطابقة والإجراءات', 'الموردون', 'التدريب', 'مراجعة الإدارة'], 'التدقيق',
  'الأيزو 9001 · خطة التدقيق الداخلي', 'تدقيق جديد', [('مستندات مضبوطة', '148', ''), ('حالات عدم مطابقة مفتوحة', '6', 'a'), ('عمليات تدقيق منجزة', '9 من 12', 'g'), ('مخاطر تمت مراجعتها', '92%', 'g')],
  'جدول التدقيق الداخلي', 'قائمة تحقق لكل بند', ['المرجع', 'العملية', 'البند', 'المدقق', 'الموعد', 'الحالة'],
  [(['IA-10', '<b>المشتريات والموردون</b>', '8.4', 'مدقق الجودة', '21 ديسمبر', T('مجدول')], 0),
   (['IA-11', '<b>التدريب والكفاءة</b>', '7.2', 'مدقق خارجي', '05 يناير', T('مجدول')], 0),
   (['IA-09', '<b>ضبط المستندات</b>', '7.5', 'مدقق الجودة', '02 ديسمبر', T('ملاحظة واحدة', 'w')], 1),
   (['IA-08', '<b>رضا العملاء والشكاوى</b>', '9.1.2', 'مدير العمليات', '18 نوفمبر', T('مكتمل', 'ok')], 0),
   (['IA-07', '<b>المخاطر والفرص</b>', '6.1', 'مدقق الجودة', '04 نوفمبر', T('مكتمل', 'ok')], 0),
   (['IA-06', '<b>العمليات في المواقع</b>', '8.5', 'مدير العمليات', '21 أكتوبر', T('مكتمل', 'ok')], 0),
   (['IA-05', '<b>الأهداف ومؤشرات القياس</b>', '6.2', 'مدقق الجودة', '07 أكتوبر', T('مكتمل', 'ok')], 0),
   (['IA-04', '<b>إدارة التغيير</b>', '6.3', 'مدقق خارجي', '23 سبتمبر', T('مكتمل', 'ok')], 0)],
  'الأدلة مرفقة بكل تدقيق · صلاحية اطلاع للمدقق', 'تقرير التدقيق PDF')
S['qms-sample-ar'] = with_note(ar.replace('<style>', '<style>' + AR_CSS.replace('{', '{', 1) + '\n', 1)
                               .replace('<html>', '<html lang="ar" dir="rtl">'), 'شاشة نموذجية · بيانات افتراضية', 'left')

if __name__ == '__main__':
    from PIL import Image
    for name, html in S.items():
        w, h = 1440, 900
        p = f"{D}/.{name}.html"; open(p, 'w', encoding='utf-8').write(html)
        subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{OUT}/{name}.png'}});await b.close();}})();"""], check=True)
        os.remove(p)
        im = Image.open(f"{OUT}/{name}.png").convert('RGB'); im.thumbnail((1400, 900))
        im.save(f"{OUT}/{name}.jpg", quality=84, optimize=True, progressive=True); os.remove(f"{OUT}/{name}.png")
        print('ok', name)
