#!/usr/bin/env python3
"""Item 20ao (18 Dec 2026): remove the UEC "650 staff in under 2 hours" figure from the remaining sources.
Rule (Abrar, 17 Dec): no real client figures; UEC may be named only as "in daily use". Cold messages name no client.
Run from the repo root: python3 src/figure-pass/fixes_20ao.py  (idempotent; fails if an old string is missing AND the new one is absent)."""
import pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
FIX = {
 'src/ads-month1/copy.py': [
  ("'Payroll for 650 staff in under 2 hours at a UAE manpower client. Book your demo today.'",
   "'Every page is checked against the total written on the sheet. In daily use in the UAE.'"),
  ("'رواتب 650 موظفاً في أقل من ساعتين لدى عميل في توريد العمالة. احجز عرضك اليوم.'",
   "'تُطابَق كل صفحة مع المجموع المكتوب عليها. يُستخدم يومياً في الإمارات.'"),
  ("In daily use at a UAE manpower company: payroll for 650 staff in under 2 hours.",
   "In daily use at a UAE manpower company: whole monthly timesheet packs, every page checked against the total written on the sheet."),
  ("يُستخدم يومياً لدى شركة توريد عمالة في الإمارات: رواتب 650 موظفاً في أقل من ساعتين.",
   "يُستخدم يومياً لدى شركة توريد عمالة في الإمارات: جداول الدوام الشهرية كاملةً، وكل صفحة تُطابَق مع المجموع المكتوب عليها."),
 ],
 'src/ads-month1/vid/specs.py': [
  ("dict(type='stat', num='&lt; 2 hrs', label='to run payroll for 650 staff', was='was <s>about a week</s>', vo='Today, payroll for six hundred and fifty staff runs in under two hours.', cap='Payroll for 650 staff: under 2 hours', capHl=['2', 'hours,'])",
   "dict(type='stat', num='1 click', label='from approved hours to the WPS file', was='was <s>about a week of typing</s>', vo='Approved hours go to payroll and the WPS file in one click.', cap='Approved hours to WPS file: 1 click', capHl=['one', 'click.'])"),
 ],
 'src/sales-kit/content.py': [
  ("This is the UEC case: 650 staff processed in under 2 hours.",
   "This is the flow in daily use at UEC — name UEC only as 'in daily use' and quote no UEC figures (headcount, payroll time); show the sample screens."),
 ],
 'src/target-lists/messages.md': [
  ("bilingual payslips. At a UAE manpower company it runs payroll for 650 staff in under 2 hours.",
   "bilingual payslips. It is in daily use at a UAE manpower company, where it reads whole monthly timesheet packs and checks each page against the total written on it."),
  ("وقسائم رواتب باللغتين. لدى شركة توريد عمالة في الإمارات يُنجز النظام رواتب 650 موظفاً في أقل من ساعتين.",
   "وقسائم رواتب باللغتين. ويُستخدم النظام يومياً لدى شركة توريد عمالة في الإمارات، حيث يقرأ كشوف الدوام الشهرية كاملةً ويطابق كل صفحة مع المجموع المكتوب عليها."),
  ("At a UAE manpower company the same system runs payroll for 650 staff in under 2 hours. It runs on your own hosting, in English and Arabic.",
   "The same system is in daily use at a UAE manpower company. It runs on your own hosting, in English and Arabic."),
  ("with the WPS file at the end. At a UAE manpower company it runs payroll for 650 staff in under 2 hours.",
   "with the WPS file at the end. It is in daily use at a UAE manpower company, where it reads whole monthly timesheet packs and checks each page against the total written on it."),
  ("مع ملف نظام حماية الأجور في النهاية. لدى شركة توريد عمالة في الإمارات يُنجز النظام رواتب 650 موظفاً في أقل من ساعتين.",
   "مع ملف نظام حماية الأجور في النهاية. ويُستخدم النظام يومياً لدى شركة توريد عمالة في الإمارات، حيث يقرأ كشوف الدوام الشهرية كاملةً ويطابق كل صفحة مع المجموع المكتوب عليها."),
  ("At a UAE manpower company it runs payroll for 650 staff in under 2 hours. English and Arabic, on your own hosting.",
   "It is in daily use at a UAE manpower company. English and Arabic, on your own hosting."),
  ("- The \"650 staff in under 2 hours\" line is the same proof used in the month-1 ads; keep it only if Abrar is still happy with it.",
   "- v1.2 (18 Dec): the UEC headcount / payroll-time figure was removed (rule 17 Dec: no real client figures); the proof is now \"in daily use at a UAE manpower company\" (no client named in cold messages)."),
 ],
 'src/target-lists-2/messages.md': [
  ("produces payroll and the WPS file. One client processes 650 staff in under 2 hours.",
   "produces payroll and the WPS file. It is in daily use at a UAE manpower company."),
  ("ثم يُعدّ الرواتب وملف نظام حماية الأجور. أحد عملائنا يُنجز رواتب 650 موظفاً في أقل من ساعتين.",
   "ثم يُعدّ الرواتب وملف نظام حماية الأجور. ويُستخدم يومياً لدى شركة توريد عمالة في الإمارات."),
  ("One client processes 650 staff in under 2 hours. Could I show you",
   "The system is in daily use at a UAE manpower company. Could I show you"),
 ],
}
bad = 0
for f, pairs in FIX.items():
    p = R / f; t = p.read_text(encoding='utf-8')
    for old, new in pairs:
        if old in t: t = t.replace(old, new)
        elif new not in t: print('MISSING', f, old[:60]); bad += 1
    p.write_text(t, encoding='utf-8')
print('done, missing:', bad); sys.exit(1 if bad else 0)
