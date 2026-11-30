/* WHY? · What happens inside a microwave? — the 3D science sequence (lines 2–9), one continuous page, frame-exact.
   Page time = video time (narration lead included); every beat comes from media/beats.js (word timings of the locked voice).
   Acts (each its own Three.js scene, blended by a compositor during transitions):
     oven     the same black microwave and white ceramic biryani bowl as the footage: follow the energy
              (magnetron → waveguide → chamber → food); later the top view of the chamber for interference + turntable
     grain    continuous zoom from the bowl into one basmati grain
     mol      water molecules: one molecule → its charges → the alternating field → irregular responses →
              energy to neighbours → faster random motion, temperature up (simplified model, slowed down)
     thermal  the bowl cut in half: simplified heat map, outer layers first, thick centre last
     mesh     door mesh vs wavelength: 12 cm microwaves reflected, light (≈ 0.0005 mm) passes through ≈ 1 mm holes
   Rendered per language with render/render.js (RANGE = the engine windows); the hybrid production lays the footage
   and the Reveal Lens around it. */
import * as THREE from 'three';
import { makeRenderer, kitchenStudio, contactShadow } from '../../engine3d/studio.js';
import { microwaveRig } from '../../engine3d/microwave.js';
import { biryaniBowl } from '../../engine3d/food.js';
import { overlay } from '../../engine3d/overlay.js';
import { buildGrain } from './acts/grain.js';
import { buildMol } from './acts/mol.js';
import { buildThermal } from './acts/thermal.js';
import { buildMesh } from './acts/mesh.js';
import { standingWaves } from '../../engine3d/fields.js';

const Q = new URLSearchParams(location.search), RENDER = Q.get('render') === '1', LANG = Q.get('lang') || 'en';
if (RENDER) document.body.classList.add('render');
if (Q.get('clean') === '1') document.getElementById('ui').style.display = 'none';   /* clean plates for covers */
const B = window.MW_BEATS[LANG];
const W = 1080, H = 1920;
const renderer = makeRenderer(THREE, document.getElementById('c'), W, H);
const O = overlay(document.getElementById('ui'), { lang: LANG });
const sm = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x), win = (t, a, b) => sm((t - a) / (b - a)), lerp = (a, b, k) => a + (b - a) * k;
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const TX = {
  en: { cut: 'CUTAWAY · SIMPLIFIED', mag: 'MAGNETRON', elec: 'ELECTRICITY', mw: 'MICROWAVES', wg: 'WAVEGUIDE · METAL CHANNEL', chamber: 'COOKING CHAMBER', food: 'WAVES PASS INTO THE FOOD',
        strong: 'STRONGER', weak: 'WEAKER', turn: 'TURNTABLE', pattern: 'WAVE PATTERN · SIMPLIFIED' },
  te: { cut: 'లోపలి చిత్రం · సరళంగా', mag: 'మ్యాగ్నెట్రాన్', elec: 'కరెంట్', mw: 'మైక్రోవేవ్స్', wg: 'లోహపు దారి · వేవ్‌గైడ్', chamber: 'వంట గది', food: 'తరంగాలు ఫుడ్‌లోకి',
        strong: 'బలంగా', weak: 'బలహీనంగా', turn: 'తిరిగే ప్లేట్', pattern: 'తరంగాల తీరు · సరళంగా' }
}[LANG];

