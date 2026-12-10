/* WHY? · Maps traffic · city sample v2: a real Hyderabad neighbourhood (Erragadda → SR Nagar → Ameerpet) built from
   OpenStreetMap road geometry and building footprints (© OpenStreetMap contributors, ODbL; media/city.json via osm/prep.py).
   Traffic, colours, signage and heights where OSM has none are illustrative.
   Timeline (s): 0–1.5 street level in Sandeep's lane · 1.5–6.8 the camera travels his real 2 km route (rises over the
   colonies, follows the main road onto the Mumbai Highway under the metro) · 6.8–7.9 drops to the driver's eye and stops
   in the jam · 7.9–9.0 slides to a car window · 9.0–10.4 inside: the driver's phone navigating, sharing speed + location ·
   10.4–12.2 pull back, location pins pop over the vehicles · 12.2–16 rise to top-down; the same city flattens into the
   navigation map: speed colours, Sandeep's route, the jam. */
import * as THREE from 'three';
import { RoomEnvironment } from '../../engine3d/vendor/addons/RoomEnvironment.js';
const Q = new URLSearchParams(location.search), RENDER = Q.get('render') === '1', LANG = Q.get('lang') || 'en';
if (RENDER) document.body.classList.add('render');
const W = 1080, H = 1920;
/* v4 (user Dec 2, second review): page t=0 is the Reveal Lens on "Come, let's follow that red line". Every beat comes from the
   voice timings (media/beats_fresh.json, written by edit/compose_city4.py): F overhead route + distance · D one driver's-eye shot ·
   V2 "There it is!" top-down reveal of the whole queue · A zoom into one car, its phone · S1 that phone shares its location ·
   S2 many phones · S3 the speed demonstration (10 s of travel: 111 m at 40 km/h vs 22 m at 8 km/h, illustrative) · S4 the same road
   turns red and the city becomes the navigation map; accident + closure reports. */
const BEATS = await (await fetch('media/beats_fresh.json')).json(), B = BEATS[LANG] || BEATS.en, D = B.Dmax || B.ALend || B.end;
const ALT = await (await fetch('media/city_alt.json')).json();   /* the real OSM alternative route (osm_altroute.py) */
const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('c'), antialias: true, preserveDrawingBuffer: true, logarithmicDepthBuffer: true });
renderer.setSize(W, H, false); renderer.setPixelRatio(1); renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.15;
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
const data = await (await fetch('media/city.json')).json();
await Promise.all([document.fonts.load("700 40px 'Space Mono'"), document.fonts.load("40px 'Archivo Black'"), document.fonts.load("900 40px 'WhyTelugu'")]);
const ui = document.getElementById('ui');
if (Q.get('clean') === '1') ui.style.display = 'none';   /* phone-screen stills: map only, no explainer labels */
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); }, win = (t, a, b) => sm((t - a) / (b - a)), lerp = (a, b, k) => a + (b - a) * k;
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, pick = a => a[(rnd() * a.length) | 0];
const C = h => new THREE.Color(h);
const scene = new THREE.Scene();
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .35;

/* ---------- paths ---------- */
function mkPath(pts) {
  const P = pts.map(p => [p[0], p[1]]), Wd = pts.map(p => p[2] || 8), cum = [0];
  for (let i = 1; i < P.length; i++) cum.push(cum[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]));
  const len = cum[cum.length - 1];
  const at = s => {
    s = cl(s, 0, len - 1e-3); let lo = 0, hi = cum.length - 1; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (cum[m] <= s) lo = m; else hi = m; }
    const k = (s - cum[lo]) / (cum[hi] - cum[lo] || 1), dx = (P[hi][0] - P[lo][0]) / (cum[hi] - cum[lo] || 1), dz = (P[hi][1] - P[lo][1]) / (cum[hi] - cum[lo] || 1);
    return { x: lerp(P[lo][0], P[hi][0], k), z: lerp(P[lo][1], P[hi][1], k), dx, dz, w: Wd[lo] };
  };
  return { P, cum, len, at };
}
const routeP = mkPath(data.route), jamP = mkPath(data.jam), LR = routeP.len;
const camP = mkPath(data.route.concat(data.jam.slice(1)));
/* point on a path with a lane offset to the left (India drives on the left; left normal of (dx,dz) is (dz,-dx)) */
const onPath = (p, s, off) => { const a = p.at(s); return { x: a.x + a.dz * off, z: a.z - a.dx * off, dx: a.dx, dz: a.dz, w: a.w }; };

/* ---------- geometry helpers ---------- */
function bufGeo(pos, nor, uv, col) {
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  if (uv) g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); if (col) g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); return g;
}
/* flat ribbon along a polyline (segment quads + joint discs), y-up; uv = world xz / 12 */
function ribbon(acc, pts, w, y, { discs = true, from = 0 } = {}) {
  const h = w / 2, push = (x, z) => { acc.p.push(x, y, z); acc.n.push(0, 1, 0); acc.u.push(x / 12, z / 12); };
  for (let i = from + 1; i < pts.length; i++) {
    const [ax, az] = pts[i - 1], [bx, bz] = pts[i], L = Math.hypot(bx - ax, bz - az) || 1, nx = -(bz - az) / L * h, nz = (bx - ax) / L * h;
    push(ax + nx, az + nz); push(bx + nx, bz + nz); push(bx - nx, bz - nz); push(ax + nx, az + nz); push(bx - nx, bz - nz); push(ax - nx, az - nz);
    if (discs && i < pts.length - 1) for (let k = 0; k < 10; k++) { const a0 = k / 10 * 6.2832, a1 = (k + 1) / 10 * 6.2832; push(bx, bz); push(bx + Math.cos(a0) * h, bz + Math.sin(a0) * h); push(bx + Math.cos(a1) * h, bz + Math.sin(a1) * h); }
  }
}
const acc = () => ({ p: [], n: [], u: [] }), accGeo = a => bufGeo(a.p, a.n, a.u);
/* dashes along a polyline at lateral offset */
function dashes(acc, pts, off, y, dash = 3, gap = 6, wid = .16) {
  const p = mkPath(pts.map(q => [q[0], q[1]]));
  for (let s = 2; s < p.len - dash; s += dash + gap) { const a = onPath(p, s, off), b = onPath(p, s + dash, off); ribbon(acc, [[a.x, a.z], [b.x, b.z]], wid, y, { discs: false }); }
}

/* ---------- textures (procedural, drawn once) ---------- */
const tex = (c, rep = true) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t; };
const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
function noiseTex(base, spots, n = 9000, size = 512) {
  const [c, x] = cv(size, size); x.fillStyle = base; x.fillRect(0, 0, size, size);
  for (let i = 0; i < n; i++) { x.globalAlpha = .05 + rnd() * .12; x.fillStyle = pick(spots); const r = 1 + rnd() * 3; x.fillRect(rnd() * size, rnd() * size, r, r); }
  for (let i = 0; i < 14; i++) { x.globalAlpha = .05; x.fillStyle = pick(spots); x.beginPath(); x.ellipse(rnd() * size, rnd() * size, 20 + rnd() * 60, 10 + rnd() * 40, rnd() * 3, 0, 7); x.fill(); }
  x.globalAlpha = 1; return tex(c);
}
const asphaltT = noiseTex('#808080', ['#5a5a5a', '#a0a0a0', '#6c6c6c', '#3e3e3e']);
const groundT = noiseTex('#8a8a8a', ['#6a6a6a', '#a6a6a6', '#7b7466', '#9b9584'], 14000);
/* residential facade: 2 bays (window bay + balcony bay) × 1 floor; white so vertex paint shows */
function resFacade() {
  const [c, x] = cv(512, 256); x.fillStyle = '#f2efe8'; x.fillRect(0, 0, 512, 256);
  const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(70,60,45,.10)'); x.fillStyle = g; x.fillRect(0, 0, 512, 256);
  /* window bay */
  x.fillStyle = 'rgba(60,55,50,.28)'; x.fillRect(48, 58, 160, 16); x.fillStyle = '#e9e5dc'; x.fillRect(44, 48, 168, 12);   // chajja + its shadow
  x.fillStyle = '#d9d4ca'; x.fillRect(66, 80, 124, 120); x.fillStyle = '#344150'; x.fillRect(72, 86, 112, 108);
  x.fillStyle = 'rgba(190,215,235,.35)'; x.fillRect(72, 86, 56, 108); x.strokeStyle = '#8b8f94'; x.lineWidth = 3;
  for (let k = 1; k < 7; k++) { x.beginPath(); x.moveTo(72 + k * 16, 86); x.lineTo(72 + k * 16, 194); x.stroke(); }                // grille
  /* balcony bay */
  x.fillStyle = 'rgba(40,36,32,.55)'; x.fillRect(292, 40, 196, 180); x.fillStyle = '#3b3530'; x.fillRect(330, 60, 70, 150);       // recess + door
  x.fillStyle = '#e4dfd5'; x.fillRect(284, 150, 212, 10); x.strokeStyle = '#6b6f75'; x.lineWidth = 4;
  for (let k = 0; k < 14; k++) { x.beginPath(); x.moveTo(290 + k * 15, 160); x.lineTo(290 + k * 15, 220); x.stroke(); }
  x.fillStyle = '#e4dfd5'; x.fillRect(284, 218, 212, 12);
  x.fillStyle = 'rgba(0,0,0,.18)'; x.fillRect(0, 246, 512, 10);  // slab line
  return tex(c);
}
function comFacade() {
  const [c, x] = cv(256, 256); x.fillStyle = '#eef0f1'; x.fillRect(0, 0, 256, 256);
  const g = x.createLinearGradient(0, 30, 256, 220); g.addColorStop(0, '#3e5568'); g.addColorStop(.5, '#6f8ba1'); g.addColorStop(1, '#2f4252');
  x.fillStyle = g; x.fillRect(10, 30, 236, 186); x.fillStyle = '#cfd5da'; for (let k = 0; k < 4; k++) x.fillRect(10 + k * 59, 30, 4, 186);
  x.fillStyle = 'rgba(0,0,0,.2)'; x.fillRect(0, 216, 256, 6); return tex(c);
}
const SIGNS = LANG === 'te' ? ['మెడికల్స్', 'టిఫిన్స్', 'మొబైల్స్', 'స్వీట్స్', 'జిరాక్స్', 'హార్డ్‌వేర్', 'బేకరీ', 'టీ స్టాల్', 'కిరాణా', 'టైలర్స్']
  : ['MEDICALS', 'TIFFINS', 'MOBILES', 'SWEETS', 'XEROX', 'HARDWARE', 'BAKERY', 'TEA STALL', 'KIRANA', 'TAILORS', 'OPTICALS', 'FANCY STORE'];
