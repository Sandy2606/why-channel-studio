/* WHY? · Charminar city-builder world (Three.js). One shared world for EN and TE.
   Everything is a pure function of time t (seconds), so preview = render.
   Test timeline (24 s): establish (trade road) → survey cross → Charminar rises → scaffold drops → city grows around the centre. */
import * as THREE from 'three';

const W = 1080, H = 1920, D = 24;
const P = new URLSearchParams(location.search), RENDER = P.get('render') === '1';
if (RENDER) document.body.classList.add('render');

/* ---------- helpers ---------- */
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ss = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const eo = x => 1 - Math.pow(1 - clamp(x), 3);
const back = x => { x = clamp(x); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const lerp = (a, b, k) => a + (b - a) * k;
const seg = (t, a, b) => clamp((t - a) / (b - a));

/* ---------- renderer / scene ---------- */
const canvas = document.getElementById('c');
const R = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
R.setSize(W, H, false); R.setPixelRatio(1);
R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.05; R.outputColorSpace = THREE.SRGBColorSpace;
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.localClippingEnabled = true;
const scene = new THREE.Scene();
const HORIZON = new THREE.Color('#d9d2c2');
scene.fog = new THREE.Fog(HORIZON, 500, 2600);
const cam = new THREE.PerspectiveCamera(34, W / H, 1, 6000);

/* sky dome: vertical gradient */
{
  const g = new THREE.SphereGeometry(5000, 32, 16); const c = []; const top = new THREE.Color('#7fa6cf'), mid = new THREE.Color('#bcd0dd');
  const pos = g.attributes.position; for (let i = 0; i < pos.count; i++) { const y = pos.getY(i) / 5000; const k = clamp(y * 3.2); const col = y < 0 ? HORIZON.clone() : HORIZON.clone().lerp(mid, ss(k * 1.6)).lerp(top, ss(k * 1.6 - .6)); c.push(col.r, col.g, col.b); }
  g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3));
  scene.add(new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide, fog: false })));
}
scene.add(new THREE.HemisphereLight('#dfeaff', '#7d7150', 1.0));
const sun = new THREE.DirectionalLight('#ffe0b0', 3.3); sun.position.set(-260, 330, 180); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -230, right: 230, top: 230, bottom: -230, near: 50, far: 1200 }); sun.shadow.bias = -0.0004; sun.shadow.normalBias = .6;
scene.add(sun); scene.add(sun.target);

/* ---------- ground: patchwork fields, dusty centre ---------- */
function groundTex() {
  const S = 2048, c = document.createElement('canvas'); c.width = c.height = S; const x = c.getContext('2d');
  x.fillStyle = '#9fae62'; x.fillRect(0, 0, S, S);
  const greens = ['#8fa457', '#a7b766', '#7f9a4c', '#b5b874', '#98ac5c', '#c2b97a', '#889f50'];
  const cell = 48; for (let i = 0; i < S; i += cell) for (let j = 0; j < S; j += cell) { x.fillStyle = greens[(rnd() * greens.length) | 0]; x.fillRect(i + 1, j + 1, cell - 2, cell - 2); }
  for (let k = 0; k < 9000; k++) { x.fillStyle = `rgba(60,70,30,${.05 + rnd() * .08})`; x.fillRect(rnd() * S, rnd() * S, 2, 2); }
  const g = x.createRadialGradient(S / 2, S / 2, 10, S / 2, S / 2, S * .045); g.addColorStop(0, 'rgba(196,174,124,.9)'); g.addColorStop(.6, 'rgba(178,170,112,.5)'); g.addColorStop(1, 'rgba(190,168,118,0)');
  x.fillStyle = g; x.fillRect(0, 0, S, S);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
const ground = new THREE.Mesh(new THREE.PlaneGeometry(4000, 4000), new THREE.MeshStandardMaterial({ map: groundTex(), roughness: 1 }));
ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);

/* river (Musi) to the north, far hill (Golconda) to the west */
{
  const r = new THREE.Mesh(new THREE.PlaneGeometry(4000, 70), new THREE.MeshStandardMaterial({ color: '#6f95a8', roughness: .35, metalness: .1 }));
  r.rotation.x = -Math.PI / 2; r.position.set(0, .3, -720); scene.add(r);
  const bank = new THREE.Mesh(new THREE.PlaneGeometry(4000, 110), new THREE.MeshStandardMaterial({ color: '#c8b58d', roughness: 1 }));
  bank.rotation.x = -Math.PI / 2; bank.position.set(0, .2, -720); scene.add(bank);
  const hill = new THREE.Mesh(new THREE.ConeGeometry(260, 120, 7), new THREE.MeshStandardMaterial({ color: '#9a8f6a', roughness: 1, flatShading: true }));
  hill.position.set(-1500, 40, -250); scene.add(hill);
}

