// Playwright check of ALL landing pages in one lp/ folder (served over http as /lp/):
// layout at 1440 + 390 px (horizontal overflow, broken images after scrolling, images without alt, script errors),
// WhatsApp links, and the lead form: empty submit, submit with contact.php OK (POST fields), submit with contact.php failing (WhatsApp fallback).
// Usage: node check.js <lp-dir> [--shots <dir>]
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path'); const http = require('http');
const dir = path.resolve(process.argv[2]); const si = process.argv.indexOf('--shots'); const shots = si > 0 ? process.argv[si + 1] : null;
const mime = {'.html': 'text/html; charset=utf-8', '.jpg': 'image/jpeg', '.png': 'image/png', '.svg': 'image/svg+xml', '.webp': 'image/webp'};
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]); const p = path.join(dir, u.replace(/^\/lp\//, ''));
  if (u.startsWith('/lp/') && fs.existsSync(p) && fs.statSync(p).isFile()) { r.writeHead(200, {'content-type': mime[path.extname(p)] || 'application/octet-stream'}); fs.createReadStream(p).pipe(r); }
  else { r.writeHead(404); r.end('nf'); } }).listen(0);
const base = `http://127.0.0.1:${srv.address().port}/lp/`;
(async () => {
  const b = await chromium.launch(); const res = []; let bad = 0;
  const pages = fs.readdirSync(dir).filter(f => f.endsWith('.html')).sort();
  for (const f of pages) {
    const slug = f.replace('.html', ''), basePg = slug.replace(/-ar$/, ''); const out = {page: f, problems: []};
    for (const w of [1440, 390]) {
      const p = await b.newPage({viewport: {width: w, height: 900}}); const errs = [];
      await p.route(/googleapis|gstatic|googletagmanager|google-analytics/, r => r.abort());
      p.on('pageerror', e => errs.push(e.message));
      await p.goto(base + f, {waitUntil: 'load'});
      await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } scrollTo(0, 0); });
      await p.waitForTimeout(400);
      const r = await p.evaluate(() => ({ov: document.documentElement.scrollWidth - innerWidth,
        broken: [...document.images].filter(i => !i.complete || !i.naturalWidth).map(i => i.getAttribute('src')),
        noalt: [...document.images].filter(i => !i.hasAttribute('alt')).map(i => i.getAttribute('src')),
        wa: [...document.querySelectorAll('a[href*="wa.me"]')].map(a => a.href),
        small: w => 0}));
      if (r.ov > 0) out.problems.push(`${w}px overflow ${r.ov}px`);
      if (r.broken.length) out.problems.push(`${w}px broken images ${r.broken.join(' ')}`);
      if (w === 1440 && r.noalt.length) out.problems.push(`images without alt ${r.noalt.join(' ')}`);
      if (errs.length) out.problems.push(`${w}px script errors ${errs.join(' | ')}`);
      if (w === 1440) { out.wa = r.wa.length; if (!r.wa.length) out.problems.push('no WhatsApp link');
        if (r.wa.some(h => !h.startsWith('https://wa.me/971505242292'))) out.problems.push('WhatsApp link to another number'); }
      if (shots) await p.screenshot({path: path.join(shots, `${slug}-${w}.png`), fullPage: false});
      await p.close();
    }
    // form tests
    const hasForm = fs.readFileSync(path.join(dir, f), 'utf8').includes('id="lead"');
    if (hasForm) for (const mode of ['empty', 'ok', 'fail']) {
      const p = await b.newPage({viewport: {width: 1440, height: 900}}); let posted = null; const opened = [];
      await p.route(/googleapis|gstatic|googletagmanager|google-analytics/, r => r.abort());
      await p.route('**/contact.php', async r => { posted = r.request().postData() || ''; await r.fulfill({status: mode === 'fail' ? 500 : 200, body: 'ok'}); });
      await p.addInitScript(() => { window.__open = []; window.open = (u) => { window.__open.push(u); return null; }; });
      await p.goto(base + f + '?utm_source=test&utm_medium=cpc&utm_campaign=qa', {waitUntil: 'load'});
      if (mode !== 'empty') { await p.fill('#lead [name=name]', 'Test Person'); await p.fill('#lead [name=phone]', '+971500000000');
        if (await p.$('#lead [name=company]')) await p.fill('#lead [name=company]', 'Test Co'); }
      await p.evaluate(() => document.querySelector('#lead button[type=submit],#lead button').click());
      await p.waitForTimeout(500);
      const st = await p.evaluate(() => ({open: window.__open, ok: (() => { const o = document.querySelector('#lead .ok'); return o ? getComputedStyle(o).display !== 'none' : null; })()}));
      if (mode === 'empty') { out.emptySubmitPosts = posted !== null; if (posted !== null) out.problems.push('empty form is sent (required fields not enforced)'); }
      if (mode === 'ok') { const fields = {}; (posted || '').split(/\r?\n/).forEach((l, i, a) => { const m = l.match(/name="([^"]+)"/); if (m) fields[m[1]] = (a[i + 2] || '').trim(); });
        if (posted === null) out.problems.push('form did not POST to contact.php');
        else { if (!['type', 'page', 'source', 'channel', 'campaign'].every(k => k in fields)) out.problems.push('POST missing fields ' + JSON.stringify(Object.keys(fields)));
          out.type = fields.type; if (fields.source !== 'test' || fields.channel !== 'cpc' || fields.campaign !== 'qa') out.problems.push('UTM not passed ' + JSON.stringify(fields)); }
        if (!st.ok) out.problems.push('no thank-you message after OK'); }
      if (mode === 'fail') { if (!st.open.length || !st.open[0].includes('wa.me/971505242292') || !decodeURIComponent(st.open[0]).includes('Test Person')) out.problems.push('no WhatsApp fallback when contact.php fails ' + JSON.stringify(st.open)); }
      await p.close();
    } else out.problems.push('no #lead form');
    if (out.problems.length) { bad++; console.log(f, out.problems); }
    res.push(out);
  }
  fs.writeFileSync(process.env.OUT || 'check-results.json', JSON.stringify(res, null, 1));
  console.log('pages', pages.length, 'pages with problems', bad); await b.close(); srv.close();
})();
