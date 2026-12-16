// Upload dry run, browser part (16 Dec 2026). Serves the unpacked folders with the PHP built-in server
// exactly as they would sit on the server (public_html/lp/ and <demo>/websites/) and tests them like a visitor.
// Landing pages: every page opened as /lp/<page>?utm..&gclid.., every same-origin request must load, the form is
// filled and sent to a MOCK contact.php in "strict" mode (only the README type list accepted); the POST must carry
// the README fields, the page's own type, the ad attribution (source / channel / campaign / gclid / page) and the
// page must show its thank-you message without opening WhatsApp. Then contact.php edge cases on 2 pages:
// HTTP 500, HTTP 200 + {"ok":false}, 303 redirect; and attribution kept after moving to another page.
// Website demos: crawl from /websites/index.html, every link / image / font must load inside /websites/.
// Usage: node browser.js <root>   (root from static.py; mock/ next to this file)  -> <root>/browser.json
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const {spawn, execSync} = require('child_process');
const root = path.resolve(process.argv[2]); const mock = path.join(__dirname, 'mock');
const site = path.join(root, 'site'), demo = path.join(root, 'demo');
const st = JSON.parse(fs.readFileSync(path.join(root, 'static.json')));
const README_FIELDS = ['name', 'company', 'phone', 'email', 'need', 'message', 'type', 'source', 'channel', 'campaign', 'page', 'gclid'];
// mock server files into the docroot
for (const f of ['contact.php']) fs.copyFileSync(path.join(mock, f), path.join(site, f));
fs.writeFileSync(path.join(site, 'privacy.html'), '<!doctype html><title>privacy stub</title>');
fs.writeFileSync(path.join(site, 'index.html'), '<!doctype html><title>home stub</title>');
fs.writeFileSync(path.join(site, 'thanks.html'), '<!doctype html><title>thanks</title>');
fs.copyFileSync(path.join(root, 'types.txt'), path.join(site, 'types.txt'));
const setMode = m => { fs.writeFileSync(path.join(site, 'mode.txt'), m); };
const readLog = () => { const p = path.join(site, 'log.jsonl'); if (!fs.existsSync(p)) return []; const l = fs.readFileSync(p, 'utf8').trim().split('\n').filter(Boolean).map(JSON.parse); fs.unlinkSync(p); return l; };
const srv = (dir, port) => spawn('php', ['-S', `127.0.0.1:${port}`, '-t', dir], {stdio: 'ignore'});
const s1 = srv(site, 8731), s2 = srv(demo, 8732);
const P = [], W = [], INFO = {lp: {}, edge: {}, demo: {}};
(async () => {
  await new Promise(r => setTimeout(r, 800));
  const b = await chromium.launch();
  const newPage = async (w = 1440) => {
    const ctx = await b.newContext({viewport: {width: w, height: 900}}); const p = await ctx.newPage();
    const bad = [], errs = [], popups = [];
    await p.route(/googleapis|gstatic|googletagmanager|google-analytics/, r => r.abort());
    p.on('response', r => { const u = r.url(); if (u.startsWith('http://127.0.0.1') && r.status() >= 400 && !u.endsWith('/contact.php')) bad.push(`${r.status()} ${u}`); });
    p.on('requestfailed', r => { const u = r.url(); if (u.startsWith('http://127.0.0.1')) bad.push(`failed ${u}`); });
    p.on('pageerror', e => errs.push(e.message));
    ctx.on('page', np => popups.push(np));
    return {ctx, p, bad, errs, popups};
  };
  const fill = async p => {
    await p.fill('#lead [name=name]', 'Dry Run Test'); await p.fill('#lead [name=phone]', '+971 50 000 0000');
    if (await p.$('#lead [name=email]')) await p.fill('#lead [name=email]', 'test@example.com');
    if (await p.$('#lead [name=company]')) await p.fill('#lead [name=company]', 'Test Company LLC');
    const sel = await p.$('#lead select[name=need]');
    if (sel) { const v = await sel.evaluate(s => [...s.options].map(o => o.value).filter(Boolean)[0] || ''); if (v) await sel.selectOption(v); }
    if (await p.$('#lead [name=message]')) await p.fill('#lead [name=message]', 'Upload dry run — please ignore.');
  };
  const submit = async (p) => { await p.click('#lead button[type=submit], #lead button'); await p.waitForTimeout(700); };
  const okShown = p => p.evaluate(() => { const o = document.querySelector('#lead .ok'); return !!o && getComputedStyle(o).display !== 'none'; });
  // ---------- 1. every landing page, contact.php strict ----------
  setMode('strict'); readLog();
  const lpPages = Object.keys(st.info.page_types).sort();
  for (const f of lpPages) {
    const r = {problems: []}; const {ctx, p, bad, errs, popups} = await newPage(f.endsWith('-ar.html') ? 390 : 1440);
    await p.goto(`http://127.0.0.1:8731/lp/${f}?utm_source=google&utm_medium=cpc&utm_campaign=dryrun-${f.replace('.html', '')}&gclid=DRYRUN123`, {waitUntil: 'load'});
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 700) { scrollTo(0, y); await new Promise(z => setTimeout(z, 40)); } });
    await p.waitForTimeout(300);
    // the two root-relative links must point at the live site's own pages
    const links = await p.evaluate(() => [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href')).filter(h => h.startsWith('/')));
    r.rootLinks = [...new Set(links)];
    await fill(p); await submit(p);
    const log = readLog();
    if (log.length !== 1) r.problems.push(`contact.php got ${log.length} POSTs`);
    else {
      const q = log[0].post, keys = Object.keys(q);
      const miss = README_FIELDS.filter(k => !keys.includes(k)), extra = keys.filter(k => !README_FIELDS.includes(k));
      if (miss.length) r.problems.push(`POST missing fields ${miss}`);
      if (extra.length) r.problems.push(`POST has fields not in README ${extra}`);
      if (q.type !== st.info.page_types[f]) r.problems.push(`type ${q.type} != ${st.info.page_types[f]}`);
      if (q.source !== 'google' || q.channel !== 'cpc' || q.gclid !== 'DRYRUN123' || q.campaign !== `dryrun-${f.replace('.html', '')}`) r.problems.push(`attribution ${JSON.stringify([q.source, q.channel, q.campaign, q.gclid])}`);
      if (!/^lp\//.test(q.page || '')) r.problems.push(`page field ${q.page}`);
      if (q.name !== 'Dry Run Test' || !q.phone) r.problems.push('name/phone not posted');
      r.type = q.type; r.page = q.page; r.need = q.need;
      if (!q.need) W.push(`${f}: "need" empty after choosing the first option`);
    }
    if (!(await okShown(p))) r.problems.push('thank-you message not shown');
    if (popups.length) r.problems.push('WhatsApp opened although contact.php accepted');
    if (bad.length) r.problems.push(`same-origin load errors ${bad.slice(0, 4).join(' ')}`);
    if (errs.length) r.problems.push(`script errors ${errs.join(' | ')}`);
    r.problems.forEach(x => P.push(`${f}: ${x}`)); INFO.lp[f] = r; await ctx.close();
  }
  // ---------- 2. contact.php edge cases ----------
  for (const f of ['ai-payroll.html', 'nurseries-ar.html']) for (const mode of ['500', 'json-error', 'redirect']) {
    setMode(mode); readLog(); const {ctx, p, popups} = await newPage();
    await p.goto(`http://127.0.0.1:8731/lp/${f}`, {waitUntil: 'load'}); await fill(p); await submit(p); await p.waitForTimeout(500);
    const res = {posted: readLog().length, ok_shown: await okShown(p), whatsapp_opened: popups.length > 0,
      wa_url: popups[0] ? decodeURIComponent(popups[0].url()).slice(0, 80) : ''};
    INFO.edge[`${f} ${mode}`] = res; await ctx.close();
  }
  // ---------- 3. attribution kept across pages (ad click lands on one page, visitor opens websites.html) ----------
  setMode('ok'); readLog();
  { const {ctx, p} = await newPage();
    await p.goto('http://127.0.0.1:8731/lp/contracting.html?utm_source=meta&utm_medium=paid-social&utm_campaign=m1-wa&fbclid=FB1', {waitUntil: 'load'});
    await p.click('a[href="websites.html"]'); await p.waitForLoadState('load'); await fill(p); await submit(p);
    const q = (readLog()[0] || {}).post || {}; INFO.carry = {url: p.url(), source: q.source, channel: q.channel, campaign: q.campaign, type: q.type, page: q.page};
    if (q.source !== 'meta' || q.campaign !== 'm1-wa' || q.type !== 'website') P.push(`attribution not kept from contracting -> websites: ${JSON.stringify(INFO.carry)}`);
    await ctx.close(); }
  // ---------- 4. website demos inside /websites/ ----------
  { const seen = new Set(), queue = ['/websites/index.html']; const {ctx, p, bad, errs} = await newPage();
    while (queue.length) {
      const u = queue.shift(); if (seen.has(u)) continue; seen.add(u);
      const resp = await p.goto('http://127.0.0.1:8732' + u, {waitUntil: 'load'});
      if (!resp || resp.status() !== 200) { P.push(`demo ${u}: HTTP ${resp && resp.status()}`); continue; }
      await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 900) { scrollTo(0, y); await new Promise(z => setTimeout(z, 25)); } });
      const hrefs = await p.evaluate(() => [...document.querySelectorAll('a[href]')].map(a => a.href));
      for (const h of hrefs) { const x = new URL(h); if (x.origin === 'http://127.0.0.1:8732' && x.pathname.endsWith('.html')) { if (!x.pathname.startsWith('/websites/')) P.push(`demo ${u}: link leaves /websites/ -> ${x.pathname}`); else queue.push(x.pathname); }
        else if (x.origin === 'http://127.0.0.1:8732' && x.pathname.endsWith('/')) queue.push(x.pathname + 'index.html'); }
    }
    INFO.demo = {pages_reached: seen.size, load_errors: [...new Set(bad)].slice(0, 10), script_errors: errs.slice(0, 5)};
    if (seen.size !== st.info.demo_pages) P.push(`demo crawl reached ${seen.size} of ${st.info.demo_pages} pages`);
    [...new Set(bad)].forEach(x => P.push(`demo load error ${x}`)); errs.forEach(x => P.push(`demo script error ${x}`));
    await ctx.close(); }
  await b.close(); s1.kill(); s2.kill();
  fs.writeFileSync(path.join(root, 'browser.json'), JSON.stringify({problems: P, warnings: W, info: INFO}, null, 1));
  console.log(`browser: ${P.length} problems, ${W.length} warnings; lp ${lpPages.length} pages, demo ${INFO.demo.pages_reached} pages`);
  P.slice(0, 30).forEach(x => console.log(' P', x)); W.slice(0, 10).forEach(x => console.log(' W', x));
  console.log(' edge:', JSON.stringify(INFO.edge, null, 0)); console.log(' carry:', JSON.stringify(INFO.carry));
})().catch(e => { console.error(e); s1.kill(); s2.kill(); process.exit(1); });
