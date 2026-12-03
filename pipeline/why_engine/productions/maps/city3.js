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
/* v3 timeline (user Dec 2): page t=0 is the Reveal Lens. J = "There it is!" (hard cut to the highway: the jam appears),
   P = "Your phone." (the in-car phone is fully on screen). Later beats (pins, city → map) keep their v2 timing, shifted by SH. */
const J = +(Q.get('J') || 5.6), P = +(Q.get('P') || 12.8), SH = P - 9.3, D = +(Q.get('D') || 16 + SH);
const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('c'), antialias: true, preserveDrawingBuffer: true, logarithmicDepthBuffer: true });
renderer.setSize(W, H, false); renderer.setPixelRatio(1); renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.15;
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
const data = await (await fetch('media/city.json')).json();
await Promise.all([document.fonts.load("700 40px 'Space Mono'"), document.fonts.load("40px 'Archivo Black'"), document.fonts.load("900 40px 'WhyTelugu'")]);
const ui = document.getElementById('ui');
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
const ROOF = ['#b9b3a8', '#aaa49a', '#c6c0b4', '#a59e92', '#bfb6a6', '#9fa3a6'];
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
const camGrid = new Map(); for (let q = 0; q < camP.len; q += 3) { const a = camP.at(q), k = `${Math.round(a.x / 20)},${Math.round(a.z / 20)}`; (camGrid.get(k) || camGrid.set(k, []).get(k)).push([a.x, a.z, a.w]); }
const nearCam = (x, z, pad) => { for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) for (const [px, pz, w] of camGrid.get(`${Math.round(x / 20) + i},${Math.round(z / 20) + j}`) || []) if (Math.hypot(px - x, pz - z) < w * .3 + pad) return true; return false; };
const treePts = [];
for (const r of data.roads) {
  const main = !!MAIN[r.t], step = main ? 13 : 24, p = mkPath(r.p.map(q => [q[0], q[1]]));
  for (let s = 4; s < p.len; s += step + rnd() * step) {
    if (rnd() < (main ? .35 : .72)) continue;
    const side = rnd() < .5 ? 1 : -1, a = onPath(p, s, side * (r.w / 2 + (main ? 2.6 : 1.6)));
    if (nearCam(a.x, a.z, 3.4)) continue;   /* keep the camera's lane clear: these trees are never planted, nothing pops */
    treePts.push([a.x, a.z, main ? 2.8 + rnd() * 1.5 : 2.0 + rnd() * 1.3]);
  }
}
const crownG = new THREE.IcosahedronGeometry(1, 2), trunkG = new THREE.CylinderGeometry(.22, .3, 1, 6);
const crowns = new THREE.InstancedMesh(crownG, new THREE.MeshStandardMaterial({ roughness: .95 }), treePts.length * 2);
const trunks = new THREE.InstancedMesh(trunkG, new THREE.MeshStandardMaterial({ color: '#5b4636', roughness: .9 }), treePts.length);
const TG = ['#5d7f45', '#6a8c4d', '#55763f', '#78965a', '#4c6b3a'].map(C), mtx = new THREE.Matrix4();
treePts.forEach(([x, z, r], i) => {
  const th = r * 1.25; trunks.setMatrixAt(i, mtx.compose(new THREE.Vector3(x, th / 2, z), new THREE.Quaternion(), new THREE.Vector3(1, th, 1)));
  for (let k = 0; k < 2; k++) { const s = r * (k ? .75 : 1); crowns.setMatrixAt(i * 2 + k, mtx.compose(new THREE.Vector3(x + (k ? r * .45 : 0), th + r * (k ? .9 : .7), z + (k ? -r * .3 : 0)), new THREE.Quaternion().setFromEuler(new THREE.Euler(rnd(), rnd() * 3, 0)), new THREE.Vector3(s * 1.15, s * .8, s))); crowns.setColorAt(i * 2 + k, pick(TG)); }
});
crowns.castShadow = trunks.castShadow = true; const treeGroup = new THREE.Group(); treeGroup.add(crowns, trunks); scene.add(treeGroup);

