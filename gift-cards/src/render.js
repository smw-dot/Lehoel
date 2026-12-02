// Renders the gift card HTML files to 1016x642 PNG + JPEG.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const out = path.join(__dirname, '..');
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1016, height: 642 }, deviceScaleFactor: 1 });
  for (const name of ['dark', 'light', '25', '40', '50', '100']) {
    const base = path.join(out, `lehoel-chanukah-gift-card-${name}`);
    await pg.goto('file://' + base + '.html', { waitUntil: 'networkidle' });
    await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: base + '.png' });
    await pg.screenshot({ path: base + '.jpg', type: 'jpeg', quality: 95 });
  }
  await b.close();
})();
