#!/usr/bin/env python3
"""New SAMPLE screens for the live-plan replacement images (item 20r).
All companies, people and figures are INVENTED; currency AED; no client names, no Rs.
Reuses the screen kit of src/social-v2/shots_b4.py.  Output -> img/<name>.jpg"""
import os, sys, subprocess
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/img'
sys.path.insert(0, D + '/../social-v2')
from shots_b4 import lap, phone, T, PO, css, BASE  # noqa: E402
FONTS = os.path.abspath(D + '/../website-demos/fonts')
os.makedirs(OUT, exist_ok=True)

S = {}
SIZE = {}
# ---------- i06 payslip phone (contracting worker; invented) ----------
CO = ('#14284B', '#C2410C')
S['payslip-ph'] = phone(CO, 'Sample Contracting · Arjun P. · EN | ع', 'December payslip', 'Net pay · paid via WPS on 1 Jan', 'AED 2,915', 'Download payslip PDF',
  [('Basic salary', '31 days', '<b>AED 2,000</b>'), ('Overtime', '18 hours · approved', '<b>AED 295</b>'),
   ('Allowances', 'Food + transport', '<b>AED 700</b>'), ('Deductions', '1 day unpaid leave', '<b>−AED 80</b>'),
   ('Leave balance', 'Annual leave', T('21 days', 'ok'))], ['Home', 'Payslips', 'Leave', 'Me'], 'Payslips')
SIZE['payslip-ph'] = (780, 1840)
S['payslip-ph'] = S['payslip-ph'].replace('height:1688px', 'height:1840px')

# ---------- i11 licences & renewals (family office; invented) ----------
S['po-licences'] = lap(PO, 'Family Office Portal', ['Overview', 'Approvals', 'Companies', 'Licences', 'Properties', 'Payroll', 'Documents'], 'Licences',
  'Licences &amp; renewals', '+ Add document', [('Licences &amp; documents', '146', ''), ('Expiring in 30 days', '2', 'r'), ('Expiring in 60 days', '5', 'a'), ('Renewed this year', '38', 'g')],
  'Next 90 days', 'Reminders at 60 / 30 / 7 days', ['Document', 'Company', 'Expires', 'Days left', 'Owner', 'Status'],
  [(['<b>Trade licence</b>', 'Holding company', '20 Jan 2027', '<b class=r>30</b>', 'PRO', T('Renewal started', 'w')], 1),
   (['<b>Office tenancy</b>', 'Trading company', '04 Feb 2027', '<b class=r>45</b>', 'Property manager', T('Offer received')], 0),
   (['<b>Establishment card</b>', 'Contracting company', '11 Feb 2027', '52', 'PRO', T('Planned')], 0),
   (['<b>Vehicle registrations ×6</b>', 'Services company', '28 Feb 2027', '69', 'Fleet', T('Planned')], 0),
   (['<b>Property insurance</b>', 'Real estate company', '15 Mar 2027', '84', 'Finance', T('Quotes requested')], 0),
   (['<b>Trade licence</b>', 'Real estate company', '14 Mar 2027', '83', 'PRO', T('Planned')], 0)],
  'Private: runs on your own server · full audit log', 'Open renewals', num=(3,))

