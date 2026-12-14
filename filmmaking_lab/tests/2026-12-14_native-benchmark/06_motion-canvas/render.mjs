// Headless driver for the native Motion Canvas editor: the same steps as the project's own e2e test
// (packages/e2e/src/app.ts): start the Vite dev server, open the editor, click RENDER, wait for it to finish.
// Usage: node render.mjs [width]
import {chromium} from 'playwright-core';
import {createServer} from 'vite';
import fs from 'fs';
const width = Number(process.argv[2] || 720);   // 720 -> 720x1280, 1080 -> 1080x1920
const meta = JSON.parse(fs.readFileSync('src/project.meta', 'utf8'));
meta.rendering.resolutionScale = 1; meta.shared.size = {x: width, y: Math.round(width * 16 / 9)}; fs.writeFileSync('src/project.meta', JSON.stringify(meta, null, 2));
const server = await (await createServer({configFile: 'vite.config.ts', logLevel: 'warn'})).listen();
const port = server.config.server.port;
const browser = await chromium.launch({channel: 'chrome', headless: true, args: ['--autoplay-policy=no-user-gesture-required']});
const page = await browser.newPage({viewport: {width: 1600, height: 1000}});
page.on('console', (m) => { if (m.type() === 'error') console.log('[page]', m.text()); });
await page.goto(`http://localhost:${port}`);
await page.waitForSelector('main', {timeout: 120000});
await page.waitForTimeout(3000);
const t0 = Date.now();
await page.click('#render');
await page.waitForSelector('#render[data-rendering="true"]', {timeout: 30000}).catch(() => {});
await page.waitForSelector('#render:not([data-rendering="true"])', {timeout: 900000});
console.log(`render button cycle: ${((Date.now() - t0) / 1000).toFixed(1)} s`);
await page.waitForTimeout(1500);
await browser.close(); await server.close();