/* ---------- materials ---------- */
const clipPlane = new THREE.Plane(new THREE.Vector3(0, -1, 0), 0); /* keeps y < constant */
const stone = new THREE.MeshStandardMaterial({ color: '#eadcbf', roughness: .88, clippingPlanes: [clipPlane], clipShadows: true });
const stone2 = new THREE.MeshStandardMaterial({ color: '#d6c39d', roughness: .9, clippingPlanes: [clipPlane], clipShadows: true });
const stoneF = new THREE.MeshStandardMaterial({ color: '#eadcbf', roughness: .85, flatShading: true, clippingPlanes: [clipPlane], clipShadows: true });
const dark = new THREE.MeshStandardMaterial({ color: '#5a4a36', roughness: 1, clippingPlanes: [clipPlane] });
const wood = new THREE.MeshStandardMaterial({ color: '#8d6a3f', roughness: .9 });
const plain = c => new THREE.MeshStandardMaterial({ color: c, roughness: .9 });
const cast = m => { m.castShadow = true; m.receiveShadow = true; return m; };

/* pointed (Deccani) arch outline as a hole path */
function archPath(cx, y0, w, h, spring = .55) {
  const p = new THREE.Path(), hw = w / 2, hs = h * spring;
  p.moveTo(cx - hw, y0); p.lineTo(cx - hw, y0 + hs);
  p.bezierCurveTo(cx - hw, y0 + hs + (h - hs) * .55, cx - hw * .35, y0 + h * .93, cx, y0 + h);
  p.bezierCurveTo(cx + hw * .35, y0 + h * .93, cx + hw, y0 + hs + (h - hs) * .55, cx + hw, y0 + hs);
  p.lineTo(cx + hw, y0); p.lineTo(cx - hw, y0); return p;
}
function panel(w, h, holes, depth, mat) {
  const s = new THREE.Shape(); s.moveTo(-w / 2, 0); s.lineTo(w / 2, 0); s.lineTo(w / 2, h); s.lineTo(-w / 2, h); s.lineTo(-w / 2, 0);
  holes.forEach(hh => s.holes.push(hh));
  const g = new THREE.ExtrudeGeometry(s, { depth, bevelEnabled: false, curveSegments: 10 }); g.translate(0, 0, -depth / 2);
  return cast(new THREE.Mesh(g, mat));
}

/* ---------- CHARMINAR (≈ real proportions, metres) ---------- */
const CM = new THREE.Group(); scene.add(CM);
{
  const S = 20, HB = 28; /* side, body height */
  for (let k = 0; k < 4; k++) {
    const face = new THREE.Group(); face.rotation.y = k * Math.PI / 2; CM.add(face);
    /* main facade: great arch + upper arcade (two rows of small arches) */
    const holes = [archPath(0, 0, 11, 18.5)];
    for (let i = -2; i <= 2; i++) holes.push(archPath(i * 3.3, 21.2, 1.7, 3.6, .5));
    const f = panel(S, HB, holes, 2.2, stone); f.position.z = S / 2; face.add(f);
    /* arch frame (slightly proud) */
    const fr = panel(13.2, 20.4, [archPath(0, 0, 11, 18.5)], .6, stone2); fr.position.set(0, 0, S / 2 + 1.3); face.add(fr);
    /* cornice band + balcony ledge */
    const band = cast(new THREE.Mesh(new THREE.BoxGeometry(S + 1, .9, 3.4), stone2)); band.position.set(0, 20.4, S / 2); face.add(band);
    const top = cast(new THREE.Mesh(new THREE.BoxGeometry(S + 1.6, 1.1, 3.8), stone2)); top.position.set(0, HB, S / 2); face.add(top);
    /* parapet screen with tiny arches */
    const ph = []; for (let i = -6; i <= 6; i++) ph.push(archPath(i * 1.45, .5, .8, 2.1, .5));
    const par = panel(S, 3.2, ph, .7, stone); par.position.set(0, HB + .5, S / 2 - .2); face.add(par);
    /* inner dark vault so arches read as openings */
  }
  const vault = cast(new THREE.Mesh(new THREE.BoxGeometry(17.5, 1.2, 17.5), stone2)); vault.position.y = 19.6; CM.add(vault);
  const floor = new THREE.Mesh(new THREE.BoxGeometry(19, .4, 19), stone2); floor.position.y = .2; floor.receiveShadow = true; CM.add(floor);
  const fount = cast(new THREE.Mesh(new THREE.CylinderGeometry(2.2, 2.4, .8, 8), stone)); fount.position.y = .6; CM.add(fount);
  const roof = cast(new THREE.Mesh(new THREE.BoxGeometry(19, 1, 19), stone2)); roof.position.y = HB - .2; CM.add(roof);
  const roofMosque = cast(new THREE.Mesh(new THREE.BoxGeometry(14, 3, 4), stone)); roofMosque.position.set(0, HB + 1.8, -6); CM.add(roofMosque);
  /* minarets */
  const dome = new THREE.LatheGeometry([[0, 0], [1.5, 0], [2.05, .9], [2.0, 2.0], [1.4, 3.1], [.6, 3.9], [.18, 4.6], [0, 5.2]].map(p => new THREE.Vector2(p[0], p[1])), 20);
  for (const [sx, sz] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) {
    const m = new THREE.Group(); m.position.set(sx * 10.6, 0, sz * 10.6); CM.add(m);
    const base = cast(new THREE.Mesh(new THREE.CylinderGeometry(2.6, 2.8, HB + 1, 12), stoneF)); base.position.y = (HB + 1) / 2; m.add(base);
    const ring = (y, r, h) => { const o = cast(new THREE.Mesh(new THREE.CylinderGeometry(r, r * .92, h, 16), stone2)); o.position.y = y; m.add(o); };
    ring(HB + 1, 3.6, .8);                               /* first balcony */
    const shaft = cast(new THREE.Mesh(new THREE.CylinderGeometry(1.75, 2.05, 15, 12), stoneF)); shaft.position.y = HB + 8.2; m.add(shaft);
    for (const y of [HB + 4.5, HB + 9.5]) ring(y, 2.25, .5);   /* carved bands */
    ring(HB + 15.6, 3.0, .7);                              /* second balcony */
    for (let i = 0; i < 8; i++) { const c = cast(new THREE.Mesh(new THREE.CylinderGeometry(.18, .18, 2.6, 6), stone)); const a = i / 8 * Math.PI * 2; c.position.set(Math.cos(a) * 1.5, HB + 17.2, Math.sin(a) * 1.5); m.add(c); }
    ring(HB + 18.6, 2.0, .5);
    const d = cast(new THREE.Mesh(dome, stone)); d.position.y = HB + 18.9; m.add(d);
    const fin = cast(new THREE.Mesh(new THREE.CylinderGeometry(.08, .15, 2.2, 6), plain('#b89a55'))); fin.position.y = HB + 25.1; m.add(fin);
  }
  CM.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
}
const CM_TOP = 54.5;