const SIGN_TE = ['మెడికల్స్', 'టిఫిన్స్', 'స్వీట్స్', 'కిరాణా', 'బేకరీ'];
function shopFacade() {   /* 8 shop bays × 3.6 m, ground floor 3.8 m: signboard, shutters (6 AM: mostly down), one tea stall open */
  const [c, x] = cv(2048, 256); x.fillStyle = '#d8d2c6'; x.fillRect(0, 0, 2048, 256);
  const boards = ['#c62828', '#1565c0', '#2e7d32', '#f9a825', '#6a1b9a', '#ef6c00', '#00838f', '#ad1457'];
  for (let b = 0; b < 8; b++) {
    const x0 = b * 256; x.fillStyle = boards[b]; x.fillRect(x0 + 6, 8, 244, 70); x.fillStyle = 'rgba(255,255,255,.15)'; x.fillRect(x0 + 6, 8, 244, 10);
    x.fillStyle = b === 3 ? '#222' : '#fff'; const word = (b % 3 === 1 && LANG !== 'te') ? SIGN_TE[b % SIGN_TE.length] : SIGNS[(b * 5 + 3) % SIGNS.length];
    x.font = /[ఀ-౿]/.test(word) ? "900 40px 'WhyTelugu'" : "34px 'Archivo Black'"; x.textAlign = 'center'; x.textBaseline = 'middle';
    let fs = 34; while (x.measureText(word).width > 224 && fs > 16) { fs -= 2; x.font = x.font.replace(/\d+px/, fs + 'px'); }
    x.fillText(word, x0 + 128, 45);
    const open = b === 5;
    if (open) { x.fillStyle = '#2a2420'; x.fillRect(x0 + 16, 88, 224, 168); x.fillStyle = '#ffcc80'; x.globalAlpha = .55; x.fillRect(x0 + 16, 88, 224, 30); x.globalAlpha = 1;
      for (let k = 0; k < 7; k++) { x.fillStyle = pick(['#c0392b', '#f1c40f', '#ecf0f1', '#8e5a2b']); x.fillRect(x0 + 30 + k * 30, 150 + rnd() * 30, 20, 30); } }
    else { x.fillStyle = '#9aa0a6'; x.fillRect(x0 + 16, 88, 224, 168); x.fillStyle = 'rgba(0,0,0,.22)'; for (let k = 0; k < 20; k++) x.fillRect(x0 + 16, 92 + k * 8.4, 224, 2);
      x.fillStyle = 'rgba(120,90,60,.15)'; x.fillRect(x0 + 16, 200, 224, 56); }
    x.fillStyle = '#c9c2b4'; x.fillRect(x0, 80, 256, 8);
  }
  return tex(c);
}
const resT = resFacade(), comT = comFacade(), shopT = shopFacade(), roofT = noiseTex('#9c9c9c', ['#7a7a7a', '#b8b8b8', '#6b6b6b'], 6000, 256);

/* ---------- lights, sky, ground ---------- */
const hemi = new THREE.HemisphereLight(0xd6e4f5, 0xc4ab8c, 2.1); scene.add(hemi);
const sun = new THREE.DirectionalLight(0xffd6a0, 3.1); sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -0.0004; sun.shadow.normalBias = .6;
scene.add(sun); scene.add(sun.target);
const SUN_DIR = new THREE.Vector3(.78, .46, .5).normalize();   /* low morning sun from the east-south-east → long shadows westward */
const sky = new THREE.Mesh(new THREE.SphereGeometry(20000, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false,
  uniforms: { top: { value: C('#9fbfdf') }, mid: { value: C('#ece4da') }, bot: { value: C('#efdcc6') }, sunD: { value: SUN_DIR } },
  vertexShader: 'varying vec3 vd; void main(){ vd = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); gl_Position.z = gl_Position.w; }',
  fragmentShader: 'uniform vec3 top,mid,bot,sunD; varying vec3 vd; void main(){ float y=vd.y; vec3 c = y>0. ? mix(mid, top, smoothstep(0.,.45,y)) : mid; c = mix(c, bot, (1.-smoothstep(0.,.18,abs(y)))*.6); float s=max(dot(vd,sunD),0.); c += vec3(1.,.8,.55)*pow(s,40.)*.8; gl_FragColor=vec4(c,1.); }' }));
sky.frustumCulled = false; scene.add(sky);
scene.fog = new THREE.Fog(0xe6d6c2, 150, 1700);
const flats = [];   /* drawn without depth writes, in order (ground < shoulders < roads < markings); nothing sits below them */
const flatMat = (color, map, order, opts = {}) => { const m = new THREE.MeshStandardMaterial({ color, map, roughness: .95, side: THREE.DoubleSide, depthWrite: false, ...opts }); m.userData.order = order; return m; };
const groundMat = flatMat('#d9ccb5', groundT, 0); groundT.repeat.set(1, 1);
const ground = new THREE.Mesh(new THREE.PlaneGeometry(12000, 12000), groundMat); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; ground.renderOrder = 0;
ground.geometry.attributes.uv.array.forEach((v, i, a) => a[i] = v * 500); scene.add(ground);

/* ---------- roads ---------- */
const MAIN = { trunk: 1, primary: 1, secondary: 1, tertiary: 1, trunk_link: 1 };
const shoulderA = acc(), mainA = acc(), resA = acc(), markA = acc(), yellowA = acc();
for (const r of data.roads) {
  if (MAIN[r.t]) { ribbon(shoulderA, r.p, r.w + 5, 0); ribbon(mainA, r.p, r.w, 0); }
  else ribbon(resA, r.p, r.w, 0);
  if (r.t === 'trunk' || r.t === 'primary' || (r.t === 'secondary' && r.o)) {
    const n = r.t === 'trunk' ? 3 : 2; for (let k = 1; k < n; k++) dashes(markA, r.p, r.w / 2 - k * r.w / n, 0);
    dashes(markA, r.p, r.w / 2 - .5, 0, 40, 0, .14); dashes(markA, r.p, -r.w / 2 + .5, 0, 40, 0, .14);
  } else if (r.t === 'secondary' || r.t === 'tertiary') dashes(yellowA, r.p, 0, 0, 3, 5, .16);
}
const shoulderMat = flatMat('#d2c8b7', groundT, 1), mainMat = flatMat('#8d8f93', asphaltT, 2), resMat = flatMat('#b3aea4', asphaltT, 2),
  markMat = flatMat('#f0ece2', null, 3, { transparent: true, emissive: '#222' }), yelMat = flatMat('#e8c24a', null, 3, { transparent: true });
for (const [a, m, o] of [[shoulderA, shoulderMat, 1], [mainA, mainMat, 2], [resA, resMat, 2], [markA, markMat, 3], [yellowA, yelMat, 3]]) {
  const mesh = new THREE.Mesh(accGeo(a), m); mesh.receiveShadow = true; mesh.renderOrder = o; scene.add(mesh); flats.push(mesh);
}
/* zebra crossings at the signalled junctions on the route */
const zebA = acc();
for (const [sx, sz] of data.signals) {
  let best = 0, bd = 1e9; for (let s = 0; s < camP.len; s += 4) { const a = camP.at(s), d = Math.hypot(a.x - sx, a.z - sz); if (d < bd) { bd = d; best = s; } }
  const a = camP.at(Math.max(0, best - 16)), w = a.w;
  for (let k = -6; k <= 6; k++) { const off = k * w / 13, cx = a.x + a.dz * off, cz = a.z - a.dx * off; ribbon(zebA, [[cx - a.dx * 2, cz - a.dz * 2], [cx + a.dx * 2, cz + a.dz * 2]], .5, 0, { discs: false }); }
}
const zeb = new THREE.Mesh(accGeo(zebA), markMat); zeb.renderOrder = 3; zeb.receiveShadow = true; scene.add(zeb); flats.push(zeb);

/* ---------- buildings (merged; facade paint as vertex colour) ---------- */
const RES_PAINT = ['#f3e7cf', '#f2d7c4', '#e7edf0', '#f4ecc0', '#d8e8d3', '#f1d0d4', '#dbe4f2', '#efe2cf', '#e5d1b2', '#cfe3e6', '#f6e3b4', '#e9e9e9', '#d7ccbd'];
const COM_PAINT = ['#e8ecef', '#dfe6ec', '#f0ede6', '#e6e2da'];
const ROOF = ['#b9b3a8', '#aaa49a', '#c6c0b4', '#a59e92', '#bfb6a6', '#9fa3a6', '#e6e3dc', '#e6e3dc', '#b5654a', '#c47a5a', '#4a7fb5', '#d8d2c4'];
const bA = { res: { p: [], n: [], u: [], c: [] }, com: { p: [], n: [], u: [], c: [] }, shop: { p: [], n: [], u: [], c: [] }, roof: { p: [], n: [], u: [], c: [] } };
const tanks = [], bldInfo = [];
function wall(A, pts, y0, y1, bay, fl, col, u0) {
  const n = pts.length; let per = u0;
  for (let i = 0; i < n; i++) {
    const [ax, az] = pts[i], [bx, bz] = pts[(i + 1) % n], L = Math.hypot(bx - ax, bz - az); if (L < .05) continue;
    const nx = (bz - az) / L, nz = -(bx - ax) / L;   /* outward for a CCW ring (shapely ccw in x,z) */
    const u1 = -per / bay, u2 = -(per + L) / bay, v0 = y0 / fl, v1 = y1 / fl;
    const V = [[ax, y0, az, u1, v0], [bx, y0, bz, u2, v0], [bx, y1, bz, u2, v1], [ax, y1, az, u1, v1]];
    /* winding so the face normal agrees with the outward normal */
    const e1 = [bx - ax, 0, bz - az], e2 = [0, y1 - y0, 0], cr = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]];
    const order = (cr[0] * nx + cr[2] * nz) > 0 ? [0, 1, 2, 0, 2, 3] : [0, 2, 1, 0, 3, 2];
    for (const k of order) { const v = V[k]; A.p.push(v[0], v[1], v[2]); A.n.push(nx, 0, nz); A.u.push(v[3], v[4]); A.c.push(col.r, col.g, col.b); }
    per += L;
  }
}
for (const b of data.blds) {
  const pts = b.p, h = b.h, com = b.shop && b.a > 900 && h > 12;
  const paint = C(com ? pick(COM_PAINT) : pick(RES_PAINT)), u0 = rnd() * 20;
  if (b.shop) { wall(bA.shop, pts, 0, 3.8, 28.8, 3.8, C('#ffffff'), rnd() * 28.8); wall(com ? bA.com : bA.res, pts, 3.8, h, com ? 3.6 : 7.2, 3.1, paint, u0); }
  else wall(bA.res, pts, 0, h, 7.2, 3.1, paint, u0);
  const contour = pts.map(p => new THREE.Vector2(p[0], p[1])), tri = THREE.ShapeUtils.triangulateShape(contour, []), rc = C(pick(ROOF));
  for (const [i, j, k] of tri) {
    const A = pts[i], B = pts[j], Cc = pts[k], up = (B[0] - A[0]) * (Cc[1] - A[1]) - (B[1] - A[1]) * (Cc[0] - A[0]);
    for (const q of (up < 0 ? [A, B, Cc] : [A, Cc, B])) { bA.roof.p.push(q[0], h, q[1]); bA.roof.n.push(0, 1, 0); bA.roof.u.push(q[0] / 8, q[1] / 8); bA.roof.c.push(rc.r, rc.g, rc.b); }
  }
  let cx = 0, cz = 0; for (const p of pts) { cx += p[0]; cz += p[1]; } cx /= pts.length; cz /= pts.length;
  bldInfo.push({ cx, cz, h });
  if (!com && b.a < 1400 && rnd() < .62) { const nT = b.a > 300 && rnd() < .4 ? 2 : 1; for (let k = 0; k < nT; k++) tanks.push([cx + (rnd() - .5) * 3, h, cz + (rnd() - .5) * 3]); }
}
const bldGroup = new THREE.Group(); scene.add(bldGroup);
const resMatB = new THREE.MeshStandardMaterial({ map: resT, vertexColors: true, roughness: .88 }), comMatB = new THREE.MeshStandardMaterial({ map: comT, vertexColors: true, roughness: .35, metalness: .25 }),
  shopMatB = new THREE.MeshStandardMaterial({ map: shopT, vertexColors: true, roughness: .8 }), roofMatB = new THREE.MeshStandardMaterial({ map: roofT, vertexColors: true, roughness: .95 });
