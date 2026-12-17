#!/usr/bin/env python3
"""Render SAMPLE portal screens for industry landing page set 6 (equipment & crane rental), 17 Dec 2026.
Reuses the look and helpers of ../industry-lp/shots.py. Company, people, machines and figures are INVENTED (no client data).
Figures add up: invoice = 23 standard days + 38 h overtime + 4 Fridays + 1 public holiday, 2 breakdown days not charged.
Output: img/<name>.jpg   Run: python3 shots.py"""
import os, subprocess
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/img'; os.makedirs(OUT, exist_ok=True)
_src = open(D + '/../industry-lp/shots.py', encoding='utf-8').read()
exec(_src[_src.index('BASE = '):_src.index('S = {}')])   # BASE, LAP, PH, lap(), phone(), T()
MENU = ['Dashboard', 'Fleet', 'Contracts', 'Timesheets', 'Handovers', 'Invoices', 'Operators']
S = {}
S['crane-ts'] = lap('Sample Cranes &amp; Equipment Rental', MENU, 'Timesheets',
  'Crane timesheet · CR-07 · November 2026', 'Approve &amp; invoice',
  [('Days read by AI', '30 of 30', 'g'), ('Standard days', '23', ''), ('Overtime hours', '38', 'a'), ('Breakdown days (not charged)', '2', 'r')],
  'Read by AI from the signed site timesheet (PDF)', 'Contract: standard day 10 h · overtime above',
  ['Date', 'Day', 'Start', 'Finish', 'Hours', 'Overtime', 'Charged as'],
  [(['03 Nov', 'Tue', '07:00', '19:00', '12', '2', T('Standard + OT', 'ok')], 0),
   (['04 Nov', 'Wed', '07:00', '17:00', '10', '—', T('Standard', 'ok')], 0),
   (['05 Nov', 'Thu', '—', '—', '0', '—', T('Breakdown · not charged', 'w')], 1),
   (['06 Nov', 'Fri', '07:00', '15:00', '8', '—', T('Friday rate')], 0),
   (['07 Nov', 'Sat', '06:00', '19:30', '13.5', '3.5', T('Standard + OT', 'ok')], 0),
   (['08 Nov', 'Sun', '07:00', '17:00', '10', '—', T('Standard', 'ok')], 0)],
  'Operator R. Pillai · 38 h overtime passed to payroll', 'Approve &amp; invoice')
S['custody-ph'] = phone('Handover · CR-07 · 50 t mobile crane', 'Sample Contracting · Site 14', 'Hour meter at handover', '4,812 h', 'Sign &amp; create PDF',
  [('Photos &amp; damage', '12 photos · 2 old marks noted', T('Added', 'ok')),
   ('Signatures', 'Operator + thumb + photo · supervisor PIN', T('Signed', 'ok')),
   ('Custody letter', 'EN + AR · No. HC-0418 · QR check', T('Ready', 'ok'))], ['Today', 'Fleet', 'Handovers', 'Me'], 'Handovers')
S['rental-inv'] = lap('Sample Cranes &amp; Equipment Rental', MENU, 'Invoices',
  'Invoice INV-R-2611 · November 2026', 'Send for approval',
  [('Subtotal', 'AED 80,080', ''), ('VAT 5%', 'AED 4,004', ''), ('Total', 'AED 84,084', 'g'), ('Breakdown days', '2 · not charged', 'a')],
  'Sample Contracting LLC · CR-07 · 50 t mobile crane with operator', 'Built from the approved timesheet',
  ['Line', 'Quantity', 'Rate', 'Amount', 'From'],
  [(['<b>Standard days</b> (10 h)', '23 days', 'AED 2,400', 'AED 55,200', 'Timesheet'], 0),
   (['<b>Overtime</b> above 10 h', '38 h', 'AED 260', 'AED 9,880', 'Timesheet'], 0),
   (['<b>Fridays</b>', '4 days', 'AED 3,000', 'AED 12,000', 'Timesheet'], 0),
   (['<b>Public holiday</b>', '1 day', 'AED 3,000', 'AED 3,000', 'Timesheet'], 0),
   (['<b>Breakdown days</b>', '2 days', '—', 'AED 0', 'Not charged'], 1)],
  'Handover HC-0418 and return HC-0431 attached · hour meter 4,812 → 5,086 h', 'Send for approval')
if __name__ == '__main__':
    for name, html in S.items():
        w, h = (780, 1688) if name.endswith('-ph') else (1440, 900)
        p = f"{D}/.{name}.html"; open(p, 'w').write(html)
        subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{OUT}/{name}.png'}});await b.close();}})();"""], check=True)
        os.remove(p)
        im = Image.open(f"{OUT}/{name}.png").convert('RGB'); im.thumbnail((600, 1300) if w == 780 else (1400, 900))
        im.save(f"{OUT}/{name}.jpg", quality=82, optimize=True, progressive=True); os.remove(f"{OUT}/{name}.png")
        print('ok', name)
