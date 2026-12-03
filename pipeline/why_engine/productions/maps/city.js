/* WHY? · Maps traffic · sample: the physical city becomes the navigation map (DIR-15: 2.5D isometric city where space matters,
   then clean 2D map graphics). One fixed city layout: Sandeep's home, his route north then east, the jam 2 km ahead.
   Sample timeline (page time, s): 0–3 morning city, cars moving, camera drifts toward the jam · 3–6 cars in the jam get location pins with
   speeds (8 km/h) while a free road shows 40 km/h · 6–7.5 pins become data dots · 7.5–11.5 the camera rises to top-down, buildings
   flatten into map blocks, cars fade, dots stay · 11.5–15 roads take their speed colours (green / orange / red), blue route, legend. */
import * as THREE from 'three';
import { makeRenderer } from '../../engine3d/studio.js';
const Q = new URLSearchParams(location.search), RENDER = Q.get('render') === '1', LANG = Q.get('lang') || 'en';
if (RENDER) document.body.classList.add('render');
const W = 1080, H = 1920, D = 16;
const renderer = makeRenderer(THREE, document.getElementById('c'), W, H); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
const ui = document.getElementById('ui');
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); }, win = (t, a, b) => sm((t - a) / (b - a)), lerp = (a, b, k) => a + (b - a) * k;
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const scene = new THREE.Scene();
const SKY_A = new THREE.Color('#f3c9a6'), SKY_B = new THREE.Color('#151a21'); scene.background = SKY_A.clone();
/* lights: early-morning sun, soft sky */
const hemi = new THREE.HemisphereLight(0xfff1e0, 0x8a93a3, 1.6); scene.add(hemi);
const sun = new THREE.DirectionalLight(0xffd2a1, 2.6); sun.position.set(-60, 70, 40); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -90, right: 90, top: 90, bottom: -90, near: 1, far: 260 }); scene.add(sun);
/* ---------- layout ---------- */
const BL = 11, RW = 3.2, P = BL + RW;                  // block size, road width, pitch
const NX = 7, NZ = 11, X0 = -((NX - 1) * P) / 2, Z0 = -((NZ - 1) * P) / 2;
const roadX = i => X0 + i * P, roadZ = j => Z0 + j * P;  // road centre lines
const ground = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshStandardMaterial({ color: '#b9b2a6', roughness: 1 }));
ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);
const roadMat = new THREE.MeshStandardMaterial({ color: '#5b5f66', roughness: .95 }), markMat = new THREE.MeshBasicMaterial({ color: '#e9e4d8' });
const roads = new THREE.Group(); scene.add(roads);
const XL = (NX - 1) * P + 8, ZL = (NZ - 1) * P + 8;
for (let i = 0; i < NX; i++) { const m = new THREE.Mesh(new THREE.BoxGeometry(RW, .1, ZL), roadMat); m.position.set(roadX(i), .05, 0); m.receiveShadow = true; roads.add(m); }
for (let j = 0; j < NZ; j++) { const m = new THREE.Mesh(new THREE.BoxGeometry(XL, .1, RW), roadMat); m.position.set(0, .051, roadZ(j)); m.receiveShadow = true; roads.add(m); }
/* dashed centre lines */
for (let i = 0; i < NX; i++) for (let z = -ZL / 2; z < ZL / 2; z += 3) { const d = new THREE.Mesh(new THREE.BoxGeometry(.14, .02, 1.3), markMat); d.position.set(roadX(i), .12, z); roads.add(d); }
for (let j = 0; j < NZ; j++) for (let x = -XL / 2; x < XL / 2; x += 3) { const d = new THREE.Mesh(new THREE.BoxGeometry(1.3, .02, .14), markMat); d.position.set(x, .121, roadZ(j)); roads.add(d); }
/* buildings: windows texture */
function winTex(base) { const c = document.createElement('canvas'); c.width = 64; c.height = 128; const x = c.getContext('2d'); x.fillStyle = base; x.fillRect(0, 0, 64, 128);
  for (let r = 0; r < 12; r++) for (let k = 0; k < 4; k++) { x.fillStyle = rnd() < .25 ? '#ffd998' : 'rgba(40,52,70,.55)'; x.fillRect(6 + k * 14, 6 + r * 10, 9, 6); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; }
const PAL = ['#e8dcc8', '#d6dbe2', '#e3cfc0', '#cfd6cc', '#ece4d6', '#d9d0e0', '#c9d3dc'];
const texes = PAL.map(winTex), roofMat = new THREE.MeshStandardMaterial({ color: '#9aa1a8', roughness: .9 });
const blds = [], trees = [];
const MAPBLOCK = new THREE.Color('#2a3039');
for (let i = 0; i < NX - 1; i++) for (let j = 0; j < NZ - 1; j++) {
  const cx = roadX(i) + P / 2, cz = roadZ(j) + P / 2, park = rnd() < .1;
  const pad = new THREE.Mesh(new THREE.BoxGeometry(BL, .25, BL), new THREE.MeshStandardMaterial({ color: park ? '#9fc28a' : '#d8d2c6', roughness: 1 })); pad.position.set(cx, .125, cz); pad.receiveShadow = true; scene.add(pad); blds.push({ m: pad, pad: true, c0: pad.material.color.clone() });
  if (park) { for (let k = 0; k < 6; k++) { const tr = new THREE.Mesh(new THREE.SphereGeometry(1 + rnd() * .5, 12, 10), new THREE.MeshStandardMaterial({ color: '#6f9a5a', roughness: .9 })); tr.position.set(cx - 3.5 + rnd() * 7, 1.6, cz - 3.5 + rnd() * 7); tr.castShadow = true; scene.add(tr); trees.push(tr); } continue; }
  const n = 1 + (rnd() * 3 | 0);
  for (let k = 0; k < n; k++) {
    const w = n === 1 ? 8 + rnd() * 2 : 4 + rnd() * 1.4, d = n === 1 ? 8 + rnd() * 2 : 4 + rnd() * 2.5, h = (j === 1 || j === 2 || i === 0 || i === 1) ? 2.5 + rnd() * 4 : 4 + rnd() * 12;
    const ti = (rnd() * PAL.length) | 0, tx = texes[ti].clone(); tx.repeat.set(Math.max(1, w / 4), Math.max(1, h / 5)); tx.needsUpdate = true;
    const mat = new THREE.MeshStandardMaterial({ map: tx, roughness: .8 });
    const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), [mat, mat, roofMat, roofMat, mat, mat]);
    const ox = n === 1 ? 0 : (k % 2 ? 2.6 : -2.6), oz = n === 1 ? 0 : (k < 2 ? -2.4 : 2.4) * (n === 3 && k === 2 ? 0 : 1);
    b.position.set(cx + ox, h / 2 + .25, cz + oz); b.castShadow = b.receiveShadow = true; b.userData.h = h; scene.add(b); blds.push({ m: b, mat });
  }
}
/* street trees along the route avenue */
for (let z = -50; z < 60; z += 6) { const tr = new THREE.Mesh(new THREE.SphereGeometry(.9, 10, 8), new THREE.MeshStandardMaterial({ color: '#6c9657' })); tr.position.set(roadX(1) - RW / 2 - .9, 1.5, z); tr.castShadow = true; scene.add(tr); trees.push(tr); }
/* traffic signals at the route's intersections */
const sigs = [];
for (const [i, j] of [[1, 8], [1, 5], [1, 2], [3, 2], [5, 2]]) {
  const g = new THREE.Group(); const pole = new THREE.Mesh(new THREE.CylinderGeometry(.12, .12, 3.2, 8), new THREE.MeshStandardMaterial({ color: '#2b2f35' })); pole.position.y = 1.6; g.add(pole);
  const box = new THREE.Mesh(new THREE.BoxGeometry(.5, 1.3, .5), new THREE.MeshStandardMaterial({ color: '#1d2025' })); box.position.y = 3.4; g.add(box);
  const lights = ['#ff4b3e', '#ffb224', '#3fd16b'].map((c, k) => { const l = new THREE.Mesh(new THREE.SphereGeometry(.16, 10, 8), new THREE.MeshBasicMaterial({ color: c })); l.position.set(0, 3.8 - k * .4, .27); g.add(l); return l; });
  g.position.set(roadX(i) + RW / 2 + .5, 0, roadZ(j) + RW / 2 + .5); scene.add(g); sigs.push({ g, lights });
}
/* ---------- the route: home (bottom left) → north on avenue 1 → east on street 2 (the jam) ---------- */
const HOME = new THREE.Vector3(roadX(1), 0, roadZ(9));
const routePts = [HOME, new THREE.Vector3(roadX(1), 0, roadZ(2)), new THREE.Vector3(roadX(5), 0, roadZ(2))];
const JAM = { z: roadZ(2), x0: roadX(1) + 3, x1: roadX(5) };
/* cars */
const CARC = ['#d94f3d', '#f2f2f2', '#2f6fd6', '#1f2328', '#e2b23b', '#8a96a3', '#3d9b6a', '#f2f2f2', '#b9c0c8'];
function car(col) { const g = new THREE.Group(); const body = new THREE.Mesh(new THREE.BoxGeometry(2.1, .7, 1.05), new THREE.MeshStandardMaterial({ color: col, roughness: .35, metalness: .3 })); body.position.y = .55; body.castShadow = true; g.add(body);
  const cab = new THREE.Mesh(new THREE.BoxGeometry(1.15, .5, .95), new THREE.MeshStandardMaterial({ color: '#27313d', roughness: .2, metalness: .5 })); cab.position.set(-.1, 1.1, 0); cab.castShadow = true; g.add(cab); scene.add(g); return g; }
