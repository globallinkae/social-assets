// node render.js in.html out.pdf — A4 PDF with page numbers; also saves page PNGs for review into out/png/
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const [inp, out, ver] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('requestfailed', r => errs.push('failed ' + r.url()));
  await p.goto('file://' + path.resolve(inp)); await p.evaluate(() => document.fonts.ready);
  const broken = await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.src));
  await p.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true,
    headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:7.5px;color:#8a92a6;width:100%;padding:0 13mm;display:flex;justify-content:space-between;font-family:sans-serif"><span>Global Link · delivery &amp; hand-over kit ' + (ver || '') + ' · internal draft</span><span><span class=pageNumber></span> / <span class=totalPages></span></span></div>' });
  console.log(JSON.stringify({ errors: errs, broken }));
  await b.close();
  if (errs.length || broken.length) process.exit(1);
})();
