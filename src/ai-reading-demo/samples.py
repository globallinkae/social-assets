#!/usr/bin/env python3
"""Render the three sample handwritten timesheets (invented names) as phone-photo JPEGs
and write the matching expected results (used by read.php in preview mode, before the API key is set).

Usage:  FS=<dir containing node_modules/@fontsource> python3 samples.py
Output: demo/samples/ts-1.jpg ... ts-3.jpg  +  ts-1.json ... ts-3.json  (+ thumbnails)
"""
import os, json, random, hashlib, asyncio, io
from PIL import Image, ImageFilter
import numpy as np
from playwright.async_api import async_playwright

D = os.path.dirname(os.path.abspath(__file__))
OUT = D + '/demo/samples'
FS = os.environ.get('FS', D) + '/node_modules/@fontsource'
os.makedirs(OUT, exist_ok=True)

def hrs(a, b, brk=0.0):
    h1, m1 = map(int, a.split(':')); h2, m2 = map(int, b.split(':'))
    return round(((h2 * 60 + m2) - (h1 * 60 + m1)) / 60 - brk, 2)

# ---------- sample data (all names invented) ----------
S1 = dict(  # contracting: daily sheet, many workers
    key='ts-1', font='Caveat', size=36, ink='#1d3c9e', rot=-1.6,
    title='DAILY TIMESHEET', company='Site / Project', site='Site 22 – Al Reem Island', date='Tue 8 Dec',
    cols=['Date', 'Name', 'ID', 'In', 'Out', 'Hrs', 'Sign'],
    rows=[('8/12', 'R. Menon', '2041', '07:00', '17:30', '9.5'),
          ('8/12', 'A. Haddad', '2056', '07:00', '17:00', '9.0'),
          ('8/12', 'T. Okafor', '2073', '06:30', '17:30', '10.0'),
          ('8/12', 'L. Perera', '2088', '07:00', '19:30', '11.5'),
          ('8/12', 'S. Gurung', '2091', '07:15', '17:00', '9.0'),   # written 9.0, real 8.75 -> mismatch
          ('8/12', 'M. Rahman', '2102', '07:00', '17:00', '9.0'),
          ('8/12', 'J. Dela Cruz', '2117', '07:30', '17:30', '9.0'),
          ('8/12', 'K. Boateng', '2120', '07:00', '16:30', '8.5')],
    brk=1.0)
S2 = dict(  # cleaning: weekly sheet, one person
    key='ts-2', font='Kalam', size=31, ink='#151515', rot=1.3,
    title='WEEKLY TIME SHEET', company='Employee', site='Maria Santos · ID 3315', date='Week 50 · Marina Office Tower',
    cols=['Day', 'Date', 'Location', 'In', 'Out', 'Hrs', 'Sup.'],
    rows=[('Sun', '6/12', 'Tower B – L3', '08:00', '16:00', '8.0'),
          ('Mon', '7/12', 'Tower B – L3', '08:00', '16:00', '8.0'),
          ('Tue', '8/12', 'Tower B – L5', '08:00', '17:00', '9.0'),
          ('Wed', '9/12', 'Tower A – Lobby', '07:30', '16:00', '8.5'),
          ('Thu', '10/12', 'Tower A – Lobby', '08:00', '16:00', '8.0'),
          ('Fri', '11/12', 'Tower B – L3', '08:00', '13:00', '5.0')],
    brk=0.0)
S3 = dict(  # manpower supply: client sign-off sheet
    key='ts-3', font='Patrick Hand', size=33, ink='#20307a', rot=-0.8,
    title='MANPOWER TIMESHEET', company='Client', site='Harbour Logistics – Warehouse 4', date='Wed 9 Dec',
    cols=['Date', 'Worker', 'ID', 'In', 'Out', 'Hrs', 'Sign'],
    rows=[('9/12', 'P. Nair', '5012', '06:00', '15:00', '9.0'),
          ('9/12', 'H. Ali', '5019', '06:00', '15:00', '9.0'),
          ('9/12', 'D. Shrestha', '5027', '06:00', '18:00', '12.0'),
          ('9/12', 'F. Mensah', '5031', '07:00', '15:00', '8.0'),
          ('9/12', 'V. Kumar', '5044', '06:00', '15:00', '9.0'),
          ('9/12', 'E. Mwangi', '5050', '06:00', '14:30', '8.5')],
    brk=0.0)
SAMPLES = [S1, S2, S3]

def expected(s):
    rows = []
    for r in s['rows']:
        if s['key'] == 'ts-2':
            day, date, loc, a, b, h = r
            rows.append(dict(date=date, name='Maria Santos', employee_id='3315', location=loc, time_in=a, time_out=b, hours_written=float(h), confidence='high', note=''))
        else:
            date, name, eid, a, b, h = r
            rows.append(dict(date=date, name=name, employee_id=eid, location='', time_in=a, time_out=b, hours_written=float(h), confidence='high', note=''))
    if s['key'] == 'ts-3':
        rows[3]['confidence'] = 'medium'; rows[3]['note'] = 'In time corrected by hand (06:00 crossed out, 07:00 written).'
    hdr = dict(ts_1=dict(document_type='Daily timesheet', company_or_client='', site_or_project='Site 22 – Al Reem Island', period='8 Dec', break_hours=1.0),
               ts_2=dict(document_type='Weekly timesheet', company_or_client='', site_or_project='Marina Office Tower', period='Week 50', break_hours=0.0),
               ts_3=dict(document_type='Manpower timesheet', company_or_client='Harbour Logistics', site_or_project='Warehouse 4', period='9 Dec', break_hours=0.0))[s['key'].replace('-', '_')]
    return dict(header=hdr, rows=rows, unreadable_notes='')

