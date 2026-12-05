// Usage: node render.js config.json out.mp4 [music.wav] [--fps 30] [--preview t1,t2,...]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');
const args = process.argv.slice(2);
const cfgPath = args[0], out = args[1], music = args[2] && !args[2].startsWith('--') ? args[2] : null;
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const FPS = +opt('--fps', 30), DUR = 22.5, preview = opt('--preview', null);
const cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.addInitScript(c => { window.CFG = c; }, cfg);
  await page.goto('file://' + path.resolve(__dirname, 'reel.html'));
  await page.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => {}))); });
  if (preview) {
    for (const t of preview.split(',').map(Number)) {
      await page.evaluate(([t, f]) => window.render(t, f), [t, Math.round(t * FPS)]);
      await page.screenshot({ path: `${out}-${t.toFixed(2)}.png` });
    }
    await browser.close(); return;
  }
  const silent = out.replace(/\.mp4$/, '.silent.mp4');
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-movflags', '+faststart', silent], { stdio: ['pipe', 'inherit', 'inherit'] });
  const N = Math.round(DUR * FPS);
  for (let f = 0; f < N; f++) {
    await page.evaluate(([t, f]) => window.render(t, f), [f / FPS, f]);
    const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 90 === 0) process.stdout.write(`frame ${f}/${N}\n`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  await browser.close();
  if (music) {
    await new Promise((res, rej) => spawn('ffmpeg', ['-y', '-loglevel', 'error', '-i', silent, '-i', music,
      '-af', 'loudnorm=I=-14:TP=-1:LRA=11', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', out],
      { stdio: 'inherit' }).on('close', c => c ? rej(c) : res()));
    fs.unlinkSync(silent);
  } else fs.renameSync(silent, out);
  console.log('done', out);
})();
