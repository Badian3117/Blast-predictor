// Génère le PDF du guide et les images du logo et des bouteilles.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const url = 'file://' + path.join(__dirname, 'guide-jus-papaye.html');
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(url); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(__dirname, 'guide-jus-papaye-DIYA.pdf'), format: 'A4', printBackground: true,
    margin: { top: '15mm', bottom: '16mm', left: '14mm', right: '14mm' }, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;font-family:sans-serif;font-size:7pt;color:#888;padding:0 14mm;display:flex;justify-content:space-between"><span>DIYA · Ferme Betterdigs — Guide jus de papaye</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>' });
  // Images : gamme de bouteilles et logo, fond crème, haute définition
  const s = await b.newPage({ viewport: { width: 900, height: 700 }, deviceScaleFactor: 3 });
  await s.goto(url); await s.evaluate(() => document.fonts.ready);
  await s.locator('#lineup2').screenshot({ path: path.join(__dirname, 'bouteilles-DIYA.png') });
  await s.evaluate(() => { const d = document.getElementById('logo2'); d.style.padding = '24px'; d.style.background = '#fff'; });
  await s.locator('#logo2').screenshot({ path: path.join(__dirname, 'logo-DIYA.png') });
  console.log('errors', errs);
  await b.close();
})();
