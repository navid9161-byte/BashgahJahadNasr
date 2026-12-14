// node mobile-shot.js state out.png -> 1080x1959 mobile page, prints boxes (px)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 360, height: 653 }, deviceScaleFactor: 3 });
  await p.goto('file://' + path.resolve('mobile.html') + '?s=' + process.argv[2]); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
  await p.screenshot({ path: process.argv[3] }); console.log(process.argv[2], JSON.stringify(await p.evaluate(() => window.boxes()))); await b.close(); })();
