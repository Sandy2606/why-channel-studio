/* WHY? · What happens in the 2 seconds after you scan a UPI QR? — the engine sequences, one page, frame-exact
   (page time = video time). One act: the journey of the ₹15 payment request (lines 2–10).
   Rendered per language with render/render.js (RANGE = a window); the hybrid edit lays clips A/B and the Reveal Lens around it. */
import * as THREE from 'three';
import { makeRenderer } from '../../engine3d/studio.js';
import { overlay } from '../../engine3d/overlay.js';
import { buildJourney } from './acts/journey.js';

const Q = new URLSearchParams(location.search), RENDER = Q.get('render') === '1', LANG = Q.get('lang') || 'en';
if (RENDER) document.body.classList.add('render');
if (Q.get('clean') === '1') document.getElementById('ui').style.display = 'none';
const B = window.MW_BEATS[LANG], W = 1080, H = 1920;
const renderer = makeRenderer(THREE, document.getElementById('c'), W, H);
const ui = document.getElementById('ui');
const O = overlay(ui, { lang: LANG });
const J = buildJourney(THREE, renderer, B, O, LANG, ui);
function frame(t) {
  O.hideAll();
  const cam = J.frame(t); renderer.setRenderTarget(null); renderer.render(J.scene, cam); J.labels(t);
  const el = document.getElementById('time'); if (el) el.textContent = t.toFixed(2) + ' s';
}
const D = B.L10e + 6;
await document.fonts.load("52px 'Archivo Black'"); await document.fonts.load("700 40px 'Space Mono'"); await document.fonts.load("900 56px 'WhyTelugu'").catch(() => {});
await new Promise(r => setTimeout(r, 400));
frame(B.L2 + 1);
window.WHY_RENDER = { ready: true, duration: D, start: 0, cues: () => [], seek: t => { frame(t); return true; } };
if (!RENDER) {
  const seek = document.getElementById('seek'); seek.max = D; seek.oninput = () => frame(+seek.value);
  let t0 = null, playing = false; const loop = () => { if (!playing) return; const t = (performance.now() - t0) / 1000; seek.value = t; frame(t); requestAnimationFrame(loop); };
  document.getElementById('play').onclick = () => { playing = !playing; t0 = performance.now() - seek.value * 1000; loop(); };
  const fit = () => { const s = Math.min(innerWidth / W, (innerHeight - 50) / H); document.getElementById('stage').style.transform = `scale(${s})`; }; fit(); addEventListener('resize', fit);
}
