/* WHY? · "Why is Charminar in the middle of the road?" — full film, one Three.js world shared by EN and TE.
   Every beat is keyed to the voice (media/beats.js, video seconds). frame(t) is a pure function of t.
   Phases: TODAY → rewind (city un-builds) → Golconda → trade road + map → new city → survey → construction
           → growth around the centre → payoff (streets glow into the centre) → TODAY (loop) + closing. */
import * as THREE from 'three';

const W = 1080, H = 1920;
const P = new URLSearchParams(location.search), RENDER = P.get('render') === '1';
const LANG = P.get('lang') === 'te' ? 'te' : 'en';
const E = window.CM_BEATS[LANG], D = E.D;
document.body.classList.add(LANG); if (RENDER) document.body.classList.add('render');

/* ---------- helpers ---------- */
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ss = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const eo = x => 1 - Math.pow(1 - clamp(x), 3);
const back = x => { x = clamp(x); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const lerp = (a, b, k) => a + (b - a) * k;
const seg = (t, a, b) => clamp((t - a) / (b - a));

/* ---------- text (EN / TE) ---------- */
const TX = {
  en: { today: 'TODAY', oldcity: 'HYDERABAD · OLD CITY', recon: 'RECONSTRUCTION · ILLUSTRATIVE', cm: 'CHARMINAR', fort: 'GOLCONDA FORT', water: 'WATER: SHORT', road: 'TRADE ROAD',
        roadSub: 'TO MACHILIPATNAM PORT', river: 'MUSI RIVER', newcity: 'NEW CITY', ck: 'CHAR KAMAN', gh: 'GULZAR HOUZ', mm: 'MECCA MASJID', centre: 'THE CENTRE',
        mGol: 'GOLCONDA', mHyd: 'NEW CITY', mPort: 'MACHILIPATNAM PORT', mSea: 'BAY OF BENGAL', mNote: 'SKETCH MAP · APPROXIMATE', mTitle: 'THE TRADE ROAD' },
  te: { today: 'ఇప్పుడు', oldcity: 'హైదరాబాద్ · పాతబస్తీ', recon: 'ఊహాచిత్రం · పునర్నిర్మాణం', cm: 'చార్మినార్', fort: 'గోల్కొండ కోట', water: 'నీళ్లు తక్కువ', road: 'వ్యాపార దారి',
        roadSub: 'మచిలీపట్నం రేవుకి', river: 'మూసీ నది', newcity: 'కొత్త నగరం', ck: 'చార్ కమాన్', gh: 'గుల్జార్ హౌజ్', mm: 'మక్కా మసీదు', centre: 'కేంద్రం',
        mGol: 'గోల్కొండ', mHyd: 'కొత్త నగరం', mPort: 'మచిలీపట్నం రేవు', mSea: 'బంగాళాఖాతం', mNote: 'సుమారుగా గీసిన మ్యాప్', mTitle: 'వ్యాపార దారి' },
}[LANG];

/* ---------- renderer / scene ---------- */
const canvas = document.getElementById('c');
const R = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
R.setSize(W, H, false); R.setPixelRatio(1);
R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.02; R.outputColorSpace = THREE.SRGBColorSpace;
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.localClippingEnabled = true;
const scene = new THREE.Scene();
const HORIZON = new THREE.Color('#dfe0d6');
scene.fog = new THREE.Fog(HORIZON, 650, 3200);
const cam = new THREE.PerspectiveCamera(34, W / H, 1, 7000);
{
  const g = new THREE.SphereGeometry(6000, 32, 16); const c = []; const top = new THREE.Color('#6f9cc8'), mid = new THREE.Color('#bcd0dc');
  const pos = g.attributes.position; for (let i = 0; i < pos.count; i++) { const y = pos.getY(i) / 6000; const k = clamp(y * 3.2); const col = y < 0 ? HORIZON.clone() : HORIZON.clone().lerp(mid, ss(k * 1.5)).lerp(top, ss(k * 1.6 - .55)); c.push(col.r, col.g, col.b); }
  g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3));
  scene.add(new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide, fog: false })));
}
scene.add(new THREE.HemisphereLight('#d6e6f7', '#76694a', 1.05));
const sun = new THREE.DirectionalLight('#ffe4bd', 3.3); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0004; sun.shadow.normalBias = .7;
scene.add(sun); scene.add(sun.target);
const SUNDIR = new THREE.Vector3(-0.62, 0.52, 0.58).normalize();

/* ---------- ground ---------- */
function groundTex() {
  const S = 2048, c = document.createElement('canvas'); c.width = c.height = S; const x = c.getContext('2d');
  x.fillStyle = '#9fae62'; x.fillRect(0, 0, S, S);
  const greens = ['#8fa457', '#a7b766', '#7f9a4c', '#b5b874', '#98ac5c', '#c2b97a', '#889f50', '#a9a05c'];
  const cell = 40; for (let i = 0; i < S; i += cell) for (let j = 0; j < S; j += cell) { x.fillStyle = greens[(rnd() * greens.length) | 0]; x.fillRect(i + 1, j + 1, cell - 2, cell - 2); }
  for (let k = 0; k < 14000; k++) { x.fillStyle = `rgba(60,70,30,${.05 + rnd() * .08})`; x.fillRect(rnd() * S, rnd() * S, 2, 2); }
  const g = x.createRadialGradient(S / 2, S / 2, 10, S / 2, S / 2, S * .05); g.addColorStop(0, 'rgba(196,174,124,.9)'); g.addColorStop(.6, 'rgba(178,170,112,.5)'); g.addColorStop(1, 'rgba(178,170,112,0)');
  x.fillStyle = g; x.fillRect(0, 0, S, S);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
const ground = new THREE.Mesh(new THREE.PlaneGeometry(5000, 5000), new THREE.MeshStandardMaterial({ map: groundTex(), roughness: 1 }));
ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);
/* city ground: packed earth/paving under the built-up area (fades in with the city) */
const cityGroundMat = new THREE.MeshStandardMaterial({ color: '#cfc3a6', roughness: 1, transparent: true, opacity: 0 });
const cityGround = new THREE.Mesh(new THREE.CircleGeometry(1, 64), cityGroundMat); cityGround.rotation.x = -Math.PI / 2; cityGround.position.y = .08; cityGround.receiveShadow = true; scene.add(cityGround);

/* river (Musi) to the north */
{
  const r = new THREE.Mesh(new THREE.PlaneGeometry(5000, 70), new THREE.MeshStandardMaterial({ color: '#6f95a8', roughness: .3, metalness: .1 }));
  r.rotation.x = -Math.PI / 2; r.position.set(0, .3, -720); scene.add(r);
  const bank = new THREE.Mesh(new THREE.PlaneGeometry(5000, 110), new THREE.MeshStandardMaterial({ color: '#c8b58d', roughness: 1 }));
  bank.rotation.x = -Math.PI / 2; bank.position.set(0, .2, -720); scene.add(bank);
}

/* ---------- materials ---------- */
const clipPlane = new THREE.Plane(new THREE.Vector3(0, -1, 0), 1000);
const stoneC = c => new THREE.MeshStandardMaterial({ color: c, roughness: .85, clippingPlanes: [clipPlane], clipShadows: true });
const stone = stoneC('#ecdcbc'), stone2 = stoneC('#d3be95');
const stoneF = new THREE.MeshStandardMaterial({ color: '#ecdcbc', roughness: .82, flatShading: true, clippingPlanes: [clipPlane], clipShadows: true });
const wood = new THREE.MeshStandardMaterial({ color: '#8d6a3f', roughness: .9 });
const plain = c => new THREE.MeshStandardMaterial({ color: c, roughness: .9 });
const cast = m => { m.castShadow = true; m.receiveShadow = true; return m; };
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
const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), Sc = new THREE.Vector3(), EU = new THREE.Euler();
const setI = (im, i, x, y, z, sx, sy, sz, ry = 0) => { EU.set(0, ry, 0); Q.setFromEuler(EU); V.set(x, y, z); Sc.set(Math.max(sx, 1e-4), Math.max(sy, 1e-4), Math.max(sz, 1e-4)); M4.compose(V, Q, Sc); im.setMatrixAt(i, M4); };