/* ---------- metro viaduct (Hyderabad Metro, OSM railway=subway; elevated here) ---------- */
const viaGroup = new THREE.Group(); scene.add(viaGroup);
const viaMat = new THREE.MeshStandardMaterial({ color: '#cfc9bd', roughness: .85 }), viaParts = [];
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
const LANES = [3.6, 0, -3.6], QEND = 560;
const S_MERGE = (() => { for (let s = 0; s < LR; s += 2) if (Math.abs(camP.at(s).w - 12.1) < .2) return s; return LR - 200; })();
const QS = S_MERGE + 38, Q0 = QS - LR;   /* queue tail 38 m after Sandeep's route joins the highway */
const crawl = t => Math.max(0, t - 6) * .75 + .35 * Math.sin(t * .9);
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
    vehicles.push({ g: v, path: p, s0, off, dir, v: (ty === 'bus' ? 9 : 11) + rnd() * 3, jam: false, type: ty, loop: true });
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
  if (o.jam) s = o.s0 + crawl(t + o.lane * .4) + .25 * Math.sin(t * .7 + o.ph);
  else { s = o.s0 + o.dir * o.v * t; if (o.loop) s = ((s % o.path.len) + o.path.len) % o.path.len; }
  const a = onPath(o.path, s, o.dir === -1 ? -off : off); o.g.position.set(a.x, 0, a.z);
  o.g.rotation.y = Math.atan2(a.dx * (o.dir || 1), a.dz * (o.dir || 1)); o.s = s; o.cur = a;
}

