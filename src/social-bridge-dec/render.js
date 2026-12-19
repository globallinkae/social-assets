// node render.js <htmlDir> <pngDir>   -> renders every pNN/bNN.html at 1080x1350 and checks for problems
// node render.js --pdf <html> <pdf>   -> prints a page to PDF
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const b = await chromium.launch();
  if (process.argv[2] === '--pdf') {
    const p = await b.newPage();
    await p.goto('file://' + path.resolve(process.argv[3]), { waitUntil: 'load' });
    await p.pdf({ path: process.argv[4], format: 'A4', landscape: true, printBackground: true });
    await b.close(); return;
  }
  const [dir, out] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const ctx = await b.newContext({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('requestfailed', r => errs.push('failed ' + r.url()));
  let problems = 0;
  for (const f of fs.readdirSync(dir).filter(f => /^[pb]\d+\.html$/.test(f)).sort()) {
    errs.length = 0;
    await p.goto('file://' + path.resolve(dir, f), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const issues = await p.evaluate(() => {
      const r = [];
      document.querySelectorAll('img').forEach(i => { if (!i.complete || !i.naturalWidth) r.push('broken img ' + i.src); });
      const foot = document.querySelector('.foot').getBoundingClientRect();
      if (foot.bottom > 1351 || foot.top < 900) r.push('footer at ' + Math.round(foot.top) + '-' + Math.round(foot.bottom));
      const els = document.querySelectorAll('.head,.items,.steps,.chips,.quote,.note,.stage,.mos,.mossub,.stepsub');
      els.forEach(e => { const b = e.getBoundingClientRect(); if (b.bottom > foot.top + 1) r.push('overlaps footer: ' + e.className + ' ' + Math.round(b.bottom) + '>' + Math.round(foot.top)); });
      document.querySelectorAll('h1,.sub,.chip,.it span,.st h3,.st p').forEach(e => { if (e.scrollWidth > e.clientWidth + 1) r.push('h-overflow ' + e.className + ': ' + e.textContent.slice(0, 30)); });
      if (document.documentElement.scrollWidth > 1080) r.push('page wider than 1080');
      const fs = [...document.fonts].filter(f => f.status === 'loaded').length; if (!fs) r.push('no fonts loaded');
      return r;
    });
    issues.push(...errs);
    if (issues.length) { problems += issues.length; console.log(f, issues.join(' | ')); }
    await p.screenshot({ path: path.join(out, f.replace('.html', '.png')) });
  }
  console.log('render problems:', problems);
  await b.close();
})();
