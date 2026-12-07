const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:540,height:960}});
 await p.goto('http://localhost:8765/scene.html?w=540&h=960'); await p.waitForFunction('window.READY',null,{timeout:120000});
 const cands=JSON.parse(process.argv[2]);
 for(const c of cands){
  const r=await p.evaluate((c)=>{const V=window.V3; window.SC[0]=[[V(...c[0]),V(...c[1])],[V(...c[2]),V(...c[3])]]; window.SC[7][1]=window.SC[0][0]; const o=[]; for(const t of [0,1.2,2.3]){window.renderAt(t);o.push([t,window.footScreen(),window.probe().c0])} return o},c);
  console.log(JSON.stringify(c),JSON.stringify(r));
 }
 await b.close();
})();