/* survey lines + THE SPOT ring */
const amber = new THREE.MeshBasicMaterial({ color: '#FFB224', transparent: true, opacity: .95, depthWrite: false, fog: false });
const chalk = new THREE.MeshBasicMaterial({ color: '#fff8e6', transparent: true, opacity: .9, depthWrite: false });
const lineNS = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 1), chalk); lineNS.rotation.x = -Math.PI / 2; lineNS.position.y = .35; scene.add(lineNS);
const lineEW = new THREE.Mesh(new THREE.PlaneGeometry(1, 1.2), chalk); lineEW.rotation.x = -Math.PI / 2; lineEW.position.y = .35; scene.add(lineEW);
const spot = new THREE.Mesh(new THREE.RingGeometry(16, 19, 64), amber); spot.rotation.x = -Math.PI / 2; spot.position.y = .5; scene.add(spot);

/* ---------- roads: old trade road (E–W dirt, exists from the start) + the four paved streets ---------- */
const dirt = new THREE.Mesh(new THREE.PlaneGeometry(4000, 11), plain('#b69a68')); dirt.rotation.x = -Math.PI / 2; dirt.position.y = .12; dirt.receiveShadow = true; scene.add(dirt);
const paveMat = new THREE.MeshStandardMaterial({ color: '#cfc4ad', roughness: .95 });
const glowMat = new THREE.MeshBasicMaterial({ color: '#FFB224', transparent: true, opacity: 0, depthWrite: false, fog: false });
const streets = []; /* each: mesh grows from centre outward */
for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
  const g = new THREE.PlaneGeometry(1, 1); g.translate(.5, 0, 0);
  const m = new THREE.Mesh(g, paveMat); m.rotation.x = -Math.PI / 2; m.rotation.z = Math.atan2(dz, dx) * -1; m.position.y = .2; m.receiveShadow = true; scene.add(m);
  const gl = new THREE.Mesh(g, glowMat); gl.rotation.copy(m.rotation); gl.position.y = .45; scene.add(gl);
  streets.push({ m, gl, dx, dz });
}

/* ---------- scaffolding (instanced poles) ---------- */
const POLES = [], LEDG = [];
{
  const e = 13.6; for (let i = -4; i <= 4; i++) for (const [x, z] of [[i * 3.3, e], [i * 3.3, -e], [e, i * 3.3], [-e, i * 3.3]]) POLES.push([x, z]);
  for (const [sx, sz] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) for (let a = 0; a < 6; a++) { const an = a / 6 * Math.PI * 2; POLES.push([sx * 10.6 + Math.cos(an) * 4.4, sz * 10.6 + Math.sin(an) * 4.4, 1]); }
  for (let y = 3; y <= 60; y += 3) { LEDG.push([0, y, e, 0], [0, y, -e, 0], [e, y, 0, 1], [-e, y, 0, 1]); }
}
const poleI = new THREE.InstancedMesh(new THREE.BoxGeometry(.35, 1, .35), wood, POLES.length); poleI.castShadow = true; scene.add(poleI);
const ledgI = new THREE.InstancedMesh(new THREE.BoxGeometry(28, .3, .3), wood, LEDG.length); ledgI.castShadow = true; scene.add(ledgI);
const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), Sc = new THREE.Vector3(), E = new THREE.Euler();
const setI = (im, i, x, y, z, sx, sy, sz, ry = 0) => { E.set(0, ry, 0); Q.setFromEuler(E); V.set(x, y, z); Sc.set(Math.max(sx, 1e-4), Math.max(sy, 1e-4), Math.max(sz, 1e-4)); M4.compose(V, Q, Sc); im.setMatrixAt(i, M4); };

