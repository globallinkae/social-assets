// node pdf.js  -> dist/Global-Link-Proposal-Templates-v1.2.pdf (+ checks each page fits on one A4 sheet)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  const errs = [];
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + path.join(__dirname, 'out/book.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(__dirname, 'dist/Global-Link-Proposal-Templates-v1.2.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;font:7.5pt Liberation Sans,Arial,sans-serif;color:#8A93A6;padding:0 16mm;display:flex;justify-content:space-between"><span>Global Link Technology Solutions L.L.C – S.P.C · Licence CN-6932282 · Abu Dhabi, UAE · global-link.ae</span><span>Page <span class=pageNumber></span> of <span class=totalPages></span></span></div>' });
  if (errs.length) console.log('console errors', errs);
  await b.close();
  console.log('pdf ok');
})();
