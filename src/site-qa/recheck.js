// Re-check pages that reported "broken images" at 390 px: scroll each image into view and wait for it (lazy images on a
// long phone page can still be loading when the first pass reads them). Usage: node recheck.js <check-results.json> <demosBase> <starterBase>
const { chromium } = require('playwright'); const fs = require('fs');
const [RES, DB, SB] = process.argv.slice(2); const res = JSON.parse(fs.readFileSync(RES));
(async () => {
  const b = await chromium.launch(); let still = 0;
  for (const r of res.filter(x => x.issues.some(i => i.startsWith('broken images')))) {
    const p = await b.newPage({ viewport: { width: r.width, height: r.width > 500 ? 900 : 844 } });
    await p.goto(`${r.kind === 'demos' ? DB : SB}/${r.page}`, { waitUntil: 'networkidle' });
    const broken = await p.evaluate(async () => { const out = [];
      for (const i of document.images) { i.scrollIntoView(); for (let k = 0; k < 40 && !(i.complete && i.naturalWidth); k++) await new Promise(r => setTimeout(r, 100));
        if (!i.naturalWidth) out.push(i.getAttribute('src')); } return out; });
    if (broken.length) { still++; console.log('STILL BROKEN', r.kind, r.page, r.width, broken.join(', ')); }
    else { r.issues = r.issues.filter(i => !i.startsWith('broken images')); r.ok = !r.issues.length; r.recheck = 'images load when scrolled into view (lazy loading, not broken)'; }
    await p.close();
  }
  await b.close(); fs.writeFileSync(RES, JSON.stringify(res, null, 1));
  console.log(`recheck done: ${still} pages still with broken images; problems now ${res.filter(x => !x.ok).length}`);
})();
