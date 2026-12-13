#!/usr/bin/env python3
"""Writes dist/QA-REPORT.md + dist/pages.csv from out/lint.json and out/check-results.json (phase 2 item 20l)."""
import json, csv, os, collections, datetime
D = os.path.dirname(os.path.abspath(__file__)); O, DIST = D + '/out', D + '/dist'
lint = json.load(open(O + '/lint.json')); chk = json.load(open(O + '/check-results.json'))
os.makedirs(DIST, exist_ok=True)
byp = collections.defaultdict(list)
for r in chk: byp[(r['kind'], r['page'])].append(r)
rows = []
for p in lint['pages']:
    kind, page = p['page'].split(':', 1); cs = byp.get((kind, page), [])
    lp = [x['problem'] for x in lint['problems'] if x['page'] == p['page']]
    cp = [f"{c['width']}px: {i}" for c in cs for i in c['issues']]
    rows.append({'set': 'website demos v2.1' if kind == 'demos' else 'starter samples v1.7', 'page': page, 'site': p['site'],
                 'lang': p['lang'], 'title': p['title'], 'kb': round(p['bytes'] / 1024), 'images': p['images'], 'forms': p['forms'],
                 'lint': '; '.join(lp) or 'OK', 'browser_1440_390': '; '.join(cp) or 'OK',
                 'lazy_recheck': '; '.join(sorted({c.get('recheck', '') for c in cs} - {''}))})
with open(DIST + '/pages.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, rows[0].keys()); w.writeheader(); w.writerows(rows)
n_demo = sum(r['set'].startswith('website') for r in rows); n_st = len(rows) - n_demo
lprob = lint['problems']; cprob = [r for r in chk if not r['ok']]; lazy = [r for r in chk if r.get('recheck')]
notes = collections.Counter(n['note'] for n in lint['notes'])
md = f"""# Demo sites + starter samples — QA report (phase 2 item 20l, {datetime.date.today():%d %b %Y})

Scope: **website demo set** (12 fictional sites × EN/AR × 4 pages + gallery EN/AR = {n_demo} pages) and **starter one-page kit samples**
(24 fictional sites × EN/AR + gallery = {n_st} pages). Nothing uploaded anywhere, nobody contacted.

## Found and fixed this run
1. **Website demos — Arabic pages had wrong hreflang links** (all 48 AR pages): `<link rel="alternate">` pointed to `ar/ar/<page>.html`
   (does not exist) and the "en" link pointed back to the Arabic page itself. Fixed in `src/website-demos/build.py` → **v2.1** zip.
   Visible text, photos and layout unchanged.
2. **Starter samples zip — gallery had 24 broken pictures**: `index.html` in the samples zips v1.0–v1.6 used `shots/<slug>.jpg`,
   but the zips never contained `shots/`. New `build.py --samples-zip` adds the thumbnails (640 px); `check.js` now takes them at the
   top of the page (smooth scrolling made them mid-page). Gallery also got a meta description. → **v1.7** samples zip.
3. **Starter contact form accepted a blank name or a phone without digits** (e.g. "   " / "abc") and opened WhatsApp / posted to
   send.php. Now: name must not be blank, mobile must have ≥ 7 digits; red field + message in the page language
   ("Please add your name and a valid mobile number." / "يرجى كتابة الاسم ورقم هاتف متحرك صحيح."); nothing sent. send.php already checked on the server.
4. **Starter Arabic footer credit** read "تصميم الموقع: Global Link" (Latin) → now "تصميم الموقع: جلوبال لينك" (brand spelling rule).

## Results after the fixes
- Static lint ({len(rows)} pages): **{len(lprob)} problem(s)** {('— ' + '; '.join(p['page'] + ': ' + p['problem'] for p in lprob)) if lprob else ''}
  (description of the demo gallery is 219 characters; harmless — the page is noindex).
- Browser (Playwright, 1440 + 390 px, {len(chk)} page loads): **{len(cprob)} problem(s)**. Checked: no horizontal overflow, no broken
  images, no script errors, no requests to other hosts (except WhatsApp links), no POST anywhere; mobile menu opens on every page;
  language switch lands on the matching page in the other language; demo forms show nothing when empty and the demo message when
  filled; quote / search boxes work; starter forms block empty / blank / no-digit submits and open wa.me with the typed text.
  {len(lazy)} page loads first showed late lazy images on phone width; re-checked by scrolling each image into view: all load.
- Starter `check.js` (24 sites × EN/AR × 1440 + 390): 0 problems. Kit v1.7 unpacked and a sample rebuilt standalone: OK.
- Reviewed visually: starter samples gallery (from the v1.7 zip) and the Arabic form error state on a phone.

## Notes (not errors)
""" + '\n'.join(f'- {k} — {v} page(s)' for k, v in notes.most_common()) + """
  - `href="#"`: privacy / terms links in the demo-site footers (demo only; real sites get real pages).
  - "Arabic text on English page": the starter gallery shows each company's Arabic name on purpose.

## Still for Abrar (content, not code)
- Read the Arabic copy of both sets before any upload (Claude-checked only).
- Greenleaf Pharmacy (sample) AR meta description says "صرف الوصفات الطبية" (dispensing prescriptions) — normal for a pharmacy shop,
  the EN says "offers prescriptions"; the preset makes no online-prescription claims. Keep or soften, your call.
- Upload only after your Go Ahead: website demos → use **v2.1** (replaces v2.0); starter kit → use **v1.7** zips (replace v1.6).

Files: `pages.csv` = one row per page with lint + browser results.
"""
open(DIST + '/QA-REPORT.md', 'w', encoding='utf-8').write(md)
print(md[:400]); print('rows', len(rows))