/* ---------- camera journey ---------- */
const cam = new THREE.PerspectiveCamera(52, W / H, .3, 30000);
const firstJam = vehicles.filter(v => v.jam && v.lane === 0).sort((a, b) => a.s0 - b.s0)[0];
const T_STOP = J + 2.0, S_STOP = firstJam.s0 - firstJam.g.userData.len / 2 - 7.0 + crawl(T_STOP);
const S_TURN = (() => { for (let s = 120; s < S_MERGE; s += 2) { const a = camP.at(s - 12), b = camP.at(s + 12); if (Math.abs(Math.atan2(a.dx * b.dz - a.dz * b.dx, a.dx * b.dx + a.dz * b.dz)) > .9) return s; } return 400; })();
/* connected driver's-eye shots along the real route: colony lane → the junction turn → the main road → (cut on "There it is!") the highway */
const SHOTS = [[0, 1.8, S_TURN - 190, 15], [1.8, 3.7, S_TURN - 22, 17], [3.7, J, S_MERGE - 34 - 22 * (J - 3.7), 22]];
function camS(t) {
  for (const [a, z, s0, v] of SHOTS) if (t < z) return s0 + v * (t - a);
  if (t < T_STOP) { const u = (t - J) / (T_STOP - J); return S_STOP - 32 * (1 - u) * (1 - u); }
  return S_STOP + crawl(t) - crawl(T_STOP);
}
const hAt = t => t < T_STOP + .6 ? 1.25 : lerp(1.25, 2.1, win(t, T_STOP + .6, T_STOP + 3.2));
const laneOff = s => { let o = 0; for (let k = -2; k <= 2; k++) o += Math.min(camP.at(s + k * 6).w * .3, 3.6); return o / 5; };
/* keep the camera's path clear: drop moving vehicles whose path would cross the camera's position during the journey */
for (let i = vehicles.length - 1; i >= 0; i--) {
  const o = vehicles[i]; if (o.jam || o.parked) continue;
  for (let t = 0; t < T_STOP + .5; t += .25) {
    placeVeh(o, t); const c = onPath(camP, camS(t), laneOff(camS(t)));
    if (Math.hypot(o.g.position.x - c.x, o.g.position.z - c.z) < 4.5) { vehGroup.remove(o.g); vehicles.splice(i, 1); break; }
  }
}
const smoothPt = (s, wnd) => { let x = 0, z = 0; for (let k = -3; k <= 3; k++) { const a = onPath(camP, s + k * wnd / 3, laneOff(s + k * wnd / 3)); x += a.x; z += a.z; } return [x / 7, z / 7]; };
const tCar = vehicles.filter(v => v.jam && v.lane === 1 && v.type === 'car').sort((a, b) => Math.abs(a.s0 - (firstJam.s0 + 16)) - Math.abs(b.s0 - (firstJam.s0 + 16)))[0];
const MAPC = (() => { let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; for (const p of data.route.concat(data.jam)) { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); z0 = Math.min(z0, p[1]); z1 = Math.max(z1, p[1]); } return { x: (x0 + x1) / 2, z: (z0 + z1) / 2 + 40, w: x1 - x0, h: z1 - z0 }; })();
const MAP_FOV = 18, MAP_H = Math.max(MAPC.h * 1.12, MAPC.w * 1.12 * H / W) / (2 * Math.tan(MAP_FOV / 2 * Math.PI / 180));
const qLook = (pos, tgt, up) => new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().lookAt(pos, tgt, up));
const UPY = new THREE.Vector3(0, 1, 0), NORTH = new THREE.Vector3(0, 0, -1);
function poseAt(t) {   /* returns {pos, q, fov} */
  if (t < 7.9 + SH || !tCar) {
    const s = camS(t), h = hAt(t), [x, z] = smoothPt(s, 4), [tx, tz] = smoothPt(s + 16, 7);
    const pos = new THREE.Vector3(x, h, z), tgt = new THREE.Vector3(tx, h - .25, tz);
    return { pos, q: qLook(pos, tgt, UPY), fov: 56 };
  }
  t -= SH;
  const base = poseAt(7.899 + SH), c = tCar.cur || onPath(jamP, tCar.s0, tCar.off);
  const rx = -c.dz, rz = c.dx;   /* right normal (driver side in India) */
  const win0 = new THREE.Vector3(c.x + rx * 2.1 - c.dx * .2, 1.3, c.z + rz * 2.1 - c.dz * .2), winIn = new THREE.Vector3(c.x + rx * .35 + c.dx * .1, 1.2, c.z + rz * .35 + c.dz * .1);
  const lookIn = new THREE.Vector3(c.x + c.dx * 1.2 - rx * .2, 1.05, c.z + c.dz * 1.2 - rz * .2);
  if (t < 9.05) {
    const k1 = win(t, 7.9, 8.7), k2 = win(t, 8.55, 9.05);
    const p = base.pos.clone().lerp(win0, k1).lerp(winIn, k2);
    const q = base.q.clone().slerp(qLook(win0, lookIn, UPY), sm((t - 7.9) / .9));
    return { pos: p, q, fov: lerp(56, 60, k2) };
  }
  /* pull back over the jam, then rise to the top-down map */
  const above = new THREE.Vector3(c.x - c.dx * 30 - rx * 10, 34, c.z - c.dz * 30 - rz * 10), over = new THREE.Vector3(c.x - c.dx * 70 - rx * 40, 130, c.z - c.dz * 70 - rz * 40);
  const lookC = new THREE.Vector3(c.x + c.dx * 22, 0, c.z + c.dz * 22);
  const k = win(t, 10.3, 12.4), pA = above.clone().lerp(over, k), qA = qLook(pA, lookC, UPY);
  const m = win(t, 12.2, 15.2), mapPos = new THREE.Vector3(MAPC.x, MAP_H, MAPC.z), mapT = new THREE.Vector3(MAPC.x, 0, MAPC.z);
  const em = m * m * (3 - 2 * m), pos = new THREE.Vector3(lerp(pA.x, mapPos.x, sm(m * 1.1)), Math.exp(lerp(Math.log(pA.y), Math.log(mapPos.y), em)), lerp(pA.z, mapPos.z, sm(m * 1.1)));
  const qB = qLook(mapPos, mapT, NORTH), q = qA.clone().slerp(qB, sm(m * 1.15));
  const push = 1 - .03 * win(t, 15.1, 16) ;
  pos.y *= push;
  return { pos, q, fov: lerp(52, MAP_FOV, em) };
}

/* ---------- pins and dots ---------- */
function pinTex() { const [c, x] = cv(128, 160); x.shadowColor = 'rgba(0,0,0,.45)'; x.shadowBlur = 10; x.shadowOffsetY = 4;
  x.fillStyle = '#4c8dff'; x.beginPath(); x.arc(64, 58, 44, Math.PI * .82, Math.PI * 2.18); x.lineTo(64, 150); x.closePath(); x.fill();
  x.shadowColor = 'transparent'; x.fillStyle = '#fff'; x.beginPath(); x.arc(64, 58, 19, 0, 7); x.fill(); return tex(c, false); }
