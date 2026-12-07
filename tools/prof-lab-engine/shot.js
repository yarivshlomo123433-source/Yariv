const { chromium } = require('playwright');
const fs=require('fs');
(async()=>{
 const [w,h]=[+process.argv[2]||540,+process.argv[3]||960]; const times=(process.argv[4]||'0,2,5,9,13,16.5,19,22.5,23.3').split(',').map(Number);
 const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:w,height:h}});
 p.on('console',m=>{if(m.type()==='error')console.log('ERR',m.text())}); p.on('pageerror',e=>console.log('PAGEERR',e.message));
 await p.goto(`http://localhost:8765/scene.html?w=${w}&h=${h}`); await p.waitForFunction('window.READY',null,{timeout:120000});
 console.log('DUR',await p.evaluate('window.DUR'));
 fs.mkdirSync('stills',{recursive:true});
 for(const t of times){ await p.evaluate(t=>{window.renderAt(t);window.renderAt(t)},t); const t0=Date.now(); await p.locator('canvas').screenshot({path:`stills/t${t}.png`}); console.log(t, JSON.stringify(await p.evaluate('window.probe()'))); }
 await b.close();
})();