for (const [k, m] of [['res', resMatB], ['com', comMatB], ['shop', shopMatB], ['roof', roofMatB]]) {
  const a = bA[k]; const mesh = new THREE.Mesh(bufGeo(a.p, a.n, a.u, a.c), m); mesh.castShadow = mesh.receiveShadow = true; bldGroup.add(mesh);
}
/* rooftop water tanks (the black Sintex-style tanks on Hyderabad roofs) */
const tankMesh = new THREE.InstancedMesh(new THREE.CylinderGeometry(.62, .62, 1.3, 12), new THREE.MeshStandardMaterial({ color: '#1e2023', roughness: .55 }), tanks.length);
tanks.forEach((p, i) => tankMesh.setMatrixAt(i, new THREE.Matrix4().makeTranslation(p[0], p[1] + .65, p[2]))); tankMesh.castShadow = true; bldGroup.add(tankMesh);

/* ---------- trees (neem / rain trees along main roads, some in the colonies) ---------- */
const bGrid = new Map(); for (const b of data.blds) { const p = b.p[0], k = `${Math.round(p[0] / 25)},${Math.round(p[1] / 25)}`; (bGrid.get(k) || bGrid.set(k, []).get(k)).push(b); }
const camGrid = new Map(); for (let q = 0; q < camP.len; q += 3) { const a = camP.at(q), k = `${Math.round(a.x / 20)},${Math.round(a.z / 20)}`; (camGrid.get(k) || camGrid.set(k, []).get(k)).push([a.x, a.z, a.w]); }
const nearCam = (x, z, pad) => { for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) for (const [px, pz, w] of camGrid.get(`${Math.round(x / 20) + i},${Math.round(z / 20) + j}`) || []) if (Math.hypot(px - x, pz - z) < w * .3 + pad) return true; return false; };
const treePts = [];
for (const r of data.roads) {
  const main = !!MAIN[r.t], step = main ? 13 : 24, p = mkPath(r.p.map(q => [q[0], q[1]]));
  for (let s = 4; s < p.len; s += step + rnd() * step) {
    if (rnd() < (main ? .3 : .5)) continue;
    const side = rnd() < .5 ? 1 : -1, a = onPath(p, s, side * (r.w / 2 + (main ? 2.6 : 1.6)));
    if (nearCam(a.x, a.z, 3.4)) continue;   /* keep the camera's lane clear: these trees are never planted, nothing pops */
    treePts.push([a.x, a.z, main ? 2.8 + rnd() * 1.5 : 2.0 + rnd() * 1.3]);
  }
}
{ const inPoly = (x, z, pts) => { let c = false; for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) { const [xi, zi] = pts[i], [xj, zj] = pts[j]; if ((zi > z) !== (zj > z) && x < (xj - xi) * (z - zi) / (zj - zi) + xi) c = !c; } return c; };
  for (let n = 0; n < 9000 && treePts.length < 9000; n++) {   /* courtyard and plot trees: the Hyderabad canopy between buildings */
    const q = rnd() * camP.len, a = camP.at(q), r = 40 + rnd() * 520, ang = rnd() * 6.283, x = a.x + Math.cos(ang) * r, z = a.z + Math.sin(ang) * r;
    if (nearCam(x, z, 9)) continue; let bad = false;
    for (let i = -1; i <= 1 && !bad; i++) for (let j = -1; j <= 1 && !bad; j++) for (const b of bGrid.get(`${Math.round(x / 25) + i},${Math.round(z / 25) + j}`) || []) if (inPoly(x, z, b.p)) { bad = true; break; }
    if (!bad) treePts.push([x, z, 2.2 + rnd() * 2.2]);
  } }
const crownG = new THREE.IcosahedronGeometry(1, 2), trunkG = new THREE.CylinderGeometry(.18, .28, 1, 6);
{ const p = crownG.attributes.position; for (let i = 0; i < p.count; i++) { const v = new THREE.Vector3().fromBufferAttribute(p, i), n = 1 + .13 * Math.sin(v.x * 7.1 + v.y * 3.3) * Math.cos(v.z * 5.7 - v.y * 2.1); p.setXYZ(i, v.x * n, v.y * n, v.z * n); } crownG.computeVertexNormals(); }
const LUMPS = 4;
const crowns = new THREE.InstancedMesh(crownG, new THREE.MeshStandardMaterial({ roughness: .95 }), treePts.length * LUMPS);
const trunks = new THREE.InstancedMesh(trunkG, new THREE.MeshStandardMaterial({ color: '#5b4636', roughness: .9 }), treePts.length);
const TG = ['#4e6e3a', '#5a7a41', '#466633', '#66844b', '#3f5c30', '#6f8a4f', '#53723c'].map(C), mtx = new THREE.Matrix4();
treePts.forEach(([x, z, r], i) => {
  const th = r * 1.15; trunks.setMatrixAt(i, mtx.compose(new THREE.Vector3(x, th / 2, z), new THREE.Quaternion(), new THREE.Vector3(1, th, 1)));
  const base = pick(TG);
  for (let k = 0; k < LUMPS; k++) {   /* a canopy of several lumps, wider than tall, not a ball */
    const a = k / LUMPS * 6.28 + rnd(), rr = k ? r * (.45 + rnd() * .2) : r * .75, d = k ? r * .55 : 0;
    crowns.setMatrixAt(i * LUMPS + k, mtx.compose(new THREE.Vector3(x + Math.cos(a) * d, th + r * (.55 + rnd() * .3) + (k ? 0 : r * .25), z + Math.sin(a) * d), new THREE.Quaternion().setFromEuler(new THREE.Euler(rnd(), rnd() * 3, 0)), new THREE.Vector3(rr * 1.25, rr * .7, rr * 1.15)));
    crowns.setColorAt(i * LUMPS + k, base.clone().offsetHSL((rnd() - .5) * .03, (rnd() - .5) * .1, (rnd() - .5) * .08));
  }
});
crowns.castShadow = trunks.castShadow = true; const treeGroup = new THREE.Group(); treeGroup.add(crowns, trunks); scene.add(treeGroup);

/* ---------- metro viaduct (Hyderabad Metro, OSM railway=subway; elevated here) ---------- */
const viaGroup = new THREE.Group(); scene.add(viaGroup);
const viaMat = new THREE.MeshStandardMaterial({ color: '#cfc9bd', roughness: .85, transparent: true, opacity: 1 }), viaParts = [];
const kept = [];
for (const line of data.rails) {
  const mid = line[(line.length / 2) | 0]; if (kept.some(k => k.some(q => Math.hypot(q[0] - mid[0], q[1] - mid[1]) < 14))) continue; kept.push(line);
  const p = mkPath(line);
  for (let s = 0; s < p.len - 1; s += 12) {
    const a = p.at(s), e = Math.min(12, p.len - s), ang = Math.atan2(a.dx, a.dz);
    const beam = new THREE.BoxGeometry(8.6, 1.7, e + .4); beam.applyMatrix4(new THREE.Matrix4().compose(new THREE.Vector3(a.x + a.dx * e / 2, 12.2, a.z + a.dz * e / 2), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, ang, 0)), new THREE.Vector3(1, 1, 1))); viaParts.push(beam);
    const par = new THREE.BoxGeometry(.3, 1.1, e + .4); for (const sd of [-4.15, 4.15]) { const g = par.clone(); g.applyMatrix4(new THREE.Matrix4().compose(new THREE.Vector3(a.x + a.dx * e / 2 + a.dz * sd, 13.6, a.z + a.dz * e / 2 - a.dx * sd), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, ang, 0)), new THREE.Vector3(1, 1, 1))); viaParts.push(g); }
    if (Math.round(s / 12) % 3 === 0) {
      const col = new THREE.CylinderGeometry(1.1, 1.1, 11.4, 14); col.translate(a.x, 5.7, a.z); viaParts.push(col);
      const cap = new THREE.BoxGeometry(5.6, 1.2, 2.4); cap.applyMatrix4(new THREE.Matrix4().compose(new THREE.Vector3(a.x, 11, a.z), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, ang, 0)), new THREE.Vector3(1, 1, 1))); viaParts.push(cap);
    }
  }
}
function mergeGeos(list) { let n = 0; const G = list.map(g => g.index ? g.toNonIndexed() : g); for (const g of G) n += g.attributes.position.count;
  const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3); let o = 0; for (const g of G) { pos.set(g.attributes.position.array, o * 3); nor.set(g.attributes.normal.array, o * 3); o += g.attributes.position.count; }
  const r = new THREE.BufferGeometry(); r.setAttribute('position', new THREE.BufferAttribute(pos, 3)); r.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); return r; }
const via = new THREE.Mesh(mergeGeos(viaParts), viaMat); via.castShadow = via.receiveShadow = true; viaGroup.add(via);

/* ---------- signals, poles, wires ---------- */
const furn = new THREE.Group(); scene.add(furn);
const poleMat = new THREE.MeshStandardMaterial({ color: '#3a3d42', roughness: .6 }), headMat = new THREE.MeshStandardMaterial({ color: '#16181b', roughness: .5 });
const lampOn = { r: new THREE.MeshBasicMaterial({ color: '#ff3b30' }), g: new THREE.MeshBasicMaterial({ color: '#30d158' }) }, lampOff = new THREE.MeshStandardMaterial({ color: '#2a2c2f' });
for (const [sx, sz] of data.signals) {
  let best = 0, bd = 1e9; for (let s = 0; s < camP.len; s += 4) { const a = camP.at(s), d = Math.hypot(a.x - sx, a.z - sz); if (d < bd) { bd = d; best = s; } }
  const s0 = Math.max(0, best - 20), a = camP.at(s0), inJam = s0 > LR - 30, off = a.w / 2 + 1.2;
  const g = new THREE.Group(); g.position.set(a.x + a.dz * off, 0, a.z - a.dx * off); g.rotation.y = Math.atan2(-a.dx, -a.dz);   /* faces oncoming (our) traffic */
  const pole = new THREE.Mesh(new THREE.CylinderGeometry(.12, .14, 6.2, 8), poleMat); pole.position.y = 3.1; g.add(pole);
  const arm = new THREE.Mesh(new THREE.BoxGeometry(Math.min(a.w * .7, 7), .14, .14), poleMat); arm.position.set(Math.min(a.w * .7, 7) / 2, 6, 0); g.add(arm);  /* local +x → toward the road (right of facing) */
  for (const hx of [Math.min(a.w * .55, 5.5), .0]) {
    const head = new THREE.Mesh(new THREE.BoxGeometry(.45, 1.35, .4), headMat); head.position.set(hx, hx ? 5.3 : 3.6, 0); g.add(head);
    ['r', 'y', 'g'].forEach((c, k) => { const on = (inJam && c === 'r') || (!inJam && c === 'g'); const l = new THREE.Mesh(new THREE.SphereGeometry(.14, 10, 8), on ? lampOn[c] : lampOff); l.position.set(hx, (hx ? 5.3 : 3.6) + .42 - k * .42, .21); g.add(l); });
  }
  g.traverse(o => o.castShadow = true); furn.add(g);
}
/* electric poles + sagging wires along Sandeep's colony lanes (first 700 m of the route) */
{ const wireMat = new THREE.LineBasicMaterial({ color: '#2b2b2b' }); let prev = null;
  for (let s = 8; s < 700; s += 34) {
    const a = onPath(routeP, s, -(routeP.at(s).w / 2 + .8)); const p = new THREE.Mesh(new THREE.CylinderGeometry(.11, .16, 8, 6), new THREE.MeshStandardMaterial({ color: '#bdb7aa' })); p.position.set(a.x, 4, a.z); p.castShadow = true; furn.add(p);
    const top = new THREE.Vector3(a.x, 7.6, a.z);
    if (prev) for (const dy of [0, -.5]) { const pts = []; for (let k = 0; k <= 12; k++) { const u = k / 12; pts.push(new THREE.Vector3(lerp(prev.x, top.x, u), prev.y + dy - Math.sin(u * Math.PI) * .7, lerp(prev.z, top.z, u))); } furn.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), wireMat)); }
    prev = top;
  } }

