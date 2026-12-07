const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:540,height:960}});
 await p.goto('http://localhost:8765/scene.html?w=540&h=960'); await p.waitForFunction('window.READY',null,{timeout:120000});
 const jobs=JSON.parse(process.argv[2]);
 const res=await p.evaluate((jobs)=>{
  const T=window.THREE_, out={};
  for(const j of jobs){ const k=j.key, i=j.shot;
   const a=window.CUT[i], bb=i<7?window.CUT[i+1]:window.DUR-0.8;
   const ts=[a+0.15,(a+bb)/2,bb-0.08];
   let [x,y,sc,z]=window.CP[k]; const zp=z===undefined?-0.293:z;
   let box;
   for(let it=0;it<10;it++){
    window.CP[k]=z===undefined?[x,y,sc]:[x,y,sc,z];
    let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
    for(const t of ts){window.renderAt(t);const r=window.probe()[k]; if(!r) continue; x0=Math.min(x0,r[0]);y0=Math.min(y0,r[1]);x1=Math.max(x1,r[2]);y1=Math.max(y1,r[3]);}
    box=[x0|0,y0|0,x1|0,y1|0];
    const cx=(x0+x1)/2, cy=(y0+y1)/2, w=x1-x0;
    window.renderAt(ts[1]); const cam=window.CAM;
    const toP=(px,py)=>{const v=new T.Vector3(px/1080*2-1,1-py/1920*2,0.5).unproject(cam);const d=v.sub(cam.position).normalize();const s=(zp-cam.position.z)/d.z;return cam.position.clone().add(d.multiplyScalar(s))};
    const pw=toP(j.want[0],j.want[1]), pc=toP(cx,cy);
    x+=(pw.x-pc.x)*0.9; y+=(pw.y-pc.y)*0.9;
    sc*=Math.min(1.3,Math.max(0.7,j.w/w));
   }
   window.CP[k]=z===undefined?[x,y,sc]:[x,y,sc,z];
   out[k]={cp:window.CP[k].map(v=>+v.toFixed(3)),box};
  }
  return out;},jobs);
 console.log(JSON.stringify(res));
 await b.close();
})();
