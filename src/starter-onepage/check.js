// Playwright check of built sites: horizontal overflow, broken images, console/script errors, at 1440 and 390 px.
// usage: (cd out && python3 -m http.server 8741 &) ; node check.js http://localhost:8741 [shotsDir] [slug ...]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const base = process.argv[2] || 'http://localhost:8741';
  const shots = process.argv[3] || '';
  let slugs = process.argv.slice(4);
  if (!slugs.length) slugs = fs.readdirSync(path.join(__dirname, 'out')).filter(d => fs.existsSync(path.join(__dirname, 'out', d, 'index.html')));
  if (shots) fs.mkdirSync(shots, { recursive: true });
  const b = await chromium.launch(); let problems = 0;
  for (const s of slugs) for (const pg of ['index.html', 'ar.html']) for (const w of [1440, 390]) {
    const p = await b.newPage({ viewport: { width: w, height: w > 500 ? 900 : 844 } });
    const errs = [];
    p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    p.on('pageerror', x => errs.push(String(x)));
    await p.goto(`${base}/${s}/${pg}`, { waitUntil: 'networkidle' });
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); } window.scrollTo(0, document.body.scrollHeight); await new Promise(r => setTimeout(r, 400)); window.scrollTo(0, 0); });
    await p.waitForTimeout(300);
    await p.waitForFunction(() => [...document.images].every(i => i.complete), null, { timeout: 4000 }).catch(() => {}); // v1.4: lazy images can still be loading
    const r = await p.evaluate(() => ({
      over: document.documentElement.scrollWidth - document.documentElement.clientWidth,
      broken: [...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src),
      wide: [...document.querySelectorAll('body *')].filter(el => { const b = el.getBoundingClientRect(); return b.width > 0 && (b.right > innerWidth + 1 || b.left < -1) && getComputedStyle(el).position !== 'absolute' && !el.closest('.hero>img') && !el.classList.contains('hp'); }).slice(0, 3).map(el => el.tagName + '.' + el.className),
      fonts: document.fonts.status,
    }));
    const bad = r.over > 0 || r.broken.length || errs.length || r.wide.length;
    if (bad) { problems++; console.log('PROBLEM', s, pg, w, JSON.stringify({ ...r, errs })); }
    if (shots) {
      await p.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; window.scrollTo(0, 0); }); await p.waitForTimeout(400); // v1.7: html has smooth scrolling, so thumbnails were taken mid-scroll
      const tag = `${s}-${pg.replace('.html', '')}-${w}`;
      if (w === 1440 && pg === 'index.html') await p.screenshot({ path: `${shots}/${s}.jpg`, type: 'jpeg', quality: 70 });
      await p.screenshot({ path: `${shots}/full-${tag}.jpg`, type: 'jpeg', quality: 60, fullPage: true });
    }
    await p.close();
  }
  await b.close();
  console.log(`checked ${slugs.length} sites x 2 languages x 2 widths: ${problems} problems`);
  process.exit(problems ? 1 : 0);
})();