/* ---------- vehicles ---------- */
const carShape = pts => { const sh = new THREE.Shape(); pts.forEach(([x, y], i) => i ? sh.lineTo(x, y) : sh.moveTo(x, y)); sh.closePath(); return sh; };
const extr = (pts, w, bev = .06) => { const g = new THREE.ExtrudeGeometry(carShape(pts), { depth: w, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 2, curveSegments: 4 }); g.translate(0, 0, -w / 2); g.rotateY(-Math.PI / 2); g.computeVertexNormals(); return g; };
const CARG = { body: extr([[-2.0, .3], [-2.04, .62], [-1.96, .88], [-1.62, .96], [1.0, .96], [1.82, .84], [2.02, .68], [2.0, .34], [1.6, .28], [-1.6, .28]], 1.64),
  cabin: extr([[-1.6, .94], [-1.08, 1.4], [.32, 1.44], [1.0, .94]], 1.46, .05), roof: extr([[-1.0, 1.4], [.28, 1.43], [.3, 1.47], [-1.0, 1.45]], 1.36, .03) };
const VG = { box: new THREE.BoxGeometry(1, 1, 1), sph: new THREE.SphereGeometry(1, 10, 8), whl: new THREE.CylinderGeometry(.5, .5, 1, 14).rotateZ(Math.PI / 2) };
const vm = {}; const mat = (c, o = {}) => vm[c + JSON.stringify(o)] || (vm[c + JSON.stringify(o)] = new THREE.MeshStandardMaterial({ color: c, roughness: .45, metalness: .15, ...o }));
const glass = new THREE.MeshStandardMaterial({ color: '#3a4652', roughness: .08, metalness: .7 }), dark = mat('#17181a', { roughness: .8 });
const shadowTex = (() => { const [c, x] = cv(64, 64); const g = x.createRadialGradient(32, 32, 4, 32, 32, 32); g.addColorStop(0, 'rgba(0,0,0,.55)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return tex(c, false); })();
const shadowMat = new THREE.MeshBasicMaterial({ map: shadowTex, transparent: true, depthWrite: false });
const part = (g, m, sx, sy, sz, x, y, z) => { const o = new THREE.Mesh(VG[g], m); o.scale.set(sx, sy, sz); o.position.set(x, y, z); return o; };
function vehicle(type) {
  const g = new THREE.Group(); let len = 4.2, wid = 1.8;
  if (type === 'car') {
    const col = pick(['#f4f4f2', '#f4f4f2', '#c9ccd0', '#8a8f96', '#b3201f', '#25456e', '#2c2d30', '#e9e3d6']);
    const M = (geo, m) => new THREE.Mesh(geo, m);
    g.add(M(CARG.body, mat(col, { roughness: .3, metalness: .35 })), M(CARG.cabin, glass), M(CARG.roof, mat(col, { roughness: .3, metalness: .35 })),
      ...[[-.86, 1.3], [.86, 1.3], [-.86, -1.3], [.86, -1.3]].map(([x, z]) => part('box', mat('#b9bec4', { metalness: .6, roughness: .3 }), .02, .34, .34, x * 1.13, .32, z)),
      ...[-.62, .62].map(x => part('box', mat('#fff6d8', { emissive: '#fff1c4', emissiveIntensity: .6 }), .34, .12, .05, x, .74, 2.06)), ...[-.66, .66].map(x => part('box', mat('#b0101a', { emissive: '#ff2a2a', emissiveIntensity: 1.2 }), .3, .12, .05, x, .8, -2.06)),
      ...[[-.82, 1.3], [.82, 1.3], [-.82, -1.3], [.82, -1.3]].map(([x, z]) => part('whl', dark, .64, .64, .24, x, .32, z)));
  } else if (type === 'auto') {
    len = 2.7; wid = 1.35;
    g.add(part('box', mat('#2f7d32'), 1.3, .5, 2.4, 0, .55, 0), part('box', mat('#f2c230'), 1.2, .72, .55, 0, .95, 1.0), part('box', glass, 1.05, .55, .05, 0, 1.55, 1.12),
      part('box', mat('#141414', { roughness: .9 }), 1.36, .12, 2.1, 0, 1.86, -.1), part('box', mat('#f2c230'), 1.3, .95, .08, 0, 1.3, -1.18), part('box', dark, .06, 1.1, .06, .62, 1.3, 1.05), part('box', dark, .06, 1.1, .06, -.62, 1.3, 1.05),
      part('box', mat('#b0101a', { emissive: '#ff2a2a', emissiveIntensity: 1.2 }), .9, .1, .05, 0, .7, -1.23),
      ...[[0, .95], [-.6, -.8], [.6, -.8]].map(([x, z]) => part('whl', dark, .44, .44, .16, x, .22, z)), part('sph', mat('#141414', { roughness: .9 }), .7, .18, 1.05, 0, 1.9, -.1));
  } else if (type === 'bus') {
    len = 11.5; wid = 2.6;
    g.add(part('box', mat('#b5282e'), 2.55, 1.3, 11.4, 0, 1.0, 0), part('box', mat('#efe6d2'), 2.55, 1.35, 11.4, 0, 2.3, 0), part('box', glass, 2.58, .78, 10.8, 0, 2.2, 0), part('box', mat('#efe6d2'), 2.4, .12, 11, 0, 3.02, 0),
      part('box', glass, 2.3, 1.0, .05, 0, 2.1, 5.71), part('box', mat('#b0101a', { emissive: '#ff2a2a', emissiveIntensity: 1.4 }), 2.2, .14, .05, 0, .95, -5.71),
      part('box', mat('#ffb224', { emissive: '#ffb224', emissiveIntensity: .8 }), 1.6, .22, .04, 0, 2.82, 5.72),
      ...[[-1.15, 3.8], [1.15, 3.8], [-1.15, -3.2], [1.15, -3.2], [-1.15, -4.4], [1.15, -4.4]].map(([x, z]) => part('whl', dark, 1.0, 1.0, .3, x, .5, z)));
  } else {   /* motorcycle + rider */
    len = 1.9; wid = .7;
    const shirt = pick(['#2f5d8a', '#c0392b', '#ecf0f1', '#27ae60', '#8e44ad', '#f39c12', '#34495e']);
    g.add(part('whl', dark, .62, .62, .1, 0, .31, .68), part('whl', dark, .62, .62, .1, 0, .31, -.68), part('box', mat('#9aa0a6', { metalness: .6 }), .7, .04, .04, 0, 1.05, .55),
      part('box', dark, .3, .36, 1.3, 0, .62, 0), part('box', mat('#3a3d42'), .36, .25, .7, 0, .8, .25), part('box', mat(shirt, { roughness: .9 }), .46, .62, .3, 0, 1.28, -.05),
      part('sph', mat(pick(['#111', '#c62828', '#f5f5f5', '#1565c0'])), .19, .2, .21, 0, 1.78, -.02), part('box', mat('#b0101a', { emissive: '#ff2a2a', emissiveIntensity: 1.2 }), .14, .08, .05, 0, .75, -.92));
    if (rnd() < .35) g.add(part('box', mat(pick(['#e84393', '#fdcb6e', '#6c5ce7', '#00b894']), { roughness: .9 }), .44, .58, .28, 0, 1.25, -.45), part('sph', mat('#2d2219'), .15, .16, .16, 0, 1.68, -.45));
  }
  const sh = new THREE.Mesh(new THREE.PlaneGeometry(wid * 1.5, len * 1.25), shadowMat); sh.rotation.x = -Math.PI / 2; sh.position.y = .03; sh.renderOrder = 4; g.add(sh);
  if (type === 'bus') g.traverse(o => { if (o.isMesh && o !== sh) o.castShadow = true; });
  g.userData = { len, type }; return g;
}
const vehGroup = new THREE.Group(); scene.add(vehGroup);
const vehicles = [];
/* the jam: SE carriageway of the Mumbai Highway towards Ameerpet, 3 lanes, queue from 40 m into the jam stretch */
const LANES = [3.6, 0, -3.6];
const S_MERGE = (() => { for (let s = 0; s < LR; s += 2) if (Math.abs(camP.at(s).w - 12.1) < .2) return s; return LR - 200; })();
const QS = S_MERGE + 38, Q0 = QS - LR;   /* queue tail 38 m after Sandeep's route joins the highway */
const S_FRONT = (() => { let best = null; for (const [x, z] of data.signals) { for (let q = QS + 250; q < camP.len; q += 4) { const a = camP.at(q); if (Math.hypot(a.x - x, a.z - z) < 25) { if (!best || q < best) best = q; break; } } } return best || QS + 600; })();
const QEND = S_FRONT - 14 - LR;   /* the queue reaches the junction, where the accident is */
const crawl = t => t * 2.2;   /* 8 km/h, illustrative */
for (let li = 0; li < 3; li++) {
  let s = Q0 + rnd() * 3 + li * 1.7;
  while (s < QEND) {
    const ty = li === 0 && rnd() < .18 ? 'bus' : (rnd() < .5 ? 'car' : rnd() < .5 ? 'auto' : 'bike');
    const v = vehicle(ty); vehGroup.add(v);
    const lat = ty === 'bike' ? LANES[li] + (rnd() - .5) * 1.6 : LANES[li] + (rnd() - .5) * .5;
    vehicles.push({ g: v, path: camP, s0: LR + s + v.userData.len / 2, off: lat, jam: true, lane: li, ph: rnd() * 6, type: ty });
    if (ty === 'bike' && rnd() < .5) { const v2 = vehicle('bike'); vehGroup.add(v2); vehicles.push({ g: v2, path: camP, s0: LR + s + .6, off: lat + (lat > LANES[li] ? -1.1 : 1.1), jam: true, lane: li, ph: rnd() * 6, type: 'bike' }); }
    s += v.userData.len + 1.1 + rnd() * 1.6;
  }
}
/* moving traffic: other main roads near the route + the opposite carriageway; light traffic in Sandeep's lane */
const nearRoute = (x, z) => { for (let s = 0; s < camP.len; s += 25) { const a = camP.at(s); if (Math.abs(a.x - x) + Math.abs(a.z - z) < 900) return true; } return false; };
const onJam = (x, z) => { for (let s = QS - 60; s < LR + QEND + 400; s += 6) { const a = camP.at(s); if (Math.hypot(a.x - x, a.z - z) < 9) return true; } return false; };
const routeRoad = r => { let n = 0; for (const p of r.p) { let near = false; for (let s = 0; s < LR; s += 8) { const a = camP.at(s); if (Math.abs(a.x - p[0]) + Math.abs(a.z - p[1]) < 7) { near = true; break; } } if (near) n++; } return n > r.p.length * .5; };
for (const r of data.roads) {
  if (!(r.t === 'trunk' || r.t === 'secondary' || r.t === 'primary' || r.t === 'tertiary')) continue;
  const p = mkPath(r.p); if (p.len < 30 || (r.t !== 'trunk' && routeRoad(r))) continue;   /* nothing drives in the camera's own lane */
  const mid = p.at(p.len / 2); if (!nearRoute(mid.x, mid.z)) continue;
  const n = Math.round(p.len / (r.t === 'tertiary' ? 70 : 38) * (.6 + rnd() * .5));
  for (let k = 0; k < n; k++) {
    const s0 = rnd() * p.len, a = p.at(s0); if (r.t === 'trunk' && onJam(a.x, a.z)) continue;
    const ty = rnd() < .42 ? 'car' : rnd() < .45 ? 'bike' : rnd() < .7 ? 'auto' : 'bus', v = vehicle(ty); vehGroup.add(v);
    const dir = r.o ? 1 : (rnd() < .5 ? 1 : -1), off = r.o ? (rnd() - .5) * (r.w - 3) : r.w / 4 + (rnd() - .5);
    vehicles.push({ g: v, path: p, s0, off, dir, v: r.t === 'trunk' ? 11.1 : (ty === 'bus' ? 9 : 11) + rnd() * 3, jam: false, type: ty, loop: true });
  }
}
/* a few in Sandeep's own lanes ahead of the camera, parked bikes at the start */
for (let k = 0; k < 40; k++) {   /* oncoming traffic on the two-way stretches of Sandeep's route */
  const s0 = 20 + rnd() * (S_MERGE - 60), w = camP.at(s0).w; if (Math.abs(w - 7.15) < .2 || Math.abs(w - 12.1) < .2) continue;
  const ty = pick(['car', 'bike', 'bike', 'auto', 'car']), v = vehicle(ty); vehGroup.add(v); vehicles.push({ g: v, path: camP, s0, off: w * .28, dir: -1, v: 7 + rnd() * 3, jam: false, type: ty }); }
for (let k = 0; k < 7; k++) { const v = vehicle('bike'); vehGroup.add(v); const s = 14 + k * 7 + rnd() * 3, a = onPath(routeP, s, -(routeP.at(s).w / 2 + .3)); v.position.set(a.x, 0, a.z); v.rotation.y = Math.atan2(a.dz, -a.dx) + (rnd() - .5) * .3; vehicles.push({ g: v, parked: true, type: 'bike' }); }
function placeVeh(o, t) {
  if (o.parked) return;
  let s, off = o.off;
  if (o.jam) s = o.crash ? o.s0 : Math.min(o.s0 + crawl(t) + .3 * Math.sin(t * .7 + o.ph), o.sMax || 1e9);
  else { s = o.s0 + o.dir * o.v * t; if (o.loop) s = ((s % o.path.len) + o.path.len) % o.path.len; }
  const a = onPath(o.path, s, o.dir === -1 ? -off : off); o.g.position.set(a.x, 0, a.z);
  o.g.rotation.y = Math.atan2(a.dx * (o.dir || 1), a.dz * (o.dir || 1)); o.s = s; o.cur = a;
}

/* ---------- the accident at the head of the queue (reports help too) ---------- */
const S_CRASH = S_FRONT - 10;
{ const lane0 = vehicles.filter(v => v.jam && v.lane === 0).sort((a, b) => b.s0 - a.s0); let lim = S_CRASH - 7;
  for (const o of lane0) { o.sMax = lim; lim -= o.g.userData.len + 1.0; } }
const crashCars = [];
for (const [off, rot, ds] of [[3.4, .45, 0], [1.4, -.3, 4.2]]) {
  const v = vehicle('car'); vehGroup.add(v); const o = { g: v, path: camP, s0: S_CRASH + ds, off, jam: true, crash: true, lane: -1, ph: 0, type: 'car', rot };
  vehicles.push(o); crashCars.push(o);
}
/* ---------- the car we look inside: see-through roof, a phone on the dashboard ---------- */
const tCar = (() => { const c = vehicles.filter(v => v.jam && v.lane === 1 && v.type === 'car' && !v.crash); const mid = (QS + S_FRONT) / 2 - 60; return c.sort((a, b) => Math.abs(a.s0 - mid) - Math.abs(b.s0 - mid))[0]; })();
const seeThrough = [];
tCar.g.traverse(o => { if (o.isMesh && (o.geometry === CARG.cabin || o.geometry === CARG.roof)) { o.material = o.material.clone(); o.material.transparent = true; seeThrough.push(o); } });
const phoneScreenMat = new THREE.MeshBasicMaterial({ color: '#7fb2ff', toneMapped: false });
{ const g = tCar.g, seat = mat('#2b2724', { roughness: .9 });
  g.add(part('box', seat, .55, .5, .6, .42, .75, -.25), part('box', seat, .55, .5, .6, -.42, .75, -.25), part('box', mat('#1f1d1c', { roughness: .8 }), 1.5, .25, .45, 0, .98, .62));
  const ph = new THREE.Group(); ph.position.set(.2, 1.3, .45); ph.rotation.x = -1.25; ph.scale.setScalar(2.4);
  ph.add(part('box', mat('#111'), .16, .3, .02, 0, 0, 0)); const sc = new THREE.Mesh(new THREE.PlaneGeometry(.14, .27), phoneScreenMat); sc.position.z = .012; ph.add(sc); g.add(ph); tCar.phone = ph; }

/* ---------- simulation time: during the speed demonstration 10 s of travel play in DEMO seconds ---------- */
const D0 = B.S3u - .15, D1 = Math.max(B.S3n + .9, D0 + 2.6), WARP = 10 / (D1 - D0);
const simT = t => t + (WARP - 1) * (cl(t, D0, D1) - D0);
/* the free-flowing car on the opposite carriageway for the demonstration */
const RIGHT_OFF = (() => { const a = camP.at(tCar.s0), rx = -a.dz, rz = a.dx; let best = 14;
  for (const r of data.roads) { if (r.t !== 'trunk') continue; for (let i = 1; i < r.p.length; i++) { const [px, pz] = r.p[i], lat = (px - a.x) * rx + (pz - a.z) * rz, lon = (px - a.x) * a.dx + (pz - a.z) * a.dz;
    const hx = r.p[i][0] - r.p[i - 1][0], hz = r.p[i][1] - r.p[i - 1][1]; if (lat > 6 && lat < 30 && Math.abs(lon) < 60 && hx * a.dx + hz * a.dz < 0 && lat < best + 8) best = Math.min(best === 14 ? lat : best, lat); } }
  return best; })();
const freeCar = (() => { const v = vehicle('car'); vehGroup.add(v); const sAt = tCar.s0 + crawl(simT(D0)) + 58; const o = { g: v, path: camP, s0: 0, off: RIGHT_OFF + 1.8, dir: -1, v: 11.1, jam: false, type: 'car', demo: true };
  o.s0 = sAt + 11.1 * simT(D0); vehicles.push(o); return o; })();   /* placed so that at D0 it is 58 m ahead of the tracked car, driving towards it */

/* ---------- camera ---------- */
const cam = new THREE.PerspectiveCamera(50, W / H, .3, 40000);
const qLook = (pos, tgt, up) => new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().lookAt(pos, tgt, up));
const UPY = new THREE.Vector3(0, 1, 0), NORTH = new THREE.Vector3(0, 0, -1);
const laneOff = s => { let o = 0; for (let k = -2; k <= 2; k++) o += Math.min(camP.at(s + k * 6).w * .3, 3.6); return o / 5; };
const smoothPt = (s, wnd) => { let x = 0, z = 0; for (let k = -3; k <= 3; k++) { const a = onPath(camP, s + k * wnd / 3, laneOff(s + k * wnd / 3)); x += a.x; z += a.z; } return [x / 7, z / 7]; };
/* aerial pose: above (cx,cz) at height h, the road direction (dx,dz) pointing up the screen; tilt leans the camera back */
function aerial(cx, cz, h, dx, dz, tilt = 0, fov = 50) { const pos = new THREE.Vector3(cx - dx * h * tilt, h, cz - dz * h * tilt); return { pos, q: qLook(pos, new THREE.Vector3(cx, 0, cz), new THREE.Vector3(dx, 0, dz)), fov }; }
const blend = (A, Bp, k) => ({ pos: A.pos.clone().lerp(Bp.pos, k), q: A.q.clone().slerp(Bp.q, k), fov: lerp(A.fov, Bp.fov, k) });
const HOME = data.home, qMid = camP.at((QS + S_FRONT) / 2);
const OV = (() => { const dx = qMid.x - HOME[0], dz = qMid.z - HOME[1], L = Math.hypot(dx, dz); return { cx: (HOME[0] + qMid.x) / 2, cz: (HOME[1] + qMid.z) / 2, dx: dx / L, dz: dz / L, L }; })();
const OV_H = OV.L * 1.6 / (2 * Math.tan(25 * Math.PI / 180));
const MAPC = (() => { let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; for (let q = 0; q < S_FRONT + 40; q += 10) { const a = camP.at(q); x0 = Math.min(x0, a.x); x1 = Math.max(x1, a.x); z0 = Math.min(z0, a.z); z1 = Math.max(z1, a.z); } return { x: (x0 + x1) / 2, z: (z0 + z1) / 2, w: x1 - x0, h: z1 - z0 }; })();
const MAP_FOV = 20, MAP_H = Math.max(MAPC.h * 1.35, MAPC.w * 1.45 * H / W) / (2 * Math.tan(MAP_FOV / 2 * Math.PI / 180));
const carPos = (o, t) => { placeVeh(o, simT(t)); return o.cur; };
function revealPose(t) {   /* "There it is!": top-down over the queue, rising to show its whole length up to the junction */
  const k = win(t, B.V2, B.A + .6), s = lerp((QS + S_FRONT) / 2 - 40, (QS + S_FRONT) / 2 + 30, k), a = onPath(camP, s, -1.5);
  return aerial(a.x, a.z, lerp(140, 320, sm(k)), a.dx, a.dz, .1);
}
function poseAt(t) {
  if (t < B.D) {   /* overhead: Sandeep's lane at the bottom, the jam 2 km up the screen */
    const k = win(t, 0, B.D); return aerial(OV.cx, OV.cz, OV_H * lerp(1.0, .9, k), OV.dx, OV.dz, .22, 50);
  }
  if (t < B.V2) {   /* one driver's-eye shot: the main road towards the highway, traffic getting louder */
    const s = S_MERGE - 30 - 20 * (B.V2 - t), [x, z] = smoothPt(s, 4), [tx, tz] = smoothPt(s + 16, 7);
    const pos = new THREE.Vector3(x, 1.25, z); return { pos, q: qLook(pos, new THREE.Vector3(tx, 1.0, tz), UPY), fov: 56 };
  }
  if (t < B.A + .6) return revealPose(t);
  const c = carPos(tCar, t);
  const inCar = aerial(c.x + c.dx * .35, c.z + c.dz * .35, 5.6, c.dx, c.dz, .3, 50);
  if (t < B.S1) return blend(revealPose(B.A + .6), inCar, sm(win(t, B.A + .6, B.Aph + .1) ** .7));
  if (t < B.S2) return blend(inCar, aerial(c.x, c.z, 34, c.dx, c.dz, .25), win(t, B.S1, B.S2));
  const midS = camP.at(c.s), lat = -RIGHT_OFF / 2 - 1;   /* frame both carriageways */
  const both = aerial(c.x - midS.dz * lat + c.dx * 26, c.z + midS.dx * lat + c.dz * 26, 150, c.dx, c.dz, .04);
  if (t < B.S3) return blend(aerial(c.x, c.z, 34, c.dx, c.dz, .25), aerial(c.x, c.z, 260, c.dx, c.dz, .12), win(t, B.S2, B.S2 + (B.S3 - B.S2) * .7));
  if (t < B.S4) return blend(aerial(c.x, c.z, 260, c.dx, c.dz, .12), both, win(t, B.S3, B.S3u - .1));
  /* the road turns red, then the city becomes the map (north up, the whole route) */
  const mapP = t > (B.P16 || 1e9) - .5 ? aerial(MAPC2.x, MAPC2.z, MAPC2.hgt * (1.08 - .12 * win(t, B.P16 - .5, B.Dmax)), 0, -1, 0, MAP_FOV) : t > (B.AL || 1e9) - .5 ? aerial(MAPC2.x, MAPC2.z, MAPC2.hgt * (1.04 - .06 * win(t, B.AL, B.ALend)), 0, -1, 0, MAP_FOV) : aerial(MAPC.x, MAPC.z, MAP_H * (1 - .14 * win(t, B.S4r + .8, B.end)), 0, -1, 0, MAP_FOV), k = win(t, B.S4 + 1.1, B.S4r);
  const lift = aerial(c.x, c.z, 420, c.dx, c.dz, .08);
  return blend(blend(both, lift, win(t, B.S4, B.S4 + 1.3)), mapP, sm(k));
}

/* ---------- sprites: dots, rings, phone icons, breadcrumbs ---------- */
function dotTex(col, ring = true) { const [c, x] = cv(64, 64); if (ring) { x.fillStyle = '#fff'; x.beginPath(); x.arc(32, 32, 30, 0, 7); x.fill(); } x.fillStyle = col; x.beginPath(); x.arc(32, 32, ring ? 22 : 30, 0, 7); x.fill(); return tex(c, false); }
function ringTex() { const [c, x] = cv(128, 128); x.strokeStyle = '#7fb2ff'; x.lineWidth = 7; x.beginPath(); x.arc(64, 64, 58, 0, 7); x.stroke(); return tex(c, false); }
function phoneTex() { const [c, x] = cv(64, 112); x.fillStyle = '#0b0d10'; x.beginPath(); x.roundRect(4, 4, 56, 104, 12); x.fill(); x.fillStyle = '#4c8dff'; x.beginPath(); x.roundRect(10, 12, 44, 86, 6); x.fill(); x.strokeStyle = '#fff'; x.lineWidth = 3; x.beginPath(); x.roundRect(4, 4, 56, 104, 12); x.stroke(); return tex(c, false); }
const SPR = (map, order = 20) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map, transparent: true, depthTest: false, sizeAttenuation: false, toneMapped: false })); s.renderOrder = order; s.visible = false; scene.add(s); return s; };
const dotB = dotTex('#4c8dff'), dotR = dotTex('#e8392e'), dotG = dotTex('#35c46a'), ringT = ringTex(), phT = phoneTex(), crumbR = dotTex('#ff5a4a', false), crumbG = dotTex('#3fd16b', false);
const meDot = SPR(dotB, 30), myDot = SPR(dotB, 31), rings = [0, 1, 2].map(() => SPR(ringT, 29));
const others = vehicles.filter(v => !v.parked && !v.crash && v !== tCar && !v.demo).map(o => ({ o, dot: SPR(o.jam ? dotR : dotG, 21), ph: SPR(phT, 22) }));
const crumbs = { jam: [], free: [] }; for (let k = 0; k <= 10; k++) { crumbs.jam.push(SPR(crumbR, 23)); crumbs.free.push(SPR(crumbG, 23)); }
const demoHalo = { jam: SPR(dotTex('rgba(255,90,74,.35)', false), 19), free: SPR(dotTex('rgba(63,209,107,.35)', false), 19) };
const hazard = SPR((() => { const [c, x] = cv(128, 120); x.fillStyle = '#ffb224'; x.beginPath(); x.moveTo(64, 6); x.lineTo(122, 112); x.lineTo(6, 112); x.closePath(); x.fill(); x.fillStyle = '#111'; x.font = "900 70px 'Archivo Black'"; x.textAlign = 'center'; x.fillText('!', 64, 100); return tex(c, false); })(), 32);
const closure = SPR((() => { const [c, x] = cv(120, 120); x.fillStyle = '#e8392e'; x.beginPath(); x.arc(60, 60, 56, 0, 7); x.fill(); x.fillStyle = '#fff'; x.fillRect(22, 50, 76, 20); return tex(c, false); })(), 32);
const MAPC0 = (() => { let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; for (let q = 0; q < S_FRONT + 40; q += 10) { const a = camP.at(q); x0 = Math.min(x0, a.x); x1 = Math.max(x1, a.x); z0 = Math.min(z0, a.z); z1 = Math.max(z1, a.z); } return { x: (x0 + x1) / 2, z: (z0 + z1) / 2 }; })();
const CLOSE_PT = (() => { /* a side street ~220 m to the left of the junction, for the illustrative closure report */
  const f = camP.at(S_FRONT), L0 = Math.hypot(MAPC0.x - f.x, MAPC0.z - f.z), tx = f.x - 300, tz = f.z + 330; let best = null;
  for (const r of data.roads) { if (r.t !== 'residential' && r.t !== 'tertiary') continue; for (const p of r.p) { const d = Math.hypot(p[0] - tx, p[1] - tz); if (!best || d < best.d) best = { d, x: p[0], z: p[1] }; } } return best; })();

