const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960}});
await p.goto('http://localhost:8765/scene.html?w=540&h=960');await p.waitForFunction('window.READY');
let i=0;for(const P of JSON.parse(process.argv[2])){await p.evaluate(P=>{window.C0P=P;window.renderAt(+P[3]||0)},P);await p.screenshot({path:`stills/c0_${i++}.png`});}
await b.close()})();