const cars = [];
/* jam: two lanes on street 2, bunched, crawling east */
for (let k = 0; k < 40; k++) { const lane = k % 2; cars.push({ g: car(CARC[k % CARC.length]), kind: 'jam', lane, s0: JAM.x0 - 4 + (k >> 1) * 2.7 + rnd() * .3, v: .45 + rnd() * .12, pin: k % 3 === 1 }); }
/* free flow: avenue 4 (north–south) and street 7 */
for (let k = 0; k < 12; k++) cars.push({ g: car(CARC[(k + 3) % CARC.length]), kind: 'free', axis: 'z', x: roadX(4) + (k % 2 ? .8 : -.8), s0: -80 + k * 13, v: (k % 2 ? 1 : -1) * 7, pin: k === 4 });
for (let k = 0; k < 8; k++) cars.push({ g: car(CARC[(k + 5) % CARC.length]), kind: 'free', axis: 'x', z: roadZ(7) + (k % 2 ? .8 : -.8), s0: -55 + k * 14, v: (k % 2 ? 1 : -1) * 6, pin: false });
/* Sandeep's parked car at home */
const myCar = car('#3a7bd5'); myCar.position.copy(HOME).add(new THREE.Vector3(RW / 2 + 1.4, 0, 0)); myCar.rotation.y = Math.PI / 2;
/* sprites: location pins (with speed) */
function pinTex(txt, col) { const c = document.createElement('canvas'); c.width = 256; c.height = 320; const x = c.getContext('2d');
  x.fillStyle = col; x.beginPath(); x.arc(128, 110, 92, Math.PI, 0); x.quadraticCurveTo(220, 190, 128, 300); x.quadraticCurveTo(36, 190, 36, 110); x.fill();
  x.fillStyle = '#fff'; x.beginPath(); x.roundRect(98, 58, 60, 100, 12); x.fill(); x.fillStyle = col; x.fillRect(106, 70, 44, 72);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
function tagTex(txt, col) { const c = document.createElement('canvas'); c.width = 512; c.height = 160; const x = c.getContext('2d');
  x.fillStyle = 'rgba(12,14,18,.92)'; x.beginPath(); x.roundRect(8, 8, 496, 144, 40); x.fill(); x.strokeStyle = col; x.lineWidth = 8; x.stroke();
  x.fillStyle = col; x.font = "700 84px 'Space Mono'"; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(txt, 256, 86); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
const PIN_SLOW = pinTex('', '#ff5a4a'), PIN_FAST = pinTex('', '#3fd16b');
cars.forEach(c => { if (!c.pin) return; c.sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: c.kind === 'jam' ? PIN_SLOW : PIN_FAST, transparent: true, depthTest: false })); c.sp.scale.set(1.7, 2.1, 1); scene.add(c.sp);
  c.dot = new THREE.Mesh(new THREE.CircleGeometry(.55, 20), new THREE.MeshBasicMaterial({ color: c.kind === 'jam' ? '#ff5a4a' : '#3fd16b', transparent: true })); c.dot.rotation.x = -Math.PI / 2; scene.add(c.dot); });