/* ---------- CHARMINAR ---------- */
const CM = new THREE.Group(); scene.add(CM);
{
  const S = 20, HB = 28;
  for (let k = 0; k < 4; k++) {
    const face = new THREE.Group(); face.rotation.y = k * Math.PI / 2; CM.add(face);
    const holes = [archPath(0, 0, 11, 18.5)]; for (let i = -2; i <= 2; i++) holes.push(archPath(i * 3.3, 21.2, 1.7, 3.6, .5));
    const f = panel(S, HB, holes, 2.2, stone); f.position.z = S / 2; face.add(f);
    const fr = panel(13.2, 20.4, [archPath(0, 0, 11, 18.5)], .6, stone2); fr.position.set(0, 0, S / 2 + 1.3); face.add(fr);
    const band = cast(new THREE.Mesh(new THREE.BoxGeometry(S + 1, .9, 3.4), stone2)); band.position.set(0, 20.4, S / 2); face.add(band);
    const top = cast(new THREE.Mesh(new THREE.BoxGeometry(S + 1.6, 1.1, 3.8), stone2)); top.position.set(0, HB, S / 2); face.add(top);
    const ph = []; for (let i = -6; i <= 6; i++) ph.push(archPath(i * 1.45, .5, .8, 2.1, .5));
    const par = panel(S, 3.2, ph, .7, stone); par.position.set(0, HB + .5, S / 2 - .2); face.add(par);
    /* clock disc above each great arch (added 1889 — shown only in TODAY) */
  }
  const vault = cast(new THREE.Mesh(new THREE.BoxGeometry(17.5, 1.2, 17.5), stone2)); vault.position.y = 19.6; CM.add(vault);
  const floor = new THREE.Mesh(new THREE.BoxGeometry(19, .4, 19), stone2); floor.position.y = .2; floor.receiveShadow = true; CM.add(floor);
  const fount = cast(new THREE.Mesh(new THREE.CylinderGeometry(2.2, 2.4, .8, 8), stone)); fount.position.y = .6; CM.add(fount);
  const roof = cast(new THREE.Mesh(new THREE.BoxGeometry(19, 1, 19), stone2)); roof.position.y = HB - .2; CM.add(roof);
  const rm = cast(new THREE.Mesh(new THREE.BoxGeometry(14, 3, 4), stone)); rm.position.set(0, HB + 1.8, -6); CM.add(rm);
  const dome = new THREE.LatheGeometry([[0, 0], [1.5, 0], [2.05, .9], [2.0, 2.0], [1.4, 3.1], [.6, 3.9], [.18, 4.6], [0, 5.2]].map(p => new THREE.Vector2(p[0], p[1])), 20);
  for (const [sx, sz] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) {
    const m = new THREE.Group(); m.position.set(sx * 10.6, 0, sz * 10.6); CM.add(m);
    const base = cast(new THREE.Mesh(new THREE.CylinderGeometry(2.6, 2.8, HB + 1, 12), stoneF)); base.position.y = (HB + 1) / 2; m.add(base);
    const ring = (y, r, h) => { const o = cast(new THREE.Mesh(new THREE.CylinderGeometry(r, r * .92, h, 16), stone2)); o.position.y = y; m.add(o); };
    ring(HB + 1, 3.6, .8);
    const shaft = cast(new THREE.Mesh(new THREE.CylinderGeometry(1.75, 2.05, 15, 12), stoneF)); shaft.position.y = HB + 8.2; m.add(shaft);
    for (const y of [HB + 4.5, HB + 9.5]) ring(y, 2.25, .5);
    ring(HB + 15.6, 3.0, .7);
    for (let i = 0; i < 8; i++) { const c = cast(new THREE.Mesh(new THREE.CylinderGeometry(.18, .18, 2.6, 6), stone)); const a = i / 8 * Math.PI * 2; c.position.set(Math.cos(a) * 1.5, HB + 17.2, Math.sin(a) * 1.5); m.add(c); }
    ring(HB + 18.6, 2.0, .5);
    const d = cast(new THREE.Mesh(dome, stone)); d.position.y = HB + 18.9; m.add(d);
    const fin = cast(new THREE.Mesh(new THREE.CylinderGeometry(.08, .15, 2.2, 6), stoneC('#b89a55'))); fin.position.y = HB + 25.1; m.add(fin);
  }
}
const CM_TOP = 54.5;

/* survey cross + THE SPOT ring */
const amber = new THREE.MeshBasicMaterial({ color: '#FFB224', transparent: true, opacity: .95, depthWrite: false, fog: false });
const chalk = new THREE.MeshBasicMaterial({ color: '#fff8e6', transparent: true, opacity: .9, depthWrite: false });
const lineNS = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 1), chalk); lineNS.rotation.x = -Math.PI / 2; lineNS.position.y = .5; scene.add(lineNS);
const lineEW = new THREE.Mesh(new THREE.PlaneGeometry(1, 1.4), chalk); lineEW.rotation.x = -Math.PI / 2; lineEW.position.y = .5; scene.add(lineEW);
const foot = new THREE.Mesh(new THREE.RingGeometry(13.6, 14.6, 4, 1, Math.PI / 4), chalk); foot.rotation.x = -Math.PI / 2; foot.position.y = .55; scene.add(foot);
const spot = new THREE.Mesh(new THREE.RingGeometry(17, 20, 64), amber); spot.rotation.x = -Math.PI / 2; spot.position.y = .6; scene.add(spot);

/* ---------- roads ---------- */
const dirt = new THREE.Mesh(new THREE.PlaneGeometry(5000, 11), plain('#b69a68')); dirt.rotation.x = -Math.PI / 2; dirt.position.y = .12; dirt.receiveShadow = true; scene.add(dirt);
const paveMat = new THREE.MeshStandardMaterial({ color: '#cbbfa6', roughness: .95 });
const tarMat = new THREE.MeshStandardMaterial({ color: '#6d6a66', roughness: .9, transparent: true, opacity: 0 });
const glowMat = new THREE.MeshBasicMaterial({ color: '#FFB224', transparent: true, opacity: 0, depthWrite: false, fog: false });
const streets = [];
for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
  const g = new THREE.PlaneGeometry(1, 1); g.translate(.5, 0, 0);
  const mk = (mat, y) => { const m = new THREE.Mesh(g, mat); m.rotation.x = -Math.PI / 2; m.rotation.z = -Math.atan2(dz, dx); m.position.y = y; m.receiveShadow = true; scene.add(m); return m; };
  streets.push({ m: mk(paveMat, .2), tar: mk(tarMat, .25), gl: mk(glowMat, .5), dx, dz });
}
/* ring road (TODAY: traffic is routed around the old core) — subtle, only shown in TODAY */
const RL = 1000;

/* ---------- scaffolding ---------- */
const POLES = [], LEDG = [];
{
  const e = 13.6; for (let i = -4; i <= 4; i++) for (const [x, z] of [[i * 3.3, e], [i * 3.3, -e], [e, i * 3.3], [-e, i * 3.3]]) POLES.push([x, z, 0]);
  for (const [sx, sz] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) for (let a = 0; a < 6; a++) { const an = a / 6 * Math.PI * 2; POLES.push([sx * 10.6 + Math.cos(an) * 4.4, sz * 10.6 + Math.sin(an) * 4.4, 1]); }
  for (let y = 3; y <= 33; y += 3) LEDG.push([0, y, e, 0], [0, y, -e, 0], [e, y, 0, 1], [-e, y, 0, 1]);
  for (let y = 36; y <= 57; y += 3) for (const [sx, sz] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) LEDG.push([sx * 10.6, y, sz * 10.6, 2]);
}
const poleI = new THREE.InstancedMesh(new THREE.BoxGeometry(.35, 1, .35), wood, POLES.length); poleI.castShadow = true; scene.add(poleI);
const ledgI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, .3, .3), wood, LEDG.length); ledgI.castShadow = true; scene.add(ledgI);
const STACK = []; for (let i = 0; i < 16; i++) { const a = rnd() * Math.PI * 2, r = 26 + rnd() * 18; STACK.push([Math.cos(a) * r, Math.sin(a) * r, rnd() * Math.PI]); }
const stackI = new THREE.InstancedMesh(new THREE.BoxGeometry(4, 1.6, 3), plain('#d9c9a4'), STACK.length); stackI.castShadow = stackI.receiveShadow = true; scene.add(stackI);
/* a pulley crane (wooden A-frame + hanging block) beside the site */
const crane = new THREE.Group(); scene.add(crane);
{ const l1 = cast(new THREE.Mesh(new THREE.BoxGeometry(.6, 30, .6), wood)); l1.position.set(-2, 14, 0); l1.rotation.z = .12; crane.add(l1);
  const l2 = l1.clone(); l2.position.x = 2; l2.rotation.z = -.12; crane.add(l2);
  const bm = cast(new THREE.Mesh(new THREE.BoxGeometry(.5, .5, 14), wood)); bm.position.set(0, 29, -5); crane.add(bm);
  const rope = new THREE.Mesh(new THREE.BoxGeometry(.08, 1, .08), plain('#3a2e20')); rope.name = 'rope'; crane.add(rope);
  const blk = cast(new THREE.Mesh(new THREE.BoxGeometry(2.4, 1.4, 1.8), plain('#e0d0ad'))); blk.name = 'blk'; crane.add(blk); }