/* ---------------- act: oven ---------------- */
const ovenScene = new THREE.Scene();
kitchenStudio(THREE, ovenScene, renderer, { bg: 'media/kitchen_bg.jpg', counterY: -15.9, backdropZ: 40, bgTint: 0xffffff });
const bowl = biryaniBowl(THREE, { grains: 2400, seed: 9 });
const R = microwaveRig(THREE, ovenScene, { bowl });
const cs = contactShadow(THREE, 80, 62, .8); cs.position.set(0, -15.85, 0); ovenScene.add(cs);
const pattern = standingWaves(THREE, { w: R.dims.CX1 - R.dims.CX0 - .8, d: R.dims.CZ1 - R.dims.CZ0 - .8 });
pattern.mesh.position.set(R.dims.cx, R.dims.CY0 + 4.2, R.dims.cz); ovenScene.add(pattern.mesh);
const ovenCam = new THREE.PerspectiveCamera(34, W / H, .5, 900);
const cx = R.dims.cx, cz = R.dims.cz;
/* camera keys [time, position, target, fov] — matched to the footage at both lens points */
const K1 = [
  [B.L2, V(cx, -1, 44), V(cx, -5, 0), 30],                 /* = the footage at the lens: bowl through the door mesh */
  [B.look + .9, V(-22, 9, 86), V(-1, -2.5, 0), 32],             /* pull back: the whole oven, as in the kitchen shots */
  [B.magnetron - .1, V(100, 20, 62), V(15, -1.5, 1), 32],       /* round to the side as it turns to glass */
  [B.electricity + .3, V(78, 6, 56), V(17, -4, 2), 32],
  [B.waves + .5, V(52, 6, 66), V(12, 0, 3), 32],
  [B.channel + .6, V(40, 9, 62), V(10, 2.5, 3), 32],              /* waveguide */
  [B.box + .4, V(38, 92, 62), V(-4, -6, 0), 32],                /* over the top into the chamber */
  [B.food + .2, V(-8, 52, 42), V(cx, -9, 0), 32],
  [B.zoom + .9, V(cx + .6, -2.5, 10), V(cx, -10, -.5), 34]      /* dive towards the rice */
];
const K2 = [
  [B.L8 - .8, V(cx, 74, 4), V(cx, -12, 0), 34],
  [B.plate, V(cx, 66, 10), V(cx, -12, 0), 34],
  [B.carrying + .1, V(cx, 52, 48), V(cx, -10, 0), 32],
  [B.carrying + .6, V(-4, 22, 90), V(-5, -3, 0), 31],
  [B.carrying + 1.1, V(-27, 18, 113), V(-17, -9, 0), 31]   /* = the footage at the lens out: the whole oven, as the real door swings shut */
];
function camAt(K, t) { let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const [t0, p0, a0, f0] = K[i], [t1, p1, a1, f1] = K[i + 1]; const k = sm((t - t0) / (t1 - t0)); return [p0.clone().lerp(p1, k), a0.clone().lerp(a1, k), lerp(f0, f1, k)]; }
['cut', 'mag', 'elec', 'mw', 'wg', 'food', 'strong', 'weak', 'turn', 'pattern'].forEach(k => O.chip(k, TX[k], { small: k === 'cut' || k === 'pattern' }));
O.chip('strong2', TX.strong); O.chip('weak2', TX.weak);
function ovenFrame(t) {
  const late = t > B.L7;     /* second window: interference + turntable */
  if (!late) {
    const st = {
      side: win(t, B.behind - .1, B.behind + 1.0) * (1 - win(t, B.box, B.box + .8)), top: win(t, B.box - .3, B.box + .6), door: .3 + win(t, B.look + .1, B.look + .8) * .3 * (1 - win(t, B.box, B.box + .5)) + win(t, B.food, B.food + .5) * .8,
      current: win(t, B.electricity - .1, B.electricity + .4) * (1 - win(t, B.channel + .8, B.box)), glow: win(t, B.waves - .3, B.waves + .4),
      waves: win(t, B.waves, B.waves + .5) * (1 - .5 * win(t, B.food, B.food + 1)), wgGlass: win(t, B.waves - .2, B.waves + .5) * (1 - win(t, B.box + .6, B.box + 1.2)),
      bounce: win(t, B.bounce - .3, B.bounce + .4), rightWall: 0, panel: win(t, B.waves - .3, B.waves + .4) * (1 - win(t, B.box - .2, B.box + .3)), foodGlow: win(t, B.food, B.food + 1.2),
      focus: { magnetron: win(t, B.magnetron - .1, B.magnetron + .3) * (1 - win(t, B.electricity + .2, B.electricity + .7)), waveguide: win(t, B.channel - .1, B.channel + .4) * (1 - win(t, B.box, B.box + .5)) },
      spin: (t - B.L2) * .45, fan: t * 30 * win(t, B.electricity, B.electricity + 1), lamp: 1
    };
    R.update(t, st); pattern.update(t, 0);
    const [p, a, f] = camAt(K1, t); ovenCam.position.copy(p); ovenCam.lookAt(a); ovenCam.fov = f; ovenCam.updateProjectionMatrix();
  } else {
    const st = { side: 0, top: 1 - win(t, B.carrying + .5, B.carrying + 1.0), door: .3, current: 0, glow: .6, waves: 0, wgGlass: 0, bounce: win(t, B.L8 - .4, B.overlap) * (1 - .65 * win(t, B.stronger - .2, B.stronger + .5)) * (1 - win(t, B.carrying, B.carrying + .8)), foodGlow: .3,
      spin: 1.2 + .4 * (t - B.L8) + 2.2 * Math.max(0, t - B.plate) * win(t, B.plate - .2, B.plate + .6), fan: t * 30, lamp: 1 };
    R.update(t, st); pattern.update(t, win(t, B.overlap - .2, B.stronger) * (1 - win(t, B.carrying - .15, B.carrying + .3)));
    const [p, a, f] = camAt(K2, t); ovenCam.position.copy(p); ovenCam.lookAt(a); ovenCam.fov = f; ovenCam.updateProjectionMatrix();
  }
  return ovenCam;
}
function ovenLabels(t) {
  const pr = v => O.project(ovenCam, v), wp = o => o.isVector3 ? o.clone() : o.getWorldPosition(new THREE.Vector3());
  if (t < B.L7) {
    O.show('cut', 300, 170, t, B.L2 + .9, B.zoom + .3);
    const m = pr(wp(R.points.magnetron)), tf = pr(wp(R.points.transformer)), wg = pr(wp(R.points.waveguide)), port = pr(R.points.port), bw = pr(R.points.bowl);
    O.show('mag', m[0] - 40, m[1] - 300, t, B.magnetron, B.waves + .5, { anchor: m });
    O.show('elec', tf[0] - 80, tf[1] + 260, t, B.electricity, B.microwaves, { anchor: [tf[0], tf[1] + 30] });
    O.show('mw', m[0] - 60, m[1] - 300, t, B.microwaves - .05, B.channel - .1, { anchor: [wg[0], wg[1] + 40] });
    O.show('wg', 540, 330, t, B.channel, B.box + .4, { anchor: wg });
    O.show('food', 540, 330, t, B.food, B.zoom + .2, { anchor: bw });
  } else {
    O.show('pattern', 330, 170, t, B.overlap, B.carrying + .3);
    /* label one strong and one weak spot of the pattern (fixed in the chamber) */
    const hs = pattern.spots(R.dims), [s1, s2, w1, w2] = hs.map(v => pr(v));
    O.show('strong', s1[0], s1[1] - 200, t, B.stronger, B.plate, { anchor: s1 });
    O.show('weak', w1[0], w1[1] + 220, t, B.weaker, B.plate, { anchor: w1 });
    const c = pr(V(cx + 9, R.dims.CY0 + 3, cz + 9));
    O.show('turn', 540, 1180, t, B.plate + .1, B.carrying + .6, { anchor: c });
  }
}