/* ---------- map layer: the road turns red; speed colours; Sandeep's route ---------- */
const mapGroup = new THREE.Group(); scene.add(mapGroup);
const rib = col => new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0, depthWrite: false, toneMapped: false, side: THREE.DoubleSide });
const lineOn = (from, to, off = 0, step = 4) => { const pts = []; for (let q = from; q <= to; q += step) { const a = onPath(camP, q, off); pts.push([a.x, a.z]); } return pts; };
const redPts = lineOn(QS - 20, S_FRONT + 6, 0, 3), redA = acc(); ribbon(redA, redPts, 11, .45);
const redM = new THREE.Mesh(accGeo(redA), rib('#e8392e')); redM.renderOrder = 11; const redCount = redM.geometry.attributes.position.count;
const red2A = acc(); ribbon(red2A, redPts, 44, .5); const red2M = new THREE.Mesh(accGeo(red2A), rib('#e8392e')); red2M.renderOrder = 12;   /* map-scale width */
const greenA = acc(); for (const r of data.roads) if ((r.t === 'trunk' || r.t === 'secondary' || r.t === 'primary') && !onJam(...r.p[(r.p.length / 2) | 0])) ribbon(greenA, r.p, Math.max(r.w * .9, 9), .4);
const greenM = new THREE.Mesh(accGeo(greenA), rib('#35c46a')); greenM.renderOrder = 10;
const green2A = acc(); for (const r of data.roads) if ((r.t === 'trunk' || r.t === 'secondary' || r.t === 'primary') && !onJam(...r.p[(r.p.length / 2) | 0])) ribbon(green2A, r.p, 20, .42);
const green2M = new THREE.Mesh(accGeo(green2A), rib('#35c46a')); green2M.renderOrder = 10;
const oraA = acc(); ribbon(oraA, lineOn(QS - 210, QS - 15, 0, 5), 40, .55); const oraM = new THREE.Mesh(accGeo(oraA), rib('#ff9a2e')); oraM.renderOrder = 13;
const routePts = lineOn(0, QS - 200, 0, 5), blueA = acc(); ribbon(blueA, routePts, 26, .6); const blueM = new THREE.Mesh(accGeo(blueA), rib('#4c8dff')); blueM.renderOrder = 14;
const blueCount = blueM.geometry.attributes.position.count;
/* overhead: the route line drawn from Sandeep's lane to the jam (blue, then red) */
const ovBlueA = acc(); ribbon(ovBlueA, lineOn(0, QS - 20, 0, 5), 30, 2); const ovBlue = new THREE.Mesh(accGeo(ovBlueA), rib('#4c8dff')); ovBlue.renderOrder = 15; ovBlue.material.depthTest = false;
const ovRedA = acc(); ribbon(ovRedA, lineOn(QS - 20, S_FRONT, 0, 5), 34, 2.1); const ovRed = new THREE.Mesh(accGeo(ovRedA), rib('#ff4b3e')); ovRed.renderOrder = 16; ovRed.material.depthTest = false;
const ovBlueN = ovBlue.geometry.attributes.position.count, ovRedN = ovRed.geometry.attributes.position.count;
mapGroup.add(greenM, green2M, redM, red2M, oraM, blueM, ovBlue, ovRed);
/* line 14: the stranger's new way (real alternative route), drawn from his dot */
const altPts = ALT.alt.map(p => [p[0], p[1]]), altA = acc(); ribbon(altA, altPts, 30, .7); const altM = new THREE.Mesh(accGeo(altA), rib('#4c8dff')); altM.renderOrder = 15; mapGroup.add(altM);
const altCount = altM.geometry.attributes.position.count, altP = mkPath(altPts);
const MAPC2 = (() => { let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; const add = (x, z) => { x0 = Math.min(x0, x); x1 = Math.max(x1, x); z0 = Math.min(z0, z); z1 = Math.max(z1, z); };
  altPts.forEach(p => add(p[0], p[1])); for (let q = 0; q < S_FRONT + 40; q += 10) { const a = camP.at(q); add(a.x, a.z); }
  return { x: (x0 + x1) / 2, z: (z0 + z1) / 2, hgt: Math.max((z1 - z0) * 1.3, (x1 - x0) * 1.35 * H / W) / (2 * Math.tan(MAP_FOV / 2 * Math.PI / 180)) }; })();