# ---------- HTML of one photographed sheet ----------
def jit(text, rnd):
    out = []
    for w in text.split(' '):
        out.append(f'<span style="display:inline-block;transform:translateY({rnd.uniform(-2,2):.1f}px) rotate({rnd.uniform(-2.5,2.5):.1f}deg)">{w}</span>')
    return ' '.join(out)

def page(s):
    rnd = random.Random(s['key'])
    th = ''.join(f'<th>{c}</th>' for c in s['cols'])
    w = [11, 24, 10, 15, 13, 10, 11] if s['key'] != 'ts-2' else [8, 11, 29, 12, 12, 10, 9]
    cg = '<colgroup>' + ''.join(f'<col style="width:{x}%">' for x in w) + '</colgroup>'
    trs = ''
    for i, r in enumerate(s['rows']):
        cells = list(r) + [r[1].split(' ')[-1][:3] + '~' if s['key'] != 'ts-2' else 'ok']
        if s['key'] == 'ts-3' and i == 3:  # correction: crossed-out in time
            cells[3] = '<s style="text-decoration-thickness:3px">06:00</s> 07:00'
        tds = ''.join(f'<td>{c if "<s" in str(c) else jit(str(c), rnd)}</td>' for c in cells)
        trs += f'<tr>{tds}</tr>'
    blanks = ''.join('<tr>' + '<td>&nbsp;</td>' * len(s['cols']) + '</tr>' for _ in range(10 - len(s['rows'])))
    foot = ('Break 1 hr (12–1)' if s['brk'] else '') + ('<br>Supervisor: ____ ' + jit('checked', rnd) if s['key'] != 'ts-2' else '<br>Employee sign: ' + jit('M. Santos', rnd))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Caveat;src:url(file://{FS}/caveat/files/caveat-latin-500-normal.woff2)}}
@font-face{{font-family:Kalam;src:url(file://{FS}/kalam/files/kalam-latin-400-normal.woff2)}}
@font-face{{font-family:'Patrick Hand';src:url(file://{FS}/patrick-hand/files/patrick-hand-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:400;src:url(file://{FS}/inter/files/inter-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:700;src:url(file://{FS}/inter/files/inter-latin-700-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1200px;height:1600px;overflow:hidden;background:radial-gradient(ellipse at 40% 35%,#8a6a4a,#4a3524 70%,#2c1f15);font-family:Inter}}
.stage{{position:absolute;inset:0;perspective:1800px}}
.paper{{position:absolute;left:110px;top:120px;width:980px;height:1340px;background:linear-gradient(170deg,#fbf8ef,#f1ecdf 60%,#e9e2d1);
 transform:rotateX(7deg) rotateY({s['rot']*-1.5}deg) rotate({s['rot']}deg);box-shadow:0 40px 60px rgba(0,0,0,.45),0 4px 10px rgba(0,0,0,.3);padding:64px 58px}}
.paper:after{{content:"";position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,.35),transparent 35%,transparent 70%,rgba(0,0,0,.08))}}
h1{{text-align:center;font-weight:700;font-size:40px;letter-spacing:3px;color:#222}}
.sub{{display:flex;justify-content:center;gap:30px;font-size:21px;color:#555;margin:10px 0 18px}}
.hw{{font-family:'{s['font']}';color:{s['ink']};font-size:{s['size']+6}px;margin:0 0 18px 8px}}
table{{width:100%;border-collapse:collapse;color:#333;table-layout:fixed}}

th{{background:#ddd5c2;font-size:19px;font-weight:400;padding:8px 4px;border:1.5px solid #555}}
td{{border:1.5px solid #555;height:86px;text-align:center;font-family:'{s['font']}';color:{s['ink']};font-size:{s['size']}px;padding:0 4px}}
.ft{{margin-top:26px;font-family:'{s['font']}';color:{s['ink']};font-size:{s['size']-2}px;line-height:1.6}}
</style></head><body><div class="stage"><div class="paper">
<h1>{s['title']}</h1><div class="sub"><span>{s['company']} ______________</span><span>Date / Week ________</span></div>
<div class="hw">{jit(s['site'] + ' · ' + s['date'], rnd)}</div>
<table>{cg}<tr>{th}</tr>{trs}{blanks}</table><div class="ft">{foot}</div></div></div></body></html>"""

def photo(png, key):
    im = Image.open(io.BytesIO(png)).convert('RGB')
    a = np.asarray(im).astype(np.float32)
    h, w, _ = a.shape
    yy, xx = np.mgrid[0:h, 0:w]
    light = 1.06 - 0.22 * (((xx - w * .35) / w) ** 2 + ((yy - h * .3) / h) ** 2)   # uneven room light
    a = a * light[..., None]
    a += np.random.default_rng(hash(key) & 0xffff).normal(0, 4.5, a.shape)           # sensor noise
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
    return im

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1200, 'height': 1600})
        for s in SAMPLES:
            hp = f"{OUT}/_tmp.html"; open(hp, 'w').write(page(s))
            await pg.goto('file://' + hp); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300); os.remove(hp)
            im = photo(await pg.screenshot(), s['key'])
            im.save(f"{OUT}/{s['key']}.jpg", quality=82, optimize=True, progressive=True)
            t = im.copy(); t.thumbnail((360, 480)); t.save(f"{OUT}/{s['key']}-thumb.jpg", quality=78)
            sha = hashlib.sha1(open(f"{OUT}/{s['key']}.jpg", 'rb').read()).hexdigest()
            json.dump(dict(sha1=sha, result=expected(s)), open(f"{OUT}/{s['key']}.json", 'w'), ensure_ascii=False, indent=1)
            print(s['key'], sha, os.path.getsize(f"{OUT}/{s['key']}.jpg") // 1024, 'KB')
        await b.close()

asyncio.run(main())