function dotTex(col) { const [c, x] = cv(64, 64); x.fillStyle = '#fff'; x.beginPath(); x.arc(32, 32, 30, 0, 7); x.fill(); x.fillStyle = col; x.beginPath(); x.arc(32, 32, 22, 0, 7); x.fill(); return tex(c, false); }
const pinT = pinTex(), dotR = dotTex('#e8392e'), dotG = dotTex('#35c46a');
const pinned = [];
const nearT = (o) => tCar ? Math.hypot(o.g.position.x - tCar.g.position.x, o.g.position.z - tCar.g.position.z) : 0;
for (const o of vehicles) {
  if (o.parked || rnd() < (o.jam ? .15 : .5)) continue;
  const pin = new THREE.Sprite(new THREE.SpriteMaterial({ map: pinT, transparent: true, depthTest: false, sizeAttenuation: false, toneMapped: false }));
  pin.center.set(.5, 0); pin.renderOrder = 20; pin.visible = false; scene.add(pin);
  const dot = new THREE.Sprite(new THREE.SpriteMaterial({ map: o.jam ? dotR : dotG, transparent: true, depthTest: false, sizeAttenuation: false, toneMapped: false }));
  dot.renderOrder = 21; dot.visible = false; scene.add(dot);
  pinned.push({ o, pin, dot, d: 0 });
}
if (tCar && !pinned.some(p => p.o === tCar)) { const p = pinned[0]; p.o = tCar; }

/* ---------- map layer: speed colours, route, jam ---------- */
const mapGroup = new THREE.Group(); scene.add(mapGroup);
const rib = (col, order) => new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0, depthWrite: false, depthTest: false, toneMapped: false });
const greenA = acc(); for (const r of data.roads) if ((r.t === 'trunk' || r.t === 'secondary' || r.t === 'primary') && !onJam(...r.p[(r.p.length / 2) | 0])) ribbon(greenA, r.p, Math.max(r.w * 1.1, 16), 0);
const greenM = new THREE.Mesh(accGeo(greenA), rib('#35c46a')); greenM.renderOrder = 10;
const redA = acc(); { const pts = []; for (let q = QS; q <= camP.len; q += 6) { const a = camP.at(q); pts.push([a.x, a.z]); } ribbon(redA, pts, 34, 0); }; const redM = new THREE.Mesh(accGeo(redA), rib('#e8392e')); redM.renderOrder = 11;
const oraA = acc(); { const pts = []; for (let s = QS - 200; s <= QS; s += 6) { const a = camP.at(s); pts.push([a.x, a.z]); } ribbon(oraA, pts, 34, 0); }
const oraM = new THREE.Mesh(accGeo(oraA), rib('#ff9a2e')); oraM.renderOrder = 13;
const blueA = acc(); { const pts = []; for (let q = 0; q <= QS - 200; q += 5) { const a = camP.at(q); pts.push([a.x, a.z]); } ribbon(blueA, pts, 24, 0); }; const blueM = new THREE.Mesh(accGeo(blueA), rib('#4c8dff')); blueM.renderOrder = 12;
const blueCount = blueM.geometry.attributes.position.count;
mapGroup.add(greenM, redM, oraM, blueM);
const meDot = new THREE.Sprite(new THREE.SpriteMaterial({ map: dotTex('#4c8dff'), transparent: true, depthTest: false, sizeAttenuation: false, toneMapped: false })); meDot.position.set(data.home[0], 2, data.home[1]); meDot.renderOrder = 30; meDot.visible = false; scene.add(meDot);

