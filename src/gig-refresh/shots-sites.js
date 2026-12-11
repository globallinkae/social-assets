// node shots-sites.js <website-demos dir> <industry lp dir> -> img/site-*.jpg (phone + desktop + full-page screens)
const { chromium } = require('playwright'); const path = require('path');
const [WD, LP] = process.argv.slice(2); const OUT = path.join(__dirname, 'img') + '/';
(async () => {
  const b = await chromium.launch();
  const jobs = [
    [WD + '/amberleaf-salon-spa/index.html', 'ph-salon', 390, 844],
    [WD + '/ironpeak-fitness/index.html', 'ph-gym', 390, 844],
    [WD + '/saffron-and-salt/ar/index.html', 'ph-restaurant-ar', 390, 844],
    [WD + '/little-lanterns-nursery/index.html', 'ph-nursery', 390, 844],
    [WD + '/harbourline-marine/ar/index.html', 'ph-marine-ar', 390, 844],
    [WD + '/bluecircuit-it/index.html', 'ph-it', 390, 844],
    [WD + '/index.html', 'gallery', 1440, 900],
    [WD + '/amberleaf-salon-spa/index.html', 'full-salon', 1440, 0],
    [WD + '/meadowcare-medical/index.html', 'full-clinic', 1440, 0],
    [LP + '/marine.html', 'lp-marine', 1440, 900],
    [LP + '/restaurants-ar.html', 'ph-lp-restaurants-ar', 390, 844],
  ];
  for (const [u, n, w, h] of jobs) {
    const p = await b.newPage({ viewport: { width: w, height: h || 900 }, deviceScaleFactor: w < 500 ? 2 : 1 });
    await p.goto('file://' + path.resolve(u), { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: OUT + n + '.jpg', type: 'jpeg', quality: 86, fullPage: !h });
    await p.close();
  }
  await b.close();
})();
