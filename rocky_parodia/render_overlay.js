const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const mode = process.argv[2] || 'frames';
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve('overlay.html')); await p.waitForFunction(() => window.READY);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  if (mode.startsWith('still:')) {
    for (const t of mode.slice(6).split(',').map(Number)) { await p.evaluate(t => seek(t), t); await p.screenshot({ path: `render/still_${t}.png`, omitBackground: true }); }
  } else {
    fs.mkdirSync('render/ov', { recursive: true });
    const N = Math.round(47.368707 * 30);
    for (let i = 0; i < N; i++) { await p.evaluate(t => seek(t), i / 30); await p.screenshot({ path: `render/ov/f${String(i).padStart(5, '0')}.png`, omitBackground: true }); }
  }
  await b.close();
})();
