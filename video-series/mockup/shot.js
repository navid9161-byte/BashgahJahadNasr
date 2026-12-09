const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const it of JSON.parse(process.argv[2])){await p.goto('file://'+path.resolve('phone.html')+'?'+new URLSearchParams(it).toString());
await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:it.out});}
await b.close();})();
