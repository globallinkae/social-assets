// node render.js  — intro decks → PNG (1920x1080) + PDF; then kit.html → A4 PDF. Run after build.py (and sheet.py between the two steps: see make.sh).
const { chromium } = require('playwright');
const path = require('path');
const OUT = path.join(__dirname, 'out'), DIST = path.join(__dirname, 'dist');
const step = process.argv[2] || 'all';
(async () => {
  const b = await chromium.launch(); const errs = [];
  const watch = p => { p.on('pageerror', e => errs.push(e.message)); p.on('requestfailed', r => errs.push('failed ' + r.url())); };
  if (step === 'intro' || step === 'all') for (const lang of ['en', 'ar']) {
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 }); watch(p);
    await p.goto('file://' + OUT + `/intro-${lang}.html`); await p.evaluate(() => document.fonts.ready);
    const bad = await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.src)); if (bad.length) errs.push('broken ' + bad);
    const over = await p.evaluate(() => [...document.querySelectorAll('section')].map((s, i) => [i + 1, [...s.querySelectorAll('*')].some(e => { const r = e.getBoundingClientRect(), q = s.getBoundingClientRect(); return r.bottom > q.bottom - 30 || r.right > q.right - 40 || r.left < q.left + 40; })]).filter(x => x[1]));
    if (over.length) errs.push(lang + ' overflow ' + JSON.stringify(over));
    const secs = await p.$$('section');
    for (let i = 0; i < secs.length; i++) await secs[i].screenshot({ path: `${DIST}/intro-${lang}-${i + 1}.png` });
    await p.pdf({ path: `${DIST}/Global-Link-Intro-${lang.toUpperCase()}.pdf`, width: '1920px', height: '1080px', printBackground: true, preferCSSPageSize: true });
    await p.close();
  }
  if (step === 'kit' || step === 'all') {
    const p = await b.newPage(); watch(p);
    await p.goto('file://' + OUT + '/kit.html'); await p.evaluate(() => document.fonts.ready);
    const bad = await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.src)); if (bad.length) errs.push('broken ' + bad);
    await p.pdf({ path: `${DIST}/Global-Link-Online-Demo-Kit-v1.12.pdf`, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true,
      headerTemplate: '<span></span>',
      footerTemplate: '<div style="font-size:7.5px;color:#8a92a6;width:100%;padding:0 13mm;display:flex;justify-content:space-between;font-family:sans-serif"><span>Global Link · online demo kit v1.12 · internal draft</span><span><span class=pageNumber></span> / <span class=totalPages></span></span></div>' });
  }
  console.log(JSON.stringify({ errors: errs }));
  await b.close(); if (errs.length) process.exit(1);
})();