crane.position.set(19, 0, 19); crane.rotation.y = Math.PI / 4;

/* ---------- house textures (facade with windows/door, roof with parapet) ---------- */
function facadeTex() {
  const c = document.createElement('canvas'); c.width = 128; c.height = 128; const x = c.getContext('2d');
  x.fillStyle = '#ffffff'; x.fillRect(0, 0, 128, 128);
  for (let k = 0; k < 700; k++) { x.fillStyle = `rgba(120,100,70,${rnd() * .06})`; x.fillRect(rnd() * 128, rnd() * 128, 3, 3); }
  x.fillStyle = 'rgba(110,85,55,.35)'; x.fillRect(0, 0, 128, 7); x.fillRect(0, 62, 128, 4);
  x.fillStyle = '#4a3a2c'; for (const wx of [18, 56, 94]) { x.fillRect(wx, 22, 16, 26); x.fillRect(wx, 78, 16, 26); }
  x.fillStyle = 'rgba(255,255,255,.35)'; for (const wx of [18, 56, 94]) { x.fillRect(wx, 22, 16, 3); x.fillRect(wx, 78, 16, 3); }
  x.fillStyle = '#5a3f28'; x.fillRect(54, 92, 20, 36);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function roofTex() {
  const c = document.createElement('canvas'); c.width = 64; c.height = 64; const x = c.getContext('2d');
  x.fillStyle = '#f4efe6'; x.fillRect(0, 0, 64, 64); x.strokeStyle = 'rgba(90,70,45,.55)'; x.lineWidth = 6; x.strokeRect(3, 3, 58, 58);
  for (let k = 0; k < 160; k++) { x.fillStyle = `rgba(110,95,70,${rnd() * .12})`; x.fillRect(rnd() * 64, rnd() * 64, 2, 2); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
const FAC = facadeTex(), ROOF = roofTex();
const houseMats = (() => { const f = new THREE.MeshStandardMaterial({ map: FAC, roughness: .92 }), r = new THREE.MeshStandardMaterial({ map: ROOF, roughness: .95 }); return [f, f, r, r, f, f]; })();

/* ---------- city lots ---------- */
const HOUSE_COLS = ['#f1e7d3', '#e9dcc2', '#f3ebdb', '#e6d1a8', '#f0d9c6', '#dbe3d8', '#f1e2cd', '#ebd0b6', '#e0e5ea', '#f2d6a2', '#d9e7ef', '#efc9b8', '#e8e0a8'];
const LOTS = [];
function free(x, z) {
  if (Math.abs(x) < 9 || Math.abs(z) < 9) return false;
  if (Math.hypot(x, z) < 38) return false;
  if (Math.abs(x) < 46 && z < -55 && z > -136) return false;
  if (x > -98 && x < -26 && z > 40 && z < 108) return false;
  if (Math.abs(z + 720) < 70) return false;
  return true;
}
const GROW0 = E.streets, GROW1 = E.centre;
for (let d = 40; d < 640; d += 5.2) for (const s of [-1, 1]) for (const [ax, az] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
  const x = ax * d + (az ? s * 12 : 0), z = az * d + (ax ? s * 12 : 0); if (!free(x, z)) continue;
  LOTS.push({ x, z, w: 4.6, dpt: 6, h: 4 + rnd() * 4, ry: ax ? 0 : Math.PI / 2, g: d / 640 * .55 + rnd() * .04, shop: true, tank: rnd() < .5 });
}
for (let x = -680; x < 680; x += 7.4) for (let z = -680; z < 680; z += 7.4) {
  const ix = Math.round(x / 7.4), iz = Math.round(z / 7.4); if (ix % 5 === 0 || iz % 5 === 0) continue;
  if (rnd() < .1) continue; const wob = Math.sin(z * .013 + x * .004) * 3.2;
  const jx = x + wob + (rnd() - .5) * 2.2, jz = z + Math.sin(x * .011) * 3 + (rnd() - .5) * 2.2; if (!free(jx, jz)) continue;
  if (Math.abs(jx) < 17 || Math.abs(jz) < 17) continue;
  const r = Math.hypot(jx, jz); if (r > 700) continue;
  const near = Math.min(Math.abs(jx), Math.abs(jz));
  LOTS.push({ x: jx, z: jz, w: 5 + rnd() * 1.8, dpt: 5 + rnd() * 1.8, h: 3.5 + rnd() * (r < 220 ? 8 : 5) + (rnd() < .07 ? 6 : 0), ry: Math.sin(x * .006 + z * .004) * .22 + (rnd() - .5) * .1, g: .12 + (r * .55 + near * .45) / 560 * .88 + rnd() * .05, tank: rnd() < .45 });
}
/* rewind order: outermost (latest) first */
LOTS.forEach(l => { l.rw = 1 - clamp(l.g); });
const houseI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), houseMats, LOTS.length);
houseI.castShadow = true; houseI.receiveShadow = true; scene.add(houseI);
const awnI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, .25, 1), new THREE.MeshStandardMaterial({ roughness: .8 }), LOTS.length); awnI.castShadow = true; scene.add(awnI);
const goodsI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), new THREE.MeshStandardMaterial({ roughness: .8 }), LOTS.length); goodsI.castShadow = true; scene.add(goodsI);
const tankI = new THREE.InstancedMesh(new THREE.CylinderGeometry(.75, .75, 1.6, 10).translate(0, .8, 0), plain('#26292b'), LOTS.length); tankI.castShadow = true; scene.add(tankI);
const AWN = ['#b8462e', '#2f6d8a', '#d9a233', '#3f7a4a', '#a33d5c', '#e07b39', '#6a4c93'];
LOTS.forEach((l, i) => { houseI.setColorAt(i, new THREE.Color(HOUSE_COLS[(rnd() * HOUSE_COLS.length) | 0])); awnI.setColorAt(i, new THREE.Color(AWN[(rnd() * AWN.length) | 0])); goodsI.setColorAt(i, new THREE.Color(AWN[(rnd() * AWN.length) | 0]).lerp(new THREE.Color('#e8dcc0'), .3)); });

/* city trees (neem) among the houses */
const CT = []; for (let i = 0; i < 420; i++) { const a = rnd() * 6.28, r = 45 + Math.pow(rnd(), .8) * 640; const x = Math.cos(a) * r, z = Math.sin(a) * r; if (!free(x, z) || Math.abs(x) < 15 || Math.abs(z) < 15) continue; CT.push({ x, z, h: 6 + rnd() * 5, g: .15 + r / 640 * .8 }); }
const ctTr = new THREE.InstancedMesh(new THREE.CylinderGeometry(.35, .5, 1, 5), plain('#6b5133'), CT.length);
const ctCr = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshStandardMaterial({ roughness: 1, flatShading: true }), CT.length);
ctTr.castShadow = ctCr.castShadow = true; scene.add(ctTr, ctCr); CT.forEach((c, i) => ctCr.setColorAt(i, new THREE.Color().setHSL(.24 + rnd() * .07, .42, .3 + rnd() * .1)));

/* countryside trees + grass + garden houses */
const TREES = []; for (let i = 0; i < 640; i++) { const a = rnd() * 6.28, r = 60 + Math.pow(rnd(), .7) * 900; const x = Math.cos(a) * r, z = Math.sin(a) * r; if (Math.abs(z) < 9 || Math.abs(z + 720) < 60) continue; TREES.push([x, z, 5 + rnd() * 6, r]); }
const trunkI = new THREE.InstancedMesh(new THREE.CylinderGeometry(.35, .5, 1, 5), plain('#6b5133'), TREES.length);
const crownI = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshStandardMaterial({ roughness: 1, flatShading: true }), TREES.length);
trunkI.castShadow = crownI.castShadow = true; scene.add(trunkI, crownI); TREES.forEach((tr, i) => crownI.setColorAt(i, new THREE.Color().setHSL(.25 + rnd() * .06, .38, .3 + rnd() * .1)));
const GR = []; for (let i = 0; i < 9000; i++) { const a = rnd() * 6.28, r = 22 + Math.pow(rnd(), .6) * 560; const x = Math.cos(a) * r, z = Math.sin(a) * r; if (Math.abs(z) < 7) continue; GR.push([x, z, .8 + rnd() * 1.4, r]); }
const grassI = new THREE.InstancedMesh(new THREE.ConeGeometry(.35, 1, 4), new THREE.MeshStandardMaterial({ roughness: 1, flatShading: true }), GR.length); grassI.receiveShadow = true; scene.add(grassI);
GR.forEach((g, i) => grassI.setColorAt(i, new THREE.Color().setHSL(.23 + rnd() * .05, .45, .34 + rnd() * .12)));
const GH = []; for (let i = 0; i < 28; i++) { const x = (rnd() < .5 ? -1 : 1) * (70 + rnd() * 500), z = (rnd() < .5 ? -1 : 1) * (22 + rnd() * 120); GH.push([x, z, rnd() * 3, Math.hypot(x, z)]); }
const ghI = new THREE.InstancedMesh(new THREE.BoxGeometry(8, 4, 6).translate(0, 2, 0), plain('#e9dcc2'), GH.length); ghI.castShadow = ghI.receiveShadow = true; scene.add(ghI);
const ghR = new THREE.InstancedMesh(new THREE.ConeGeometry(5.6, 2.4, 4).translate(0, 5.2, 0), plain('#a55a3c'), GH.length); ghR.castShadow = true; scene.add(ghR);