/* stone stacks near the site (shrink as the building rises) */
const STACK = []; for (let i = 0; i < 14; i++) { const a = rnd() * Math.PI * 2, r = 26 + rnd() * 16; STACK.push([Math.cos(a) * r, Math.sin(a) * r, rnd() * Math.PI]); }
const stackI = new THREE.InstancedMesh(new THREE.BoxGeometry(4, 1.6, 3), plain('#d9c9a4'), STACK.length); stackI.castShadow = true; stackI.receiveShadow = true; scene.add(stackI);

/* ---------- people (instanced capsules) ---------- */
const NP = 900;
const pplI = new THREE.InstancedMesh(new THREE.CapsuleGeometry(.32, 1.05, 2, 6), new THREE.MeshStandardMaterial({ roughness: .8 }), NP); pplI.castShadow = true; scene.add(pplI);
const CLOTH = ['#f4f1ea', '#f4f1ea', '#e9e2cf', '#b8462e', '#2f5d8a', '#d9a233', '#3f7a4a', '#7a3b6b', '#efe7d2'];
const PPL = [];
for (let i = 0; i < NP; i++) {
  const kind = i < 70 ? 'work' : 'street';
  const axis = (rnd() * 4) | 0; const lane = (rnd() < .5 ? -1 : 1) * (2 + rnd() * 3.2);
  PPL.push({ kind, axis, lane, off: rnd() * 400, sp: (rnd() < .5 ? -1 : 1) * (1.1 + rnd() * .9), born: kind === 'work' ? 4.6 + rnd() * 1.2 : 14.6 + Math.pow(rnd(), 1.4) * 8.5, a: rnd() * 6.28, r: 15.5 + rnd() * 14, ph: rnd() * 6.28 });
  pplI.setColorAt(i, new THREE.Color(CLOTH[(rnd() * CLOTH.length) | 0]));
}

/* carts on the trade road (bullock carts: box + yoke) */
const NC = 10; const cartI = new THREE.InstancedMesh(new THREE.BoxGeometry(3.4, 1.8, 2.2), plain('#7d5a35'), NC); cartI.castShadow = true; scene.add(cartI);
const oxI = new THREE.InstancedMesh(new THREE.BoxGeometry(2.4, 1.5, 1.2), plain('#e7e0d0'), NC * 2); oxI.castShadow = true; scene.add(oxI);
const CARTS = []; for (let i = 0; i < NC; i++) CARTS.push({ x0: -900 + rnd() * 1800, dir: i % 2 ? 1 : -1, sp: 5 + rnd() * 2, lane: i % 2 ? 2.2 : -2.2 });

/* ---------- trees (gardens of the old south bank) ---------- */
const TREES = []; for (let i = 0; i < 520; i++) { const a = rnd() * 6.28, r = 60 + Math.pow(rnd(), .7) * 700; const x = Math.cos(a) * r, z = Math.sin(a) * r; if (Math.abs(z) < 9 || (Math.abs(x) < 12 && r < 320)) continue; TREES.push([x, z, 5 + rnd() * 6]); }
const trunkI = new THREE.InstancedMesh(new THREE.CylinderGeometry(.35, .5, 1, 5), plain('#6b5133'), TREES.length);
const crownI = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshStandardMaterial({ color: '#5f8a3d', roughness: 1, flatShading: true }), TREES.length);
trunkI.castShadow = crownI.castShadow = true; scene.add(trunkI, crownI);
TREES.forEach(([x, z, h], i) => { setI(trunkI, i, x, h * .25, z, 1, h * .5, 1); setI(crownI, i, x, h * .62, z, h * .42, h * .36, h * .42, i); crownI.setColorAt(i, new THREE.Color().setHSL(.25 + rnd() * .06, .38, .32 + rnd() * .1)); });

