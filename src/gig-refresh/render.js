// node render.js <outDir> <pngDir>  -> renders every page listed in jobs.json at its size and checks for problems
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const [dir, out] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
  const jobs = JSON.parse(fs.readFileSync(path.join(dir, 'jobs.json')));
  const b = await chromium.launch(); let problems = 0;
  for (const [name, w, h] of jobs) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('requestfailed', r => errs.push('failed ' + r.url()));
    await p.goto('file://' + path.resolve(dir, name + '.html'), { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready);
    const issues = await p.evaluate(([W, H]) => {
      const r = [];
      document.querySelectorAll('img').forEach(i => { if (!i.complete || !i.naturalWidth) r.push('broken img ' + i.src.split('/').pop()); });
      document.querySelectorAll('[style*=background-image]').forEach(e => {});
      const foot = document.querySelector('.foot').getBoundingClientRect();
      if (foot.bottom > H + 1) r.push('footer off canvas');
      document.querySelectorAll('.txt,.row,.card,.grid,.steps,.lap,.ph,.phones .ph,.pc,h2,.pic').forEach(e => { const b = e.getBoundingClientRect(); if (b.bottom > foot.top + 2) r.push('overlaps footer: ' + e.className + ' ' + Math.round(b.bottom) + '>' + Math.round(foot.top)); if (b.top < 20) r.push('too high: ' + e.className + ' ' + Math.round(b.top)); if (b.right > W + 1 || b.left < -1) r.push('off right: ' + e.className); });
      document.querySelectorAll('h1,h2,.tile,li,.cap,.chip').forEach(e => { if (e.scrollWidth > e.clientWidth + 1) r.push('h-overflow: ' + e.textContent.slice(0, 30)); });
      const t = document.querySelector('.txt'); const v = document.querySelector('.vis');
      if (t && v) { const a = t.getBoundingClientRect(), c = v.querySelector('.lap,.phones .ph'); if (c && c.getBoundingClientRect().left < a.right - 2) r.push('visual overlaps text'); }
      return r;
    }, [w, h]);
    issues.push(...errs);
    if (issues.length) { problems += issues.length; console.log(name, issues.join(' | ')); }
    await p.screenshot({ path: path.join(out, name + '.png') }); await p.close();
  }
  console.log('pages:', jobs.length, 'render problems:', problems); await b.close();
})();