/* ---------------- other acts ---------------- */
const acts = {
  oven: { frame: ovenFrame, labels: ovenLabels, scene: ovenScene, cam: () => ovenCam },
  grain: buildGrain(THREE, renderer, B, O, LANG),
  mol: buildMol(THREE, renderer, B, O, LANG),
  thermal: buildThermal(THREE, renderer, B, O, LANG),
  mesh: buildMesh(THREE, renderer, B, O, LANG)
};
/* timeline of acts: [name, from, to]; overlaps are crossfades (with a slight push for zoom-ins) */
const X = {
  ovenToGrain: [B.zoom + .45, B.zoom + 1.15], grainToMol: [B.water - .35, B.water + .35],
  molToThermal: [B.heat + .9, B.L7 + .25], thermalToOven: [B.L8 - .7, B.L8 - .05]
};
const PLAN = [
  ['oven', B.L2 - 1, X.ovenToGrain[1]], ['grain', X.ovenToGrain[0], X.grainToMol[1]], ['mol', X.grainToMol[0], X.molToThermal[1]],
  ['thermal', X.molToThermal[0], X.thermalToOven[1]], ['oven', X.thermalToOven[0], B.L9 - .2], ['mesh', B.door, B.L9e + 1]
];
export const WINDOWS = { first: [B.L2, B.carrying + 1.1], second: [B.wave12 - .05, B.L9e + .3] };

