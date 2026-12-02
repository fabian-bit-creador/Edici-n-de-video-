// Uso: node render_graphics.js <escena> [modo]   modo=frames (defecto) | still:t1,t2,...
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const sid = process.argv[2], mode = process.argv[3] || 'frames';
  const meta = JSON.parse(fs.readFileSync('graficos/meta.json'));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(`graficos/html/${sid}.html`));
  await page.waitForFunction(() => window.READY === true);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  if (mode.startsWith('still:')) {
    fs.mkdirSync('graficos/stills', { recursive: true });
    for (const t of mode.slice(6).split(',').map(Number)) {
      await page.evaluate(t => window.seek(t), t);
      await page.screenshot({ path: `graficos/stills/${sid}_${t.toFixed(1)}.png`, omitBackground: true });
    }
  } else {
    const dir = `graficos/frames/${sid}`; fs.mkdirSync(dir, { recursive: true });
    const N = Math.round(meta[sid].dur * 30);
    for (let i = 0; i < N; i++) {
      await page.evaluate(t => window.seek(t), i / 30);
      await page.screenshot({ path: `${dir}/f${String(i).padStart(5, '0')}.png`, omitBackground: true });
    }
  }
  await browser.close();
  console.log('done', sid);
})();
