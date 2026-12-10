// Render out/<name>.html -> dist/<name>.pdf (A4) + out/prev/<name>-p<N>.png; report overflow.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [OUT, DIST] = process.argv.slice(2);
  const jobs = JSON.parse(fs.readFileSync(path.join(OUT, 'jobs.json')));
  fs.mkdirSync(path.join(OUT, 'prev'), { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  let problems = 0;
  for (const n of jobs) {
    await p.goto('file://' + path.join(OUT, n + '.html'));
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    const issues = await p.evaluate(() => {
      const out = [];
      document.querySelectorAll('.pg').forEach((pg, i) => {
        if (pg.scrollHeight > pg.clientHeight + 1) out.push(`page ${i + 1}: content taller than A4 by ${pg.scrollHeight - pg.clientHeight}px`);
        const body = pg.querySelector('.body'), cta = pg.querySelector('.cta') || pg.querySelector('.legal');
        if (body && cta) { const last = body.lastElementChild.getBoundingClientRect().bottom, top = cta.getBoundingClientRect().top;
          if (last > top + 1) out.push(`page ${i + 1}: body overlaps footer by ${Math.round(last - top)}px`); else out.push(`page ${i + 1}: free ${Math.round(top - last)}px`); }
        pg.querySelectorAll('img').forEach(im => { if (!im.complete || !im.naturalWidth) out.push('broken img ' + im.src); });
      });
      return out;
    });
    issues.filter(s => !s.includes('free')).forEach(() => problems++);
    console.log(n, issues.join(' | '));
    await p.pdf({ path: path.join(DIST, n + '.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
    const pgs = await p.$$('.pg');
    for (let i = 0; i < pgs.length; i++) await pgs[i].screenshot({ path: path.join(OUT, 'prev', `${n}-p${i + 1}.png`) });
  }
  await b.close();
  console.log('problems:', problems);
})();
