// node desk-shot.js page out.png  -> renders desktop.html page at 2880x1800, prints element boxes (px)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve('desktop.html') + '?page=' + process.argv[2]);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
  await p.screenshot({ path: process.argv[3] });
  console.log(JSON.stringify(await p.evaluate(() => window.boxes())));
  await b.close();
})();
