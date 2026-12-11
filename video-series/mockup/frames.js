// node frames.js outDir '[{img,s,y,ring}, ...]'  -> outDir/0000.png ...
const { chromium } = require('playwright'); const path=require('path');
(async()=>{const [,,out,spec]=process.argv; const fr=JSON.parse(require('fs').readFileSync(spec,'utf8'));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve('phone.html')+'?img='+fr[0].img);await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
let cur=fr[0].img;
for(let i=0;i<fr.length;i++){const f=fr[i];
 if(f.img&&f.img!==cur){cur=f.img;await p.evaluate(src=>new Promise(r=>{const im=document.getElementById('im');im.onload=r;im.src=src;}),f.img);}
 await p.evaluate(f=>{const el=document.getElementById('p');el.style.setProperty('--s',f.s);el.style.setProperty('--y',f.y||0);
  const r=document.getElementById('r');if(f.ring){const [x,y,w,h]=f.ring.split(',');Object.assign(r.style,{display:'block',left:x+'px',top:y+'px',width:w+'px',height:h+'px',opacity:f.ro??1})}else r.style.display='none';},f);
 await p.screenshot({path:path.join(out,String(i).padStart(4,'0')+'.png')});}
await b.close();})();