/* ---------- CHAR KAMAN + GULZAR HOUZ ---------- */
const CK = new THREE.Group(); CK.position.set(0, 0, -95); scene.add(CK);
const ckMat = new THREE.MeshStandardMaterial({ color: '#e6d6b5', roughness: .9 });
for (const [x, z, ry] of [[0, 30, 0], [0, -30, 0], [30, 0, Math.PI / 2], [-30, 0, Math.PI / 2]]) {
  const a = panel(14, 17, [archPath(0, 0, 7.5, 12.5)], 3, ckMat); a.position.set(x, 0, z); a.rotation.y = ry; CK.add(a);
  const cap = cast(new THREE.Mesh(new THREE.BoxGeometry(15, 1, 3.6), ckMat)); cap.position.set(x, 17, z); cap.rotation.y = ry; CK.add(cap);
}
const pool = cast(new THREE.Mesh(new THREE.CylinderGeometry(7, 7.4, 1, 8), plain('#d7c6a0'))); pool.position.y = .5; CK.add(pool);
const water = new THREE.Mesh(new THREE.CylinderGeometry(6.2, 6.2, .3, 8), new THREE.MeshStandardMaterial({ color: '#7fb3c4', roughness: .2 })); water.position.y = 1; CK.add(water);
const jet = new THREE.Mesh(new THREE.ConeGeometry(.8, 4, 8), new THREE.MeshStandardMaterial({ color: '#d9f0f7', transparent: true, opacity: .7 })); jet.position.y = 3; CK.add(jet);

/* ---------- MECCA MASJID ---------- */
const MM = new THREE.Group(); MM.position.set(-62, 0, 70); scene.add(MM);
const mmMat = new THREE.MeshStandardMaterial({ color: '#c9b591', roughness: .95 });
{
  const hall = cast(new THREE.Mesh(new THREE.BoxGeometry(54, 18, 22), mmMat)); hall.position.set(0, 9, 30); MM.add(hall);
  for (let i = -2; i <= 2; i++) { const ar = panel(8, 14, [archPath(0, 0, 6, 11)], .8, mmMat); ar.position.set(i * 10, 0, 18.7); MM.add(ar); const dk = new THREE.Mesh(new THREE.PlaneGeometry(6, 10.5), plain('#4f4232')); dk.position.set(i * 10, 5.2, 18.95); MM.add(dk); }
  for (const x of [-27, 27]) { const mn = cast(new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.9, 30, 10), mmMat)); mn.position.set(x, 15, 30); MM.add(mn); const d = cast(new THREE.Mesh(new THREE.SphereGeometry(2.1, 12, 8), mmMat)); d.position.set(x, 31, 30); MM.add(d); }
  for (const [x, z, w, d] of [[0, -22, 60, 2], [-29, 0, 2, 44], [29, 0, 2, 44]]) { const wl = cast(new THREE.Mesh(new THREE.BoxGeometry(w, 5, d), mmMat)); wl.position.set(x, 2.5, z); MM.add(wl); }
  const tank = new THREE.Mesh(new THREE.BoxGeometry(14, .4, 8), new THREE.MeshStandardMaterial({ color: '#7fb3c4', roughness: .2 })); tank.position.set(0, .3, -5); MM.add(tank);
}

/* ---------- GOLCONDA (west, reconstruction) ---------- */
const GOL = new THREE.Group(); GOL.position.set(-1150, 0, 160); scene.add(GOL);
const rock = new THREE.MeshStandardMaterial({ color: '#9c8f72', roughness: 1, flatShading: true });
const GOLH = [], GOLP = [];
{
  const hill = cast(new THREE.Mesh(new THREE.CylinderGeometry(38, 105, 48, 10, 3), rock)); hill.position.y = 24; GOL.add(hill);
  for (let i = 0; i < 26; i++) { const a = rnd() * 6.28, r = 40 + rnd() * 60; const b = cast(new THREE.Mesh(new THREE.DodecahedronGeometry(4 + rnd() * 6, 0), rock)); b.position.set(Math.cos(a) * r, 48 * (1 - (r - 38) / 67) + 1, Math.sin(a) * r); GOL.add(b); }
  const cit = cast(new THREE.Mesh(new THREE.BoxGeometry(24, 12, 18), plain('#cdb994'))); cit.position.set(0, 54, 0); GOL.add(cit);
  const tw = cast(new THREE.Mesh(new THREE.CylinderGeometry(4.5, 5.5, 18, 8), plain('#cdb994'))); tw.position.set(12, 57, 7); GOL.add(tw);
  const wallM = plain('#c2ad85');
  for (let i = 0; i < 44; i++) { const a = i / 44 * Math.PI * 2, r = 230; const s = cast(new THREE.Mesh(new THREE.BoxGeometry(34, 10, 4), wallM)); s.position.set(Math.cos(a) * r, 5, Math.sin(a) * r); s.rotation.y = -a + Math.PI / 2; GOL.add(s);
    if (i % 4 === 0) { const b = cast(new THREE.Mesh(new THREE.CylinderGeometry(6, 7, 14, 8), wallM)); b.position.set(Math.cos(a) * r, 7, Math.sin(a) * r); GOL.add(b); } }
  for (let i = 0; i < 1500; i++) { const a = rnd() * 6.28, r = 112 + Math.sqrt(rnd()) * 112; GOLH.push([Math.cos(a) * r, Math.sin(a) * r, 3 + rnd() * 5, rnd() * 3]); }
  for (let i = 0; i < 380; i++) { const a = rnd() * 6.28, r = 110 + rnd() * 110; GOLP.push([Math.cos(a) * r, Math.sin(a) * r, rnd() * 6.28]); }
}
const golHI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), houseMats, GOLH.length); golHI.castShadow = golHI.receiveShadow = true; GOL.add(golHI);
GOLH.forEach(([x, z, h, r], i) => { const kk = Math.hypot(x - 120, z - 150) < 28 ? 0 : 1; setI(golHI, i, x, 0, z, 5.2 * kk, h * kk, 5.2 * kk, r); golHI.setColorAt(i, new THREE.Color(HOUSE_COLS[(rnd() * 8) | 0])); });
const golTank = new THREE.Group(); golTank.position.set(120, 0, 150); GOL.add(golTank);
for (const [x, z, w, d] of [[0, 16, 34, 2], [0, -16, 34, 2], [16, 0, 2, 34], [-16, 0, 2, 34]]) { const wl = cast(new THREE.Mesh(new THREE.BoxGeometry(w, 6, d), plain('#b9a47c'))); wl.position.set(x, 3, z); golTank.add(wl); }
for (let k = 0; k < 6; k++) { const st = cast(new THREE.Mesh(new THREE.BoxGeometry(30 - k * 4, .9, 30 - k * 4), plain('#a8936d'))); st.position.y = 5.2 - k * .9; golTank.add(st); }
const gtWater = new THREE.Mesh(new THREE.BoxGeometry(29.6, .3, 29.6), new THREE.MeshStandardMaterial({ color: '#6f9fb2', roughness: .2 })); golTank.add(gtWater);

