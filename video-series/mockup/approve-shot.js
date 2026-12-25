// node approve-shot.js 'ok=1' out.png -> 716x1300 phone screen for approve.html, then phone frame via phone.html
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 716, height: 1300 } });
  await p.goto('file://' + path.resolve('approve.html') + '?' + process.argv[2]); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
  await p.screenshot({ path: process.argv[3] }); console.log(JSON.stringify(await p.evaluate(() => window.boxes())));
  await p.setViewportSize({ width: 1080, height: 1920 }); await p.goto('file://' + path.resolve('phone.html') + '?img=' + path.resolve(process.argv[3]));
  await p.waitForTimeout(200); await p.screenshot({ path: process.argv[3].replace('.png', '-phone.png') }); await b.close(); })();