/* grass tufts (fade out where the city comes) */
const GR = []; for (let i = 0; i < 9000; i++) { const a = rnd() * 6.28, r = 22 + Math.pow(rnd(), .6) * 520; const x = Math.cos(a) * r, z = Math.sin(a) * r; if (Math.abs(z) < 7) continue; GR.push([x, z, .8 + rnd() * 1.4, r]); }
const grassI = new THREE.InstancedMesh(new THREE.ConeGeometry(.35, 1, 4), new THREE.MeshStandardMaterial({ color: '#6f9a3e', roughness: 1, flatShading: true }), GR.length); grassI.receiveShadow = true; scene.add(grassI);
GR.forEach(([x, z, h], i) => { setI(grassI, i, x, h / 2, z, 1, h, 1, i); grassI.setColorAt(i, new THREE.Color().setHSL(.23 + rnd() * .05, .45, .34 + rnd() * .12)); });
/* garden houses along the old road (Baghnagar) */
const GH = []; for (let i = 0; i < 26; i++) { const x = (rnd() < .5 ? -1 : 1) * (70 + rnd() * 480), z = (rnd() < .5 ? -1 : 1) * (22 + rnd() * 120); GH.push([x, z, rnd() * 3]); }
const ghI = new THREE.InstancedMesh(new THREE.BoxGeometry(8, 4, 6).translate(0, 2, 0), plain('#e9dcc2'), GH.length); ghI.castShadow = true; ghI.receiveShadow = true; scene.add(ghI);
const ghR = new THREE.InstancedMesh(new THREE.ConeGeometry(5.6, 2.4, 4).translate(0, 5.2, 0), plain('#a55a3c'), GH.length); ghR.castShadow = true; scene.add(ghR);
GH.forEach(([x, z, r], i) => { setI(ghI, i, x, 0, z, 1, 1, 1, r); setI(ghR, i, x, 0, z, 1, 1, 1, r + Math.PI / 4); });

/* ---------- CHAR KAMAN (four arches north, around a fountain) + GULZAR HOUZ ---------- */
const CK = new THREE.Group(); CK.position.set(0, 0, -95); scene.add(CK);
const ckMat = new THREE.MeshStandardMaterial({ color: '#e6d6b5', roughness: .9 });
for (const [x, z, ry] of [[0, 30, 0], [0, -30, 0], [30, 0, Math.PI / 2], [-30, 0, Math.PI / 2]]) {
  const a = panel(14, 17, [archPath(0, 0, 7.5, 12.5)], 3, ckMat); a.position.set(x, 0, z); a.rotation.y = ry; CK.add(a);
  const cap = cast(new THREE.Mesh(new THREE.BoxGeometry(15, 1, 3.6), ckMat)); cap.position.set(x, 17, z); cap.rotation.y = ry; CK.add(cap);
}
const pool = new THREE.Mesh(new THREE.CylinderGeometry(7, 7.4, 1, 8), plain('#d7c6a0')); pool.position.y = .5; CK.add(cast(pool));
const water = new THREE.Mesh(new THREE.CylinderGeometry(6.2, 6.2, .3, 8), new THREE.MeshStandardMaterial({ color: '#7fb3c4', roughness: .2 })); water.position.y = 1; CK.add(water);
const jet = new THREE.Mesh(new THREE.ConeGeometry(.8, 4, 8), new THREE.MeshStandardMaterial({ color: '#d9f0f7', transparent: true, opacity: .7 })); jet.position.y = 3; CK.add(jet);

/* ---------- MECCA MASJID (south-west): courtyard walls, prayer hall, two minarets ---------- */
const MM = new THREE.Group(); MM.position.set(-62, 0, 70); scene.add(MM);
const mmMat = new THREE.MeshStandardMaterial({ color: '#c9b591', roughness: .95 });
{
  const hall = cast(new THREE.Mesh(new THREE.BoxGeometry(54, 18, 22), mmMat)); hall.position.set(0, 9, 30); MM.add(hall);
  for (let i = -2; i <= 2; i++) { const ar = new THREE.Mesh(new THREE.PlaneGeometry(6, 11), plain('#4f4232')); ar.position.set(i * 10, 6, 18.9); MM.add(ar); }
  for (const x of [-27, 27]) { const mn = cast(new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.9, 30, 10), mmMat)); mn.position.set(x, 15, 30); MM.add(mn); const d = cast(new THREE.Mesh(new THREE.SphereGeometry(2.1, 12, 8), mmMat)); d.position.set(x, 31, 30); MM.add(d); }
  for (const [x, z, w, d] of [[0, -22, 60, 2], [-29, 0, 2, 44], [29, 0, 2, 44]]) { const wl = cast(new THREE.Mesh(new THREE.BoxGeometry(w, 5, d), mmMat)); wl.position.set(x, 2.5, z); MM.add(wl); }
}