/* ---------- DOM ---------- */
const TF = LANG === 'te' ? "'WhyTelugu'" : "'Archivo Black'", MF = "'Space Mono'", TFW = LANG === 'te' ? '900 ' : '';
const X = LANG === 'te'
  ? { you: 'ఇంకో డ్రైవర్', jam: 'ట్రాఫిక్ జామ్', km: 'కి.మీ', ill: 'ఉదాహరణ మాత్రమే', loc: 'లొకేషన్ · అనామకంగా', many: 'ప్రతి ఫోన్ · ఒక డాట్', t10: 'సెకన్లు · వేగంగా చూపిస్తున్నాం',
      free: ['10 సెకన్లలో 111 మీ', '≈ 40 కి.మీ/గం'], slow: ['10 సెకన్లలో 22 మీ', '≈ 8 కి.మీ/గం'], live: 'లైవ్ ట్రాఫిక్ · ఉదాహరణ', acc: 'ప్రమాదం రిపోర్ట్', clo: 'రోడ్డు మూసివేత రిపోర్ట్', osm: 'మ్యాప్ డేటా © OpenStreetMap contributors (ODbL)', save: '15 నిమిషాలు మిగిలాయి', slow2: 'సందీప్ నెమ్మదైన డాట్' }
  : { you: 'ANOTHER DRIVER', jam: 'TRAFFIC JAM', km: 'KM', ill: 'ILLUSTRATIVE', loc: 'LOCATION · ANONYMISED', many: 'EVERY PHONE · ONE DOT', t10: 'SECONDS · SPED UP',
      free: ['111 M IN 10 S', '≈ 40 KM/H'], slow: ['22 M IN 10 S', '≈ 8 KM/H'], live: 'LIVE TRAFFIC · ILLUSTRATIVE', acc: 'ACCIDENT REPORT', clo: 'ROAD CLOSED REPORT', osm: 'MAP DATA © OPENSTREETMAP CONTRIBUTORS (ODbL)', save: '15 MIN SAVED', slow2: "SANDEEP'S SLOW DOT" };
