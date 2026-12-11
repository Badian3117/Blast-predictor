// Rend carte.html en PDF d'impression (fond perdu 3 mm) et en aperçus PNG au format fini.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = __dirname, url = 'file://' + path.join(dir, 'carte.html');
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto(url); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(dir, 'carte-visite-betterdigs-impression.pdf'), width: '91mm', height: '61mm', printBackground: true, pageRanges: '1-2' });
  // Aperçus : 85 x 55 mm à 600 dpi (fond perdu rogné) + version 300 dpi avec fond perdu
  const mm = 96 / 25.4;
  for (const [i, name] of [[0, 'recto'], [1, 'verso']]) {
    const s = await b.newPage({ deviceScaleFactor: 600 / 96, viewport: { width: 400, height: 260 } });
    await s.goto(url); await s.evaluate(() => document.fonts.ready);
    const box = await s.locator('.card').nth(i).boundingBox();
    await s.screenshot({ fullPage: true, path: path.join(dir, `${name}.png`), clip: { x: box.x + 3 * mm, y: box.y + 3 * mm, width: 85 * mm, height: 55 * mm } });
    await s.close();
  }
  await b.close();
})();
