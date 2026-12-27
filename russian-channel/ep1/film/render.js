// node render.js <font> <outdir> <from> <to> [step]: frames of a 30 fps film
const {chromium}=require('playwright'),fs=require('fs');const [,,font,out,a,b,st='1']=process.argv;
(async()=>{const br=await chromium.launch({args:['--disable-checker-imaging','--disable-partial-raster','--run-all-compositor-stages-before-draw','--disable-new-content-rendering-timeout']}),p=await br.newPage({viewport:{width:1280,height:720},deviceScaleFactor:st=='1'?1.5:1});p.on('pageerror',e=>{console.error(e.message);process.exit(1)});
await p.setContent(`<style>@font-face{font-family:R;src:url(data:font/ttf;base64,${fs.readFileSync(font).toString('base64')});font-weight:300 900}body{margin:0;background:#000}text{font-family:R;font-weight:900}</style><svg width="1280" height="720" viewBox="0 0 1280 720"><defs id="d"></defs><g id="g"></g></svg>`);
await p.addScriptTag({content:fs.readFileSync(__dirname+'/base.js','utf8')+fs.readFileSync(__dirname+'/film.js','utf8')});await p.evaluate(()=>{d.innerHTML=DEFS;return document.fonts.load('900 20px R','Жя')});
for(let i=+a;i<+b;i+=+st){await p.evaluate(t=>new Promise(r=>{g.innerHTML=draw(t);requestAnimationFrame(()=>requestAnimationFrame(r))}),i/30);
// a frame counts only when two shots in a row are the same: the browser can return one with undrawn tiles
let q=null,n=0;for(;;){const s=await p.screenshot({type:'jpeg',quality:94});if(q&&s.equals(q))break;q=s;if(++n>12)throw Error('unstable frame '+i)}if(n>1)console.log('redrawn',i,n);fs.writeFileSync(`${out}/${String(i).padStart(5,'0')}.jpg`,q)}await br.close()})();
