const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const meta = JSON.parse(fs.readFileSync('graficos/meta.json'));
  const only = process.argv[2] ? process.argv[2].split(',') : Object.keys(meta);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  fs.mkdirSync('graficos/stills2', { recursive: true });
  for (const sid of only) {
    await p.goto('file://' + path.resolve(`graficos/html/${sid}.html`)); await p.waitForFunction(() => window.READY);
    await p.evaluate(() => document.fonts.ready);
    for (const [tag, t] of [['mid', meta[sid].dur * 0.55], ['end', meta[sid].dur - 0.6]]) {
      await p.evaluate(t => seek(t), t);
      await p.screenshot({ path: `graficos/stills2/${sid}_${tag}.png`, omitBackground: true });
    }
  }
  await b.close();
})();