/* ---------- people, vehicles, stalls, pigeons ---------- */
const capG = new THREE.CapsuleGeometry(.32, 1.05, 2, 6);
const NP = 1400; const pplI = new THREE.InstancedMesh(capG, new THREE.MeshStandardMaterial({ roughness: .8 }), NP); pplI.castShadow = true; scene.add(pplI);
const CLOTH = ['#f4f1ea', '#f4f1ea', '#e9e2cf', '#b8462e', '#2f5d8a', '#d9a233', '#3f7a4a', '#7a3b6b', '#efe7d2', '#1f1f1f', '#c2185b'];
const PPL = [];
for (let i = 0; i < NP; i++) {
  const kind = i < 80 ? 'work' : i < 260 ? 'plaza' : 'street';
  PPL.push({ kind, axis: (rnd() * 4) | 0, lane: (rnd() < .5 ? -1 : 1) * (2 + rnd() * 4.5), off: rnd() * 640, sp: (rnd() < .5 ? -1 : 1) * (1.0 + rnd() * .9), a: rnd() * 6.28, r: kind === 'work' ? 15.5 + rnd() * 16 : 24 + rnd() * 13, ph: rnd() * 6.28, g: .02 + Math.pow(rnd(), 1.3) * .95 });
  pplI.setColorAt(i, new THREE.Color(CLOTH[(rnd() * CLOTH.length) | 0]));
}
const golPI = new THREE.InstancedMesh(capG, new THREE.MeshStandardMaterial({ roughness: .8 }), GOLP.length); golPI.castShadow = true; GOL.add(golPI);
GOLP.forEach((p, i) => golPI.setColorAt(i, new THREE.Color(CLOTH[(rnd() * CLOTH.length) | 0])));
/* ox carts on the trade road (history) */
const NC = 12; const cartI = new THREE.InstancedMesh(new THREE.BoxGeometry(3.4, 1.8, 2.2), plain('#7d5a35'), NC); cartI.castShadow = true; scene.add(cartI);
const oxI = new THREE.InstancedMesh(new THREE.BoxGeometry(2.4, 1.5, 1.2), plain('#e7e0d0'), NC * 2); oxI.castShadow = true; scene.add(oxI);
const CARTS = []; for (let i = 0; i < NC; i++) CARTS.push({ x0: -1300 + rnd() * 1800, dir: i % 2 ? 1 : -1, sp: 5 + rnd() * 2, lane: i % 2 ? 2.2 : -2.2 });
/* modern traffic: autos, cars, buses on the four streets (TODAY only) */
const NV = 150; const vehI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), new THREE.MeshStandardMaterial({ roughness: .5, metalness: .2 }), NV); vehI.castShadow = true; scene.add(vehI);
const VEH = []; const VC = ['#f2c230', '#2e8b57', '#f2c230', '#d8d8d8', '#c0392b', '#1d3557', '#ffffff', '#7f8c8d'];
for (let i = 0; i < NV; i++) { const bus = rnd() < .08; VEH.push({ axis: (rnd() * 4) | 0, lane: (rnd() < .5 ? -1 : 1) * (2 + rnd() * 2.2), off: rnd() * 640, sp: (rnd() < .5 ? -1 : 1) * (5 + rnd() * 4) * (bus ? .7 : 1), L: bus ? 9 : rnd() < .5 ? 2.6 : 4, Hh: bus ? 3 : 1.6, Ww: bus ? 2.5 : 1.6 }); vehI.setColorAt(i, new THREE.Color(bus ? '#b03a2e' : VC[(rnd() * VC.length) | 0])); }
/* market stalls around the plaza (TODAY) */
const NS = 70; const stallI = new THREE.InstancedMesh(new THREE.BoxGeometry(2.6, 1.1, 1.6).translate(0, .55, 0), plain('#8a6a42'), NS); stallI.castShadow = true; scene.add(stallI);
const umbI = new THREE.InstancedMesh(new THREE.ConeGeometry(2, .9, 8).translate(0, 2.8, 0), new THREE.MeshStandardMaterial({ roughness: .8 }), NS); umbI.castShadow = true; scene.add(umbI);
const STALL = []; for (let i = 0; i < NS; i++) { const a = i / NS * 6.28 + rnd() * .05; if (Math.abs(Math.sin(a * 2)) < .22) { STALL.push(null); continue; } const r = 26 + rnd() * 6; STALL.push([Math.cos(a) * r, Math.sin(a) * r, a]); umbI.setColorAt(i, new THREE.Color(AWN[(rnd() * AWN.length) | 0])); }
/* pigeons circling the minarets */
const NB = 70; const birdI = new THREE.InstancedMesh(new THREE.BoxGeometry(.9, .12, .35), plain('#5b6066'), NB); scene.add(birdI);
const BIRD = []; for (let i = 0; i < NB; i++) BIRD.push({ r: 22 + rnd() * 28, y: 36 + rnd() * 26, w: .35 + rnd() * .25, p: rnd() * 6.28, b: rnd() * 6.28 });

/* ---------- map overlay (sketch map: Golconda → new city → Machilipatnam) ---------- */
const mapC = document.getElementById('map'), mx = mapC.getContext('2d');
const base = document.createElement('canvas'); base.width = W; base.height = H;
const LON0 = 77.9, LON1 = 81.75, LAT0 = 18.4, LAT1 = 15.3; /* lat top→bottom */
const PX = (lon, lat) => [80 + (lon - LON0) / (LON1 - LON0) * 920, 380 + (lat - LAT0) / (LAT1 - LAT0) * 1180];
const PTS = { gol: PX(78.40, 17.38), hyd: PX(78.47, 17.36), port: PX(81.13, 16.19) };
const FONT = LANG === 'te' ? '900 50px WhyTelugu' : '42px "Archivo Black"', FONTS = LANG === 'te' ? '900 34px WhyTelugu' : '700 28px "Space Mono"';
function drawBase() {
  const x = base.getContext('2d');
  const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#efe2c4'); g.addColorStop(1, '#e2cfa6'); x.fillStyle = g; x.fillRect(0, 0, W, H);
  for (let k = 0; k < 26000; k++) { x.fillStyle = `rgba(120,90,50,${rnd() * .05})`; x.fillRect(rnd() * W, rnd() * H, 2, 2); }
  /* sea (east of a sketched coast) */
  const coast = [[79.9, 14.6], [80.05, 15.2], [80.2, 15.7], [80.6, 15.9], [80.95, 15.8], [81.15, 16.05], [81.15, 16.35], [81.5, 16.35], [81.9, 16.55], [82.25, 16.85], [82.35, 17.2], [82.9, 17.55], [83.4, 18.0]];
  x.beginPath(); coast.forEach(([lo, la], i) => { const [px, py] = PX(lo, la); i ? x.lineTo(px, py) : x.moveTo(px, py); }); x.lineTo(W + 50, 0); x.lineTo(W + 50, H); x.lineTo(PX(79.9, 14.6)[0], H); x.closePath();
  x.fillStyle = 'rgba(111,149,168,.42)'; x.fill(); x.strokeStyle = '#7d6a4a'; x.lineWidth = 4; x.stroke();
  /* rivers: Krishna (rough) */
  x.strokeStyle = 'rgba(90,130,150,.7)'; x.lineWidth = 5; x.beginPath(); [[77.5, 16.4], [78.3, 16.25], [79.0, 16.55], [79.7, 16.5], [80.4, 16.45], [80.9, 15.95]].forEach(([lo, la], i) => { const [px, py] = PX(lo, la); i ? x.lineTo(px, py) : x.moveTo(px, py); }); x.stroke();
  x.fillStyle = 'rgba(70,90,110,.75)'; x.font = FONTS; x.textAlign = 'center'; x.fillText(TX.mSea, PX(81.15, 15.55)[0], PX(81.15, 15.55)[1]);
  x.fillStyle = '#5a4630'; x.font = LANG === 'te' ? '900 64px WhyTelugu' : '58px "Archivo Black"'; x.textAlign = 'center'; x.fillText(TX.mTitle, W / 2, 300);
  x.font = FONTS; x.fillStyle = 'rgba(90,70,48,.8)'; x.fillText(TX.mNote, W / 2, 1640);
  /* frame */ x.strokeStyle = 'rgba(90,70,48,.6)'; x.lineWidth = 6; x.strokeRect(40, 190, W - 80, 1500);
}

function dot(x, px, py, r, col) { x.beginPath(); x.arc(px, py, r, 0, 6.28); x.fillStyle = col; x.fill(); x.lineWidth = 5; x.strokeStyle = '#0A0A0A'; x.stroke(); }
function pill(x, text, px, py) { x.font = FONT; const w = x.measureText(text).width + 50, h = LANG === 'te' ? 76 : 66; x.fillStyle = '#FFB224'; x.beginPath(); x.roundRect(px - w / 2, py - h, w, h, h / 2); x.fill(); x.fillStyle = '#0A0A0A'; x.textAlign = 'center'; x.fillText(text, px, py - (LANG === 'te' ? 20 : 17)); }
function drawMap(t) {
  const k = ss(seg(t, E.port - 2.6, E.port - 2.2)) * (1 - ss(seg(t, E.port + 1.3, E.port + 1.7)));
  mapC.style.opacity = k; if (k <= 0) return;
  mx.clearRect(0, 0, W, H); mx.drawImage(base, 0, 0);
  const pr = eo(seg(t, E.port - 2.0, E.port + .2));
  const a = PTS.gol, b = PTS.port; const cx = (a[0] + b[0]) / 2 + 40, cy = (a[1] + b[1]) / 2 + 120;
  mx.setLineDash([22, 16]); mx.lineWidth = 10; mx.strokeStyle = '#8a5a2a'; mx.beginPath(); mx.moveTo(a[0], a[1]);
  const N = 60; for (let i = 1; i <= N * pr; i++) { const u = i / N; mx.lineTo((1 - u) * (1 - u) * a[0] + 2 * (1 - u) * u * cx + u * u * b[0], (1 - u) * (1 - u) * a[1] + 2 * (1 - u) * u * cy + u * u * b[1]); } mx.stroke(); mx.setLineDash([]);
  dot(mx, a[0], a[1], 16, '#8a5a2a'); pill(mx, TX.mGol, Math.max(a[0], 200), a[1] - 40);
  dot(mx, PTS.hyd[0] + 30, PTS.hyd[1] + 14, 14, '#FFB224'); if (t > E.port - 1.2) pill(mx, TX.mHyd, PTS.hyd[0] + 150, PTS.hyd[1] + 150);
  if (pr > .95) { dot(mx, b[0], b[1], 18, '#8a5a2a'); pill(mx, TX.mPort, Math.min(b[0], W - 280), b[1] - 36); }
}

