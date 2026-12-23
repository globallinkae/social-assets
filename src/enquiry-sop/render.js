// node render.js — out/sop.html → dist/Global-Link-Enquiry-to-Meeting-SOP-<V>.pdf (A4) + page previews in out/
const { chromium } = require('playwright');
const path = require('path');
const OUT = path.join(__dirname, 'out'), DIST = path.join(__dirname, 'dist');
const V = require('fs').readFileSync(path.join(OUT, 'version.txt'), 'utf8').trim();
(async () => {
  const b = await chromium.launch(); const errs = [];
  const p = await b.newPage();
  p.on('pageerror', e => errs.push(e.message)); p.on('requestfailed', r => errs.push('failed ' + r.url()));
  await p.goto('file://' + OUT + '/sop.html'); await p.evaluate(() => document.fonts.ready);
  const bad = await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.src)); if (bad.length) errs.push('broken ' + bad);
  await p.pdf({ path: `${DIST}/Global-Link-Enquiry-to-Meeting-SOP-${V}.pdf`, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true,
    headerTemplate: '<span></span>',
    footerTemplate: `<div style="font-size:7.5px;color:#8a92a6;width:100%;padding:0 13mm;display:flex;justify-content:space-between;font-family:sans-serif"><span>Global Link · enquiry-to-meeting SOP ${V} · internal</span><span><span class=pageNumber></span> / <span class=totalPages></span></span></div>` });
  console.log(JSON.stringify({ errors: errs }));
  await b.close(); if (errs.length) process.exit(1);
})();
