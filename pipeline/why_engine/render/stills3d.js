/* Stills from a WHY_RENDER page at given times: node render/stills3d.js <page.html> <lang> <outPrefix> t1 t2 ...  (writes JPEGs, prints per-frame ms) */
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [page, lang, pre, ...ts] = process.argv.slice(2);
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--allow-file-access-from-files', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + path.resolve(page) + `?render=1&clean=${process.env.CLEAN || 0}&lang=${lang}${process.env.QS ? "&" + process.env.QS : ""}`);
  try { await p.waitForFunction(() => window.WHY_RENDER && window.WHY_RENDER.ready, null, { timeout: 60000 }); } catch (e) { console.log('not ready', errs.join('\n')); process.exit(1); }
  for (const t of ts) { const a = Date.now(); await p.evaluate(t => window.WHY_RENDER.seek(+t), t); await p.screenshot({ path: `${pre}_${t}.jpg`, type: 'jpeg', quality: 85 }); console.log(t, Date.now() - a, 'ms'); }
  if (errs.length) console.log('errors:', errs.slice(0, 6).join('\n'));
  await b.close();
})();
