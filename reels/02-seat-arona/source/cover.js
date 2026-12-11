const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: +(process.argv[3]||1) });
  await p.goto('file://' + path.resolve(__dirname, process.argv[4]||'cover.html')); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: process.argv[2], type: 'jpeg', quality: 95 }); await b.close(); })();
