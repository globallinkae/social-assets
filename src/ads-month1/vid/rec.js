const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
(async()=>{const name=process.argv[2];const spec=JSON.parse(fs.readFileSync(__dirname+'/tmp/'+name+'.json'));const FPS=60,NF=Math.round(spec.total*FPS);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.goto('file://'+__dirname+'/engine.html');await p.evaluate(s=>init(s),spec);await p.evaluate(()=>document.fonts.ready);
const snaps=(process.env.SNAP||'').split(',').filter(Boolean).map(Number);
if(snaps.length){for(const t of snaps){await p.evaluate(t=>render(t),t);await p.screenshot({path:`${__dirname}/tmp/${name}-snap-${t}.jpg`,type:'jpeg',quality:70});}console.log(errs.join('\n')||'ok');await b.close();process.exit(0);}
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r',String(FPS),`${__dirname}/tmp/${name}-v.mp4`],{stdio:['pipe','inherit','inherit']});
for(let f=0;f<NF;f++){await p.evaluate(t=>render(t),f/FPS);const buf=await p.screenshot({type:'jpeg',quality:88});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));if(errs.length)console.log('ERR',errs.join('\n'));await b.close();})();
