/* Frame check: node render/stills.js <page.html> <prod> <lang> <outdir> t1 t2 ...  (t = seconds from window start) */
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [page, prod, lang, out, ...ts] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); const errs = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + path.resolve(page) + `?render=1&p=${prod}&lang=${lang}`);
  await p.waitForFunction(() => window.WHY_RENDER && window.WHY_RENDER.ready, null, { timeout: 20000 });
  for (const t of ts) { await p.evaluate(t => window.WHY_RENDER.seek(+t), t); await p.screenshot({ path: `${out}/${prod}_${lang}_${(+t).toFixed(2)}.jpg`, type: 'jpeg', quality: 80 }); }
  console.log(errs.slice(0, 8).join('\n') || 'no errors'); await b.close();
})();