# ---------- i08 Arabic HR dashboard (RTL; invented) ----------
AR_CSS = BASE + f"""
@font-face{{font-family:Plex;src:url(file://{FONTS}/ibm-plex-sans-arabic-arabic-400-normal.woff2);font-weight:400;unicode-range:U+0600-06FF,U+FE70-FEFF}}
@font-face{{font-family:Plex;src:url(file://{FONTS}/ibm-plex-sans-arabic-arabic-600-normal.woff2);font-weight:600;unicode-range:U+0600-06FF,U+FE70-FEFF}}
@font-face{{font-family:Plex;src:url(file://{FONTS}/ibm-plex-sans-arabic-arabic-700-normal.woff2);font-weight:700;unicode-range:U+0600-06FF,U+FE70-FEFF}}
body{{font-family:Plex,Inter,sans-serif;direction:rtl;width:1440px;height:900px;background:#F4F6FA;display:flex;position:relative}}
.side{{width:240px;background:#123B5C;color:#C9D7E6;padding:26px 18px;font-size:17px}}.side .lg{{color:#fff;font-weight:700;font-size:19px;margin-bottom:28px;line-height:1.5}}
.side div.i{{padding:10px 12px;border-radius:8px;margin-bottom:4px}}.side div.on{{background:rgba(255,255,255,.14);color:#fff;font-weight:600}}
.main{{flex:1;padding:26px 34px}}.hd{{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}}
.hd h1{{font-size:28px}}.hd .b{{background:#0E7490;color:#fff;font-weight:700;padding:10px 20px;border-radius:9px;font-size:16px}}.hd .lng{{font-size:15px;color:#6B7590;margin-left:18px}}
.cards{{display:flex;gap:16px;margin-bottom:18px}}.card{{flex:1;background:#fff;border-radius:12px;padding:15px 18px;box-shadow:0 1px 3px rgba(0,0,0,.06)}}
.card .k{{font-size:15px;color:#6B7590}}.card .v{{font-size:27px;font-weight:700;margin-top:2px}}.g{{color:#0E9F6E}}.a{{color:#D97706}}
.box{{background:#fff;border-radius:12px;box-shadow:0 1px 3px rgba(0,0,0,.06);overflow:hidden}}
.bh{{display:flex;justify-content:space-between;padding:13px 18px;border-bottom:1px solid #E6E9F0;font-size:16px}}.bh b{{font-size:17px}}
table{{width:100%;border-collapse:collapse;font-size:16px}}th{{text-align:right;color:#6B7590;font-weight:600;padding:10px 16px;background:#FAFBFD;font-size:14px}}
td{{padding:11px 16px;border-top:1px solid #EEF0F5}}tr.fl td{{background:#FFF7E6}}
.tg{{background:#E0F2FE;color:#075985;font-weight:600;font-size:13px;padding:4px 12px;border-radius:20px;white-space:nowrap}}.tg.w{{background:#FDE7C2;color:#92400E}}.tg.ok{{background:#DCFCE7;color:#166534}}
.ft{{display:flex;justify-content:space-between;align-items:center;padding:13px 18px;border-top:1px solid #E6E9F0;font-size:16px}}.ft .p{{background:#123B5C;color:#fff;padding:8px 18px;border-radius:8px;font-weight:600}}
.smp{{left:16px;right:auto;font-size:13px}}"""
_rows = [('أحمد س.', 'المشاريع', '26 من 26', '14', '—', 'AED 6,850', T('معتمد', 'ok'), 0),
         ('راجيش ك.', 'الصيانة', '25 من 26', '9', 'يوم واحد', 'AED 3,420', T('معتمد', 'ok'), 0),
         ('ماريا ل.', 'المحاسبة', '26 من 26', '0', '—', 'AED 7,900', T('معتمد', 'ok'), 0),
         ('يوسف م.', 'الموقع 3', '24 من 26', '21', 'يومان', 'AED 3,180', T('بانتظار الاعتماد', 'w'), 1),
         ('سانجاي ب.', 'المستودع', '26 من 26', '6', '—', 'AED 2,960', T('معتمد', 'ok'), 0),
         ('فاطمة ح.', 'الموارد البشرية', '26 من 26', '0', '—', 'AED 8,400', T('معتمد', 'ok'), 0),
         ('بيتر و.', 'المشتريات', '26 من 26', '4', '—', 'AED 5,200', T('معتمد', 'ok'), 0),
         ('خالد ع.', 'الموقع 1', '25 من 26', '17', 'يوم واحد', 'AED 3,650', T('معتمد', 'ok'), 0),
         ('ديفيا ر.', 'السلامة', '26 من 26', '2', '—', 'AED 4,750', T('معتمد', 'ok'), 0)]
_tr = ''.join(f'<tr class="{"fl" if f else ""}"><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td><b dir=ltr>{n}</b></td><td>{t}</td></tr>' for a, b, c, d, e, n, t, f in _rows)
_menu = ''.join(f'<div class="i{" on" if m == "الرواتب" else ""}">{m}</div>' for m in ['لوحة التحكم', 'الموظفون', 'الحضور', 'الرواتب', 'الإجازات', 'المستندات', 'التقارير'])
S['ar-hr'] = f"""<!doctype html><html lang=ar dir=rtl><head><meta charset="utf-8"><style>{AR_CSS}</style></head><body><div class=side><div class=lg>شركة نموذجية للمقاولات</div>{_menu}</div>
<div class=main><div class=hd><h1>الرواتب · ديسمبر 2026</h1><div style="display:flex;align-items:center"><span class=lng>العربية | English</span><div class=b>إنشاء ملف حماية الأجور</div></div></div>
<div class=cards><div class=card><div class=k>الموظفون</div><div class=v>412</div></div><div class=card><div class=k>الحضور اليوم</div><div class=v>96%</div></div>
<div class=card><div class=k>ساعات إضافية</div><div class="v a">1,180</div></div><div class=card><div class=k>صافي الرواتب جاهز</div><div class="v g" dir=ltr>AED 1.38 m</div></div></div>
<div class=box><div class=bh><b>رواتب الموظفين من سجلات الحضور</b><span>كل شاشة وكل تقرير بالعربية والإنجليزية</span></div>
<table><tr><th>الموظف</th><th>القسم</th><th>أيام الحضور</th><th>ساعات إضافية</th><th>إجازة</th><th>صافي الراتب</th><th>الحالة</th></tr>{_tr}</table>
<div class=ft><span>موظف واحد تجاوز 10 ساعات في يومين · للمراجعة</span><span class=p>اعتماد الرواتب</span></div></div></div>
<div class=smp>شاشة نموذجية · بيانات افتراضية · Sample screen</div></body></html>"""

if __name__ == '__main__':
    for name, html in S.items():
        w, h = SIZE.get(name, (1440, 900))
        p = f"{D}/.{name}.html"; open(p, 'w', encoding='utf-8').write(html)
        subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({{path:'{OUT}/{name}.png'}});await b.close();}})();"""], check=True)
        os.remove(p)
        Image.open(f"{OUT}/{name}.png").convert('RGB').save(f"{OUT}/{name}.jpg", quality=88, optimize=True); os.remove(f"{OUT}/{name}.png")
        print('ok', name)