const el = (css, html = '') => { const d = document.createElement('div'); d.style.cssText = 'position:absolute;' + css; d.innerHTML = html; ui.appendChild(d); return d; };
const card = 'padding:14px 22px;border-radius:18px;background:rgba(10,11,13,.84);border:2px solid rgba(255,255,255,.16);color:#F4F1EA;white-space:nowrap';
/* tilt-shift (premium miniature) for aerial shots: soft blur at the top and bottom of the frame */
const tsTop = el('left:0;right:0;top:0;height:560px;backdrop-filter:blur(3.5px);-webkit-mask-image:linear-gradient(#000,transparent);mask-image:linear-gradient(#000,transparent);opacity:0');
const tsBot = el('left:0;right:0;bottom:0;height:560px;backdrop-filter:blur(3.5px);-webkit-mask-image:linear-gradient(transparent,#000);mask-image:linear-gradient(transparent,#000);opacity:0');
const osmT = el(`left:0;right:0;bottom:26px;text-align:center;font:700 17px ${MF};color:rgba(255,255,255,.8);text-shadow:0 1px 3px rgba(0,0,0,.85)`, X.osm);
const lab = (css, html) => el(`${card};opacity:0;transform:translate(-50%,-50%);${css}`, html);
const youL = lab(`font:${TFW}34px ${TF};border-color:#4c8dff`, X.you);
const kmL = lab(`font:700 54px ${MF};border-color:#ff4b3e;color:#fff;padding:10px 26px`, '0.0');
const jamL = lab(`font:${TFW}34px ${TF};border-color:#ff4b3e;color:#ff8a7a`, X.jam);
const locL = lab(`font:${TFW}28px ${TF};border-color:#4c8dff;color:#cfe0ff`, X.loc);
const manyL = el(`${card};left:50%;top:170px;transform:translateX(-50%);font:${TFW}32px ${TF};border-color:#4c8dff;opacity:0`, X.many);
const timerL = el(`${card};left:50%;top:150px;transform:translateX(-50%);text-align:center;opacity:0;padding:16px 30px`, `<div id="tnum" style="font:700 76px ${MF};color:#fff;line-height:1">0 s</div><div style="font:${TFW}20px ${TF};color:#aab;margin-top:6px">${X.t10} · ${X.ill}</div>`);
const freeL = lab(`font:700 34px ${MF};border-color:#3fd16b;text-align:center;line-height:1.35`, `${X.free[0]}<br><span style="color:#7be59a;font-size:48px">${X.free[1]}</span>`);
const slowL = lab(`font:700 34px ${MF};border-color:#ff5a4a;text-align:center;line-height:1.35`, `${X.slow[0]}<br><span style="color:#ff8a7a;font-size:48px">${X.slow[1]}</span>`);
const liveL = el(`${card};left:50%;top:150px;transform:translateX(-50%);font:${TFW}30px ${TF};border-color:#e8392e;opacity:0`, `<span style="display:inline-block;width:16px;height:16px;border-radius:8px;background:#ff4b3e;margin-right:14px"></span>${X.live}`);
const accL = lab(`font:${TFW}28px ${TF};border-color:#ffb224;color:#ffd27a`, X.acc), cloL = lab(`font:${TFW}28px ${TF};border-color:#e8392e;color:#ffb0a8`, X.clo);
const saveL = lab(`font:${TFW}34px ${TF};border-color:#38b861;color:#9be8b4`, X.save), slowL2 = lab(`font:${TFW}28px ${TF};border-color:#4c8dff;color:#bcd4ff`, X.slow2);
const sdx = onPath(camP, QS + 120, 0);   /* Sandeep, in the queue */
/* lines 16–17: the whole city's phones as moving dots on the major roads; the jam's dots crawl */
const majR = data.roads.filter(r => ['trunk', 'primary', 'secondary', 'tertiary'].includes(r.t) && r.p.length > 1).map(r => mkPath(r.p.map(q => [q[0], q[1], r.w]))).filter(p => p.len > 120);
const cityDots = []; { let sd = 7; const rr = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 420; i++) { const p = majR[(rr() * majR.length) | 0]; cityDots.push({ p, o: rr() * p.len, v: (5 + rr() * 9) * (rr() < .5 ? 1 : -1), sp: SPR(dotB, 26) }); }
  for (let i = 0; i < 60; i++) cityDots.push({ p: camP, o: QS + rr() * (S_FRONT - QS), v: .8 + rr() * .6, sp: SPR(dotB, 26), jam: true }); }
const yourL = lab(`font:${TFW}32px ${TF};border-color:#4c8dff;color:#bcd4ff`, LANG === 'te' ? 'మీ ఫోన్' : 'YOUR PHONE');
const proj = v => { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H, p.z < 1]; };
function place(d, wx, wz, dy = 0, op = 1, dxp = 0) {   /* project a world point and keep the label fully inside the frame */
  const [x, y, ok] = proj(new THREE.Vector3(wx, 0, wz)); d.style.opacity = ok ? op : 0; if (!op) return;
  const w = d.offsetWidth, h = d.offsetHeight; d.style.left = cl(x + dxp, w / 2 + 36, W - w / 2 - 36) + 'px'; d.style.top = cl(y + dy, h / 2 + 130, H - h / 2 - 90) + 'px';
}

