// Playwright QA for the website demo set + starter one-page samples (phase 2 item 20l, 13 Dec 2026).
// usage: node check.js <demosBase> <starterBase> <demosOutDir> <starterOutDir>   (each out dir served over http)
// Per page at 1440 + 390 px: horizontal overflow, broken images, console/script errors, requests to other hosts.
// Functional: mobile menu opens (390), language switch lands on the counterpart page, forms:
//   demos   — empty form shows no "thank you", filled form shows the demo message, nothing is POSTed anywhere;
//             quote / search boxes show their demo message or go to an existing page.
//   starter — empty / blank-name / no-digit phone opens nothing and shows the message; filled form opens wa.me with the text.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [DB, SB, DD, SD] = process.argv.slice(2);
const OUT = process.env.OUT || 'out/check-results.json';
function pages(root, kind) {
  const r = [];
  const walk = d => fs.readdirSync(d, { withFileTypes: true }).forEach(e => {
    const p = path.join(d, e.name);
    if (e.isDirectory()) { if (!['assets', 'shots'].includes(e.name)) walk(p); }
    else if (e.name.endsWith('.html')) r.push(path.relative(root, p));
  });
  walk(root); return r.sort().map(rel => ({ kind, rel }));
}
(async () => {
  const list = [...pages(DD, 'demos'), ...pages(SD, 'starter')];
  const b = await chromium.launch(); const results = []; let problems = 0;
  for (const { kind, rel } of list) for (const w of [1440, 390]) {
    const base = kind === 'demos' ? DB : SB; const url = `${base}/${rel}`;
    const p = await b.newPage({ viewport: { width: w, height: w > 500 ? 900 : 844 } });
    const errs = [], ext = [], posts = [];
    p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    p.on('pageerror', x => errs.push(String(x)));
    p.on('request', q => { const u = q.url(); if (!u.startsWith(base.replace(/\/$/, '')) && !u.startsWith('data:')) ext.push(u); if (q.method() === 'POST') posts.push(u); });
    await p.addInitScript(() => { window.__opened = []; window.open = (u) => { window.__opened.push(String(u)); return null; }; });
    await p.goto(url, { waitUntil: 'networkidle' });
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 30)); } window.scrollTo(0, 0); });
    await p.waitForFunction(() => [...document.images].every(i => i.complete), null, { timeout: 5000 }).catch(() => {});
    const r = await p.evaluate(() => ({
      over: document.documentElement.scrollWidth - document.documentElement.clientWidth,
      broken: [...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src')),
      lang: document.documentElement.lang,
    }));
    const issues = [];
    if (r.over > 0) issues.push(`horizontal overflow ${r.over}px`);
    if (r.broken.length) issues.push(`broken images ${r.broken.slice(0, 3).join(', ')}`);
    if (errs.length) issues.push(`script errors ${errs.slice(0, 2).join(' | ')}`);
    const gallery = !rel.includes('/');
    // mobile menu
    if (w === 390 && !gallery) {
      const btn = kind === 'demos' ? '.burger' : '.mbtn', nav = kind === 'demos' ? '.nav' : 'nav.main';
      if (await p.locator(btn).isVisible().catch(() => false)) {
        await p.click(btn); await p.waitForTimeout(250);
        const open = await p.evaluate(n => { const el = document.querySelector(n); const a = el && el.querySelector('a'); return !!(el && el.classList.contains('open') && a && a.getBoundingClientRect().height > 0); }, nav);
        if (!open) issues.push('mobile menu did not open');
        await p.click(btn).catch(() => {});
      } else issues.push('no mobile menu button at 390 px');
    }
    // forms (desktop pass only)
    if (w === 1440 && kind === 'demos' && await p.locator('form.f').count()) {
      const f = p.locator('form.f').first();
      await f.locator('button[type=submit]').click(); await p.waitForTimeout(150);
      if (await f.locator('.fok').isVisible()) issues.push('demo form: empty form shows thank-you');
      const inputs = f.locator('input[required]');
      await inputs.nth(0).fill('Test Person'); await inputs.nth(1).fill('050 123 4567');
      await f.locator('button[type=submit]').click(); await p.waitForTimeout(200);
      if (!await f.locator('.fok').isVisible()) issues.push('demo form: filled form shows no demo message');
    }
    if (w === 1440 && kind === 'demos') {
      const n = await p.locator('form.qcard, form.search').count();
      for (let i = 0; i < n; i++) {
        const q = p.locator('form.qcard, form.search').nth(i);
        const go = await q.getAttribute('data-go'); const hasOk = await q.locator('.qok').count();
        if (!hasOk && go) { const tgt = path.normalize(path.join(path.dirname(path.join(DD, rel)), go.split('#')[0])); if (!fs.existsSync(tgt)) issues.push(`quote/search box goes to missing ${go}`); }
        if (!hasOk && !go) issues.push('quote/search box has neither a demo message nor a target');
        if (hasOk) {
          await q.locator('input[required]').evaluateAll(els => els.forEach(e => { e.value = e.type === 'tel' ? '0501234567' : 'Test'; }));
          await q.evaluate(f => f.requestSubmit()); await p.waitForTimeout(150);
          if (!await q.locator('.qok').isVisible()) issues.push('quote box: no demo message after submit');
        }
      }
    }
    if (w === 1440 && kind === 'starter' && await p.locator('#cf').count()) {
      const f = p.locator('#cf'); const send = f.locator('button[type=submit]');
      await send.click(); await p.waitForTimeout(150);
      let op = await p.evaluate(() => window.__opened.length); if (op) issues.push('starter form: empty form opened WhatsApp');
      await f.locator('[name=name]').fill('   '); await f.locator('[name=phone]').fill('abc'); await send.click(); await p.waitForTimeout(150);
      op = await p.evaluate(() => window.__opened.length); const msg = await f.locator('.fmsg').innerText();
      if (op) issues.push('starter form: blank name / no-digit phone opened WhatsApp');
      if (!msg.trim()) issues.push('starter form: no message shown for a blocked submit');
      await f.locator('[name=name]').fill('Test Person'); await f.locator('[name=phone]').fill('050 123 4567'); await send.click(); await p.waitForTimeout(150);
      const opened = await p.evaluate(() => window.__opened);
      if (opened.length !== 1 || !/^https:\/\/wa\.me\/9715\d{8}\?text=/.test(opened[0]) || !decodeURIComponent(opened[0]).includes('Test Person')) issues.push(`starter form: WhatsApp link wrong ${opened}`);
      if ((await f.locator('.fmsg').innerText()).trim()) issues.push('starter form: error message stays after a good submit');
    }
    // language switch (desktop pass, not galleries)
    if (w === 1440 && !gallery) {
      const want = r.lang === 'ar' ? 'en' : 'ar';
      const sel = kind === 'demos' ? 'a.lang' : `a[hreflang="${want}"], a[lang="${want}"], a.lang`;
      const a = p.locator(sel).first();
      if (await a.count()) {
        await Promise.all([p.waitForNavigation({ waitUntil: 'domcontentloaded' }).catch(() => {}), a.click()]);
        const l2 = await p.evaluate(() => document.documentElement.lang);
        if (l2 !== want) issues.push(`language switch went to ${p.url()} (lang ${l2})`);
        const exp = rel.includes('/ar/') ? rel.replace('/ar/', '/') : rel.endsWith('/ar.html') ? rel.replace('ar.html', 'index.html')
          : kind === 'demos' ? rel.replace(/^([^/]+)\//, '$1/ar/') : rel.replace('index.html', 'ar.html');
        if (!p.url().endsWith('/' + exp)) issues.push(`language switch landed on ${p.url().replace(base, '')}, expected ${exp}`);
      } else issues.push('no language switch link');
    }
    const extU = [...new Set(ext.filter(u => !/^https:\/\/wa\.me\//.test(u)))];
    if (extU.length) issues.push(`requests to other hosts: ${extU.slice(0, 3).join(', ')}`);
    if (posts.length) issues.push(`POST requests: ${posts.join(', ')}`);
    if (issues.length) { problems++; console.log('PROBLEM', kind, rel, w, issues.join(' ; ')); }
    results.push({ kind, page: rel, width: w, ok: !issues.length, issues });
    await p.close();
  }
  await b.close();
  fs.mkdirSync(path.dirname(OUT), { recursive: true }); fs.writeFileSync(OUT, JSON.stringify(results, null, 1));
  console.log(`checked ${list.length} pages x 2 widths: ${problems} with problems`);
})();
