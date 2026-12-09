// Checks every page at 1440 and 390 px (overflow, broken images, script errors) and renders gallery thumbnails.
// node check.js <baseURL> <outDir> [review]
const { chromium } = require('playwright');
const fs = require('fs');
const base = process.argv[2], outDir = process.argv[3], review = process.argv[4];
const sites = fs.readdirSync('out').filter(d => fs.existsSync(`out/${d}/index.html`));
(async () => {
  const b = await chromium.launch(); let problems = 0;
  for (const vw of [1440, 390]) {
    const ctx = await b.newContext({ viewport: { width: vw, height: vw === 390 ? 844 : 900 } });
    for (const s of sites) for (const lang of ['', 'ar/']) for (const p of ['index', 'services', 'about', 'contact']) {
      const pg = await ctx.newPage(); const errs = [];
      pg.on('pageerror', e => errs.push('js ' + e.message)); pg.on('console', m => { if (m.type() === 'error') errs.push('console ' + m.text()); });
      pg.on('requestfailed', r => errs.push('req ' + r.url()));
      await pg.goto(`${base}/${s}/${lang}${p}.html`, { waitUntil: 'networkidle' });
      await pg.evaluate(() => { document.querySelectorAll('.reveal').forEach(e => { e.style.transition = 'none'; e.classList.add('in'); }); document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager'); });
      await pg.waitForLoadState('networkidle'); await pg.waitForTimeout(150);
      const r = await pg.evaluate(() => ({
        over: document.documentElement.scrollWidth - window.innerWidth,
        broken: [...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src),
        fonts: [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + f.weight).length,
      }));
      if (r.over > 0 || r.broken.length || errs.length) { problems++; console.log('PROBLEM', vw, s, lang, p, JSON.stringify(r), errs.join(' | ')); }
      if (review && vw === +review.split(':')[0] && `${s}/${lang}${p}` === review.split(':')[1]) await pg.screenshot({ path: `${outDir}/review.png`, fullPage: true });
      if (vw === 1440 && p === 'index') {
        await pg.screenshot({ path: `${outDir}/${s}${lang ? '-ar' : ''}.jpg`, type: 'jpeg', quality: 78, clip: { x: 0, y: 0, width: 1440, height: 990 } });
      }
      await pg.close();
    }
    await ctx.close();
  }
  await b.close(); console.log('problems', problems);
})();
