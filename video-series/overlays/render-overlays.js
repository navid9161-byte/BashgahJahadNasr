const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const items = JSON.parse(process.argv[2]);
  for (const it of items) {
    await p.goto('file://' + path.resolve('clock.html') + '?' + new URLSearchParams(it).toString());
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
    await p.screenshot({ path: it.out, omitBackground: true });
  }
  await b.close();
})();
