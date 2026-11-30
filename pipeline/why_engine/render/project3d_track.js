const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--allow-file-access-from-files'] });
 const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
 await p.goto('file://' + path.resolve('productions/microwave/cutaway.html') + '?render=1');
 await p.waitForFunction(() => window.WHY_RENDER && window.WHY_RENDER.ready);
 const out = await p.evaluate(() => { const r = {}; for (const n of ['magnetron', 'transformer', 'waveguide', 'antenna', 'bowl', 'port']) { r[n] = []; for (let i = 0; i <= 450; i++) r[n].push(window.WHY_RENDER.project(n, i / 30).map(v => Math.round(v))); } return r; });
 fs.writeFileSync('productions/microwave/media/proj.js', 'window.MW_PROJ = ' + JSON.stringify(out) + ';\n'); await b.close(); console.log('proj ok'); })();
