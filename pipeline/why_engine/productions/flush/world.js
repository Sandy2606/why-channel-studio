/* WHY? · Flush Journey — shared "one world" look for every scene: renderer, grade, lights, materials, the water colour stages,
   deterministic helpers and the on-screen chips. All scenes are pure functions of t (seek-safe). */
import * as THREE from 'three';
import { RoomEnvironment } from '../../engine3d/vendor/addons/RoomEnvironment.js';
export { THREE };
export const Q = new URLSearchParams(location.search), RENDER = Q.get('render') === '1', LANG = Q.get('lang') || 'en';
if (RENDER) document.body.classList.add('render');
export const W = 1080, H = 1920;
export const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); };
export const win = (t, a, b) => sm((t - a) / (b - a)), lerp = (a, b, k) => a + (b - a) * k;
export const hash = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
/* water colour by treatment stage (illustrative): 1 inlet → 2 screened → 3 de-gritted → 4 treated (clearer, never crystal blue) */
export const WATER = [null, '#4f4130', '#5a4f3b', '#635c48', '#64827a'];
export const waterColor = s => { const i = Math.floor(cl(s, 1, 4)), f = cl(s, 1, 4) - i; return new THREE.Color(WATER[i]).lerp(new THREE.Color(WATER[Math.min(4, i + 1)]), f); };
export function setup({ exposure = 1.0, bg = '#07080a', env = .35 } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('c'), antialias: true, preserveDrawingBuffer: true });
  renderer.setSize(W, H, false); renderer.setPixelRatio(1); renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = exposure;
  renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene(); scene.background = new THREE.Color(bg);
  scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = env;
  const camera = new THREE.PerspectiveCamera(42, W / H, .05, 400);
  return { renderer, scene, camera };
}
function canvasTex(w, h, draw, rep = [1, 1]) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
/* wet concrete: grain, stains, joints along u */
export function concreteTex({ base = '#6d675c', joints = 0, rep = [1, 1], stain = true, rows = false } = {}) {
  return canvasTex(512, 512, (x, w, h) => {
    x.fillStyle = base; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 9000; i++) { const v = hash(i) * 60 - 30; x.fillStyle = `rgba(${v > 0 ? 255 : 0},${v > 0 ? 255 : 0},${v > 0 ? 240 : 0},${Math.abs(v) / 300})`; x.fillRect(hash(i + .3) * w, hash(i + .7) * h, 1 + hash(i + 1.1) * 3, 1 + hash(i + 1.9) * 3); }
    if (stain) for (let i = 0; i < 40; i++) { const g = x.createRadialGradient(hash(i * 3) * w, hash(i * 5) * h, 0, hash(i * 3) * w, hash(i * 5) * h, 20 + hash(i * 7) * 70); g.addColorStop(0, 'rgba(40,32,20,.22)'); g.addColorStop(1, 'rgba(40,32,20,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); }
    for (let j = 0; j < joints; j++) { const u = (j + .5) / joints * (rows ? h : w); x.fillStyle = 'rgba(0,0,0,.45)'; rows ? x.fillRect(0, u - 3, w, 6) : x.fillRect(u - 3, 0, 6, h); x.fillStyle = 'rgba(255,255,255,.08)'; rows ? x.fillRect(0, u + 3, w, 2) : x.fillRect(u + 3, 0, 2, h); }
  }, rep);
}
/* flowing water surface: long streaks + foam flecks; scroll .offset to move it */
export function waterTex({ rep = [1, 1], foam = .5 } = {}) {
  return canvasTex(256, 512, (x, w, h) => {
    x.fillStyle = '#808080'; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 520; i++) { const a = .05 + hash(i) * .18; x.strokeStyle = `rgba(255,255,255,${a})`; x.lineWidth = 1 + hash(i + .5) * 3; const px = hash(i + .2) * w, py = hash(i + .9) * h, L = 20 + hash(i + 2) * 90; x.beginPath(); x.moveTo(px, py); x.bezierCurveTo(px + 6, py + L * .3, px - 6, py + L * .6, px + hash(i) * 8 - 4, py + L); x.stroke(); }
    for (let i = 0; i < 400 * foam; i++) { x.fillStyle = `rgba(255,250,235,${.15 + hash(i * 9) * .35})`; x.beginPath(); x.arc(hash(i * 3.3) * w, hash(i * 7.7) * h, .8 + hash(i * 5.1) * 2.2, 0, 7); x.fill(); }
  }, rep);
}
export function steelMat(c = '#8f969c', r = .45) { return new THREE.MeshStandardMaterial({ color: c, metalness: .85, roughness: r }); }
export function paintMat(c, r = .6) { return new THREE.MeshStandardMaterial({ color: c, metalness: .1, roughness: r }); }
/* DOM chips in the WHY? style */
const ui = document.getElementById('ui');
export function chip(txt, { x = 540, y = 200, size = 30, color = '#F4F1EA', border = 'rgba(255,255,255,.2)', bg = 'rgba(10,11,13,.82)', font = "700 {s}px 'Space Mono'" } = {}) {
  const d = document.createElement('div'); d.textContent = txt;
  Object.assign(d.style, { position: 'absolute', left: x + 'px', top: y + 'px', transform: 'translate(-50%,-50%)', padding: '12px 24px', borderRadius: '16px', border: `3px solid ${border}`, background: bg, color, font: font.replace('{s}', size), whiteSpace: 'nowrap', opacity: 0 });
  ui.appendChild(d); return { el: d, set(a, nx, ny) { d.style.opacity = a; if (nx != null) d.style.left = nx + 'px'; if (ny != null) d.style.top = ny + 'px'; }, text(s) { d.textContent = s; } };
}
export async function fonts() { await Promise.all([document.fonts.load("700 40px 'Space Mono'"), document.fonts.load("40px 'Archivo Black'")]); }
export function expose(duration, frame) {
  window.WHY_RENDER = { ready: true, duration, start: 0, cues: () => [], seek: t => { frame(t); return true; } };
  frame(0);
  if (!RENDER) { const s = document.getElementById('seek'), b = document.getElementById('play'); s.max = duration; s.oninput = () => frame(+s.value);
    let on = false, t0 = 0; b.onclick = () => { on = !on; t0 = performance.now() / 1000 - +s.value; const loop = () => { if (!on) return; let t = performance.now() / 1000 - t0; if (t > duration) t0 += duration, t -= duration; s.value = t; frame(t); requestAnimationFrame(loop); }; loop(); }; }
}
