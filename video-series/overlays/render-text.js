// node render-text.js '[{"sub":"...","out":"x.png"},{"head":"...","out":"y.png"}]'
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const it of JSON.parse(process.argv[2])) {
    await p.goto('file://' + path.resolve('sub.html') + '?' + new URLSearchParams(it).toString());
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(120);
    await p.screenshot({ path: it.out, omitBackground: true });
  }
  await b.close();
})();
