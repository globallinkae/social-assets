// Test + screenshots for the nursery admin time calculator (item 20bf).
// node test.js  -> prints problems (0 expected) and writes dist/shots/*.png
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const FILE = 'file://' + path.join(__dirname, 'dist', 'Global-Link-Nursery-Admin-Time-Calculator.html');
const SHOTS = path.join(__dirname, 'dist', 'shots'); fs.mkdirSync(SHOTS, { recursive: true });

// Independent copy of the model (kept apart from the page code on purpose).
function expect(v) {
  const lines = [
    [v.children * v.days * v.t_rep_now / 60, v.children * v.days * v.t_rep_app / 60],
    [v.notices * v.t_not_now / 60, v.notices * v.t_not_app / 60],
    [v.invoices * v.t_fee_now / 60, v.invoices * v.t_fee_app / 60],
    [v.children * v.obs * v.t_obs_now / 60, v.children * v.obs * v.t_obs_app / 60],
    [v.h_pay_now, v.h_pay_new]];
  let now = 0, wth = 0, saved = 0;
  for (const [n, w] of lines) { now += n; wth += w; saved += Math.max(0, n - w); }
  return { now, wth, saved, year: saved * 12, days: saved * 12 / 8, value: v.rate > 0 ? saved * v.rate : null };
}
const close = (a, b) => Math.abs(a - b) < 1e-9;
const IDS = ['children', 'days', 't_rep_now', 't_rep_app', 'notices', 't_not_now', 't_not_app', 'invoices', 't_fee_now',
             't_fee_app', 'obs', 't_obs_now', 't_obs_app', 'h_pay_now', 'h_pay_new', 'rate'];