const tagSlow = new THREE.Sprite(new THREE.SpriteMaterial({ map: tagTex('8 km/h', '#ff5a4a'), transparent: true, depthTest: false })); tagSlow.scale.set(6, 1.9, 1); scene.add(tagSlow);
const tagFast = new THREE.Sprite(new THREE.SpriteMaterial({ map: tagTex('40 km/h', '#3fd16b'), transparent: true, depthTest: false })); tagFast.scale.set(6, 1.9, 1); scene.add(tagFast);
/* map layer: speed-coloured ribbons over the road centre lines + the blue route */
const ribbons = [];
function ribbon(x0, z0, x1, z1, col, wdt = 2.9) { const len = Math.hypot(x1 - x0, z1 - z0); const m = new THREE.Mesh(new THREE.BoxGeometry(len, .05, wdt), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0 }));
  m.position.set((x0 + x1) / 2, .3, (z0 + z1) / 2); m.rotation.y = -Math.atan2(z1 - z0, x1 - x0); scene.add(m); ribbons.push(m); return m; }
const greens = [], oranges = [], reds = [];
for (const i of [4, 6]) greens.push(ribbon(roadX(i), -ZL / 2, roadX(i), ZL / 2, '#35c46a'));
for (const j of [5, 7, 9]) greens.push(ribbon(-XL / 2, roadZ(j), XL / 2, roadZ(j), '#35c46a'));
greens.push(ribbon(roadX(1), roadZ(2) + 2, roadX(1), ZL / 2, '#35c46a'));
oranges.push(ribbon(roadX(1) + 2, roadZ(2), roadX(2) + 2, roadZ(2), '#ff9a2e'));
reds.push(ribbon(roadX(2) + 2, roadZ(2), roadX(4), roadZ(2), '#e8392e')); reds.push(ribbon(roadX(4), roadZ(2), roadX(5), roadZ(2), '#9e1a1a'));
oranges.push(ribbon(roadX(5), roadZ(2), XL / 2, roadZ(2), '#ff9a2e')); greens.push(ribbon(-XL / 2, roadZ(2), roadX(1) - 2, roadZ(2), '#35c46a'));
const route = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([HOME.clone().setY(.5), routePts[1].clone().add(new THREE.Vector3(0, .5, 1.4))], false, 'catmullrom', 0), 40, .55, 8, false), new THREE.MeshBasicMaterial({ color: '#4c8dff', transparent: true, opacity: 0 }));
scene.add(route);
const me = new THREE.Mesh(new THREE.CircleGeometry(1.4, 32), new THREE.MeshBasicMaterial({ color: '#4c8dff', transparent: true, opacity: 0 })); me.rotation.x = -Math.PI / 2; me.position.copy(HOME).setY(.6); scene.add(me);
const meRing = new THREE.Mesh(new THREE.RingGeometry(1.5, 2.1, 32), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0 })); meRing.rotation.x = -Math.PI / 2; meRing.position.copy(me.position); scene.add(meRing);
/* camera: isometric ortho, then top-down */
const cam = new THREE.OrthographicCamera(-W / 2, W / 2, H / 2, -H / 2, -500, 1000);
/* DOM labels */
const TF = LANG === 'te' ? "'WhyTelugu'" : "'Archivo Black'";
const X = LANG === 'te' ? { tag: 'ఉదాహరణ నగరం · సరళంగా', leg: ['ట్రాఫిక్ లేదు', 'మధ్యస్థం', 'ఆలస్యం'], src: 'రంగులు: Google Maps Help', you: 'సందీప్', jam: 'జామ్ · 2 కి.మీ ముందు' }
  : { tag: 'ILLUSTRATIVE CITY · SIMPLIFIED', leg: ['NO DELAYS', 'MEDIUM', 'DELAYS'], src: 'COLOURS: GOOGLE MAPS HELP', you: 'SANDEEP', jam: 'JAM · 2 KM AHEAD' };