/* ---------- DOM: phone inside the car, labels, legend, attribution ---------- */
const TF = LANG === 'te' ? "'WhyTelugu'" : "'Archivo Black'", MF = "'Space Mono'";
const X = LANG === 'te'
  ? { slow: 'భారీ ట్రాఫిక్', spd: '8 కి.మీ/గం', share: 'వేగం + లొకేషన్ · అనామకంగా', leg: ['ట్రాఫిక్ లేదు', 'మధ్యస్థం', 'ఆలస్యం'], you: 'సందీప్', jam: 'జామ్ · 2 కి.మీ ముందు', place: 'హైదరాబాద్ · ఉదయం', ill2: 'ఉదాహరణ మాత్రమే', live: 'లైవ్ ట్రాఫిక్ · ఉదాహరణ', ill: 'ట్రాఫిక్ సరళీకృతం', osm: 'మ్యాప్ డేటా © OpenStreetMap contributors (ODbL)', fast: '40 కి.మీ/గం' }
  : { slow: 'HEAVY TRAFFIC', spd: '8 KM/H', share: 'SPEED + LOCATION · ANONYMISED', leg: ['NO DELAYS', 'MEDIUM', 'DELAYS'], you: 'SANDEEP', jam: 'JAM · 2 KM AHEAD', place: 'HYDERABAD · MORNING', ill2: 'ILLUSTRATIVE', live: 'LIVE TRAFFIC · ILLUSTRATIVE', ill: 'TRAFFIC ILLUSTRATIVE', osm: 'MAP DATA © OPENSTREETMAP CONTRIBUTORS (ODbL)', fast: '40 KM/H' };