/* ---------------- compositor ---------------- */
const rtOpt = { type: THREE.HalfFloatType, samples: 4 };
const rtA = new THREE.WebGLRenderTarget(W, H, rtOpt), rtB = new THREE.WebGLRenderTarget(W, H, rtOpt);
const blend = new THREE.ShaderMaterial({
  uniforms: { tA: { value: rtA.texture }, tB: { value: rtB.texture }, k: { value: 0 }, zA: { value: 1 }, zB: { value: 1 } },
  vertexShader: 'varying vec2 vU; void main(){ vU = uv; gl_Position = vec4(position.xy, 0., 1.); }',
  fragmentShader: `uniform sampler2D tA, tB; uniform float k, zA, zB; varying vec2 vU;
    void main(){ vec2 c = vec2(.5); vec4 a = texture2D(tA, c + (vU - c) / zA), b = texture2D(tB, c + (vU - c) / zB);
      gl_FragColor = mix(a, b, smoothstep(0., 1., k));
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`, depthTest: false, depthWrite: false, toneMapped: true
});
const quadScene = new THREE.Scene(), quadCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
quadScene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), blend));

function frame(t) {
  O.hideAll();
  const live = PLAN.filter(([n, a, b]) => t >= a && t < b);
  if (!live.length) live.push(PLAN[t < PLAN[0][1] ? 0 : PLAN.length - 1]);
  if (live.length === 1) {
    const a = acts[live[0][0]]; const cam = a.frame(t); renderer.setRenderTarget(null); renderer.render(a.scene, cam); a.labels(t);
  } else {
    const [A, Bn] = live, a = acts[A[0]], b = acts[Bn[0]];
    const k = (t - Bn[1]) / (A[2] - Bn[1]);
    const ca = a.frame(t); renderer.setRenderTarget(rtA); renderer.render(a.scene, ca);
    const cb = b.frame(t); renderer.setRenderTarget(rtB); renderer.render(b.scene, cb);
    const zoomIn = A[0] === 'oven' && Bn[0] === 'grain' || A[0] === 'grain' && Bn[0] === 'mol';
    blend.uniforms.k.value = k; blend.uniforms.zA.value = zoomIn ? 1 + 1.6 * sm(k) : 1; blend.uniforms.zB.value = zoomIn ? .7 + .3 * sm(k) : 1;
    renderer.setRenderTarget(null); renderer.render(quadScene, quadCam);
    if (k < .5) a.labels(t); else b.labels(t);
  }
  const el = document.getElementById('time'); if (el) el.textContent = t.toFixed(2) + ' s';
}

const D = B.L9e + 1.2;
await document.fonts.load("52px 'Archivo Black'"); await document.fonts.load("900 56px 'WhyTelugu'").catch(() => {});
/* textures (backdrop) load async: wait until ready before declaring the page ready */
await new Promise(r => setTimeout(r, 600));
frame(B.L2);
window.WHY_RENDER = { ready: true, duration: D, start: 0, windows: WINDOWS, cues: () => [], seek: t => { frame(t); return true; } };
if (!RENDER) {
  const seek = document.getElementById('seek'); seek.max = D; seek.oninput = () => frame(+seek.value);
  let t0 = null, playing = false; const loop = () => { if (!playing) return; const t = B.L2 + (performance.now() - t0) / 1000; seek.value = t; frame(t); requestAnimationFrame(loop); };
  document.getElementById('play').onclick = () => { playing = !playing; t0 = performance.now() - (seek.value - B.L2) * 1000; loop(); };
  const fit = () => { const s = Math.min(innerWidth / W, (innerHeight - 50) / H); document.getElementById('stage').style.transform = `scale(${s})`; }; fit(); addEventListener('resize', fit);
}
