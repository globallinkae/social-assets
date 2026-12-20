// P7 v2.1 request-flow check (20 Dec 2026). Usage: node check_request.js <lp-dir> [--shots dir]
// Every page at 1440 + 390 px: 2 request buttons (header, hero) pointing to the form section that exists; hero button
// fully visible, text says "Microsoft Teams"; Mon-Thu note under it; no overflow; floating WhatsApp; no booking link /
// data-book / {BOOKING_URL}; form has the 22:09 questions (industry, meeting radio with online default, day, time) and
// a staff/children question (size select or a size "need" list); hero click scrolls to the form (390);
// fill + submit with contact.php mocked: POST carries industry, meeting, day, time (+ size when present).
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path'); const http = require('http');
const dir = path.resolve(process.argv[2]);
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
    const probs = []; const src = fs.readFileSync(path.join(dir, f), 'utf8');
    for (const s of ['{BOOKING_URL}', 'data-book', 'PRIVATE_BOOKING_LINK', 'outlook.office365.com/book', 'Muhammad Abrar', 'محمد أبرار', 'founder', 'مؤسس'])
      if (src.includes(s)) probs.push(`contains ${s}`);
    for (const w of [1440, 390]) {
      const p = await b.newPage({viewport: {width: w, height: 900}}); const errs = [];
      await p.route(/googleapis|gstatic|googletagmanager|google-analytics/, r => r.abort());
      p.on('pageerror', e => errs.push(e.message));
      await p.goto(base + f, {waitUntil: 'load'});
      const r = await p.evaluate(() => {
        const rq = [...document.querySelectorAll('a[data-req]')];
        const hero = document.querySelector('.cta a[data-req]'); const hr = hero && hero.getBoundingClientRect();
        const fm = document.getElementById('lead'); const q = n => fm && fm.querySelector(`[name="${n}"]`);
        const need = q('need'); const needSize = need && /children|staff|cleaners|workers|Under 50|طفل|موظف|عامل|أقل من 50/.test(need.textContent);
        const rad = fm ? [...fm.querySelectorAll('input[name="meeting"]')] : [];
        return {n: rq.length, ids: rq.map(a => a.getAttribute('href').startsWith('#') && !!document.getElementById(a.getAttribute('href').slice(1))),
          heroVis: !!hr && hr.width > 0 && hr.right <= innerWidth + 1 && hr.left >= -1, heroText: hero ? hero.textContent : '',
          note: !!document.querySelector('.rq-note') && /Monday to Thursday|من الإثنين إلى الخميس/.test(document.querySelector('.rq-note').textContent),
          ov: document.documentElement.scrollWidth - innerWidth, float: !!document.querySelector('a.float[href*="wa.me"]'),
          ind: !!q('industry'), size: !!q('size') || needSize, radios: rad.length, def: rad[0] && rad[0].checked && /Teams/.test(rad[0].value),
          day: q('day') ? q('day').options.length : 0, time: q('time') ? q('time').options.length : 0};
      });
      if (r.n !== 2 || r.ids.some(x => !x)) probs.push(`${w}: request buttons ${r.n} ${r.ids}`);
      if (!r.heroVis) probs.push(`${w}: hero request button not fully visible`);
      if (!/Microsoft Teams/.test(r.heroText)) probs.push(`${w}: hero text "${r.heroText}"`);
      if (!r.note) probs.push(`${w}: Mon-Thu note missing`);
      if (r.ov > 0) probs.push(`${w}: overflow ${r.ov}px`);
      if (!r.float) probs.push(`${w}: no floating WhatsApp`);
      if (!r.ind || !r.size || r.radios !== 2 || !r.def || r.day !== 5 || r.time !== 3) probs.push(`${w}: form fields ${JSON.stringify(r)}`);
      if (errs.length) probs.push(`${w}: script error ${errs[0]}`);
      if (w === 390 && r.n) {
        const u0 = p.url(); await p.click('.cta a[data-req]'); await p.waitForTimeout(300);
        const st = await p.evaluate(() => ({y: scrollY, u: location.href}));
        if (!st.u.startsWith(u0.split('#')[0]) || st.y < 300) probs.push(`390: hero click did not scroll to the form (y=${st.y})`);
      }
      if (w === 1440) {
        let posted = null; await p.route('**/contact.php', async rt => { posted = rt.request().postData() || ''; await rt.fulfill({status: 200, body: 'ok'}); });
        await p.fill('#lead [name=name]', 'Test Person'); await p.fill('#lead [name=phone]', '+971500000000');
        try { await p.check('#lead input[name=meeting] >> nth=1', {timeout: 2000}); await p.selectOption('#lead [name=day]', {index: 2}, {timeout: 2000}); await p.selectOption('#lead [name=time]', {index: 1}, {timeout: 2000}); }
        catch (e) { probs.push('could not fill meeting/day/time'); }
        await p.click('#lead button[type=submit]'); await p.waitForTimeout(300);
        const fields = {}; (posted || '').split(/\r?\n/).forEach((l, i, a) => { const m = l.match(/name="([^"]+)"/); if (m) fields[m[1]] = (a[i + 2] || '').trim(); });
        if (posted === null) probs.push('form did not POST');
        else { for (const k of ['industry', 'meeting', 'day', 'time', 'name', 'phone', 'type']) if (!(k in fields)) probs.push('POST missing ' + k);
          if (!/visit|زيارة/.test(fields.meeting || '')) probs.push('meeting radio not posted: ' + fields.meeting); }
        const ok = await p.evaluate(() => getComputedStyle(document.querySelector('#lead .ok')).display !== 'none');
        if (!ok) probs.push('no thank-you message');
      }
      if (shots && /^(nurseries|websites|ai-payroll|cleaning)(-ar)?\.html$/.test(f)) {
        await p.evaluate(() => scrollTo(0, 0)); await p.screenshot({path: path.join(shots, `${f.replace('.html', '')}-${w}-hero.png`)});
        await p.evaluate(() => document.getElementById('lead').scrollIntoView()); await p.screenshot({path: path.join(shots, `${f.replace('.html', '')}-${w}-form.png`)}); }
      await p.close();
    }
    if (probs.length) { bad++; console.log(f, probs.join(' | ')); }
  }
  console.log(`pages ${pages.length} with request-flow problems ${bad}`); await b.close(); srv.close(); process.exit(bad ? 1 : 0);
})();