const el = (css, html = '') => { const d = document.createElement('div'); d.style.cssText = 'position:absolute;' + css; d.innerHTML = html; ui.appendChild(d); return d; };
const card = 'padding:12px 20px;border-radius:16px;background:rgba(10,11,13,.82);border:2px solid rgba(255,255,255,.14);color:#F4F1EA;white-space:nowrap';
const placeT = el(`left:60px;top:110px;${card};font:20px ${TF};color:#ddd`, `${X.place} · <span style="color:#9a9a9a">${X.ill}</span>`);
const osmT = el(`left:0;right:0;bottom:26px;text-align:center;font:700 17px ${MF};color:rgba(255,255,255,.78);text-shadow:0 1px 3px rgba(0,0,0,.8)`, X.osm);
/* car interior + phone */
const inside = el('inset:0;opacity:0');
const dash = el('left:-40px;right:-40px;top:1560px;height:700px;border-radius:60px 60px 0 0;background:linear-gradient(#1a1715,#0b0a09);box-shadow:0 -10px 40px rgba(0,0,0,.6)'); inside.appendChild(dash);
const windscreen = el('left:0;right:0;top:0;bottom:0;backdrop-filter:blur(6px) brightness(.92);background:radial-gradient(120% 70% at 50% 35%, rgba(0,0,0,0) 45%, rgba(8,7,6,.55) 100%)'); inside.insertBefore(windscreen, inside.firstChild);
const pillarL = el('left:-60px;top:-40px;width:150px;height:1500px;background:#0c0b0a;transform:skewX(14deg)'), pillarR = el('right:-60px;top:-40px;width:150px;height:1500px;background:#0c0b0a;transform:skewX(-14deg)'); inside.appendChild(pillarL); inside.appendChild(pillarR);
const phone = el('left:150px;top:150px;width:780px;height:1600px;border-radius:92px;background:#050505;box-shadow:0 30px 80px rgba(0,0,0,.7), inset 0 0 0 3px #2a2a2a;transform-origin:50% 60%'); inside.appendChild(phone);
const scr = document.createElement('canvas'); scr.width = 740; scr.height = 1560; scr.style.cssText = 'position:absolute;left:20px;top:20px;width:740px;height:1560px;border-radius:74px'; phone.appendChild(scr);
const shareChip = el(`left:0;right:0;top:1790px;text-align:center;font:30px ${TF};color:#9cc3ff;letter-spacing:1px`, X.share); inside.appendChild(shareChip);
function drawPhone(pulse) {
  const x = scr.getContext('2d'), c = tCar.cur || onPath(jamP, tCar.s0, tCar.off), ang = Math.atan2(c.dx, c.dz), S = 2.3;   /* px per metre */
  x.setTransform(740 / 456, 0, 0, 1560 / 996, 0, 0);
  x.save(); x.fillStyle = '#2b313a'; x.fillRect(0, 0, 456, 996);
  x.translate(228, 640); x.rotate(ang - Math.PI); x.scale(S, S); x.translate(-c.x, -c.z);
  x.fillStyle = '#3d4551'; for (const b of data.blds) { const p = b.p[0]; if (Math.abs(p[0] - c.x) > 260 || Math.abs(p[1] - c.z) > 260) continue; x.beginPath(); b.p.forEach((q, i) => i ? x.lineTo(q[0], q[1]) : x.moveTo(q[0], q[1])); x.fill(); }
  x.lineCap = x.lineJoin = 'round';
  for (const r of data.roads) { const p = r.p[0]; if (Math.abs(p[0] - c.x) > 600 || Math.abs(p[1] - c.z) > 600) continue; x.strokeStyle = MAIN[r.t] ? '#8995a5' : '#626c79'; x.lineWidth = r.w * .9; x.beginPath(); r.p.forEach((q, i) => i ? x.lineTo(q[0], q[1]) : x.moveTo(q[0], q[1])); x.stroke(); }
  x.strokeStyle = '#ff4b3e'; x.lineWidth = 10; x.beginPath(); for (let q = QS; q <= camP.len; q += 5) { const a = camP.at(q); q === QS ? x.moveTo(a.x, a.z) : x.lineTo(a.x, a.z); } x.stroke();
  x.restore();
  /* puck + pulse (the phone sharing its position) */
  x.fillStyle = 'rgba(76,141,255,.25)'; x.beginPath(); x.arc(228, 640, 26 + pulse * 70, 0, 7); x.globalAlpha = 1 - pulse; x.fill(); x.globalAlpha = 1;
  x.fillStyle = '#fff'; x.beginPath(); x.arc(228, 640, 22, 0, 7); x.fill(); x.fillStyle = '#4c8dff'; x.beginPath(); x.moveTo(228, 622); x.lineTo(242, 652); x.lineTo(228, 645); x.lineTo(214, 652); x.closePath(); x.fill();
  /* top card */
  x.fillStyle = '#12161b'; x.beginPath(); x.roundRect(20, 40, 416, 168, 28); x.fill();
  x.fillStyle = '#ff6a5c'; x.font = `${LANG === 'te' ? '900 40px' : '40px'} ${TF}`; x.fillText(X.slow, 44, 104);
  x.fillStyle = '#f2f2f2'; x.font = `700 34px ${MF}`; x.fillText(X.spd, 44, 156);
  x.fillStyle = '#9aa3ad'; x.font = `${LANG === 'te' ? '900 18px' : '700 16px'} ${LANG === 'te' ? TF : MF}`; x.fillText(X.ill2, 44, 188);
  x.fillStyle = '#0f1216'; x.beginPath(); x.roundRect(20, 880, 416, 90, 28); x.fill(); x.fillStyle = '#9aa3ad'; x.font = `700 26px ${MF}`; x.fillText('AMEERPET', 44, 935);
}
const tags = [];
const mkTag = (o, txt, col) => tags.push({ o, d: el(`${card};font:700 30px ${MF};color:${col};opacity:0;transform:translate(-50%,-100%);text-align:center`, `${txt}<div style="font:700 13px ${MF};color:#aab;letter-spacing:1px">${X.ill2}</div>`) });
const liveChip = el(`${card};left:50%;top:150px;transform:translateX(-50%);font:28px ${TF};border-color:#e8392e;opacity:0`, `<span style="display:inline-block;width:14px;height:14px;border-radius:7px;background:#ff4b3e;margin-right:12px"></span>${X.live}`);
const labelYou = el(`${card};font:34px ${TF};border-color:#4c8dff;opacity:0;transform:translate(-50%,-150%)`, X.you);
const labelJam = el(`${card};font:34px ${TF};border-color:#e8392e;color:#ff8a7a;opacity:0;transform:translate(-50%,-130%)`, X.jam);
const legend = el(`${card};left:60px;top:1500px;font:32px ${TF};display:flex;flex-direction:column;gap:12px;padding:22px 28px;opacity:0`,
  [['#35c46a', 0], ['#ff9a2e', 1], ['#e8392e', 2]].map(([c, i]) => `<div style="display:flex;align-items:center;gap:16px"><span style="width:56px;height:14px;border-radius:7px;background:${c}"></span>${X.leg[i]}</div>`).join(''));
{ const js = vehicles.filter(v => v.jam && v.type === 'car' && v !== tCar).sort((a, b) => a.s0 - b.s0); mkTag(js[6], X.spd, '#ff8a7a'); mkTag(js[14], X.spd, '#ff8a7a');
  const fast = vehicles.find(v => !v.jam && !v.parked && v.path && v.path !== routeP && v.type === 'car' && v.path.len > 300 && Math.hypot(v.path.at(v.s0).x - jamP.at(70).x, v.path.at(v.s0).z - jamP.at(70).z) < 120); if (fast) mkTag(fast, X.fast, '#7be59a'); }
