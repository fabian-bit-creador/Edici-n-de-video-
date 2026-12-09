// Renderiza index.html cuadro a cuadro con Chromium y lo codifica con ffmpeg.
// Uso:
//   node render.js preview <carpeta>          -> una captura por escena (al final de cada una)
//   node render.js render <salida.mp4> [fps] [workers]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

const URL = 'file://' + path.join(__dirname, 'index.html');

async function open(browser) {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await page.goto(URL);
  await page.evaluate(() => window.__ready);
  return page;
}

async function preview(dir) {
  fs.mkdirSync(dir, { recursive: true });
  const browser = await chromium.launch();
  const page = await open(browser);
  const tl = await page.evaluate(() => window.timeline);
  const total = await page.evaluate(() => window.TOTAL);
  console.log(`escenas: ${tl.length}  duración: ${total.toFixed(1)} s (${(total / 60).toFixed(2)} min)`);
  for (let i = 0; i < tl.length; i++) {
    const t = tl[i].start + tl[i].dur - 0.05;
    await page.evaluate(t => window.renderAt(t), t);
    await page.screenshot({ path: path.join(dir, `s${String(i).padStart(2, '0')}.png`) });
    console.log(i, tl[i].start.toFixed(1), tl[i].dur.toFixed(1));
  }
  await browser.close();
}

async function renderChunk(browser, from, to, fps, out) {
  const page = await open(browser);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(fps), out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = from; f < to; f++) {
    await page.evaluate(t => window.renderAt(t), f / fps);
    const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if ((f - from) % 300 === 0) console.log(`${path.basename(out)}: ${f - from}/${to - from}`);
  }
  ff.stdin.end();
  await new Promise((res, rej) => ff.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg ' + c))));
  await page.close();
}

async function render(out, fps = 30, workers = 4) {
  const browser = await chromium.launch();
  const p = await open(browser);
  const total = await p.evaluate(() => window.TOTAL);
  await p.close();
  const frames = Math.ceil(total * fps);
  const per = Math.ceil(frames / workers);
  const tmp = out + '.parts';
  fs.mkdirSync(tmp, { recursive: true });
  const parts = [];
  const jobs = [];
  for (let w = 0; w < workers; w++) {
    const a = w * per, b = Math.min(frames, a + per);
    if (a >= b) break;
    const part = path.join(tmp, `part${w}.mp4`);
    parts.push(part);
    jobs.push(renderChunk(browser, a, b, fps, part));
  }
  await Promise.all(jobs);
  await browser.close();
  fs.writeFileSync(path.join(tmp, 'list.txt'), parts.map(p => `file '${p}'`).join('\n'));
  await new Promise((res, rej) => spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'list.txt'), '-c', 'copy', out], { stdio: 'inherit' })
    .on('close', c => c === 0 ? res() : rej(new Error('concat ' + c))));
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log(`listo: ${out} (${frames} cuadros, ${total.toFixed(1)} s)`);
}

const [mode, arg, fps, workers] = process.argv.slice(2);
(mode === 'preview' ? preview(arg) : render(arg, +(fps || 30), +(workers || 4))).catch(e => { console.error(e); process.exit(1); });
