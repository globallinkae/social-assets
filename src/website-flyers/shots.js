// Render the SAMPLE screens for the website flyers from the website demo set (../website-demos/out, fictional companies).
// node shots.js <baseURL> <slug> [<slug> …]  ->  img/<slug>-en.jpg / -ar.jpg (desktop 1400×875) and -en-ph / -ar-ph (phone 600×1300)
const { chromium } = require('playwright');
const fs = require('fs');
const [base, ...slugs] = process.argv.slice(2);
(async () => {
  fs.mkdirSync('img', { recursive: true });
  const b = await chromium.launch(); let problems = 0;
  const views = [['', 1440, 900, 1400 / 1440, ''], ['', 390, 844, 600 / 390, '-ph']];
  for (const s of slugs) for (const [lang, sfx] of [['', 'en'], ['ar/', 'ar']]) for (const [, w, h, dpr, ph] of views) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: dpr });
    const pg = await ctx.newPage(); const errs = [];
    pg.on('pageerror', e => errs.push(e.message)); pg.on('requestfailed', r => errs.push('req ' + r.url()));
    await pg.goto(`${base}/${s}/${lang}index.html`, { waitUntil: 'networkidle' });
    await pg.evaluate(() => { document.querySelectorAll('.reveal').forEach(e => { e.style.transition = 'none'; e.classList.add('in'); }); });
    await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(300);
    const broken = await pg.evaluate(() => [...document.images].filter(i => i.getBoundingClientRect().top < innerHeight && (!i.complete || !i.naturalWidth)).length);
    if (broken || errs.length) { problems++; console.log('PROBLEM', s, sfx, ph, broken, errs.join(' | ')); }
    await pg.screenshot({ path: `img/${s}-${sfx}${ph}.jpg`, type: 'jpeg', quality: 86 });
    await ctx.close();
  }
  await b.close(); console.log('shots problems', problems);
})();