const proj = v => { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H, p.z < 1]; };

/* ---------- frame ---------- */
const sky0 = { top: C('#8fb4d9'), mid: C('#e9d7c0'), bot: C('#f3c79b') }, fog0 = C('#e6d6c2');
const MAPCOL = { ground: C('#1b1f25'), road: C('#3f4753'), res: C('#2f353e'), roof: C('#2a3039') };
const COL0 = { ground: groundMat.color.clone(), sh: shoulderMat.color.clone(), main: mainMat.color.clone(), res: resMat.color.clone() };
const setMap = (mt, tx) => { if (mt.map !== tx) { mt.map = tx; mt.needsUpdate = true; } };
function frame(T) {
  for (const o of vehicles) placeVeh(o, T);
  const Pz = poseAt(T), t = T - SH, P = Pz; cam.position.copy(P.pos); cam.quaternion.copy(P.q); cam.fov = P.fov; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  const alt = cam.position.y, m = win(t, 12.4, 14.2);   /* m: city → map */
  /* sun + shadow box follow what the camera looks at */
  const fwd = new THREE.Vector3(0, 0, -1).applyQuaternion(cam.quaternion), look = alt < 40 ? cam.position.clone().addScaledVector(fwd, 60 + alt * 2) : cam.position.clone().addScaledVector(fwd, alt / Math.max(.2, -fwd.y) * .8);
  look.y = 0; const ext = cl(70 + alt * 1.6, 70, 2600);
  sun.target.position.copy(look); sun.position.copy(look).addScaledVector(SUN_DIR, ext * 2 + 200);
  Object.assign(sun.shadow.camera, { left: -ext, right: ext, top: ext, bottom: -ext, near: 1, far: ext * 4 + 600 }); sun.shadow.camera.updateProjectionMatrix();
  scene.fog.near = 150 + alt * 3; scene.fog.far = (1700 + alt * 8) * (1 + m * 30);
  /* city → map */
  bldGroup.scale.y = lerp(1, .002, m); viaGroup.scale.y = lerp(1, .002, m); treeGroup.scale.setScalar(lerp(1, .001, win(t, 12.4, 13.6))); furn.visible = m < .5;
  viaGroup.visible = m < .9; treeGroup.visible = t < 13.6;
  roofMatB.color.copy(C('#ffffff')).lerp(C('#3c444f'), m); setMap(roofMatB, m > .5 ? null : roofT);
  groundMat.color.copy(COL0.ground).lerp(MAPCOL.ground, m); shoulderMat.color.copy(COL0.sh).lerp(MAPCOL.ground, m); mainMat.color.copy(COL0.main).lerp(MAPCOL.road, m); resMat.color.copy(COL0.res).lerp(MAPCOL.res, m);
  for (const mm of [groundMat, shoulderMat, mainMat, resMat]) setMap(mm, m > .6 ? null : mm === groundMat || mm === shoulderMat ? groundT : asphaltT);
  markMat.opacity = yelMat.opacity = 1 - m;
  sun.intensity = lerp(3.1, 0, m); hemi.intensity = lerp(2.1, 2.6, m); hemi.color.set('#d6e4f5').lerp(C('#ffffff'), m); hemi.groundColor.set('#b89c7c').lerp(C('#ffffff'), m);
  renderer.toneMappingExposure = lerp(1.15, 1.0, m);
  const vs = 1 - win(t, 12.6, 13.4); vehGroup.visible = vs > .01; vehGroup.children.forEach(g => g.scale.setScalar(Math.max(.001, vs)));
  /* map ribbons */
  greenM.material.opacity = win(t, 13.7, 14.4) * .95; redM.material.opacity = win(t, 13.3, 13.9); oraM.material.opacity = win(t, 13.6, 14.2);
  blueM.material.opacity = win(t, 14.0, 14.3); blueM.geometry.setDrawRange(0, Math.floor(blueCount * win(t, 14.0, 15.0) / 3) * 3);
  meDot.visible = t > 13.9; meDot.scale.setScalar(.024 * win(t, 13.9, 14.3) * (1 + .12 * Math.sin(t * 5)));
  /* pins: pop by distance from the car we looked inside; then become dots */
  if (!pinned.ranked && tCar) { pinned.sort((a, b) => Math.hypot(a.o.g.position.x - tCar.g.position.x, a.o.g.position.z - tCar.g.position.z) - Math.hypot(b.o.g.position.x - tCar.g.position.x, b.o.g.position.z - tCar.g.position.z)); pinned.forEach((p, i) => p.rank = i); pinned.ranked = true; }
  for (const p of pinned) {
    const g = p.o.g, d = tCar ? Math.hypot(g.position.x - tCar.g.position.x, g.position.z - tCar.g.position.z) : 0, few = p.rank < 7;
    const t0 = p.rank === 0 ? 10.5 : few ? 10.95 + p.rank * .09 : 1e9, k = win(t, t0, t0 + .25), pop = k < 1 ? k * (1 + .35 * Math.sin(k * Math.PI)) : 1, fade = 1 - win(t, 12.7, 13.3);
    p.pin.visible = t > t0 && fade > 0.01 && t > 10.3; p.pin.position.set(g.position.x, (g.userData.type === 'bus' ? 3.4 : 2.1), g.position.z);
    const sz = .024 * pop * fade; p.pin.scale.set(sz * .8, sz, 1);
    const td = few ? 12.6 : 11.6 + Math.min(1.0, d / 400);   /* everyone else joins as small data dots, spreading outward */
    p.dot.visible = t > td && t < 14.4; p.dot.position.set(g.position.x, 1, g.position.z); p.dot.scale.setScalar((p.o.jam ? .0062 : .005) * win(t, td, td + .3) * (1 - win(t, 13.5, 14.3)));
    p.dot.material.opacity = 1 - win(t, 15.4, 16) * 0;
  }
  /* sky / fog colours drift to the map's dark at the end */
  sky.material.uniforms.top.value.copy(sky0.top); scene.fog.color.copy(fog0).lerp(MAPCOL.ground, m);
  /* DOM */
  const ins = win(t, 8.3, 8.6) * (1 - win(t, 10.15, 10.45)); inside.style.opacity = ins;
  if (ins > 0) { phone.style.transform = `scale(${lerp(.82, 1, win(t, 8.3, 9.2)) * (1 - .05 * win(t, 10.1, 10.45))})`; drawPhone((((t - 8.5) % 1.1) + 1.1) % 1.1 / 1.1); shareChip.style.opacity = win(t, 9.4, 9.7); }
  placeT.style.opacity = 1 - win(t, 12.2, 12.8);
  for (const tg of tags) { const g = tg.o.g, [x, y, ok] = proj(new THREE.Vector3(g.position.x, 2.8, g.position.z)); tg.d.style.left = x + 'px'; tg.d.style.top = y + 'px'; tg.d.style.opacity = ok ? win(t, 11.0, 11.3) * (1 - win(t, 12.3, 12.7)) : 0; }
  { const [x, y] = proj(new THREE.Vector3(data.home[0], 0, data.home[1])); labelYou.style.left = x + 'px'; labelYou.style.top = y + 'px'; labelYou.style.opacity = win(t, 14.1, 14.5); }
  { const a = jamP.at(jamP.len * .45), [x, y] = proj(new THREE.Vector3(a.x, 0, a.z)); labelJam.style.left = (x - 170) + 'px'; labelJam.style.top = y + 'px'; labelJam.style.opacity = win(t, 14.6, 15.0); }
  legend.style.opacity = win(t, 14.4, 14.9); liveChip.style.opacity = win(t, 13.6, 14.0);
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