/* ---------- city: shops along the four streets, houses filling outward ---------- */
const HOUSE_COLS = ['#efe6d4', '#e8dcc2', '#f2ead9', '#e3cfa8', '#efd9c6', '#d9e0d6', '#f0e3cf', '#e9d1b8', '#dfe3e8'];
const LOTS = [];
function free(x, z) {
  if (Math.abs(x) < 9 || Math.abs(z) < 9) return false;                 /* four streets */
  if (Math.hypot(x, z) < 36) return false;                               /* plaza */
  if (Math.abs(x) < 46 && z < -55 && z > -136) return false;            /* Char Kaman square */
  if (x > -98 && x < -26 && z > 40 && z < 108) return false;            /* Mecca Masjid */
  if (Math.abs(z + 720) < 70) return false;                              /* river */
  return true;
}
/* shops: continuous rows lining the streets */
for (let d = 40; d < 620; d += 5.2) for (const s of [-1, 1]) for (const [ax, az] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
  const x = ax * d + (az ? s * 12 : 0), z = az * d + (ax ? s * 12 : 0); if (!free(x, z)) continue;
  LOTS.push({ x, z, w: 4.6, dpt: 6, h: 4 + rnd() * 3.5, ry: ax ? 0 : Math.PI / 2, born: 14.5 + d / 620 * 6 + rnd() * .5, shop: true });
}
/* houses: dense blocks (lanes every 4 lots) */
for (let x = -640; x < 640; x += 7.4) for (let z = -640; z < 640; z += 7.4) {
  const ix = Math.round(x / 7.4), iz = Math.round(z / 7.4); if (ix % 5 === 0 || iz % 5 === 0) continue; /* lanes */
  if (rnd() < .12) continue; const wob = Math.sin(z * .013 + x * .004) * 3.2; const jx = x + wob + (rnd() - .5) * 2.2, jz = z + Math.sin(x * .011) * 3 + (rnd() - .5) * 2.2; if (!free(jx, jz)) continue;
  if (Math.abs(jx) < 17 || Math.abs(jz) < 17) continue; /* the shop rows */
  const r = Math.hypot(jx, jz); if (r > 660) continue;
  const near = Math.min(Math.abs(jx), Math.abs(jz)); /* closer to a street → earlier */
  LOTS.push({ x: jx, z: jz, w: 5 + rnd() * 1.8, dpt: 5 + rnd() * 1.8, h: 3 + rnd() * (r < 200 ? 8 : 5) + (rnd() < .06 ? 6 : 0), ry: Math.sin(x * .006 + z * .004) * .22 + (rnd() - .5) * .1, born: 16.2 + (r * .55 + near * .45) / 520 * 7 + rnd() * .7 });
}
const houseI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), new THREE.MeshStandardMaterial({ roughness: .92 }), LOTS.length);
houseI.castShadow = true; houseI.receiveShadow = true; scene.add(houseI);
const awnI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, .25, 1), new THREE.MeshStandardMaterial({ roughness: .8 }), LOTS.length); awnI.castShadow = true; scene.add(awnI);
const AWN = ['#b8462e', '#2f6d8a', '#d9a233', '#3f7a4a', '#a33d5c', '#e07b39'];
LOTS.forEach((l, i) => { houseI.setColorAt(i, new THREE.Color(HOUSE_COLS[(rnd() * HOUSE_COLS.length) | 0])); awnI.setColorAt(i, new THREE.Color(AWN[(rnd() * AWN.length) | 0])); });

/* ---------- overlay: labels + year ---------- */
const ui = document.getElementById('ui'), svg = document.getElementById('lines'), yearB = document.querySelector('#year b');
const LABELS = [
  { id: 'road', text: 'TRADE ROAD', sub: '→ MACHILIPATNAM PORT', pos: [150, 0, 0], a: .6, b: 4.2 },
  { id: 'gol', text: 'GOLCONDA', sub: '← 11 KM', pos: [-260, 0, 0], a: .9, b: 4.2 },
  { id: 'cm', text: 'CHARMINAR', sub: '1591', pos: [0, 58, 0], a: 11.6, b: 15.6 },
  { id: 'ck', text: 'CHAR KAMAN', sub: '', pos: [0, 20, -95], a: 16.0, b: 19.6 },
  { id: 'mm', text: 'MECCA MASJID', sub: '1617', pos: [-62, 34, 100], a: 17.2, b: 20.6 },
];
LABELS.forEach(L => { L.el = document.createElement('div'); L.el.className = 'pill'; L.el.innerHTML = L.text + (L.sub ? `<small>${L.sub}</small>` : ''); ui.appendChild(L.el); L.ln = document.createElementNS('http://www.w3.org/2000/svg', 'line'); L.ln.setAttribute('stroke', '#FFB224'); L.ln.setAttribute('stroke-width', '5'); svg.appendChild(L.ln); L.dot = document.createElementNS('http://www.w3.org/2000/svg', 'circle'); L.dot.setAttribute('r', '10'); L.dot.setAttribute('fill', '#FFB224'); svg.appendChild(L.dot); });
const proj = p => { const v = new THREE.Vector3(...p).project(cam); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z]; };

