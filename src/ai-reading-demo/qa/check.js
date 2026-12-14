const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const out = [];
  for (const [port, page_, file, label] of [[8900,'ar.html','note.txt','ar-txt'],[8901,'ar.html','ok.jpg','ar-notready'],[8901,'index.html','ok.jpg','en-notready'],[8900,'index.html','ok.jpg','en-ai']]) {
    const ctx = await b.newContext({ acceptDownloads: true, viewport: {width: 1440, height: 900} }); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.route(/google/, r => r.abort());
    await p.goto(`http://127.0.0.1:${port}/${page_}`);
    await p.setInputFiles('#file', process.argv[2] + '/' + file);
    await p.waitForTimeout(2500);
    const stat = await p.textContent('#stat');
    let csv = '';
    if (label === 'en-ai') { const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#csv')]); const fs=require('fs'); csv = fs.readFileSync(await dl.path(),'utf8'); }
    out.push({label, stat, errs, csv});
    if (label==='ar-notready') await p.screenshot({path: process.argv[2]+'/ar-err.png'});
    await ctx.close();
  }
  for (const pg of ['index.html','ar.html']) for (const w of [1440,390]) {
    const p = await b.newPage({viewport:{width:w,height:850}}); await p.route(/google/, r => r.abort());
    await p.goto('http://127.0.0.1:8901/'+pg); await p.click('.smp >> nth=0'); await p.waitForTimeout(3500);
    const ov = await p.evaluate(()=>document.documentElement.scrollWidth - innerWidth);
    const rows = await p.$$eval('#tbl tr.r', x=>x.length);
    out.push({pg,w,ov,rows}); await p.close();
  }
  console.log(JSON.stringify(out,null,1)); await b.close();
})();
