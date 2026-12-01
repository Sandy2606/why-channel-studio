/* WHY? · How does an elevator know where to stop? — the 3D sequences, one page, frame-exact (page time = video time).
     tower  the speed hook (line 1): a different, record-class elevator, 440 m up at 75.6 km/h (Hitachi, Guangzhou CTF)
     shaft  Ravi's ordinary office lift, floor 1 → 7 (lines 2–8): request, motor and wheel, ropes and counterweight,
            encoder count, drift corrected at a magnet, the floor-4 call, the speed plan, the brake and the levelling
   Rendered per language with render/render.js (RANGE = a window); the hybrid edit lays clips A/B and the Reveal Lens around it. */
import * as THREE from 'three';
import { makeRenderer } from '../../engine3d/studio.js';
import { overlay } from '../../engine3d/overlay.js';
import { buildTower } from './acts/tower.js';
import { buildShaft } from './acts/shaft.js';

const Q = new URLSearchParams(location.search), RENDER = Q.get('render') === '1', LANG = Q.get('lang') || 'en';
if (RENDER) document.body.classList.add('render');
if (Q.get('clean') === '1') document.getElementById('ui').style.display = 'none';
const B = window.MW_BEATS[LANG], W = 1080, H = 1920;
const renderer = makeRenderer(THREE, document.getElementById('c'), W, H);
const ui = document.getElementById('ui');
const O = overlay(ui, { lang: LANG });
const acts = { tower: buildTower(THREE, renderer, B, O, LANG, ui), shaft: buildShaft(THREE, renderer, B, O, LANG, ui) };
const r30 = x => Math.round(x * 30) / 30;
export const WINDOWS = { tower: [r30(B.china - .15), r30(B.yet)], shaft: [r30(B.L2), r30(B.L8e)], relevel: [r30(B.L9 - .2), r30(B.L9e + .3)], montage: [r30(B.counting - .1), r30(B.button - .1)], recap: [r30(B.calc - .1), r30(B.L10e + 6)] };
function frame(t) {
  O.hideAll();
  const a = t < (B.yet + B.L2) / 2 ? acts.tower : acts.shaft;
  for (const k in acts) if (acts[k] !== a) acts[k].idle();
  const cam = a.frame(t); renderer.setRenderTarget(null); renderer.render(a.scene, cam); a.labels(t);
  const el = document.getElementById('time'); if (el) el.textContent = t.toFixed(2) + ' s';
}
const D = B.L10e + 6;
await document.fonts.load("52px 'Archivo Black'"); await document.fonts.load("700 40px 'Space Mono'"); await document.fonts.load("900 56px 'WhyTelugu'").catch(() => {});
await new Promise(r => setTimeout(r, 400));
frame(B.L2);
window.WHY_RENDER = { ready: true, duration: D, start: 0, windows: WINDOWS, cues: () => [], seek: t => { frame(t); return true; } };
if (!RENDER) {
  const seek = document.getElementById('seek'); seek.max = D; seek.oninput = () => frame(+seek.value);
  let t0 = null, playing = false; const loop = () => { if (!playing) return; const t = (performance.now() - t0) / 1000; seek.value = t; frame(t); requestAnimationFrame(loop); };
  document.getElementById('play').onclick = () => { playing = !playing; t0 = performance.now() - seek.value * 1000; loop(); };
  const fit = () => { const s = Math.min(innerWidth / W, (innerHeight - 50) / H); document.getElementById('stage').style.transform = `scale(${s})`; }; fit(); addEventListener('resize', fit);
}