/* ---------- camera path ---------- */
const KEYS = [
  [0, [330, 150, 520], [20, 0, 0]],
  [4.0, [210, 110, 330], [0, 4, 0]],
  [5.6, [120, 70, 175], [0, 16, 0]],
  [9.5, [-40, 58, 128], [0, 24, 0]],
  [13.2, [-112, 62, 52], [0, 26, 0]],
  [16.5, [-190, 150, 210], [-10, 6, -10]],
  [20.5, [-150, 330, 330], [0, 0, -30]],
  [24, [10, 560, 140], [0, 0, -20]],
];
function camAt(t) {
  let i = 0; while (i < KEYS.length - 2 && t > KEYS[i + 1][0]) i++;
  const [ta, pa, la] = KEYS[i], [tb, pb, lb] = KEYS[i + 1]; const k = ss((t - ta) / (tb - ta));
  cam.position.set(lerp(pa[0], pb[0], k), lerp(pa[1], pb[1], k), lerp(pa[2], pb[2], k));
  cam.lookAt(lerp(la[0], lb[0], k), lerp(la[1], lb[1], k), lerp(la[2], lb[2], k));
}

/* ---------- frame(t) ---------- */
function frame(t) {
  camAt(t); cam.updateMatrixWorld(); cam.updateProjectionMatrix();

  /* survey cross 3.2–5.0, fades as building starts */
  const sv = eo(seg(t, 3.2, 4.6)), sf = 1 - seg(t, 6.5, 8);
  lineNS.scale.set(1, 260 * sv, 1); lineEW.scale.set(260 * sv, 1, 1); chalk.opacity = .9 * sf;
  lineNS.visible = lineEW.visible = sv > 0 && sf > 0;
  const pulse = .5 + .5 * Math.sin(t * 5);
  spot.visible = t > 3.4; spot.scale.setScalar(t < 5 ? back(seg(t, 3.4, 4.2)) : 1 + .05 * pulse); amber.opacity = (t < 13 ? .95 : 1 - seg(t, 13, 14)) * (.75 + .25 * pulse);

  /* Charminar rises 5.0 → 12.0 (ease) */
  const hb = CM_TOP * ss(seg(t, 5.0, 12.0)) + (t >= 12 ? 3 : 0);
  clipPlane.constant = t < 5 ? -1 : hb + .01; CM.visible = t >= 5;

  /* scaffolding: rises with the course, dropped 12.6–13.8 */
  const scafTop = Math.min(60, hb + 3), drop = ss(seg(t, 12.6, 13.8)), sv2 = t > 4.8 ? 1 - drop : 0;
  POLES.forEach(([x, z, mn], i) => { const top = mn ? scafTop : Math.min(scafTop, 33); setI(poleI, i, x, top / 2 * sv2, z, 1, top * sv2, 1); });
  LEDG.forEach(([x, y, z, rot], i) => { const on = y < hb + 1 && y < (rot !== undefined ? 33 : 60) ? 1 : 0; setI(ledgI, i, x, y * sv2, z, on * sv2, on * sv2, on * sv2, rot ? Math.PI / 2 : 0); });
  poleI.instanceMatrix.needsUpdate = ledgI.instanceMatrix.needsUpdate = true;
  STACK.forEach(([x, z, r], i) => { const k = t < 4.6 ? 0 : (1 - seg(t, 6, 12.5)) * eo(seg(t, 4.6, 5.4)); setI(stackI, i, x, .8 * k, z, k, k, k, r); }); stackI.instanceMatrix.needsUpdate = true;

  /* four streets pave outward from the arches 13.6 → 16.5; glow 21.8+ */
  const pv = eo(seg(t, 13.6, 16.5)) * 640, gl = ss(seg(t, 21.6, 22.8));
  streets.forEach(s => { s.m.position.set(s.dx * 10, .2, s.dz * 10); s.gl.position.set(s.dx * 10, .45, s.dz * 10); s.m.scale.set(Math.max(pv, .01), 13, 1); s.gl.scale.set(Math.max(pv, .01), 5, 1); });
  glowMat.opacity = .9 * gl;

  /* Char Kaman + Mecca Masjid rise */
  const ck = eo(seg(t, 15.4, 16.6)); CK.visible = ck > 0; CK.scale.set(1, Math.max(ck, .001), 1);
  const mm = eo(seg(t, 16.8, 18.0)); MM.visible = mm > 0; MM.scale.set(1, Math.max(mm, .001), 1);
  jet.scale.y = .6 + .4 * Math.sin(t * 9);

  /* houses and shops pop up */
  LOTS.forEach((l, i) => {
    const k = back(seg(t, l.born, l.born + .45));
    setI(houseI, i, l.x, 0, l.z, l.w * Math.min(k, 1.05), l.h * k, l.dpt * Math.min(k, 1.05), l.ry);
    if (l.shop) { const ox = l.ry ? (l.x > 0 ? -1 : 1) * 0 : 0; const toS = l.ry ? [0, l.z > 0 ? -1 : 1] : [l.x > 0 ? -1 : 1, 0]; const fx = l.ry ? (l.x > 0 ? -1 : 1) : 0;
      const ax = l.x + (l.ry ? Math.sign(-l.x) * 3.6 : 0), az = l.z + (l.ry ? 0 : Math.sign(-l.z) * 3.6); setI(awnI, i, ax + ox, 2.8 * k, az, (l.ry ? 2 : 4.4) * k, k, (l.ry ? 4.4 : 2) * k); }
    else setI(awnI, i, l.x, 0, l.z, 0, 0, 0);
  });
  houseI.instanceMatrix.needsUpdate = awnI.instanceMatrix.needsUpdate = true;
  /* grass gives way as the city arrives (by distance), and on the four streets */
  GR.forEach(([x, z, h, r], i) => { const city = seg(t, 16 + r / 520 * 7, 16.6 + r / 520 * 7); const st = (Math.abs(x) < 11 || Math.abs(z) < 11) && pv > r ? 1 : 0; const k = Math.max(0, 1 - city - st); setI(grassI, i, x, h / 2 * k, z, k, h * k, k, i); });
  grassI.instanceMatrix.needsUpdate = true;

  /* people: workers circle the site; townsfolk walk the streets */
  PPL.forEach((p, i) => {
    const k = eo(seg(t, p.born, p.born + .5)); let x, z, ry = 0;
    if (p.kind === 'work') { const leave = 1 - seg(t, 13.2, 14.4); const a = p.a + Math.sin(t * .7 + p.ph) * .35; x = Math.cos(a) * p.r; z = Math.sin(a) * p.r; if (leave <= 0) { x = 0; z = 0; } const kk = k * (leave > 0 ? 1 : 0); setI(pplI, i, x, .85 * kk + Math.abs(Math.sin(t * 6 + p.ph)) * .15, z, kk, kk, kk); return; }
    const L = 600; let u = ((p.off + p.sp * 6 * (t - p.born)) % L + L) % L; const d = 20 + u * Math.min(1, (t - 14) / 8);
    if (p.axis === 0) { x = d; z = p.lane; } else if (p.axis === 1) { x = -d; z = p.lane; } else if (p.axis === 2) { x = p.lane; z = d; } else { x = p.lane; z = -d; }
    const paved = pv > Math.abs(d) ? 1 : 0;
    setI(pplI, i, x, .85 + Math.abs(Math.sin(t * 7 + p.ph)) * .12, z, k * paved, k * paved, k * paved, ry);
  });
  pplI.instanceMatrix.needsUpdate = true;

  /* bullock carts on the old trade road (present from the start) */
  CARTS.forEach((c, i) => { const x = ((c.x0 + c.dir * c.sp * t * 4) % 1800 + 2700) % 1800 - 900; const vis = Math.abs(x) > 24 || t < 4.8 ? 1 : 0;
    setI(cartI, i, x, 1.3, c.lane, vis, vis, vis); setI(oxI, i * 2, x + c.dir * 3.6, 1.1, c.lane - .8, vis, vis, vis); setI(oxI, i * 2 + 1, x + c.dir * 3.6, 1.1, c.lane + .8, vis, vis, vis); });
  cartI.instanceMatrix.needsUpdate = oxI.instanceMatrix.needsUpdate = true;

  /* sun follows the action for crisp shadows near the centre */
  sun.target.position.set(0, 0, -10); sun.position.set(-260, 330, 170);

  R.render(scene, cam);

  /* labels */
  LABELS.forEach(L => {
    const k = eo(seg(t, L.a, L.a + .35)) * (1 - seg(t, L.b - .3, L.b)); const [sx, sy, sz] = proj(L.pos);
    const on = k > .01 && sz < 1; L.el.style.display = L.ln.style.display = L.dot.style.display = on ? '' : 'none'; if (!on) return;
    const hw = (L.el.offsetWidth || 500) / 2 + 40; const px = clamp(sx, hw, W - hw), py = clamp(sy - 150, 640, 1500); L.el.style.left = px + 'px'; L.el.style.top = py + 'px'; L.el.style.opacity = k; L.el.style.transform = `translate(-50%,-100%) scale(${.7 + .3 * k})`;
    L.ln.setAttribute('x1', px); L.ln.setAttribute('y1', py); L.ln.setAttribute('x2', sx); L.ln.setAttribute('y2', sy); L.ln.style.opacity = k; L.dot.setAttribute('cx', sx); L.dot.setAttribute('cy', sy); L.dot.style.opacity = k;
  });
  yearB.textContent = t < 14 ? '1591' : String(Math.round(lerp(1591, 1700, ss(seg(t, 14, 23)))));
}

window.WHY_RENDER = { ready: true, duration: D, start: 0, cues: () => [], seek: t => { frame(t); return true; } };
frame(+(P.get('t') || 0));
if (!RENDER) {
  const seek = document.getElementById('seek'); seek.oninput = () => frame(+seek.value);
  let t0 = null, playing = false; const loop = () => { if (!playing) return; const t = ((performance.now() - t0) / 1000) % D; seek.value = t; frame(t); requestAnimationFrame(loop); };
  document.getElementById('play').onclick = () => { playing = !playing; t0 = performance.now() - seek.value * 1000; loop(); };
  const fit = () => { const s = Math.min(innerWidth / W, (innerHeight - 50) / H); document.getElementById('stage').style.transform = `scale(${s})`; }; fit(); addEventListener('resize', fit);
}