const card = 'position:absolute;padding:12px 20px;border-radius:16px;background:rgba(10,11,13,.85);border:2px solid rgba(255,255,255,.14);color:#F4F1EA;white-space:nowrap;transform-origin:0 0';
const tag = document.createElement('div'); tag.style.cssText = card + `;left:60px;top:110px;font:20px ${TF};color:#ddd`; tag.textContent = X.tag; ui.appendChild(tag);
const legend = document.createElement('div'); legend.style.cssText = card + `;left:60px;top:1560px;font:26px ${TF};display:flex;flex-direction:column;gap:12px;padding:22px 28px`;
legend.innerHTML = [['#35c46a', 0], ['#ff9a2e', 1], ['#e8392e', 2]].map(([c, i]) => `<div style="display:flex;align-items:center;gap:16px"><span style="width:56px;height:14px;border-radius:7px;background:${c}"></span>${X.leg[i]}</div>`).join('') + `<div style="font:16px ${TF};color:#9a9a9a;margin-top:4px">${X.src}</div>`; ui.appendChild(legend);
const youL = document.createElement('div'); youL.style.cssText = card + `;font:24px ${TF};border-color:#4c8dff`; youL.textContent = X.you; ui.appendChild(youL);
const jamL = document.createElement('div'); jamL.style.cssText = card + `;font:26px ${TF};border-color:#e8392e;color:#ff8a7a`; jamL.textContent = X.jam; ui.appendChild(jamL);
const proj = v => { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H]; };
function frame(t) {
  /* cars */
  cars.forEach(c => {
    if (c.kind === 'jam') { const s = c.s0 + t * c.v; c.g.position.set(s, 0, JAM.z + (c.lane ? .8 : -.8)); c.g.rotation.y = 0; }
    else if (c.axis === 'z') { let s = ((c.s0 + t * c.v + 90) % 180 + 180) % 180 - 90; c.g.position.set(c.x, 0, s); c.g.rotation.y = c.v > 0 ? -Math.PI / 2 : Math.PI / 2; }
    else { let s = ((c.s0 + t * c.v + 70) % 140 + 140) % 140 - 70; c.g.position.set(s, 0, c.z); c.g.rotation.y = c.v > 0 ? 0 : Math.PI; }
  });
  /* signals: route lights red in the jam, green elsewhere */
  sigs.forEach((s, i) => s.lights.forEach((l, k) => l.material.color.set(k === ((i > 2) ? 0 : 2) ? ['#ff4b3e', '#ffb224', '#3fd16b'][k] : '#2a2e34')));
  /* pins, then data dots */
  const pinK = win(t, 3, 4.2), toDot = win(t, 6, 7.5);
  cars.forEach((c, i) => { if (!c.pin) return; const st = win(t, 3 + (i % 7) * .12, 3.5 + (i % 7) * .12);
    c.sp.position.copy(c.g.position).add(new THREE.Vector3(0, 3.2 + .3 * Math.sin(t * 3 + i) , 0)); c.sp.material.opacity = st * (1 - toDot); c.sp.scale.set(1.7 * lerp(.4, 1, st), 2.1 * lerp(.4, 1, st), 1);
    c.dot.position.copy(c.g.position).setY(.45); c.dot.material.opacity = toDot; c.dot.scale.setScalar(lerp(.6, 1.1, toDot)); });
  tagSlow.position.set((JAM.x0 + JAM.x1) / 2 - 6, 6.5, JAM.z - 2); tagSlow.material.opacity = win(t, 4, 4.6) * (1 - win(t, 7, 7.6));
  tagFast.position.set(roadX(4) + 3.5, 6, JAM.z + 16); tagFast.material.opacity = win(t, 4.6, 5.2) * (1 - win(t, 7, 7.6));
  /* the transformation */
  const m = win(t, 7.5, 11.5);
  blds.forEach(b => { if (b.pad) { b.m.material.color.copy(b.c0).lerp(MAPBLOCK, m); return; } b.m.scale.y = lerp(1, .02, m); b.m.position.y = (b.m.userData.h * lerp(1, .02, m)) / 2 + .25; b.mat.color.setRGB(1, 1, 1).lerp(new THREE.Color('#3a414c'), m); b.mat.map = m > .6 ? null : b.mat.map; b.mat.needsUpdate = m > .6 && b.mat.map !== null; });
  trees.forEach(tr => { tr.visible = m < .7; tr.scale.setScalar(lerp(1, .2, m)); });
  sigs.forEach(s => { s.g.visible = m < .5; });
  cars.forEach(c => { c.g.visible = m < .75; c.g.scale.setScalar(lerp(1, .6, m)); });
  myCar.visible = m < .75;
  roadMat.color.set('#5b5f66').lerp(new THREE.Color('#545c68'), m); markMat.color.set('#e9e4d8').lerp(new THREE.Color('#545c68'), m);
  ground.material.color.set('#b9b2a6').lerp(new THREE.Color('#1b2027'), m);
  scene.background.copy(SKY_A).lerp(SKY_B, m); sun.intensity = lerp(2.6, 0, m); hemi.intensity = lerp(1.6, 3.2, m);
  /* speed colours, route, Sandeep's dot */
  const ck = win(t, 11.3, 12.4); greens.forEach(r => r.material.opacity = ck * .95);
  oranges.forEach(r => r.material.opacity = win(t, 12, 12.8) * .95); reds.forEach(r => r.material.opacity = win(t, 12.5, 13.3) * .97);
  cars.forEach(c => { if (c.dot) c.dot.material.opacity *= 1 - win(t, 12.6, 13.4); });
  route.material.opacity = win(t, 13.2, 14) * .95; me.material.opacity = win(t, 10.5, 11.3); meRing.material.opacity = me.material.opacity * .9;
  /* camera: drift toward the jam (iso), rise to top-down */
  const target = new THREE.Vector3(lerp(roadX(1), (JAM.x0 + JAM.x1) / 2 - 2, win(t, 0, 4.5)), 0, lerp(roadZ(5), JAM.z + 1, win(t, 0, 4.5)));
  target.lerp(new THREE.Vector3(roadX(3), 0, (HOME.z + JAM.z) / 2), m);
  const pitch = lerp(.62, 1.5, m), yaw = lerp(-.78, 0, m), dist = 200;
  cam.position.set(target.x + Math.sin(yaw) * Math.cos(pitch) * dist, Math.sin(pitch) * dist, target.z + Math.cos(yaw) * Math.cos(pitch) * dist); cam.up.set(0, 1, 0); if (m > .98) cam.up.set(0, 0, -1); cam.lookAt(target);
  const zoom = lerp(lerp(30, 36, win(t, 0, 4.5)), 9.6, m); cam.left = -W / 2 / zoom; cam.right = W / 2 / zoom; cam.top = H / 2 / zoom; cam.bottom = -H / 2 / zoom; cam.updateProjectionMatrix();
  renderer.render(scene, cam);
  /* DOM labels */
  tag.style.opacity = 1;
  legend.style.opacity = win(t, 12.2, 12.8);
  const [yx, yy] = proj(me.position); youL.style.left = (yx - 70) + 'px'; youL.style.top = (yy + 40) + 'px'; youL.style.opacity = me.material.opacity;
  const [jx, jy] = proj(new THREE.Vector3((JAM.x0 + JAM.x1) / 2, 0, JAM.z)); jamL.style.left = (jx - 140) + 'px'; jamL.style.top = (jy - 110) + 'px'; jamL.style.opacity = win(t, 12.8, 13.4);
  const el = document.getElementById('time'); if (el) el.textContent = t.toFixed(2) + ' s';
}
await document.fonts.load("52px 'Archivo Black'"); await document.fonts.load("700 40px 'Space Mono'"); await document.fonts.load("900 56px 'WhyTelugu'").catch(() => {});
await new Promise(r => setTimeout(r, 300));
frame(2);
window.WHY_RENDER = { ready: true, duration: D, start: 0, cues: () => [], seek: t => { frame(t); return true; } };
if (!RENDER) {
  const seek = document.getElementById('seek'); seek.max = D; seek.value = 2; seek.oninput = () => frame(+seek.value);
  let t0 = null, playing = false; const loop = () => { if (!playing) return; const t = (performance.now() - t0) / 1000; seek.value = t; frame(t); requestAnimationFrame(loop); };
  document.getElementById('play').onclick = () => { playing = !playing; t0 = performance.now() - seek.value * 1000; loop(); };
  const fit = () => { const s = Math.min(innerWidth / W, (innerHeight - 50) / H); document.getElementById('stage').style.transform = `scale(${s})`; }; fit(); addEventListener('resize', fit);
}
