const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const out = '/home/claude/social-assets/src/gig-refresh/img/';
  for (const [pg, name, vw, vh, sel, i] of [['index.html','ai-res-en',1700,1400,'.panel.out',0],['index.html','ai-res-en2',1700,1400,'.panel.out',2],]) {
    const p = await b.newPage({ viewport: { width: vw, height: vh }, deviceScaleFactor: vw < 500 ? 2 : 1 });
    await p.goto('http://127.0.0.1:8765/' + pg); await p.waitForTimeout(500);
    const btns = await p.$$('[data-src]'); await btns[i].click();
    await p.waitForTimeout(2500);
    await p.addStyleTag({ content: '.float{display:none!important}.w{max-width:1500px!important}' });
    await p.evaluate(() => { document.querySelectorAll('.panel.out *').forEach(e => { if (e.children.length===0 && /Sample result|نتيجة/.test(e.textContent) && e.textContent.length<90) e.style.display='none'; }); });
    if (sel) { const el = await p.$(sel); await el.screenshot({ path: out + name + '.jpg', type: 'jpeg', quality: 90 }); }
    else { await p.evaluate(() => { const r = document.querySelector('.panel.out'); window.scrollTo(0, r.getBoundingClientRect().top + window.scrollY - 70); }); await p.waitForTimeout(300); await p.screenshot({ path: out + name + '.jpg', type: 'jpeg', quality: 88 }); }
    await p.close();
  }
  await b.close();
})();
