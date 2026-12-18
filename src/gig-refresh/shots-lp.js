// node shots-lp.js <unpacked all-pages bundle dir> -> img/lp-marine.jpg (+ phone shot of restaurants-ar)
// 20at (18 Dec 2026): lp-marine re-shot from bundle v1.12, where the marine page shows SAMPLE screens only.
const { chromium } = require('playwright'); const path = require('path');
const [B] = process.argv.slice(2); const OUT = path.join(__dirname, 'img') + '/';
(async () => {
  const b = await chromium.launch();
  for (const [u, n, w, h] of [[B + '/lp/marine.html', 'lp-marine', 1440, 900], [B + '/lp/restaurants-ar.html', 'ph-lp-restaurants-ar', 390, 844]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: w < 500 ? 2 : 1 });
    await p.goto('file://' + path.resolve(u), { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    await p.screenshot({ path: OUT + n + '.jpg', type: 'jpeg', quality: 86 });
    await p.close();
  }
  await b.close();
})();
