const {chromium}=require('/opt/npm-tools/node_modules/playwright');const {spawn}=require('child_process');
const FPS=30,start=+process.argv[2],end=+process.argv[3],out=process.argv[4];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:720,height:1280}});
 p.on('pageerror',e=>console.log('ERR:',e.message));p.on('console',m=>{if(m.text().includes('err'))console.log('PAGE:',m.text())});
 await p.goto('file:///home/claude/vid/'+(process.argv[5]||'index.html'));await p.evaluate(()=>window.ready);
 const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
 const t0=Date.now();
 for(let f=start;f<end;f++){const d=await p.evaluate(t=>{window.draw(t);return document.getElementById('cv').toDataURL('image/jpeg',.93).slice(23)},f/FPS);
  if(!ff.stdin.write(Buffer.from(d,'base64')))await new Promise(r=>ff.stdin.once('drain',r));
  if((f-start)%150===0)console.log('frame',f,((Date.now()-t0)/1000).toFixed(1)+'s')}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done',out,((Date.now()-t0)/1000).toFixed(1)+'s');await b.close()})();