(async () => {
  const b = await chromium.launch(); const probs = [];
  const p = await b.newPage({ viewport: { width: 1440, height: 1000 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto(FILE); await p.waitForTimeout(300);

  // 1) defaults worked by hand: reports 80x22x4/60 = 117.333 -> 80x22x1.5/60 = 44; notices 20x20/60 = 6.667 -> 20x5/60 = 1.667;
  //    fees 80x8/60 = 10.667 -> 80x2/60 = 2.667; journals 80x4x10/60 = 53.333 -> 26.667; staff 8 -> 3.
  //    now 196, with 78, saved 118, year 1,416, days 177
  const d = await p.evaluate(() => window.__last);
  if (!close(d.now, 196)) probs.push('default now ' + d.now);
  if (!close(d.wth, 78)) probs.push('default with ' + d.wth);
  if (!close(d.saved, 118)) probs.push('default saved ' + d.saved);
  if (d.value !== null) probs.push('value shown without a rate');
  const want = { '#saved': '118 h', '#now': '196 h', '#with': '78 h', '#year': '1,416 h', '#dsaved': '177' };
  for (const [sel, txt] of Object.entries(want)) { const got = (await p.textContent(sel)).trim(); if (got !== txt) probs.push(`${sel} "${got}" (want "${txt}")`); }
  if (!(await p.isHidden('#valbox'))) probs.push('value box visible without rate');

  // 2) random inputs typed into the form vs the independent model
  let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const top = { children: 600, days: 31, notices: 120, invoices: 600, obs: 20, h_pay_now: 60, h_pay_new: 60, rate: 150 };
  for (let i = 0; i < 40; i++) {
    const v = {};
    for (const id of IDS) v[id] = Math.round(rnd() * (top[id] || 30) * 2) / 2;
    if (i % 4 === 0) v.rate = 0;
    for (const id of IDS) await p.fill('#' + id, v[id] === 0 && id === 'rate' ? '' : String(v[id]));
    const r = await p.evaluate(() => window.__last), e = expect(v);
    for (const k of ['now', 'wth', 'saved', 'year', 'days']) if (!close(r[k], e[k])) probs.push(`case ${i} ${k}: ${r[k]} vs ${e[k]}`);
    if ((r.value === null) !== (e.value === null) || (e.value !== null && !close(r.value, e.value))) probs.push(`case ${i} value`);
    if (r.saved < 0) probs.push(`case ${i} negative saving`);
  }
  // 3) bad input: negative / empty / overflow -> treated as 0, never NaN
  await p.fill('#children', '-5'); await p.fill('#notices', ''); await p.fill('#t_fee_now', '1e9999');
  const bad = await p.evaluate(() => window.__last);
  for (const k of ['now', 'wth', 'saved']) if (!isFinite(bad[k])) probs.push('bad input gives ' + k + '=' + bad[k]);
  if (/NaN|Infinity|undefined/.test(await p.textContent('main'))) probs.push('NaN/undefined on page');
  // "with" higher than "now" -> saving 0 on that line, not negative
  await p.click('#reset'); await p.fill('#t_rep_app', '30');
  const neg = await p.evaluate(() => window.__last); if (!close(neg.aS, 0)) probs.push('daily report saving not clamped to 0');
  await p.click('#reset');
  // rate -> value box
  await p.fill('#rate', '50'); const rv = await p.evaluate(() => window.__last);
  if (!close(rv.value, 118 * 50) || (await p.textContent('#value')).trim() !== 'AED 5,900') probs.push('value AED ' + (await p.textContent('#value')));
  await p.click('#reset');

  // 4) both languages, two widths: every label filled, no horizontal scroll, dir, links, nothing clipped
  for (const lang of ['en', 'ar']) {
    for (const w of [1440, 390]) {
      const q = await b.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: w === 390 ? 2 : 1 });
      q.on('pageerror', e => errs.push(e.message));
      await q.goto(FILE + '?lang=' + lang); await q.waitForTimeout(300);
      if (lang === 'ar') await q.fill('#rate', '60');
      const info = await q.evaluate(() => ({
        dir: document.documentElement.dir, empty: [...document.querySelectorAll('[data-t]')].filter(e => !e.textContent.trim()).map(e => e.dataset.t),
        sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
        wa: document.getElementById('wa').href, mail: document.getElementById('ctab').href, body: document.body.innerText }));
      if (info.dir !== (lang === 'ar' ? 'rtl' : 'ltr')) probs.push(`${lang} dir ${info.dir}`);
      if (info.empty.length) probs.push(`${lang} empty labels ${info.empty}`);
      if (info.sw > info.cw + 1) probs.push(`${lang} ${w}px horizontal scroll ${info.sw}>${info.cw}`);
      if (!info.wa.startsWith('https://wa.me/971505242292?text=')) probs.push('wa link ' + info.wa);
      if (!info.mail.startsWith('mailto:info@global-link.ae?subject=')) probs.push('mail link');
      const txt = decodeURIComponent(info.wa.split('text=')[1]);
      if (lang === 'en' && !txt.includes('request a free 20-minute online demo')) probs.push('wa text EN');
      if (lang === 'ar' && !txt.includes('أود طلب عرض توضيحي مجاني')) probs.push('wa text AR');
      if (lang === 'ar' && /[A-Za-z]{4,}/.test(info.body.replace(/Microsoft Teams|WPS|English|PDF|global-link\.ae|info@global-link\.ae|Global Link/g, ''))) probs.push('ar: Latin words left: ' + (info.body.match(/[A-Za-z]{4,}/g) || []).filter(x => !/Microsoft|Teams|English|global|link|info|Global|Link/.test(x)).slice(0, 5));
      // retired / banned wording on the page itself
      if (/Book a|founder|Grovaya|CKA|AED \d{3,}\s*(per|\/)/i.test(info.body)) probs.push(`${lang} banned wording`);
      const clip = await q.evaluate(() => [...document.querySelectorAll('.f label,.k .v,td,h1,h2,.btn')].filter(e => e.scrollWidth > e.clientWidth + 2).map(e => e.id || e.dataset.t || e.tagName));
      if (clip.length) probs.push(`${lang} ${w}px clipped: ${clip.slice(0, 6)}`);
      await q.screenshot({ path: path.join(SHOTS, `calc-${lang}-${w}.png`), fullPage: true });
      await q.close();
    }
  }
  if (errs.length) probs.push('page errors: ' + errs.join(' | '));
  console.log(probs.length ? probs.join('\n') : '');
  console.log(`nursery-calc test: ${probs.length} problems (defaults + 40 random cases + bad input + rate + EN/AR x 1440/390)`);
  await b.close(); process.exit(probs.length ? 1 : 0);
})();