/* ---------- overlay labels ---------- */
const ui = document.getElementById('ui'), svg = document.getElementById('lines'), yearB = document.querySelector('#year b'), yearI = document.querySelector('#year i');
const LABELS = [
  { text: TX.cm, pos: [0, 66, 0], a: E.b2 - .1, b: E.take + .3 },
  { text: TX.fort, pos: [-1150, 66, 160], a: E.golconda - .3, b: E.b5 - .2 },
  { text: TX.water, pos: [-1030, 8, 310], a: E.water - .2, b: E.b5 - .2 },
  { text: TX.road, sub: TX.roadSub, pos: null, a: E.trade - .2, b: E.port - 2.3 },
  { text: TX.river, pos: [120, 0, -720], a: E.river - .4, b: E.b7 },
  { text: TX.newcity, sub: '1591', pos: [0, 4, 0], a: E.newcity - .1, b: E.b7 + .6 },
  { text: TX.cm, sub: '1591', pos: [0, 66, 0], a: E.b9, b: E.b10 + .2 },
  { text: TX.ck, pos: [0, 20, -95], a: E.b11 - .1, b: E.fountain + .1 },
  { text: TX.gh, pos: [0, 4, -95], a: E.fountain + .1, b: E.mosque - .1 },
  { text: TX.mm, sub: '1617', pos: [-62, 34, 100], a: E.mosque - .1, b: E.b12 },
  { text: TX.centre, pos: [0, 58, 0], a: E.planned - .2, b: E.b14 },
];
LABELS.forEach(L => { L.el = document.createElement('div'); L.el.className = 'pill'; L.el.innerHTML = L.text + (L.sub ? `<small>${L.sub}</small>` : ''); ui.appendChild(L.el);
  L.ln = document.createElementNS('http://www.w3.org/2000/svg', 'line'); L.ln.setAttribute('stroke', '#FFB224'); L.ln.setAttribute('stroke-width', '5'); svg.appendChild(L.ln);
  L.dot = document.createElementNS('http://www.w3.org/2000/svg', 'circle'); L.dot.setAttribute('r', '11'); L.dot.setAttribute('fill', '#FFB224'); L.dot.setAttribute('stroke', '#0A0A0A'); L.dot.setAttribute('stroke-width', '4'); svg.appendChild(L.dot); });
const proj = p => { const v = new THREE.Vector3(...p).project(cam); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z]; };

/* ---------- camera ---------- */
const KEYS = [
  [0, [60, 560, 300], [0, 0, 0]],
  [E.four, [70, 430, 250], [0, 0, 0]],
  [Math.min(E.monument, E.b2), [95, 120, 165], [0, 26, 0]],
  [Math.max(E.monument, E.b2) + 1.2, [88, 30, 96], [0, 24, 0]],
  [Math.max(E.why + .2, Math.max(E.monument, E.b2) + 3.7), [-100, 34, 92], [0, 26, 0]],
  [E.take + .3, [-60, 120, 160], [0, 10, 0]],
  [E.away + 2.2, [150, 420, 430], [0, 0, 0]],
  [E.golconda - .2, [-860, 210, 520], [-1150, 20, 160]],
  [E.water + .4, [-940, 120, 440], [-1040, 6, 300]],
  [Math.min(E.trade + .2, E.port - 2.5), [-440, 62, 70], [-280, 2, 0]],
  [E.port - 2.2, [-260, 30, 40], [-120, 4, 0]],
  [E.port + 1.6, [-80, 80, 140], [0, 6, 0]],
  [E.river, [200, 150, 330], [0, 0, -260]],
  [E.b7, [140, 150, 230], [0, 6, 0]],
  [E.one, [50, 220, 120], [0, 0, 0]],
  [E.b8, [140, 90, 160], [0, 22, 0]],
  [E.arches, [40, 72, 175], [0, 27, 0]],
  [E.b9 + .2, [-95, 66, 150], [0, 28, 0]],
  [E.b10, [-150, 52, 40], [0, 28, 0]],
  [E.streets + 1, [-210, 180, 230], [0, 0, 0]],
  [E.fountain, [-120, 140, 60], [0, 0, -70]],
  [E.mosque + .4, [-200, 150, 230], [-50, 0, 60]],
  [E.shops + .6, [140, 90, 170], [0, 6, 0]],
  [E.centre, [-260, 470, 450], [0, 0, -20]],
  [E.planned, [6, 760, 30], [0, 0, 0]],
  [E.b14 + .4, [8, 700, 40], [0, 0, 0]],
  [E.end, [60, 560, 300], [0, 0, 0]],
  [D, [80, 480, 280], [0, 0, 0]],
];
const CAMO = P.get('cam') ? P.get('cam').split(',').map(Number) : null;
function camAt(t) {
  if (CAMO) { cam.position.set(CAMO[0], CAMO[1], CAMO[2]); cam.lookAt(CAMO[3], CAMO[4], CAMO[5]); return; }
  let i = 0; while (i < KEYS.length - 2 && t > KEYS[i + 1][0]) i++;
  const [ta, pa, la] = KEYS[i], [tb, pb, lb] = KEYS[i + 1]; const k = ss((t - ta) / (tb - ta));
  /* arc via a higher midpoint for long flights so the camera never clips buildings */
  const dist = Math.hypot(pb[0] - pa[0], pb[2] - pa[2]); const lift = dist > 500 ? Math.sin(k * Math.PI) * dist * .18 : 0;
  cam.position.set(lerp(pa[0], pb[0], k), lerp(pa[1], pb[1], k) + lift, lerp(pa[2], pb[2], k));
  cam.lookAt(lerp(la[0], lb[0], k), lerp(la[1], lb[1], k), lerp(la[2], lb[2], k));
}