/* ---------- frame ---------- */
const MAPCOL = { ground: C('#1b1f25'), road: C('#3f4753'), res: C('#2f353e') };
const COL0 = { ground: groundMat.color.clone(), sh: shoulderMat.color.clone(), main: mainMat.color.clone(), res: resMat.color.clone() };
const setMap = (mt, tx) => { if (mt.map !== tx) { mt.map = tx; mt.needsUpdate = true; } };
const freeAt = st => onPath(camP, freeCar.s0 - 11.1 * st, -(freeCar.off));
function frame(t) {
  const st = simT(t);
  for (const o of vehicles) placeVeh(o, st);
  for (const o of crashCars) o.g.rotation.y += o.rot;
  const P = poseAt(t); cam.position.copy(P.pos); cam.quaternion.copy(P.q); cam.fov = P.fov; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  const alt = cam.position.y, m = win(t, B.S4 + 1.3, B.S4r - .1);   /* m: city → map */
  const fwd = new THREE.Vector3(0, 0, -1).applyQuaternion(cam.quaternion), look = alt < 40 ? cam.position.clone().addScaledVector(fwd, 50 + alt * 2) : cam.position.clone().addScaledVector(fwd, alt / Math.max(.25, -fwd.y));
  look.y = 0; const ext = cl(60 + alt * .9, 60, 3000);
  sun.target.position.copy(look); sun.position.copy(look).addScaledVector(SUN_DIR, ext * 2 + 200);
  Object.assign(sun.shadow.camera, { left: -ext, right: ext, top: ext, bottom: -ext, near: 1, far: ext * 4 + 600 }); sun.shadow.camera.updateProjectionMatrix();
  scene.fog.near = 150 + alt * 2.5; scene.fog.far = (1700 + alt * 6) * (1 + m * 30);
  /* city → map */
  viaMat.opacity = (t >= B.D && t < B.V2) ? 1 : .22; viaMat.depthWrite = viaMat.opacity > .9;
  bldGroup.scale.y = lerp(1, .002, m); viaGroup.scale.y = lerp(1, .002, m); viaGroup.visible = m < .9; treeGroup.visible = m < .6; treeGroup.scale.setScalar(lerp(1, .001, m)); furn.visible = m < .4;
  roofMatB.color.copy(C('#ffffff')).lerp(C('#3c444f'), m); setMap(roofMatB, m > .5 ? null : roofT);
  groundMat.color.copy(COL0.ground).lerp(MAPCOL.ground, m); shoulderMat.color.copy(COL0.sh).lerp(MAPCOL.ground, m); mainMat.color.copy(COL0.main).lerp(MAPCOL.road, m); resMat.color.copy(COL0.res).lerp(MAPCOL.res, m);
  for (const mm of [groundMat, shoulderMat, mainMat, resMat]) setMap(mm, m > .6 ? null : mm === groundMat || mm === shoulderMat ? groundT : asphaltT);
  markMat.opacity = yelMat.opacity = 1 - m;
  sun.intensity = lerp(3.1, 0, m); hemi.intensity = lerp(2.1, 2.6, m); hemi.color.set('#d6e4f5').lerp(C('#ffffff'), m); hemi.groundColor.set('#c4ab8c').lerp(C('#ffffff'), m);
  renderer.toneMappingExposure = lerp(1.15, 1.0, m);
  const vs = 1 - win(t, B.S4r - .6, B.S4r + .2); vehGroup.visible = vs > .01; vehGroup.children.forEach(g => g.scale.setScalar(Math.max(.001, vs)));
  const aerialOn = (t < B.D || (t >= B.V2 && t < B.A + 1.2) || (t > B.S2 + .6 && t < B.S4 + 1.4)) ? 1 : 0; tsTop.style.opacity = tsBot.style.opacity = aerialOn * (1 - m);
  /* overhead route + distance */
  const ovK = win(t, .25, B.D - .25), ovOp = 1 - win(t, B.D - .15, B.D);
  ovBlue.material.opacity = ovRed.material.opacity = ovOp * .95; ovBlue.geometry.setDrawRange(0, Math.floor(ovBlueN * cl(ovK / .8) / 3) * 3); ovRed.geometry.setDrawRange(0, Math.floor(ovRedN * cl((ovK - .8) / .2) / 3) * 3);
  meDot.visible = t < B.D || m > .4; meDot.position.set(HOME[0], 3, HOME[1]); meDot.scale.setScalar(t < B.D ? .024 : .024 * win(t, B.S4r - .3, B.S4r + .2));
  place(youL, HOME[0], HOME[1], -70, t < B.D ? win(t, .1, .4) * ovOp : win(t, B.BKe - .2, B.BKe + .3));
  { const hs = lerp(0, QS - 20, cl(ovK / .8)), a = camP.at(hs); place(kmL, a.x, a.z, 0, t < B.D ? win(t, .3, .5) * ovOp : 0, 120); kmL.textContent = `${(Math.min(2.0, hs / (QS - 20) * 2.0)).toFixed(1)} ${X.km}`; }
  { const qa = camP.at(QS + 40); jamL._a = qa; } place(jamL, jamL._a.x, jamL._a.z, -110, t < B.D ? win(t, B.D * .78, B.D * .9) * ovOp : win(t, B.S4r + .1, B.S4r + .5), 40);
  /* the tracked car: see-through roof, glowing phone, its location dot and pings */
  const c = tCar.cur, inside = win(t, B.A + 1.0, B.Aph - .1) * (1 - win(t, B.S2 + .4, B.S2 + 1.2));
  for (const o of seeThrough) o.material.opacity = 1 - .9 * inside;
  phoneScreenMat.color.set('#4c8dff').lerp(C('#cfe3ff'), .5 + .5 * Math.sin(t * 6));
  const dotOn = win(t, B.S1, B.S1 + .4) * (1 - win(t, B.S4r - .4, B.S4r));
  myDot.visible = dotOn > .01; myDot.position.set(c.x, 2.4, c.z); myDot.scale.setScalar(.03 * dotOn);
  rings.forEach((r, i) => { const ph = ((t - B.S1 + i * .45) % 1.35) / 1.35; r.visible = t > B.S1 && t < B.S2 + .8; r.position.set(c.x, 2.4, c.z); r.scale.setScalar(.03 + ph * .09); r.material.opacity = (1 - ph) * .9; });
  place(locL, c.x, c.z, 170, win(t, B.S1 + .5, B.S1 + .8) * (1 - win(t, B.S2 - .1, B.S2 + .2)));
  /* "Their phones": phone icons over the nearby cars, then everyone's data as small dots (collective, no pins) */
  for (const p of others) {
    const g = p.o.g.position, d = Math.hypot(g.x - c.x, g.z - c.z), near = d < 110;
    const pk = near ? win(t, B.Aph + d / 300, B.Aph + d / 300 + .2) * (1 - win(t, B.S1 + .3, B.S1 + .6)) : 0;
    p.ph.visible = pk > .01; p.ph.position.set(g.x, 3.2, g.z); p.ph.scale.set(.011 * pk, .019 * pk, 1);
    const t0 = B.S2 + Math.min(1.6, d / 260), dk = win(t, t0, t0 + .3) * (1 - win(t, B.S4 + .4, B.S4 + 1.2));
    p.dot.visible = dk > .01; p.dot.position.set(g.x, 2, g.z); p.dot.scale.setScalar((p.o.jam ? .0075 : .0065) * dk);
  }
  manyL.style.opacity = win(t, B.S2 + .6, B.S2 + .9) * (1 - win(t, B.S3 - .2, B.S3 + .1));
  /* the speed demonstration: 10 s of travel, a breadcrumb every second */
  const demo = win(t, B.S3, B.S3 + .4) * (1 - win(t, B.S4 - .1, B.S4 + .35)), stD = simT(D0);
  const jamAt = k => onPath(camP, tCar.s0 + crawl(stD + k), tCar.off), fr = freeAt(stD);
  for (let k = 0; k <= 10; k++) { const on = demo > .01 && st >= stD + k - 1e-6;
    const a = jamAt(k); crumbs.jam[k].visible = on; crumbs.jam[k].position.set(a.x, 1.2, a.z); crumbs.jam[k].scale.setScalar(.015 * demo);
    const b = freeAt(stD + k); crumbs.free[k].visible = on; crumbs.free[k].position.set(b.x, 1.2, b.z); crumbs.free[k].scale.setScalar(.015 * demo); }
  for (const [h, o] of [[demoHalo.jam, tCar], [demoHalo.free, freeCar]]) { h.visible = demo > .01; h.position.set(o.g.position.x, .6, o.g.position.z); h.scale.setScalar(.05 * demo); }
  const tsec = cl((st - stD), 0, 10); timerL.style.opacity = demo * win(t, D0 - .3, D0); document.getElementById('tnum').textContent = `${tsec.toFixed(0)} s`;
  { const a = jamAt(10); place(slowL, a.x, a.z, 0, demo * win(t, D1 - .2, D1 + .2), -230); const b = freeAt(stD + 10); place(freeL, b.x, b.z, 0, demo * win(t, D1 - .5, D1 - .1), 230); }
  /* the road turns red (from the tracked car outward), then the map colours */
  const rk = win(t, B.S4, B.S4 + 1.1), mid = redCount / 2, ci = Math.floor(redCount * cl((tCar.s0 - (QS - 20)) / (S_FRONT + 26 - QS))); 
  redM.material.opacity = rk * (1 - m * .0); redM.geometry.setDrawRange(Math.max(0, Math.floor((ci - rk * redCount) / 3) * 3), Math.floor(rk * redCount * 2 / 3) * 3);
  red2M.material.opacity = m; greenM.material.opacity = win(t, B.S4 + .7, B.S4 + 1.3) * (1 - m); green2M.material.opacity = m * .95; oraM.material.opacity = m;
  blueM.material.opacity = win(t, B.S4r - .2, B.S4r + .2); blueM.geometry.setDrawRange(0, Math.floor(blueCount * win(t, B.S4r - .2, B.S4r + .8) / 3) * 3);
  liveL.style.opacity = win(t, B.S4 + .6, B.S4 + .9) * (1 - timerL.style.opacity * 0);
  /* reports: the accident at the head of the queue, an illustrative closure */
  const f = camP.at(S_CRASH + 2), rp = win(t, B.S4r, B.S4r + .35);
  hazard.visible = rp > .01; hazard.position.set(f.x, 3, f.z); hazard.scale.set(.03 * rp, .028 * rp, 1); place(accL, f.x, f.z, 90, rp, 230);
  const cp = 0;   /* fresh script: only the crash is reported */ closure.visible = cp > .01; closure.position.set(CLOSE_PT.x, 3, CLOSE_PT.z); closure.scale.setScalar(.026 * cp); place(cloL, CLOSE_PT.x, CLOSE_PT.z, -80, cp, 0);
  /* line 14: blue route dims, the new way draws from the stranger's dot on "another way", he moves along it; Sandeep's dot pulses on "Sandeep's slow dot" */
  { const on = B.AL !== undefined && t > B.AL - .2 && t < (B.P16 || 1e9) - .5, ka = on ? win(t, B.ALw, B.ALw + 1.4) : 0;
    altM.visible = on; altM.material.opacity = on ? 1 : 0; altM.geometry.setDrawRange(0, Math.floor(altCount * ka / 3) * 3);
    if (on) { blueM.material.opacity = .25; const mv = win(t, B.ALw + 1.0, B.ALend), a = altP.at(altP.len * .32 * mv); meDot.visible = true; meDot.position.set(a.x, 3, a.z); meDot.scale.setScalar(.024);
      place(youL, a.x, a.z, -70, 1); place(saveL, a.x, a.z, 75, win(t, B.ALf, B.ALf + .3), 0); place(slowL2, sdx.x, sdx.z, 0, win(t, B.ALs, B.ALs + .3) * (1 - win(t, B.ALf + .6, B.ALf + 1)), -150);
      rings.forEach((r, i) => { const ph = ((t - B.ALs + i * .45) % 1.35) / 1.35; r.visible = t > B.ALs && t < B.ALf + .8; r.position.set(sdx.x, 2.4, sdx.z); r.scale.setScalar(.03 + ph * .07); r.material.opacity = (1 - ph) * .9; }); }
    else { saveL.style.opacity = 0; slowL2.style.opacity = 0; } }
  /* line 16: the city's dots move; on "warning you" rings run back down the red road; on "yours" one dot becomes YOUR PHONE
     line 17: the two ways flicker, then one locks in green on "fastest" */
  { const on = B.P16 !== undefined && t > B.P16 - .5, a16 = on ? win(t, B.P16 - .5, B.P16) : 0;
    cityDots.forEach(c => { c.sp.visible = a16 > .01; if (!c.sp.visible) return; const L = c.p.len, q = ((c.o + c.v * (t - B.P16)) % L + L) % L, a = c.p.at(q);
      c.sp.position.set(a.x, 2.2, a.z); c.sp.scale.setScalar((c.jam ? .0062 : .0052) * a16); });
    if (on) {
      saveL.style.opacity = 0; slowL2.style.opacity = 0; meDot.visible = false; youL.style.opacity = 0; kmL.style.opacity = 0;
      rings.forEach((r, i) => { const ph = (t - B.PW - i * .35); r.visible = ph > 0 && ph < 1.6 && t < B.P17; const a = camP.at(S_FRONT - ph * 260); r.position.set(a.x, 2.4, a.z); r.scale.setScalar(.035 + ph * .02); r.material.opacity = Math.max(0, 1 - ph / 1.6); });
      const yk = win(t, B.PY, B.PY + .35) * (1 - win(t, B.P17 - .3, B.P17)), ya = camP.at(QS - 160); myDot.visible = yk > .01; myDot.position.set(ya.x, 3, ya.z); myDot.scale.setScalar(.03 * yk); place(yourL, ya.x, ya.z, -75, yk);
      const fl = t > B.P17 && t < B.PF ? (Math.floor((t - B.P17) / .32) % 2) : -1, lock = win(t, B.PF, B.PF + .4);
      altM.visible = t > B.P17; altM.geometry.setDrawRange(0, altCount); altM.material.opacity = t > B.P17 ? (fl === 0 ? 1 : fl === 1 ? .25 : 1) : 0;
      altM.material.color.set(lock > .5 ? '#8fbcff' : '#4c8dff'); blueM.material.opacity = t > B.P17 ? (fl === 1 ? 1 : fl === 0 ? .25 : .25 * (1 - lock)) : .25;
    } else { yourL.style.opacity = 0; } }
  /* line 11: follow the red back 2 km along the route to a phone that is not in the jam yet */
  if (t > B.BK - .1 && t < (B.AL || 1e9) - .5) { const kb = win(t, B.BK, B.BKe), a = camP.at(lerp(QS - 20, 0, kb)); place(kmL, a.x, a.z, 0, win(t, B.BK, B.BK + .3) * (1 - win(t, B.BKe - .1, B.BKe + .3)), 120); kmL.textContent = `${(2.0 * kb).toFixed(1)} ${X.km}`; }
  scene.fog.color.set('#e6d6c2').lerp(MAPCOL.ground, m);
  renderer.render(scene, cam);
}
window.WHY_RENDER = { ready: true, duration: D, start: 0, cues: () => [], seek: t => { frame(t); return true; } };
frame(0);
if (!RENDER) {
  const seek = document.getElementById('seek'); seek.max = D; seek.oninput = () => frame(+seek.value);
  let t0 = null, playing = false; const loop = () => { if (!playing) return; const t = (performance.now() - t0) / 1000 % D; seek.value = t; frame(t); requestAnimationFrame(loop); };
  document.getElementById('play').onclick = () => { playing = !playing; t0 = performance.now() - seek.value * 1000; loop(); };
  const fit = () => { const s = Math.min(innerWidth / W, (innerHeight - 50) / H); document.getElementById('stage').style.transform = `scale(${s})`; }; fit(); addEventListener('resize', fit);
}
