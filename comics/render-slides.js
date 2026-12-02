// Render every <section class="slide"> of a carousel HTML file to PNG (1080x1350).
// Usage: node comics/render-slides.js <carousel.html> <outDir> <prefix>
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [, , html, outDir, prefix] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + path.resolve(html));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  const slides = await p.$$('section.slide');
  for (let i = 0; i < slides.length; i++) {
    await slides[i].screenshot({ path: path.join(outDir, `${prefix}-${String(i + 1).padStart(2, '0')}.png`) });
  }
  await b.close();
})();