/* ---------- world state per time ---------- */
const RW0 = E.take + .2, RW1 = E.away + 2.0;        /* rewind window */
function frame(t) {
  camAt(t); cam.updateMatrixWorld(); cam.updateProjectionMatrix();
  /* shadows: follow what the camera looks at, wider when the camera is high */
  const look = new THREE.Vector3(); cam.getWorldDirection(look); const gpt = cam.position.clone().add(look.multiplyScalar(cam.position.y / Math.max(.2, -look.y)));
  const ext = clamp(cam.position.y * .9, 110, 520); Object.assign(sun.shadow.camera, { left: -ext, right: ext, top: ext, bottom: -ext, near: 10, far: 2600 }); sun.shadow.camera.updateProjectionMatrix();
  sun.target.position.copy(gpt).setY(0); sun.position.copy(sun.target.position).addScaledVector(SUNDIR, 900);

  const history = t >= RW0 && t < E.b12 + 2.5;
  /* modern layer: present before the rewind and back at the end of growth */
  const modern = t < E.b10 ? 1 - ss(seg(t, RW0, RW0 + .8)) : ss(seg(t, E.centre - 1.2, E.centre + .2));
  /* city presence per lot */
  const rwk = seg(t, RW0 + .4, RW1 - 1.4); const gk = seg(t, GROW0 - .4, GROW1);
  const lotK = l => t < RW0 ? 1 : t < E.b10 ? 1 - ss(seg(rwk, l.rw * .82, l.rw * .82 + .18)) : back(seg(gk, l.g * .9, l.g * .9 + .1));

  /* year chip */
  let yr;
  if (t < RW0) yr = TX.today; else if (t < RW1) yr = String(Math.round(lerp(2026, 1591, ss(seg(t, RW0, RW1 - .6))))); else if (t < E.b12) yr = t < E.b4 + .2 ? '1591' : (t < E.b6 ? '1580s' : '1591');
  else if (t < E.centre + .4) yr = String(Math.round(lerp(1591, 2026, ss(seg(t, E.b12, E.centre))))); else yr = TX.today;
  if (t >= E.b11 && t < E.b12) yr = t < E.mosque ? '1592' : '1617';
  yearB.textContent = yr; yearB.className = (yr === TX.today && LANG === 'te') ? 'word' : '';
  yearI.textContent = (yr === TX.today) ? TX.oldcity : TX.recon;

  /* survey + spot */
  const sv = eo(seg(t, E.one - 2.6, E.one - 1.2)), sf = 1 - seg(t, E.b8 + 2, E.b8 + 3.5);
  lineNS.scale.set(1, 300 * sv, 1); lineEW.scale.set(300 * sv, 1, 1); chalk.opacity = .9 * sf; lineNS.visible = lineEW.visible = foot.visible = sv > 0 && sf > 0;
  foot.scale.setScalar(Math.max(.01, eo(seg(t, E.one - .6, E.one + .2))));
  const pulse = .5 + .5 * Math.sin(t * 5);
  const spotOn = (t > E.four - .2 && t < E.take + .2) || (t > E.one - .4 && t < E.b10 + 1) || (t > E.planned - 1.2 && t < E.today + 1);
  spot.visible = spotOn; spot.scale.setScalar(1 + .05 * pulse); amber.opacity = .75 + .25 * pulse;

  /* Charminar: present → sinks at the end of the rewind → rises during the build */
  const B0 = E.b8 - .4, B1 = E.b9 - .5;
  let hb;
  if (t < RW1 - 1.2) hb = 80; else if (t < RW1) hb = lerp(80, -1, ss(seg(t, RW1 - 1.2, RW1))); else if (t < B0) hb = -1; else hb = t < B1 ? CM_TOP * ss(seg(t, B0, B1)) : 80;
  clipPlane.constant = hb; CM.visible = hb > 0;

  /* scaffolding + crane during the build, dropped at "That's Charminar" */
  const drop = ss(seg(t, E.b9 - .3, E.b9 + .9)), on = t > B0 - .6 && t < E.b9 + 1 ? (1 - drop) * eo(seg(t, B0 - .6, B0)) : 0;
  const hbb = Math.max(0, Math.min(CM_TOP, hb));
  POLES.forEach(([x, z, mn], i) => { const top = (mn ? Math.min(60, hbb + 3) : Math.min(hbb + 3, 33)); setI(poleI, i, x, top / 2 * on, z, on ? 1 : 0, top * on, on ? 1 : 0); });
  LEDG.forEach(([x, y, z, rot], i) => { const vis = on && y < hbb + 1 ? 1 : 0; const len = rot === 2 ? 9 : 28; setI(ledgI, i, x, y, z, len * vis, vis, vis, rot === 1 ? Math.PI / 2 : rot === 2 ? (i % 2) * Math.PI / 2 : 0); if (rot === 2 && vis) setI(ledgI, i, x, y, z, 9, 1, 1, (i % 2) * Math.PI / 2); });
  poleI.instanceMatrix.needsUpdate = ledgI.instanceMatrix.needsUpdate = true;
  STACK.forEach(([x, z, r], i) => { const k = t > E.one - .5 && t < E.b10 ? (1 - seg(t, B0 + 1, B1)) * eo(seg(t, E.one - .5, E.one + .3)) + .25 * seg(t, B0 + 1, B1) * (1 - seg(t, E.b9, E.b9 + 1)) : 0; setI(stackI, i, x, .8 * k, z, k, k, k, r); }); stackI.instanceMatrix.needsUpdate = true;
  crane.visible = on > .02; crane.scale.setScalar(Math.max(.01, on));
  { const y = 4 + (Math.sin((t - B0) * 1.6) * .5 + .5) * 24; const rope = crane.getObjectByName('rope'), blk = crane.getObjectByName('blk'); rope.position.set(0, (29 + y) / 2, -10); rope.scale.y = 29 - y; blk.position.set(0, y, -10); }

  /* streets: paved in TODAY, retract in the rewind, pave outward from the arches at "Main streets" */
  const pvLen = t < RW0 + .2 ? 640 : t < E.b10 ? 640 * (1 - ss(seg(t, RW0 + .6, RW1 - 1.2))) : 640 * eo(seg(t, E.streets - .3, E.streets + 2.2));
  const gl = ss(seg(t, E.planned - 1.0, E.planned + .2)) * (1 - ss(seg(t, E.b14 + .3, E.b14 + 1.3)));
  tarMat.opacity = modern * .85;
  streets.forEach(s => { for (const [m, w, y] of [[s.m, 13, .2], [s.tar, 9, .25], [s.gl, 6, .5]]) { m.position.set(s.dx * 10, y, s.dz * 10); m.scale.set(Math.max(pvLen, .01), w, 1); m.visible = pvLen > .5; } });
  glowMat.opacity = .92 * gl;

  /* Char Kaman + Mecca Masjid */
  const monK = (when) => t < RW0 ? 1 : t < E.b10 ? 1 - ss(seg(t, RW1 - 2.0, RW1 - 1.4)) : eo(seg(t, when - .3, when + .8));
  const ck = monK(E.b11), mm = monK(E.mosque);
  CK.visible = ck > .01; CK.scale.set(1, Math.max(ck, .001), 1); MM.visible = mm > .01; MM.scale.set(1, Math.max(mm, .001), 1);
  jet.scale.y = .6 + .4 * Math.sin(t * 9);

  /* city ground fades with the city */
  const cityR = t < RW0 ? 700 : t < E.b10 ? 700 * (1 - ss(seg(t, RW0 + .4, RW1 - 1))) : 720 * ss(seg(t, E.streets, GROW1));
  cityGround.scale.setScalar(Math.max(cityR, .01)); cityGroundMat.opacity = cityR > 40 ? .4 : 0;

  /* houses, shops, goods, tanks */
  LOTS.forEach((l, i) => {
    const k = lotK(l); const kk = Math.min(k, 1.05);
    setI(houseI, i, l.x, 0, l.z, l.w * kk, l.h * k, l.dpt * kk, l.ry);
    if (l.shop) { const sx = l.ry ? -Math.sign(l.x) : 0, sz = l.ry ? 0 : -Math.sign(l.z);
      const fx = l.x + (l.ry ? Math.sign(-l.x) * 3.6 : 0), fz = l.z + (l.ry ? 0 : Math.sign(-l.z) * 3.6);
      setI(awnI, i, fx, 2.9 * k, fz, (l.ry ? 2 : 4.4) * kk, kk, (l.ry ? 4.4 : 2) * kk);
      const gx = l.x + (l.ry ? Math.sign(-l.x) * 4.6 : 0), gz = l.z + (l.ry ? 0 : Math.sign(-l.z) * 4.6);
      setI(goodsI, i, gx, 0, gz, (l.ry ? 1.2 : 3.2) * kk, .9 * k, (l.ry ? 3.2 : 1.2) * kk); }
    else { setI(awnI, i, l.x, 0, l.z, 0, 0, 0); setI(goodsI, i, l.x, 0, l.z, 0, 0, 0); }
    const tk = l.tank ? modern * (k > .9 ? 1 : 0) : 0; setI(tankI, i, l.x + l.w * .2, l.h * k, l.z - l.dpt * .2, tk, tk, tk);
  });
  houseI.instanceMatrix.needsUpdate = awnI.instanceMatrix.needsUpdate = goodsI.instanceMatrix.needsUpdate = tankI.instanceMatrix.needsUpdate = true;
  CT.forEach((c, i) => { const k = t < RW0 ? 1 : t < E.b10 ? 1 - ss(seg(rwk, (1 - c.g) * .8, (1 - c.g) * .8 + .2)) : eo(seg(gk, c.g * .9, c.g * .9 + .1)); setI(ctTr, i, c.x, c.h * .25 * k, c.z, k, c.h * .5 * k, k); setI(ctCr, i, c.x, c.h * .62 * k, c.z, c.h * .42 * k, c.h * .36 * k, c.h * .42 * k, i); });
  ctTr.instanceMatrix.needsUpdate = ctCr.instanceMatrix.needsUpdate = true;

  /* countryside: trees, grass, garden houses give way where the city stands */
  const cityAt = r => t < RW0 ? 1 : t < E.b10 ? 1 - ss(seg(rwk, (1 - r / 700) * .82, (1 - r / 700) * .82 + .18)) : ss(seg(gk, .12 + r / 700 * .85, .2 + r / 700 * .85));
  TREES.forEach(([x, z, h, r], i) => { const k = r < 700 ? 1 - cityAt(r) : 1; setI(trunkI, i, x, h * .25 * k, z, k, h * .5 * k, k); setI(crownI, i, x, h * .62 * k, z, h * .42 * k, h * .36 * k, h * .42 * k, i); });
  trunkI.instanceMatrix.needsUpdate = crownI.instanceMatrix.needsUpdate = true;
  GR.forEach(([x, z, h, r], i) => { const st = (Math.abs(x) < 11 || Math.abs(z) < 11) && pvLen > r ? 1 : 0; const k = Math.max(0, 1 - cityAt(r) - st); setI(grassI, i, x, h / 2 * k, z, k, h * k, k, i); });
  grassI.instanceMatrix.needsUpdate = true;
  GH.forEach(([x, z, r, d], i) => { const k = 1 - cityAt(d); setI(ghI, i, x, 0, z, k, k, k, r); setI(ghR, i, x, 0, z, k, k, k, r + Math.PI / 4); });
  ghI.instanceMatrix.needsUpdate = ghR.instanceMatrix.needsUpdate = true;

  /* Golconda: only while we visit it (it is 11 km away) */
  GOL.visible = t > E.b4 - .5 && t < E.b5 + 1.5;
  gtWater.position.y = lerp(5.6, .6, ss(seg(t, E.water - .4, E.water + 1.2)));
  GOLP.forEach(([x, z, a], i) => { const aa = a + Math.sin(t * .4 + i) * .02; setI(golPI, i, x + Math.cos(aa + t * .05) * 3, .85 + Math.abs(Math.sin(t * 6 + i)) * .1, z + Math.sin(aa + t * .05) * 3, 1, 1, 1); });
  golPI.instanceMatrix.needsUpdate = true;

  /* people */
  const histPeople = t >= RW1 - .6 && t < E.b10 ? 0 : 1;
  PPL.forEach((p, i) => {
    let x, z, k;
    if (p.kind === 'work') { k = eo(seg(t, E.one - .3 + (i % 10) * .05, E.one + .4)) * (1 - seg(t, E.b9 + .6, E.b9 + 1.6)); const a = p.a + Math.sin(t * .7 + p.ph) * .35; x = Math.cos(a) * p.r; z = Math.sin(a) * p.r; if (t < E.one - .5 || t > E.b10) k = 0;
      setI(pplI, i, x, .85 + Math.abs(Math.sin(t * 6 + p.ph)) * .15, z, k, k, k); return; }
    const presence = t < RW0 ? 1 : t < E.b10 ? 1 - ss(seg(t, RW0 + .2, RW0 + 1.4)) : eo(seg(gk, p.g * .85, p.g * .85 + .08)) * (p.kind === 'plaza' ? ss(seg(t, E.b9, E.b10 + 2)) : 1);
    if (p.kind === 'plaza') { const a = p.a + t * .03 * (i % 2 ? 1 : -1); x = Math.cos(a) * p.r; z = Math.sin(a) * p.r; k = presence;
      setI(pplI, i, x, .85 + Math.abs(Math.sin(t * 7 + p.ph)) * .1, z, k, k, k); return; }
    const L = 640; const u = ((p.off + p.sp * 6 * t) % L + L) % L; const d = 16 + u;
    if (p.axis === 0) { x = d; z = p.lane; } else if (p.axis === 1) { x = -d; z = p.lane; } else if (p.axis === 2) { x = p.lane; z = d; } else { x = p.lane; z = -d; }
    k = presence * (pvLen > d ? 1 : 0) * histPeople;
    setI(pplI, i, x, .85 + Math.abs(Math.sin(t * 7 + p.ph)) * .12, z, k, k, k);
  });
  pplI.instanceMatrix.needsUpdate = true;

  /* ox carts on the trade road: from the rewind's end through the growth */
  const cartsOn = t > RW1 - 1 && t < E.centre ? 1 : 0;
  CARTS.forEach((c, i) => { const x = ((c.x0 + c.dir * c.sp * t * 4) % 1900 + 2850) % 1900 - 1400; const vis = cartsOn && (Math.abs(x) > 24 || t < E.b8 - .5) ? 1 : 0;
    setI(cartI, i, x, 1.3, c.lane, vis, vis, vis); setI(oxI, i * 2, x + c.dir * 3.6, 1.1, c.lane - .8, vis, vis, vis); setI(oxI, i * 2 + 1, x + c.dir * 3.6, 1.1, c.lane + .8, vis, vis, vis); });
  cartI.instanceMatrix.needsUpdate = oxI.instanceMatrix.needsUpdate = true;
  /* modern traffic, stalls */
  VEH.forEach((v, i) => { const L = 600; const u = ((v.off + v.sp * t) % L + L) % L; const d = 22 + u; let x, z, ry;
    if (v.axis === 0) { x = d; z = v.lane; ry = 0; } else if (v.axis === 1) { x = -d; z = v.lane; ry = 0; } else if (v.axis === 2) { x = v.lane; z = d; ry = Math.PI / 2; } else { x = v.lane; z = -d; ry = Math.PI / 2; }
    /* TODAY: vehicles are kept out of the pedestrian core around the monument */
    const k = modern * (d > 60 ? 1 : 0); setI(vehI, i, x, 0, z, v.L * k, v.Hh * k, v.Ww * k, ry); });
  vehI.instanceMatrix.needsUpdate = true;
  STALL.forEach((s, i) => { if (!s) { setI(stallI, i, 0, 0, 0, 0, 0, 0); setI(umbI, i, 0, 0, 0, 0, 0, 0); return; } const k = modern; setI(stallI, i, s[0], 0, s[1], k, k, k, -s[2]); setI(umbI, i, s[0], 0, s[1], k, k, k); });
  stallI.instanceMatrix.needsUpdate = umbI.instanceMatrix.needsUpdate = true;
  /* pigeons whenever the finished monument stands */
  const birds = hb >= CM_TOP ? 1 : 0;
  BIRD.forEach((b, i) => { const a = b.p + t * b.w; setI(birdI, i, Math.cos(a) * b.r, b.y + Math.sin(t * 1.3 + b.b) * 2, Math.sin(a) * b.r, birds, birds * (1 + .6 * Math.abs(Math.sin(t * 14 + i))), birds, -a); });
  birdI.instanceMatrix.needsUpdate = true;

  R.render(scene, cam);
  drawMap(t);

  /* labels (kept above the caption zone, within the safe area) */
  LABELS.forEach(L => {
    const k = eo(seg(t, L.a, L.a + .35)) * (1 - seg(t, L.b - .3, L.b));
    let sx, sy, sz;
    if (L.pos) [sx, sy, sz] = proj(L.pos); else { const cx = CARTS[2]; const x = ((cx.x0 + cx.dir * cx.sp * t * 4) % 1900 + 2850) % 1900 - 1400; [sx, sy, sz] = proj([x, 2, cx.lane]); if (sx < 80 || sx > 1000) [sx, sy, sz] = proj([-330, 1, 0]); }
    const on = k > .01 && sz < 1 && sx > -100 && sx < W + 100; L.el.style.display = L.ln.style.display = L.dot.style.display = on ? '' : 'none'; if (!on) return;
    const hw = (L.el.offsetWidth || 500) / 2 + 40; const px = clamp(sx, hw, W - hw), py = clamp(sy - 160, 560, 1240);
    L.el.style.left = px + 'px'; L.el.style.top = py + 'px'; L.el.style.opacity = k; L.el.style.transform = `translate(-50%,-100%) scale(${.75 + .25 * k})`;
    const dy = clamp(sy, py + 10, 1300);
    L.ln.setAttribute('x1', px); L.ln.setAttribute('y1', py); L.ln.setAttribute('x2', sx); L.ln.setAttribute('y2', dy); L.ln.style.opacity = k;
    L.dot.setAttribute('cx', sx); L.dot.setAttribute('cy', dy); L.dot.style.opacity = k;
  });
  document.getElementById('year').style.opacity = 1 - (+mapC.style.opacity || 0);
  if (P.get('nolabels')) { ui.style.display = 'none'; svg.style.display = 'none'; }
}

window.WHY_RENDER = { ready: false, duration: D, start: 0, cues: () => [], seek: t => { frame(t); return true; } };
document.fonts.ready.then(() => { drawBase(); window.WHY_RENDER.ready = true; frame(+(P.get('t') || 0)); });
if (!RENDER) {
  const seek = document.getElementById('seek'); seek.max = D; seek.oninput = () => frame(+seek.value);
  let t0 = null, playing = false; const loop = () => { if (!playing) return; const t = ((performance.now() - t0) / 1000) % D; seek.value = t; frame(t); requestAnimationFrame(loop); };
  document.getElementById('play').onclick = () => { playing = !playing; t0 = performance.now() - seek.value * 1000; loop(); };
  const fit = () => { const s = Math.min(innerWidth / W, (innerHeight - 50) / H); document.getElementById('stage').style.transform = `scale(${s})`; }; fit(); addEventListener('resize', fit);
}
