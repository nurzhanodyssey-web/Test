const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const root=__dirname;const srv=http.createServer((q,s)=>{const p=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(p,(e,d)=>{if(e){s.writeHead(404);s.end();return}const ext=path.extname(p);s.writeHead(200,{'Content-Type':ext==='.js'?'text/javascript':ext==='.html'?'text/html':ext==='.ttf'?'font/ttf':'application/octet-stream'});s.end(d)})}).listen(8766);
(async()=>{const page=process.argv[2],times=process.argv.slice(3).map(Number);const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:720,height:1280}});
 p.on('console',m=>console.log('PAGE:',m.text()));p.on('pageerror',e=>console.log('ERR:',e.message));
 await p.goto('http://localhost:8766/'+page);await p.waitForFunction(()=>window.ready===true,null,{timeout:90000});
 for(const t of times){const t0=Date.now();await p.evaluate(t=>window.renderAt(t),t);const d=await p.evaluate(()=>document.getElementById('out').toDataURL('image/jpeg',.9));fs.writeFileSync(`${root}/s_${page.replace('.html','')}_${t}.jpg`,Buffer.from(d.split(',')[1],'base64'));console.log(t,Date.now()-t0,'ms')}
 await b.close();srv.close()})();
