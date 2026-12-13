/* render3d.js: render.js with software WebGL flags for Three.js pages (same arguments). */
/* WHY? engine — frame-exact MP4 render (silent video) + cue export.
   node render/render.js <page.html> <prod> <lang> <out.mp4> [fps=30] [cues.json]
   Seeks the page to every frame time and pipes JPEG screenshots into ffmpeg (libx264, crf 18).
   Writes to a temporary .mp4 name and renames only when ffmpeg exits 0.
   RANGE=a:b (seconds) renders only frames round(a*fps) … round(b*fps)-1, for splicing a fixed section into an existing render (render/splice.py). */
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { spawn } = require('child_process');
(async () => {
  const [page, prod, lang, out, fpsArg, cuesOut] = process.argv.slice(2); const fps = +(fpsArg || 30);
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--allow-file-access-from-files', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + path.resolve(page) + `?render=1&p=${prod}&lang=${lang}${process.env.QS ? "&" + process.env.QS : ""}`);
  await p.waitForFunction(() => window.WHY_RENDER && window.WHY_RENDER.ready, null, { timeout: 30000 });
  const info = await p.evaluate(() => ({ dur: window.WHY_RENDER.duration, start: window.WHY_RENDER.start, cues: window.WHY_RENDER.cues() }));
  if (cuesOut) fs.writeFileSync(cuesOut, JSON.stringify(info, null, 1));
  const tmp = out.replace(/\.mp4$/, '.part.mp4');
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(fps), tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
  const n = Math.round(info.dur * fps); const t0 = Date.now();
  const rg = (process.env.RANGE || '').split(':').map(Number); const i0 = process.env.RANGE ? Math.round(rg[0] * fps) : 0, i1 = process.env.RANGE ? Math.min(n, Math.round(rg[1] * fps)) : n;
  /* warm-up: the first seek also loads any film/clip video, so seek twice before capturing frame i0 */
  for (let k = 0; k < 2; k++) { await p.evaluate(t => window.WHY_RENDER.seek(t), i0 / fps); await p.waitForTimeout(300); }
  for (let i = i0; i < i1; i++) {
    await p.evaluate(t => window.WHY_RENDER.seek(t), i / fps);
    const buf = await p.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 60 === 0) process.stdout.write(`\r${prod} ${lang} ${i}/${n}  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
  }
  ff.stdin.end(); const code = await new Promise(r => ff.on('close', r));
  await b.close();
  if (code === 0) { fs.renameSync(tmp, out); console.log(`\n${out} ✓ ${i1 - i0} frames (${i0}–${i1})`); } else { console.error('\nffmpeg failed', code); process.exit(1); }
  if (errs.length) console.log('page errors:', errs.slice(0, 5).join(' | '));
})();
