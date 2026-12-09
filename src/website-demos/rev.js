// node rev.js <url> <out.png> <width>  — one full-page review screenshot (helper)
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: +process.argv[4], height: 900 } });
  await p.goto(process.argv[2], { waitUntil: 'networkidle' });
  await p.evaluate(() => { document.querySelectorAll('.reveal').forEach(e => { e.style.transition = 'none'; e.classList.add('in'); }); document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager'); });
  await p.waitForLoadState('networkidle'); await p.waitForTimeout(300);
  await p.screenshot({ path: process.argv[3], fullPage: true }); await b.close(); })();
