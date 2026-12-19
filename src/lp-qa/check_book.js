// P7 v2.0 booking-button check. Usage: node check_book.js <lp-dir> [expected-booking-url|placeholder] [--shots dir]
// Every page: 3 booking buttons (header, hero, form section); hero button visible at 1440 + 390 px with no overflow;
// placeholder mode -> buttons point to #demo/#quote/#lead that exist and clicking scrolls (no navigation);
// real-link mode -> buttons open the booking link in a new tab; WhatsApp float still there; text says "Microsoft Teams".
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path'); const http = require('http');
const dir = path.resolve(process.argv[2]); const want = process.argv[3] || 'placeholder';
const si = process.argv.indexOf('--shots'); const shots = si > 0 ? process.argv[si + 1] : null;
const mime = {'.html': 'text/html; charset=utf-8', '.jpg': 'image/jpeg', '.png': 'image/png', '.svg': 'image/svg+xml', '.webp': 'image/webp'};
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]); const p = path.join(dir, u.replace(/^\/lp\//, ''));
  if (u.startsWith('/lp/') && fs.existsSync(p) && fs.statSync(p).isFile()) { r.writeHead(200, {'content-type': mime[path.extname(p)] || 'application/octet-stream'}); fs.createReadStream(p).pipe(r); }
  else { r.writeHead(404); r.end('nf'); } }).listen(0);
const base = `http://127.0.0.1:${srv.address().port}/lp/`;
(async () => {
  const b = await chromium.launch(); let bad = 0;
  const pages = fs.readdirSync(dir).filter(f => f.endsWith('.html')).sort();
  for (const f of pages) {
    const probs = [];
    for (const w of [1440, 390]) {
      const p = await b.newPage({viewport: {width: w, height: 900}}); const errs = [];
      await p.route(/googleapis|gstatic|googletagmanager|google-analytics/, r => r.abort());
      p.on('pageerror', e => errs.push(e.message));
      await p.goto(base + f, {waitUntil: 'load'});
      const r = await p.evaluate(() => {
        const bk = [...document.querySelectorAll('a[data-book]')];
        const hero = document.querySelector('.cta a[data-book]'); const hr = hero && hero.getBoundingClientRect();
        return {n: bk.length, hrefs: bk.map(a => a.getAttribute('href')), targets: bk.map(a => a.target),
          ids: bk.map(a => a.getAttribute('href').startsWith('#') ? !!document.getElementById(a.getAttribute('href').slice(1)) : null),
          heroVis: !!hr && hr.width > 0 && hr.right <= innerWidth + 1 && hr.left >= -1, heroText: hero ? hero.textContent : '',
          ov: document.documentElement.scrollWidth - innerWidth, float: !!document.querySelector('a.float[href*="wa.me"]')};
      });
      if (r.n !== 3) probs.push(`${w}: ${r.n} booking buttons`);
      if (!r.heroVis) probs.push(`${w}: hero booking button not fully visible`);
      if (!/Microsoft Teams/.test(r.heroText)) probs.push(`${w}: hero text "${r.heroText}"`);
      if (r.ov > 0) probs.push(`${w}: overflow ${r.ov}px`);
      if (!r.float) probs.push(`${w}: no floating WhatsApp`);
      if (errs.length) probs.push(`${w}: script error ${errs[0]}`);
      if (want === 'placeholder') { if (r.hrefs.some((h, i) => !h.startsWith('#') || !r.ids[i])) probs.push(`${w}: fallback hrefs ${r.hrefs}`); }
      else if (r.hrefs.some(h => h !== want) || r.targets.some(t => t !== '_blank')) probs.push(`${w}: booking hrefs ${r.hrefs}`);
      if (want === 'placeholder' && w === 390) {           // click the hero button: page must stay and scroll to the form
        const u0 = p.url(); await p.click('.cta a[data-book]'); await p.waitForTimeout(300);
        const st = await p.evaluate(() => ({y: scrollY, u: location.href}));
        if (!st.u.startsWith(u0.split('#')[0]) || st.y < 300) probs.push(`390: hero click did not scroll to the form (y=${st.y})`);
      }
      if (shots && (f.startsWith('nurseries') || f.startsWith('websites') || f.startsWith('ai-payroll'))) {
        await p.evaluate(() => scrollTo(0, 0)); await p.screenshot({path: path.join(shots, `${f.replace('.html', '')}-${w}.png`)}); }
      await p.close();
    }
    if (probs.length) { bad++; console.log(f, probs.join(' | ')); }
  }
  console.log(`pages ${pages.length} with booking problems ${bad} (mode: ${want})`); await b.close(); srv.close(); process.exit(bad ? 1 : 0);
})();
