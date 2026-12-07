const { chromium } = require('playwright');
(async()=>{const W=2160,H=3840;const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:540,height:960}});await p.goto(`http://localhost:8765/scene.html?w=${W}&h=${H}`);await p.waitForFunction('window.READY');
for(const t of [0.5,10]){const t0=Date.now();await p.evaluate(t=>window.renderAt(t),t);const t1=Date.now();const d=await p.evaluate(()=>document.querySelector('canvas').toDataURL('image/jpeg',0.92));console.log('render',t1-t0,'ms; encode',Date.now()-t1,'ms; bytes',d.length)}
await b.close()})();
