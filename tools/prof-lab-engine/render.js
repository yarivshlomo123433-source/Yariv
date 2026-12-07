const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const [k,n]=[+process.argv[2],+process.argv[3]]; const W=+(process.env.RW||2160),H=+(process.env.RH||3840),FPS=60;
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:540,height:960}});await p.goto(`http://localhost:8765/scene.html?w=${W}&h=${H}`);await p.waitForFunction('window.READY');
const DUR=await p.evaluate('window.DUR'); const N=Math.round(DUR*FPS);
for(let i=k;i<N;i+=n){const f=`frames/f${String(i).padStart(5,'0')}.jpg`; if(fs.existsSync(f)) continue;
 const d=await p.evaluate(t=>{window.renderAt(t);return document.querySelector('canvas').toDataURL('image/jpeg',0.95)}, i/FPS);
 fs.writeFileSync(f, Buffer.from(d.split(',')[1],'base64')); if(i%60<n) console.log(k,i,N);}
await b.close(); console.log('DONE',k)})();
