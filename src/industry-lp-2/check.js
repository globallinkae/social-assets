// Playwright check: every page at 1440 + 390 px — horizontal overflow, broken images, script errors (external fonts/GA ignored)
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const dir = path.join(__dirname, 'out/lp'); const shots = process.argv[2];
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html'))) for (const w of [1440, 390]) {
    const p = await b.newPage({viewport: {width: w, height: 900}}); const errs = [];
    await p.route(/googleapis|gstatic|googletagmanager/, r => r.abort());
    p.on('pageerror', e => errs.push(e.message));
    await p.goto('file://' + dir + '/' + f, {waitUntil: 'load'});
    const r = await p.evaluate(() => ({ov: document.documentElement.scrollWidth - innerWidth,
      broken: [...document.images].filter(i => i.complete && !i.naturalWidth).map(i => i.src)}));
    if (r.ov > 0 || r.broken.length || errs.length) { bad++; console.log(f, w, JSON.stringify(r), errs); }
    if (shots && (f === shots || f === shots.replace('.html', '-ar.html'))) await p.screenshot({path: `/tmp/claude-0/-home-claude-social-assets/094d64d4-26b5-5382-b40b-639526151152/scratchpad/v/${f}-${w}.png`, fullPage: true});
    await p.close();
  }
  console.log('problems', bad); await b.close();
})();
