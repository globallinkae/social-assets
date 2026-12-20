// Test + screenshots for the payroll time calculator (item 20bd).
// node test.js  -> prints problems (0 expected) and writes dist/shots/*.png
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const FILE = 'file://' + path.join(__dirname, 'dist', 'Global-Link-Payroll-Time-Calculator.html');
const SHOTS = path.join(__dirname, 'dist', 'shots'); fs.mkdirSync(SHOTS, { recursive: true });

// Independent copy of the model (kept apart from the page code on purpose).
function expect(v) {
  const sh = v.workers * v.periods;
  const aN = sh * v.t_manual / 60, aW = sh * (v.t_review + Math.min(v.flag_pct, 100) / 100 * v.t_fix) / 60;
  const bN = v.docs * v.t_doc / 60, bW = v.docs * v.t_conf / 60, cN = v.h_pay_now, cW = v.h_pay_new;
  const saved = Math.max(0, aN - aW) + Math.max(0, bN - bW) + Math.max(0, cN - cW);
  return { now: aN + bN + cN, wth: aW + bW + cW, saved, year: saved * 12, value: v.rate > 0 ? saved * v.rate : null };
}
const close = (a, b) => Math.abs(a - b) < 1e-9;

(async () => {
  const b = await chromium.launch(); const probs = [];
  const p = await b.newPage({ viewport: { width: 1440, height: 1000 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto(FILE); await p.waitForTimeout(300);

  // 1) defaults: worked example by hand. 150 x 4 = 600 sheets; now 600*4/60 = 40 h; with 600*(0.5+0.15*3)/60 = 9.5 h
  //    docs 200*5/60 = 16.667 h -> 200*1/60 = 3.333 h; payroll 10 -> 3. now 66.667, with 15.833, saved 50.833
  const d = await p.evaluate(() => window.__last);
  if (!close(d.now, 40 + 200 * 5 / 60 + 10)) probs.push('default now ' + d.now);
  if (!close(d.wth, 9.5 + 200 / 60 + 3)) probs.push('default with ' + d.wth);
  if (!close(d.saved, d.now - d.wth)) probs.push('default saved ' + d.saved);
  if (d.value !== null) probs.push('value shown without a rate');
  const shown = await p.textContent('#saved'); if (shown.trim() !== '51 h') probs.push('saved text "' + shown + '"');
  if (!(await p.isHidden('#valbox'))) probs.push('value box visible without rate');

  // 2) random inputs typed into the form vs the independent model
  const ids = ['workers', 't_manual', 't_review', 'flag_pct', 't_fix', 'docs', 't_doc', 't_conf', 'h_pay_now', 'h_pay_new', 'rate'];
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 40; i++) {
    const v = { periods: [1, 2, 4][i % 3] };
    for (const id of ids) v[id] = Math.round(rnd() * (id === 'workers' || id === 'docs' ? 2000 : id === 'flag_pct' ? 100 : id === 'rate' ? (i % 4 ? 120 : 0) : 20) * 2) / 2;
    for (const id of ids) await p.fill('#' + id, v[id] === 0 && id === 'rate' ? '' : String(v[id]));
    await p.selectOption('#periods', String(v.periods));
    const r = await p.evaluate(() => window.__last), e = expect(v);
    for (const k of ['now', 'wth', 'saved', 'year']) if (!close(r[k], e[k])) probs.push(`case ${i} ${k}: ${r[k]} vs ${e[k]}`);
    if ((r.value === null) !== (e.value === null) || (e.value !== null && !close(r.value, e.value))) probs.push(`case ${i} value`);
    if (r.saved < 0) probs.push(`case ${i} negative saving`);
  }
  // 3) bad input: negative / letters / empty -> treated as 0, never NaN
  await p.fill('#workers', '-5'); await p.fill('#docs', ''); await p.fill('#t_doc', '1e9999');
  const bad = await p.evaluate(() => window.__last);
  for (const k of ['now', 'wth', 'saved']) if (!isFinite(bad[k])) probs.push('bad input gives ' + k + '=' + bad[k]);
  if (/NaN|Infinity|undefined/.test(await p.textContent('main'))) probs.push('NaN/undefined on page');
  // "with" higher than "now" -> saving 0, not negative
  await p.click('#reset'); await p.fill('#h_pay_new', '50');
  const neg = await p.evaluate(() => window.__last); if (!close(neg.cS, 0)) probs.push('payroll saving not clamped to 0');
  await p.click('#reset');

  // 4) both languages, two widths: every label filled, no horizontal scroll, dir, links
  for (const lang of ['en', 'ar']) {
    for (const w of [1440, 390]) {
      const q = await b.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: w === 390 ? 2 : 1 });
      q.on('pageerror', e => errs.push(e.message));
      await q.goto(FILE + '?lang=' + lang); await q.waitForTimeout(300);
      if (lang === 'ar') await q.fill('#rate', '60');
      const info = await q.evaluate(() => ({
        dir: document.documentElement.dir, empty: [...document.querySelectorAll('[data-t]')].filter(e => !e.textContent.trim()).map(e => e.dataset.t),
        sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
        wa: document.getElementById('wa').href, mail: document.getElementById('ctab').href,
        latin: lang => 0 }));
      if (info.dir !== (lang === 'ar' ? 'rtl' : 'ltr')) probs.push(`${lang} dir ${info.dir}`);
      if (info.empty.length) probs.push(`${lang} empty labels ${info.empty}`);
      if (info.sw > info.cw + 1) probs.push(`${lang} ${w}px horizontal scroll ${info.sw}>${info.cw}`);
      if (!info.wa.startsWith('https://wa.me/971505242292?text=')) probs.push('wa link ' + info.wa);
      if (!info.mail.startsWith('mailto:info@global-link.ae?subject=')) probs.push('mail link');
      const txt = decodeURIComponent(info.wa.split('text=')[1]);
      if (lang === 'en' && !txt.includes('request a free 20-minute online demo')) probs.push('wa text EN');
      if (lang === 'ar' && !txt.includes('أود طلب عرض توضيحي مجاني')) probs.push('wa text AR');
      // overlapping / clipped labels: any element wider than its card
      const clip = await q.evaluate(() => [...document.querySelectorAll('.f label,.k .v,td,h1,h2,.btn')].filter(e => e.scrollWidth > e.clientWidth + 2).map(e => e.id || e.dataset.t || e.tagName));
      if (clip.length) probs.push(`${lang} ${w}px clipped: ${clip.slice(0, 6)}`);
      await q.screenshot({ path: path.join(SHOTS, `calc-${lang}-${w}.png`), fullPage: true });
      await q.close();
    }
  }
  if (errs.length) probs.push('page errors: ' + errs.join(' | '));
  console.log(probs.length ? probs.join('\n') : '');
  console.log(`payroll-calc test: ${probs.length} problems (40 random cases + defaults + bad input + EN/AR x 1440/390)`);
  await b.close(); process.exit(probs.length ? 1 : 0);
})();
