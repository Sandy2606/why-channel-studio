/* WHY? · Mumbai: seven islands → one city. One Three.js world for EN and TE.
   v5 (final pass): the world is built on Mumbai's real coastline (media/geo.js, from BMC ward boundaries) with the seven islands as an
   approximate reconstruction inside it. Opening: real Mumbai (footage, in the edit) → India map → zoom to Mumbai → the city shrinks to
   seven islands. Every decision changes the land; at the big achievements the same camera flashes back to the earlier land for a second.
   Ending: islands → rapid growth → finished city → Marine Drive, matched to real footage in the edit.
   Every beat is keyed to the voice: B.S[k] / B.E[k] = start / end of semantic script line k (media/beats.js).
   frame(t) is a pure function of t. */
import * as THREE from 'three';

const W = 1080, H = 1920;
const P = new URLSearchParams(location.search), RENDER = P.get('render') === '1';
const LANG = P.get('lang') === 'te' ? 'te' : 'en';
const B = window.MB_BEATS[LANG], D = B.D, G = window.MB_GEO, IN = window.MB_INDIA;
const S = k => B.S[String(k)] ?? B.S[String(Math.floor(k))], E = k => B.E[String(k)] ?? B.E[String(Math.floor(k))];
document.body.classList.add(LANG); if (RENDER) document.body.classList.add('render');
if (P.get('cover') === '1') { const st = document.createElement('style'); st.textContent = '#ui,#year,#src,svg#lines{display:none!important}'; document.head.appendChild(st); }

/* ---------- helpers ---------- */
let seed = 21; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ss = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const eo = x => 1 - Math.pow(1 - clamp(x), 3);
const back = x => { x = clamp(x); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const lerp = (a, b, k) => a + (b - a) * k;
const seg = (t, a, b) => clamp((t - a) / (b - a));
const C = c => new THREE.Color(c);
const mixC = (a, b, k) => a.clone().lerp(b, clamp(k));
const dec = (b64, T) => { const s = atob(b64), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return new T(u.buffer); };
const tex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d')); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
const cen = p => [p.reduce((a, q) => a + q[0], 0) / p.length, p.reduce((a, q) => a + q[1], 0) / p.length];

/* ---------- text ---------- */
const TX = {
  en: { recon: 'RECONSTRUCTION · ILLUSTRATIVE', shapes: 'ISLAND SHAPES APPROXIMATE', koli: 'KOLI VILLAGE', harbour: 'HARBOUR', pyd: 'PYDHONIE', pydSub: 'TODAY: A BAZAAR', breach: 'GREAT BREACH',
        hornby: 'HORNBY VELLARD', acres: '≈ 400 ACRES', colaba: 'COLABA', owi: "OLD WOMAN'S ISLAND", causeway: 'COLABA CAUSEWAY', marine: 'MARINE DRIVE', mumbai: 'MUMBAI', today: 'TODAY',
        c20: '1900s', sea: 'ALL OF THIS WAS SEA', india: 'INDIA', city: "TODAY'S ISLAND CITY",
        isl: { colaba: 'COLABA', owi: "OLD WOMAN'S", bombay: 'BOMBAY', mazagaon: 'MAZAGAON', worli: 'WORLI', parel: 'PAREL', mahim: 'MAHIM' } },
  te: { recon: 'ఊహాచిత్రం · పునర్నిర్మాణం', shapes: 'దీవుల ఆకారాలు సుమారుగా', koli: 'కోలీ గ్రామం', harbour: 'ఓడరేవు', pyd: 'పైధోనీ', pydSub: 'ఇప్పుడు బజార్', breach: 'గ్రేట్ బ్రీచ్',
        hornby: 'హార్న్‌బీ వెల్లార్డ్', acres: '≈ 400 ఎకరాలు', colaba: 'కొలాబా', owi: 'చిన్న కొలాబా', causeway: 'కొలాబా కాజ్‌వే', marine: 'మెరైన్ డ్రైవ్', mumbai: 'ముంబై', today: 'ఇప్పుడు',
        c20: '1900లు', sea: 'ఇదంతా ఒకప్పుడు సముద్రం', india: 'భారతదేశం', city: 'ఇప్పటి ముంబై నగరం',
        isl: { colaba: 'కొలాబా', owi: 'చిన్న కొలాబా', bombay: 'బొంబాయి', mazagaon: 'మజ్‌గావ్', worli: 'వర్లీ', parel: 'పరేల్', mahim: 'మాహిం' } },
}[LANG];

/* ---------- renderer / scene ---------- */
const canvas = document.getElementById('c');
const R = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
const DRAFT = P.get('draft') === '1';
R.setSize(W, H, false); R.setPixelRatio(DRAFT ? .5 : 1); R.toneMapping = THREE.ACESFilmicToneMapping; R.outputColorSpace = THREE.SRGBColorSpace;
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
const scene = new THREE.Scene(); scene.fog = new THREE.Fog(0xdde3e0, 900, 5200);
const cam = new THREE.PerspectiveCamera(34, W / H, 2, 14000);
const skyG = new THREE.SphereGeometry(11000, 32, 16); skyG.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(skyG.attributes.position.count * 3), 3));
const sky = new THREE.Mesh(skyG, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide, fog: false })); scene.add(sky);
const hemi = new THREE.HemisphereLight('#d6e6f7', '#6e6448', 1); scene.add(hemi);
const sun = new THREE.DirectionalLight('#ffe4bd', 3); sun.castShadow = true; sun.shadow.mapSize.set(DRAFT ? 1024 : 2048, DRAFT ? 1024 : 2048); sun.shadow.bias = -0.0005; sun.shadow.normalBias = .8; scene.add(sun, sun.target);

/* time of day: [t, sunElev, sunAz, sunCol, sunI, hemiI, skyTop, skyHor, fog, exposure] — morning → day → golden → dusk → a bright, readable night */
const TOD = [
  [0, 30, 100, '#fff0da', 3.0, 1.05, '#6f9cc8', '#d9e4e6', '#dfe5e2', 1.02],
  [S(10) + 1, 40, 120, '#fff0da', 3.2, 1.05, '#6f9cc8', '#d9e4e6', '#dfe5e2', 1.02],
  [S(11) + 1, 34, 130, '#eef0f2', 2.0, 1.2, '#73839a', '#b5bec6', '#b3bbc2', 1.0],      // grey sky over the breach
  [E(13), 34, 130, '#eef0f2', 2.0, 1.2, '#73839a', '#b5bec6', '#b3bbc2', 1.0],
  [E(14), 24, 200, '#ffe0b0', 3.3, 1.0, '#7393bd', '#efd9b8', '#e3d8c6', 1.02],         // clearing after the wall
  [S(16), 40, 170, '#fff0da', 3.2, 1.05, '#6f9cc8', '#d9e4e6', '#dfe5e2', 1.02],
  [S(23), 40, 170, '#fff0da', 3.2, 1.05, '#6f9cc8', '#d9e4e6', '#dfe5e2', 1.02],
  [S(24), 16, 245, '#ffc684', 3.1, .95, '#7a8fb8', '#f0c49a', '#e7cfb5', 1.02],         // golden at Colaba
  [S(29), 10, 258, '#ffb27a', 2.6, .85, '#5b6e9c', '#eab08c', '#d6b4a2', 1.0],
  [S(31), 3, 265, '#ff9e6a', 1.6, .7, '#34477a', '#d98f72', '#a48b8a', 1.02],          // dusk on Back Bay
  [S(32), -8, 270, '#a9bcff', .95, .85, '#1a2c55', '#465a86', '#33415e', 1.6],       // night, moonlit and readable
  [S(36) + 1.6, -8, 270, '#a9bcff', .95, .85, '#1a2c55', '#465a86', '#33415e', 1.6],
  [S(37) - .3, 1, 235, '#ff8a4a', .45, .4, '#1b2440', '#e3753a', '#5a4a52', 1.3],     // last light: a dark skyline against the glow, like the real dusk shot that follows
  [D, 1, 235, '#ff8a4a', .45, .4, '#1b2440', '#e3753a', '#5a4a52', 1.3],
];
let NIGHT = 0;
function applyTOD(t) {
  let i = 0; while (i < TOD.length - 2 && t > TOD[i + 1][0]) i++;
  const a = TOD[i], b = TOD[i + 1], k = ss((t - a[0]) / Math.max(.001, b[0] - a[0]));
  const el = lerp(a[1], b[1], k) * Math.PI / 180, az = lerp(a[2], b[2], k) * Math.PI / 180;
  const dir = new THREE.Vector3(Math.cos(el) * Math.sin(az), Math.sin(Math.max(el, .35)), -Math.cos(el) * Math.cos(az)).normalize();
  sun.color.copy(mixC(C(a[3]), C(b[3]), k)); sun.intensity = lerp(a[4], b[4], k); hemi.intensity = lerp(a[5], b[5], k);
  const top = mixC(C(a[6]), C(b[6]), k), hor = mixC(C(a[7]), C(b[7]), k), fog = mixC(C(a[8]), C(b[8]), k);
  scene.fog.color.copy(fog); R.toneMappingExposure = lerp(a[9], b[9], k);
  const pos = skyG.attributes.position, col = skyG.attributes.color;
  for (let j = 0; j < pos.count; j++) { const y = pos.getY(j) / 11000; const c = y < 0 ? fog : hor.clone().lerp(top, ss(y * 6)); col.setXYZ(j, c.r, c.g, c.b); }
  col.needsUpdate = true;
  NIGHT = ss(seg(t, S(32) - 2.5, S(32) + .6));
  return dir;
}

/* ---------- geography (real coastline; islands approximate) ---------- */
const ISL = G.ISL, CITY = G.CITY, ZONES = G.ZONES, ARC = G.ARC, WALL = G.WALL;
const inPoly = (x, z, p) => { let c = false; for (let i = 0, j = p.length - 1; i < p.length; j = i++) { const [xi, zi] = p[i], [xj, zj] = p[j]; if (((zi > z) !== (zj > z)) && (x < (xj - xi) * (z - zi) / (zj - zi) + xi)) c = !c; } return c; };
const segD = (x, z, a, b) => { const dx = b[0] - a[0], dz = b[1] - a[1]; const u = clamp(((x - a[0]) * dx + (z - a[1]) * dz) / (dx * dx + dz * dz)); return Math.hypot(x - a[0] - u * dx, z - a[1] - u * dz); };
const polyD = (x, z, p) => { let d = 1e9; for (let i = 0, j = p.length - 1; i < p.length; j = i++) d = Math.min(d, segD(x, z, p[j], p[i])); return inPoly(x, z, p) ? -d : d; };
const islandAt = (x, z) => { for (const k in ISL) if (inPoly(x, z, ISL[k])) return k; return null; };
const zoneAt = (x, z) => { for (const k of ['bb', 'cause', 'g1', 'flats', 'docks', 'marsh', 'marsh2', 'misc']) for (const p of ZONES[k]) if (inPoly(x, z, p)) return k; return null; };
const landAt = (x, z) => islandAt(x, z) || (inPoly(x, z, CITY) ? (zoneAt(x, z) || 'misc') : null);
const big = k => ZONES[k].reduce((a, p) => (p.length > a.length ? p : a), []);
const HILLC = G.hillC, HILLR = G.hillR;
const FORT = [-30, 490], MANDVI = [-5, 330];   // the Koli village sits on the east shore, just north of where our town starts
const ROADF = (() => { const f = big('flats'); const [cx, cz] = cen(f); return [[WALL[0][0] + 8, WALL[0][1] - 25], [cx - 10, cz + 10], [cx + 70, cz + 30], [-120, 90]]; })();   // first road across the wall's land

/* ---------- terrain ---------- */
const { X0, X1, Z0, Z1, STEP, NX, NZ } = G.grid;
const tg = new THREE.PlaneGeometry(X1 - X0, Z1 - Z0, NX - 1, NZ - 1); tg.rotateX(-Math.PI / 2); tg.translate((X0 + X1) / 2, 0, (Z0 + Z1) / 2);
const TP = tg.attributes.position, NV = TP.count;
const tcol = new Float32Array(NV * 3); tg.setAttribute('color', new THREE.BufferAttribute(tcol, 3));
const H16 = dec(G.h, Int16Array), N16 = dec(G.nz, Int16Array), ISLM = dec(G.isl, Uint8Array), CITYM = dec(G.city, Uint8Array), HILLM = dec(G.hill, Uint8Array);
const base = new Float32Array(NV), nz = new Float32Array(NV), mH = new Float32Array(NV);
const MK = {}; for (const k in G.masks) { const m = dec(G.masks[k], Uint8Array); MK[k] = new Float32Array(NV); for (let i = 0; i < NV; i++) MK[k][i] = m[i] / 255; }
for (let i = 0; i < NV; i++) { base[i] = H16[i] / 100; nz[i] = N16[i] / 100; mH[i] = HILLM[i] / 255; base[i] = lerp(base[i], -.35 + nz[i] * .12, MK.g1[i]); }
const devT = new Float32Array(NV).fill(1e9);   // when buildings arrive at this spot (ground turns to streets)
const terrain = new THREE.Mesh(tg, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .96 }));
terrain.receiveShadow = true; terrain.castShadow = true; scene.add(terrain);
const COLS = { deep: C('#1f4e5a'), mid: C('#3f8a8c'), shoal: C('#9db99c'), mud: C('#7a7058'), wet: C('#857a5a'), mudwet: C('#5e5544'), sand: C('#cdbb8a'),
  grass: C('#86a04e'), grass2: C('#6a8c3c'), hill: C('#557a37'), rock: C('#8c826a'), fresh: C('#9a7f52'), urban: C('#bdb19a'), foam: C('#eef2ee') };
const HC = new THREE.Color();

/* ---------- the land's state at (state) time t ---------- */
function landProgress(t) {
  return {
    g1: ss(seg(t, E(8) + .2, E(9) - .2)),
    drain: seg(t, lerp(S(16), E(16), .3), E(16) + 1.4),
    fillF: ss(seg(t, S(17) - .3, S(18) + .3)),
    hill: ss(seg(t, S(21) + .2, E(23) + .3)),
    marsh2: ss(seg(t, S(23), E(23) + 1.2)),
    cause: seg(t, E(27) - .6, S(28) + .8),
    dk: ss(seg(t, S(28) + 1.2, S(29) + .3)),
    bb: ss(seg(t, S(31), E(31) + .2)),
  };
}
function updateTerrain(t, lp, ty) {
  const settleF = ss(seg(t, S(18), S(19))), settleM = ss(seg(t, E(23), S(25))), settleC = ss(seg(t, S(29), S(30)));
  for (let i = 0; i < NV; i++) {
    const x = TP.getX(i), z = TP.getZ(i); let h = base[i], fresh = 0; const n = nz[i];
    let m = MK.g1[i]; if (m > 0) { h = lerp(h, 1.5 + n * .2, m * lp.g1); fresh = Math.max(fresh, m * lp.g1); }
    m = MK.flats[i]; if (m > 0) { const u = clamp((x + 300) / 150); const dp = clamp((lp.drain * 1.3 - u) / .3); h = lerp(h, .7 + n * .5, m * dp); h = lerp(h, 1.4 + n * .25, m * lp.fillF); fresh = Math.max(fresh, m * Math.max(dp * .35, lp.fillF) * (1 - settleF * .8)); }
    if (mH[i] > 0) h -= Math.max(0, h - (1.8 + n * .2)) * lp.hill * clamp(mH[i] * 3);
    m = MK.marsh[i]; if (m > 0) { const d = Math.hypot(x - HILLC[0], z - HILLC[1]); const p = clamp((lp.hill * 1.6 - d / 700) / .6); h = lerp(h, 1.4 + n * .2, m * p); fresh = Math.max(fresh, m * p * (1 - settleM * .8)); }
    m = MK.marsh2[i]; if (m > 0) { h = lerp(h, 1.4 + n * .2, m * lp.marsh2); fresh = Math.max(fresh, m * lp.marsh2 * (1 - settleM * .8)); }
    m = MK.cause[i]; if (m > 0) { const u = clamp((z - 540) / 350); const p = clamp((lp.cause * 1.25 - u) / .25); h = lerp(h, 1.5 + n * .15, m * p); fresh = Math.max(fresh, m * p * (1 - settleC * .8)); }
    m = Math.max(MK.docks[i], MK.misc[i]); if (m > 0) { h = lerp(h, 1.5, m * lp.dk); fresh = Math.max(fresh, m * lp.dk * (1 - settleC * .8)); }
    m = MK.bb[i]; if (m > 0) { const u = clamp((z - 230) / 310); const p = clamp((lp.bb * 1.3 - (1 - u) * .3) / .7); h = lerp(h, 1.5, m * p); fresh = Math.max(fresh, m * p); }
    TP.setY(i, h);
    let c; const d = ty - h;
    if (d > 2.5) c = COLS.deep; else if (d > .6) c = HC.copy(COLS.mid).lerp(COLS.deep, (d - .6) / 1.9); else if (d > 0) c = HC.copy(COLS.shoal).lerp(COLS.mid, d / .6);      // seen through the water: shallows
    else if (h < .3) c = HC.copy(COLS.mudwet).lerp(COLS.wet, clamp((h - ty) / .6));
    else if (h < 1.15) c = HC.copy(COLS.wet).lerp(COLS.sand, clamp((h - .3) / .5));
    else if (h < 6) c = HC.copy(COLS.grass).lerp(COLS.grass2, clamp(.5 + n)); else c = HC.copy(COLS.hill).lerp(COLS.rock, clamp((h - 16) / 10));
    if (h > ty && fresh > 0) c = HC.clone().copy(c).lerp(COLS.fresh, fresh * .85);
    if (MK.flats[i] > .2 && h > ty && lp.fillF < 1) c = HC.clone().copy(c).lerp(COLS.mudwet, MK.flats[i] * (1 - lp.fillF) * .9);
    if (t > devT[i] && h > 1) c = HC.clone().copy(c).lerp(COLS.urban, .75 * ss((t - devT[i]) / 1.5));
    const zsum = MK.flats[i] + MK.marsh[i] + MK.marsh2[i] + MK.cause[i] + MK.g1[i]; const fd = h - ty; if (zsum < .2 && fd > -.35 && fd < .14) { const f = (1 - Math.abs(fd + .1) / .35) * (.55 + .45 * Math.sin(n * 31 + t * 2.4 + x * .05)); if (f > 0) c = HC.clone().copy(c).lerp(COLS.foam, clamp(f) * .75); }   // surf line
    tcol[i * 3] = c.r; tcol[i * 3 + 1] = c.g; tcol[i * 3 + 2] = c.b;
  }
  TP.needsUpdate = true; tg.attributes.color.needsUpdate = true; tg.computeVertexNormals();
}
function hAt(x, z) { const fx = clamp((x - X0) / STEP, 0, NX - 1.001), fz = clamp((z - Z0) / STEP, 0, NZ - 1.001); const ix = Math.floor(fx), iz = Math.floor(fz), ax = fx - ix, az = fz - iz;
  const g = (a, b) => TP.getY(b * NX + a); return lerp(lerp(g(ix, iz), g(ix + 1, iz), ax), lerp(g(ix, iz + 1), g(ix + 1, iz + 1), ax), az); }

/* ---------- the land around the story: Salsette to the north, the mainland to the east (muted, fixed) ---------- */
{ const mat = new THREE.MeshStandardMaterial({ color: '#7f8f6a', roughness: 1 }); for (const p of G.OUTER) { const sh = new THREE.Shape(p.map(([x, z]) => new THREE.Vector2(x, -z)));
    const g = new THREE.ShapeGeometry(sh); g.rotateX(-Math.PI / 2); g.translate(0, 1.3, 0); const m = new THREE.Mesh(g, mat); m.receiveShadow = true; scene.add(m); } }
/* ---------- water: moving ripples (normal perturbation) so the sea catches the light ---------- */
const waterMat = new THREE.MeshStandardMaterial({ color: '#3f8590', roughness: .2, metalness: .15, transparent: true, opacity: .8 });
const WU = { uT: { value: 0 } };
waterMat.onBeforeCompile = sh => {
  sh.uniforms.uT = WU.uT;
  sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWP;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvWP = (modelMatrix * vec4(transformed, 1.0)).xyz;');
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vWP; uniform float uT;')
    .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
      { vec2 p = vWP.xz; float t = uT;
        vec2 d1 = vec2(.071, .033), d2 = vec2(-.052, .118), d3 = vec2(.161, -.097), d4 = vec2(-.233, -.181), d5 = vec2(.37, .29);
        float a1 = cos(dot(p, d1) + t*1.1), a2 = cos(dot(p, d2) + t*1.6), a3 = cos(dot(p, d3) + t*2.2), a4 = cos(dot(p, d4) + t*2.9), a5 = cos(dot(p, d5) + t*3.7);
        vec2 g = .9*a1*d1 + .7*a2*d2 + .45*a3*d3 + .3*a4*d4 + .18*a5*d5;
        vec3 nw = normalize(vec3(-g.x*1.2, 1.0, -g.y*1.2)); normal = normalize((viewMatrix * vec4(nw, 0.0)).xyz); }`);
};
const bed = new THREE.Mesh(new THREE.PlaneGeometry(16000, 16000), new THREE.MeshBasicMaterial({ color: '#1c4652' })); bed.rotation.x = -Math.PI / 2; bed.position.y = -7.8; scene.add(bed);
const water = new THREE.Mesh(new THREE.PlaneGeometry(16000, 16000, 1, 1), waterMat); water.rotation.x = -Math.PI / 2; water.receiveShadow = true; scene.add(water);
function tide(t) {
  let y = .25 + .12 * Math.sin(t * .7);
  y = lerp(y, -.72, ss(seg(t, S(7) - .2, S(7) + 1.4)) * (1 - ss(seg(t, S(10), S(11)))));   // low tide: the shallow channel shows
  y = lerp(y, .8, ss(seg(t, S(12) - .4, S(12) + 1.2)) * (1 - ss(seg(t, S(14), S(15)))));     // high tide pours in through the breach
  return y;
}
/* surge through the breach: foam crests travelling inland across the gap */
const WMID = [(WALL[0][0] + WALL[1][0]) / 2, (WALL[0][1] + WALL[1][1]) / 2], WSPAN = Math.abs(WALL[1][1] - WALL[0][1]);
const crestTex = tex(64, 512, x => { const g = x.createLinearGradient(0, 0, 64, 0); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(.35, 'rgba(255,255,255,.9)'); g.addColorStop(.55, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  x.fillStyle = g; x.fillRect(0, 0, 64, 512); x.globalCompositeOperation = 'destination-out'; for (let k = 0; k < 160; k++) { x.fillStyle = `rgba(0,0,0,${.3 + rnd() * .6})`; x.beginPath(); x.arc(rnd() * 64, rnd() * 512, 2 + rnd() * 7, 0, 6.29); x.fill(); } });
const NCR = 9; const foamI = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: crestTex, color: '#f4f7f5', transparent: true, opacity: .85, depthWrite: false }), NCR); scene.add(foamI);
const FOAM = []; for (let i = 0; i < NCR; i++) FOAM.push({ o: i / NCR, z: (rnd() - .5) * 20, sp: .11 });

/* ---------- instancing helpers ---------- */
const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), Sc = new THREE.Vector3(), EU = new THREE.Euler();
const setI = (im, i, x, y, z, sx, sy, sz, ry = 0, rz = 0) => { EU.set(0, ry, rz); Q.setFromEuler(EU); V.set(x, y, z); Sc.set(Math.max(sx, 1e-4), Math.max(sy, 1e-4), Math.max(sz, 1e-4)); M4.compose(V, Q, Sc); im.setMatrixAt(i, M4); };
const plain = c => new THREE.MeshStandardMaterial({ color: c, roughness: .9 });

/* ---------- buildings: pitched-roof old town, flat-roof chawls, towers, Art Deco on Marine Drive ---------- */
const FAC = tex(128, 128, x => { x.fillStyle = '#fff'; x.fillRect(0, 0, 128, 128); for (let k = 0; k < 500; k++) { x.fillStyle = `rgba(120,100,70,${rnd() * .07})`; x.fillRect(rnd() * 128, rnd() * 128, 3, 3); }
  x.fillStyle = '#4a3a2c'; for (const wx of [16, 54, 92]) { x.fillRect(wx, 22, 18, 26); x.fillRect(wx, 76, 18, 26); } x.fillStyle = 'rgba(90,60,35,.35)'; x.fillRect(0, 60, 128, 5); });
const FAC_T = tex(128, 256, x => { x.fillStyle = '#fff'; x.fillRect(0, 0, 128, 256); x.fillStyle = '#3c4654'; for (let r = 0; r < 12; r++) for (let k = 0; k < 4; k++) x.fillRect(10 + k * 30, 8 + r * 20, 20, 12); });
const ROOFF = tex(64, 64, x => { x.fillStyle = '#e7e0d0'; x.fillRect(0, 0, 64, 64); x.strokeStyle = 'rgba(90,70,45,.45)'; x.lineWidth = 6; x.strokeRect(3, 3, 58, 58); x.fillStyle = 'rgba(70,60,50,.4)'; x.fillRect(40, 10, 12, 10); });
const matF = new THREE.MeshStandardMaterial({ map: FAC, roughness: .92 }), matR = new THREE.MeshStandardMaterial({ map: ROOFF, roughness: .95 }), matT = new THREE.MeshStandardMaterial({ map: FAC_T, roughness: .7 });
const prism = (() => { const g = new THREE.BufferGeometry(); const v = [-.5, 0, -.5, .5, 0, -.5, 0, .55, -.5, -.5, 0, .5, .5, 0, .5, 0, .55, .5];
  const idx = [0, 2, 1, 3, 4, 5, 0, 3, 5, 0, 5, 2, 1, 2, 5, 1, 5, 4, 0, 1, 4, 0, 4, 3]; g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setIndex(idx); g.computeVertexNormals(); return g.toNonIndexed(); })();
prism.computeVertexNormals();
const HCOL = ['#f1e7d3', '#e9dcc2', '#f3ebdb', '#e6d1a8', '#f0d9c6', '#dbe3d8', '#f1e2cd', '#ebd0b6', '#e0e5ea', '#f2d6a2', '#d9e7ef', '#efc9b8', '#e8c7a0', '#cfe0d5'];
const RCOL = ['#a5523a', '#b5603f', '#9a4a33', '#8f5a3c', '#b8714a', '#7d4a37'];
const LOTS = [];
const lotOK = (x, z) => !(Math.hypot(x - HILLC[0], z - HILLC[1]) < HILLR + 8);
let gi = 0;
for (let x = -560; x < 560; x += 8) { let gj = 0; gi++;
  for (let z = -900; z < 960; z += 8) { gj++;
    if (gi % 5 === 0 || gj % 4 === 0) continue;                 // streets: every 5th column and 4th row stay open
    if (rnd() < .16) continue;
    const jx = x + (rnd() - .5) * 2.2, jz = z + (rnd() - .5) * 2.2; const zone = landAt(jx, jz); if (!zone || !lotOK(jx, jz)) continue;
    if (ISL[zone] && polyD(jx, jz, ISL[zone]) > -4) continue;
    if (polyD(jx, jz, CITY) > -3) continue;
    let rd = 1e9; for (let q = 0; q < ROADF.length - 1; q++) rd = Math.min(rd, segD(jx, jz, ROADF[q], ROADF[q + 1]));
    if (rd < 5) continue;
    let ad = 1e9; for (let q = 0; q < ARC.length - 1; q++) ad = Math.min(ad, segD(jx, jz, ARC[q], ARC[q + 1]));
    if (ad < 16) continue;                                       // Marine Drive road, promenade and its own row of buildings
    const dF = Math.hypot(jx - FORT[0], jz - FORT[1]);
    let on = 1e9, type = 'flat';
    if (zone === 'bombay' && dF < 150) { on = S(3) + (dF / 150) * (E(5) - S(3)) + rnd() * .4; type = 'old'; }
    else if (zone === 'bombay') { if (rnd() < .3) continue; on = S(10) + (dF / 500) * (S(19) - S(10)) + rnd() * 1.5; type = dF < 320 ? 'old' : 'flat'; }
    else if (zone === 'g1') { on = E(9) - .3 + rnd() * .9; type = 'old'; }
    else if (zone === 'flats') { if (rd > 80 && rnd() < .5) continue; on = S(18) + .3 + rd / 18 + rnd() * .5; }
    else if (zone === 'worli' || zone === 'parel' || zone === 'mahim' || zone === 'mazagaon') { if (rnd() < .45) continue; on = S(20) + rnd() * (S(24) - S(20)); }
    else if (zone === 'marsh' || zone === 'marsh2') { if (rnd() < .35) continue; on = E(23) + rnd() * (S(29) - E(23)); }
    else if (zone === 'colaba' || zone === 'owi' || zone === 'cause') { on = S(28) + .6 + rnd() * 2.2; }
    else if (zone === 'docks' || zone === 'misc') { on = S(29) + rnd() * 1.2; }
    else if (zone === 'bb') continue;
    const southTower = Math.hypot(jx + 150, jz - 600) < 80 || Math.hypot(jx + 420, jz - 300) < 70 || Math.hypot(jx + 330, jz - 200) < 50;   // Cuffe Parade / Nariman Point, Malabar Hill
    const tower = southTower ? rnd() < .4 : rnd() < .02;
    const w = 4.6 + rnd() * 2, h = type === 'old' ? 2.4 + rnd() * 1.6 : 3 + rnd() * 3.5;
    LOTS.push({ x: jx, z: jz, w, d: 4.4 + rnd() * 2, h, ry: (rnd() - .5) * .08, on, zone, type, tower, th: tower ? 9 + rnd() * 13 : h });
  } }
const N_L = LOTS.length;
const bodyI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), [matF, matF, matR, matR, matF, matF], N_L);
const roofI = new THREE.InstancedMesh(prism, new THREE.MeshStandardMaterial({ roughness: .85, flatShading: true }), N_L);
const towerI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), [matT, matT, matR, matR, matT, matT], N_L);
for (const m of [bodyI, roofI, towerI]) { m.castShadow = m.receiveShadow = true; scene.add(m); }
LOTS.forEach((l, i) => { bodyI.setColorAt(i, C(HCOL[(rnd() * HCOL.length) | 0])); roofI.setColorAt(i, C(RCOL[(rnd() * RCOL.length) | 0])); towerI.setColorAt(i, C(['#e8e4dc', '#d7dde3', '#efe6d4', '#cfd7d2'][(rnd() * 4) | 0])); });
for (const l of LOTS) { const ix = Math.round((l.x - X0) / STEP), iz = Math.round((l.z - Z0) / STEP);
  for (let a = -2; a <= 2; a++) for (let b = -2; b <= 2; b++) { const j = (iz + b) * NX + ix + a; if (j >= 0 && j < NV) devT[j] = Math.min(devT[j], l.on + .2); } }
const winMat = new THREE.MeshBasicMaterial({ color: '#ffd28a', transparent: true, opacity: 0, fog: false });
const winI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), winMat, N_L); scene.add(winI);
/* market awnings along the old town's streets */
const AWN = LOTS.filter(l => l.type === 'old' && rnd() < .18).map(l => ({ x: l.x + l.w * .62, z: l.z, on: l.on + .3 }));
const awnI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, .25, 1), new THREE.MeshStandardMaterial({ roughness: .8 }), AWN.length); AWN.forEach((a, i) => awnI.setColorAt(i, C(['#c0392b', '#e1a23a', '#2e7d6b', '#d35400', '#8e44ad'][i % 5]))); scene.add(awnI);

/* ---------- Koli villages: thatched huts, beached boats, nets drying, palms ---------- */
const KOLI = [[-205, -520], [-235, 830], [-20, -600], MANDVI];
const HUTS = [], BEACH = [], NETS = [];
for (const [cx, cz] of KOLI) { for (let i = 0; i < 16; i++) { const x = cx + (rnd() - .5) * 46, z = cz + (rnd() - .5) * 46; if (islandAt(x, z)) HUTS.push([x, z, rnd() * 6]); }
  for (let i = 0; i < 6; i++) { const a = rnd() * 6.28, r = 28 + rnd() * 18; const x = cx + Math.cos(a) * r, z = cz + Math.sin(a) * r; if (!islandAt(x, z)) BEACH.push([x, z, rnd() * 6]); }
  for (let i = 0; i < 5; i++) NETS.push([cx + (rnd() - .5) * 40, cz + (rnd() - .5) * 40, rnd() * 3]); }
const hutI = new THREE.InstancedMesh(new THREE.ConeGeometry(2.2, 2.8, 7).translate(0, 1.4, 0), new THREE.MeshStandardMaterial({ color: '#a8874f', roughness: 1, flatShading: true }), HUTS.length); hutI.castShadow = true; scene.add(hutI);
const hullG = new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0);
const beachI = new THREE.InstancedMesh(hullG, plain('#6e4b2c'), BEACH.length); scene.add(beachI);
const netI = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#3b3a35', transparent: true, opacity: .55, depthWrite: false }), NETS.length); scene.add(netI);
/* trees and palms on the original islands */
const TREES = []; for (let i = 0; i < 2600; i++) { const x = -560 + rnd() * 1120, z = -900 + rnd() * 1860; const k = islandAt(x, z); if (!k || polyD(x, z, ISL[k]) > -6) continue; if (Math.hypot(x - FORT[0], z - FORT[1]) < 120) continue; TREES.push([x, z, 4 + rnd() * 5, rnd() < .5]); }
const trunkI = new THREE.InstancedMesh(new THREE.CylinderGeometry(.3, .45, 1, 5), plain('#6b5133'), TREES.length);
const crownI = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshStandardMaterial({ roughness: 1, flatShading: true }), TREES.length);
trunkI.castShadow = crownI.castShadow = true; scene.add(trunkI, crownI); TREES.forEach((tr, i) => crownI.setColorAt(i, new THREE.Color().setHSL(.24 + rnd() * .07, .42, .26 + rnd() * .1)));
const PALMS = []; for (const k in ISL) { const p = ISL[k]; for (let i = 0; i < 70; i++) { const a = p[(rnd() * p.length) | 0]; const [cx, cz] = cen(p); const u = .03 + rnd() * .06; const x = lerp(a[0], cx, u), z = lerp(a[1], cz, u); if (polyD(x, z, p) > -2) continue; PALMS.push([x, z, 6 + rnd() * 3]); } }
const palmT = new THREE.InstancedMesh(new THREE.CylinderGeometry(.2, .32, 1, 5), plain('#7a5b3a'), PALMS.length), palmC = new THREE.InstancedMesh(new THREE.ConeGeometry(2.2, 1.0, 7), plain('#4f7d33'), PALMS.length); palmT.castShadow = palmC.castShadow = true; scene.add(palmT, palmC);

/* ---------- harbour: ships at anchor off the Fort, lighters carrying cargo to the quay, crates piling up ---------- */
const NS = 8; const shipI = new THREE.InstancedMesh(hullG, plain('#4a3222'), NS), mastI = new THREE.InstancedMesh(new THREE.CylinderGeometry(.35, .45, 1, 6).translate(0, .5, 0), plain('#3d2a1a'), NS * 2), shipSail = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshStandardMaterial({ color: '#f3ede0', side: THREE.DoubleSide }), NS * 2);
shipI.castShadow = mastI.castShadow = true; scene.add(shipI, mastI, shipSail);
const SHIPS = []; for (let i = 0; i < NS; i++) SHIPS.push({ x: 120 + (i % 4) * 55 + rnd() * 15, z: 380 + Math.floor(i / 4) * 90 + rnd() * 20, a: S(4) + i * .3, sx: 520 + rnd() * 200 });
const QUAY = [10, 470];
const NB = 30; const boatI = new THREE.InstancedMesh(hullG, plain('#6e4b2c'), NB), sailI = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshStandardMaterial({ color: '#efe6d2', side: THREE.DoubleSide }), NB); boatI.castShadow = true; scene.add(boatI, sailI);
const routes = [...SHIPS.slice(0, 6).map(s => [[s.x - 8, s.z], [QUAY[0] + 15, QUAY[1] + (s.z - 450) * .2]]), [[-260, -480], [-330, -430], [-380, -520]], [[-260, 800], [-320, 760], [-360, 860]], [[-20, -860], [-80, -900], [10, -940]], [[90, 240], [160, 260], [230, 200]]];
const BOATS = []; for (let i = 0; i < NB; i++) BOATS.push({ r: routes[i % routes.length], o: rnd(), sp: .03 + rnd() * .025, cargo: i % routes.length < 6 });
const crateI = new THREE.InstancedMesh(new THREE.BoxGeometry(1.3, 1, 1.3), new THREE.MeshStandardMaterial({ roughness: .9 }), 48); for (let i = 0; i < 48; i++) crateI.setColorAt(i, C(['#8a6a42', '#a7865a', '#6d5537', '#b49a70'][i % 4])); crateI.castShadow = true; scene.add(crateI);
const ferry = new THREE.Mesh(new THREE.BoxGeometry(9, 1.8, 3.4).translate(0, .9, 0), plain('#6e4b2c')); ferry.castShadow = true; scene.add(ferry);

/* ---------- people (small, only where work happens) and carts ---------- */
const NP = 420; const pplI = new THREE.InstancedMesh(new THREE.CapsuleGeometry(.2, .55, 2, 6), new THREE.MeshStandardMaterial({ roughness: .8 }), NP); pplI.castShadow = true; scene.add(pplI);
const CL = ['#efe9dc', '#e4dccb', '#efe9dc', '#9c4a34', '#3e5f7e', '#c99a3e', '#e4dccb', '#4d4a44'];
const PPL = []; for (let i = 0; i < NP; i++) { PPL.push({ k: i < 60 ? 'wade' : i < 140 ? 'fill' : i < 220 ? 'wall' : i < 300 ? 'dig' : i < 350 ? 'cause' : i < 400 ? 'prom' : 'quay', a: rnd(), b: rnd(), p: rnd() * 6.28 }); pplI.setColorAt(i, C(CL[(rnd() * CL.length) | 0])); }
const basketI = new THREE.InstancedMesh(new THREE.BoxGeometry(.6, .4, .6), plain('#8a6a42'), 50); scene.add(basketI);
const cartI = new THREE.InstancedMesh(new THREE.BoxGeometry(1.6, .8, 1).translate(0, .4, 0), plain('#7d5a35'), 30); cartI.castShadow = true; scene.add(cartI);
const G1C = cen(big('g1'));

/* ---------- the wall (Hornby Vellard): earth core leads, stone facing follows, built from both ends ---------- */
const NWS = 48;
const trap = (b, tp, h) => { const sh = new THREE.Shape(); sh.moveTo(-b / 2, 0); sh.lineTo(b / 2, 0); sh.lineTo(tp / 2, h); sh.lineTo(-tp / 2, h); sh.closePath(); const g = new THREE.ExtrudeGeometry(sh, { depth: 1, bevelEnabled: false }); g.translate(0, 0, -.5); return g; };
const stoneTex = tex(128, 128, x => { x.fillStyle = '#8f8c84'; x.fillRect(0, 0, 128, 128); for (let r = 0; r < 8; r++) for (let k = 0; k < 6; k++) { const v = 120 + rnd() * 50 | 0; x.fillStyle = `rgb(${v},${v - 4},${v - 12})`; x.fillRect(k * 22 + (r % 2) * 11 - 11, r * 16 + 1, 20, 14); } });
const wallFace = new THREE.InstancedMesh(trap(15, 6, 9.2), new THREE.MeshStandardMaterial({ map: stoneTex, roughness: .9 }), NWS),
      wallCore = new THREE.InstancedMesh(trap(11, 4.6, 9.6), new THREE.MeshStandardMaterial({ color: '#8b6a45', roughness: 1, flatShading: true }), NWS),
      wallTop = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), plain('#b5ab98'), NWS);
wallCore.castShadow = wallFace.castShadow = wallTop.castShadow = true; scene.add(wallCore, wallFace, wallTop);
const wbAt = t => 1.12 * ss(seg(t, S(13) + .4, lerp(S(14), E(14), .78)));
const WLEN = Math.hypot(WALL[1][0] - WALL[0][0], WALL[1][1] - WALL[0][1]), WANG = Math.atan2(WALL[1][0] - WALL[0][0], WALL[1][1] - WALL[0][1]);
const frontAt = t => { const fr = clamp(wbAt(t), 0, 1) / 2; return [lerp(WALL[0][0], WALL[1][0], fr), lerp(WALL[0][1], WALL[1][1], fr)]; };
const pileI = new THREE.InstancedMesh(new THREE.DodecahedronGeometry(1, 0), plain('#8b6a45'), 40); scene.add(pileI);

/* ---------- Marine Drive: the real Back Bay curve, promenade, Art Deco row, lamps (the Queen's Necklace), traffic ---------- */
const ARCL = (() => { let L = 0; const c = [0]; for (let i = 1; i < ARC.length; i++) { L += Math.hypot(ARC[i][0] - ARC[i - 1][0], ARC[i][1] - ARC[i - 1][1]); c.push(L); } return { c, L }; })();
const arcPt = u => { const s = clamp(u) * ARCL.L; let i = 1; while (i < ARC.length - 1 && ARCL.c[i] < s) i++; const k = (s - ARCL.c[i - 1]) / (ARCL.c[i] - ARCL.c[i - 1] || 1); return [lerp(ARC[i - 1][0], ARC[i][0], k), lerp(ARC[i - 1][1], ARC[i][1], k)]; };
const arcN = u => { const [a, b] = [arcPt(Math.max(0, u - .01)), arcPt(Math.min(1, u + .01))]; const tx = b[0] - a[0], tz = b[1] - a[1], L = Math.hypot(tx, tz) || 1; return [-tz / L, tx / L, Math.atan2(tx, tz)]; };   // normal pointing inland (east of the bay)
const inl = (u, d) => { const [x, z] = arcPt(u), [nx, nzz] = arcN(u); return [x + nx * d, z + nzz * d]; };
const NRS = 70; const roadI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, .3, 1), plain('#4f4c49'), NRS), promI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, .5, 1), plain('#cfc6b4'), NRS); roadI.receiveShadow = promI.receiveShadow = true; scene.add(roadI, promI);
const DECO = []; for (let i = 0; i < 26; i++) DECO.push({ u: .03 + i * .037, h: 5.5 + rnd() * 3, w: 10 + rnd() * 3, c: ['#efe0c8', '#f2d9c4', '#e6dcc0', '#f3e7cf', '#e9d1b8', '#dfe3da'][i % 6] });
const decoI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), new THREE.MeshStandardMaterial({ roughness: .85 }), DECO.length * 2); DECO.forEach((d, i) => { decoI.setColorAt(i * 2, C(d.c)); decoI.setColorAt(i * 2 + 1, C(d.c)); }); decoI.castShadow = decoI.receiveShadow = true; scene.add(decoI);
const decoWin = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), winMat, DECO.length); scene.add(decoWin);
const NL = 110; const lampI = new THREE.InstancedMesh(new THREE.SphereGeometry(1.3, 8, 6), new THREE.MeshBasicMaterial({ color: '#ffe0a0', fog: false }), NL); scene.add(lampI);
const glowI = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#ffbf5a', transparent: true, opacity: .42, depthWrite: false, fog: false }), NL); scene.add(glowI);
const NCAR = 60; const carI = new THREE.InstancedMesh(new THREE.BoxGeometry(2.2, .9, 1.2), new THREE.MeshBasicMaterial({ color: '#fff3d6', fog: false }), NCAR); scene.add(carI);
const refl = new THREE.Mesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#ffb65a', transparent: true, opacity: 0, depthWrite: false, fog: false })); scene.add(refl);   // the necklace's reflection on the bay

/* ---------- amber overlays ---------- */
const amberLine = (pts, closed, dashed, y = 3, w = 9, dl = 14, col = '#FFB224') => {
  const P2 = pts.slice(); if (closed) P2.push(P2[0]);
  const runs = []; if (!dashed) runs.push(P2); else { let acc = 0, on = true, cur = [P2[0]];
    for (let i = 0; i < P2.length - 1; i++) { let [x0, z0] = P2[i]; const [x1, z1] = P2[i + 1]; let L = Math.hypot(x1 - x0, z1 - z0);
      while (L > 1e-6) { const step = Math.min(L, dl - acc); const nx = x0 + (x1 - x0) * (step / L), nz2 = z0 + (z1 - z0) * (step / L);
        if (on) cur.push([nx, nz2]); x0 = nx; z0 = nz2; L -= step; acc += step;
        if (acc >= dl - 1e-6) { acc = 0; if (on) runs.push(cur); on = !on; cur = [[x0, z0]]; } } }
    if (on && cur.length > 1) runs.push(cur); }
  const pos = [];
  for (const r of runs) for (let i = 0; i < r.length - 1; i++) { const [x0, z0] = r[i], [x1, z1] = r[i + 1]; const L = Math.hypot(x1 - x0, z1 - z0) || 1; const nx = -(z1 - z0) / L * w / 2, nz2 = (x1 - x0) / L * w / 2;
    const e = w / 2 / L, ex = (x1 - x0) * e, ez = (z1 - z0) * e;
    pos.push(x0 - ex + nx, y, z0 - ez + nz2, x0 - ex - nx, y, z0 - ez - nz2, x1 + ex + nx, y, z1 + ez + nz2, x0 - ex - nx, y, z0 - ez - nz2, x1 + ex - nx, y, z1 + ez - nz2, x1 + ex + nx, y, z1 + ez + nz2); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0, depthTest: false, depthWrite: false, fog: false, side: THREE.DoubleSide }));
  m.renderOrder = 10; scene.add(m); return m; };
const ghostFill = (polys, y, col = '#FFB224') => { const grp = new THREE.Group(); const mat = new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0, depthTest: false, depthWrite: false, fog: false, side: THREE.DoubleSide });
  for (const poly of polys) { const sh = new THREE.Shape(poly.map(([x, z]) => new THREE.Vector2(x, -z))); const g = new THREE.ShapeGeometry(sh); g.rotateX(-Math.PI / 2); g.translate(0, y, 0); const m = new THREE.Mesh(g, mat); m.renderOrder = 9; grp.add(m); }
  scene.add(grp); grp.material = mat; return grp; };
const OUT = Object.values(ISL).map(p => amberLine(p, true, false, 4, 7));
const CITY_D = amberLine(CITY, true, true, 5, 6, 22, '#FFD27A');                 // today's coastline: the target
const GH_G1 = amberLine(big('g1'), true, true, 3, 1.4, 5), GH_WALL = amberLine([[WALL[0][0] - 7, WALL[0][1] + 8], [WALL[1][0] - 7, WALL[1][1] - 8]], false, true, 9, 2.6, 7);
const GH_HILL = amberLine(Array.from({ length: 40 }, (_, i) => [HILLC[0] + Math.cos(i / 40 * 6.28) * HILLR, HILLC[1] + Math.sin(i / 40 * 6.28) * HILLR]), true, true, 32, 4, 14);
const GH_MARSH = amberLine(big('marsh'), true, true, 4, 4, 18), GH_ARROW = amberLine([[HILLC[0] - 50, HILLC[1]], [-90, -300]], false, true, 24, 5, 14);
const CAUSE_L = [[-55, 560], cen(ISL.owi), cen(ISL.colaba)];
const GH_CAUSE = amberLine(CAUSE_L, false, true, 4, 3, 9);
const GF_G1 = ghostFill(ZONES.g1, 3), GF_MARSH = ghostFill(ZONES.marsh, 4), GF_FLATS = ghostFill(ZONES.flats, 3), GF_CITY = ghostFill([CITY], 2, '#FFD27A');
const TR_FLATS = amberLine(big('flats'), true, false, 4, 4.5); const TR_N = TR_FLATS.geometry.attributes.position.count;
const NRD = 40; const road2I = new THREE.InstancedMesh(new THREE.BoxGeometry(1, .3, 1), plain('#8a7a62'), NRD); road2I.receiveShadow = true; scene.add(road2I);
const roadPt = u => { const n = ROADF.length - 1, f = clamp(u) * n, i = Math.min(n - 1, Math.floor(f)), k = f - i; return [lerp(ROADF[i][0], ROADF[i + 1][0], k), lerp(ROADF[i][1], ROADF[i + 1][1], k)]; };
const RINGP = [G1C, WMID, cen(big('marsh')), cen(big('marsh2')), cen(big('cause'))];
const RINGS = RINGP.map(([x, z]) => { const m = new THREE.Mesh(new THREE.RingGeometry(16, 23, 48), new THREE.MeshBasicMaterial({ color: '#FFB224', transparent: true, opacity: 0, depthTest: false, fog: false, side: THREE.DoubleSide })); m.rotation.x = -Math.PI / 2; m.position.set(x, 6, z); m.renderOrder = 11; scene.add(m); return m; });
/* "was sea": amber wherever today's city stands on reclaimed land */
const seaTex = (() => { const c = document.createElement('canvas'); c.width = NX; c.height = NZ; const x = c.getContext('2d'); const img = x.createImageData(NX, NZ);
  for (let j = 0; j < NZ; j++) for (let i = 0; i < NX; i++) { const k = j * NX + i, q = k * 4; img.data[q] = 255; img.data[q + 1] = 178; img.data[q + 2] = 36; img.data[q + 3] = CITYM[k] && !ISLM[k] ? 160 : 0; }
  x.putImageData(img, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const seaOver = new THREE.Mesh(new THREE.PlaneGeometry(X1 - X0, Z1 - Z0), new THREE.MeshBasicMaterial({ map: seaTex, transparent: true, opacity: 0, depthTest: false, depthWrite: false, fog: false }));
seaOver.rotation.x = -Math.PI / 2; seaOver.position.set((X0 + X1) / 2, 7, (Z0 + Z1) / 2); seaOver.renderOrder = 9; scene.add(seaOver);

/* ---------- labels ---------- */
const ui = document.getElementById('ui'), svg = document.getElementById('lines'), yearB = document.querySelector('#year b'), yearI = document.querySelector('#year i'), yearD = document.getElementById('year');
const WC = cen(big('flats')), CAUSEC = cen(big('cause'));
const LBL = [
  ...Object.keys(ISL).map(k => ({ t: TX.isl[k], p: [...(k === 'bombay' ? [-150, 4, 300] : [cen(ISL[k])[0], 4, cen(ISL[k])[1]])], a: S(1) + 3.6 + .1 * Object.keys(ISL).indexOf(k), b: S(2) + 1.4, mini: true })),
  { t: TX.koli, p: [MANDVI[0], 4, MANDVI[1]], a: S(3) + .6, b: S(4) + .3 },
  { t: TX.harbour, p: [200, 4, 430], a: S(4) + .3, b: S(5) },
  { t: TX.pyd, s: TX.pydSub, p: [G1C[0], 6, G1C[1]], a: S(10) + .3, b: S(11) },
  { t: TX.breach, p: [WMID[0] + 20, 2, WMID[1]], a: S(11) + 1.0, b: S(13) },
  { t: TX.hornby, s: '1784', p: [WMID[0], 8, WMID[1]], a: lerp(S(14), E(14), .55), b: S(15) + 1 },
  { t: TX.acres, p: [WC[0], 6, WC[1]], a: S(17) + 1.4, b: S(18) + .6 },
  { t: TX.colaba, p: [...[cen(ISL.colaba)[0], 6, cen(ISL.colaba)[1]]], a: S(24) + .4, b: S(25) + 1 },
  { t: TX.owi, p: [cen(ISL.owi)[0], 5, cen(ISL.owi)[1]], a: S(26), b: S(27) + .5 },
  { t: TX.causeway, s: '1838', p: [CAUSEC[0], 6, CAUSEC[1]], a: S(28), b: S(29) },
  { t: TX.marine, p: [...(() => { const q = inl(.5, -6); return [q[0], 6, q[1]]; })()], a: S(33), b: S(34) - .1 },
  { t: TX.sea, p: [-150, 30, 60], a: S(36) + .6, b: S(37) + .2 },
];
LBL.forEach(L => { L.el = document.createElement('div'); L.el.className = 'pill' + (L.mini ? ' mini' : ''); L.el.innerHTML = L.t + (L.s ? `<small>${L.s}</small>` : ''); ui.appendChild(L.el);
  if (L.mini) return;
  L.ln = document.createElementNS('http://www.w3.org/2000/svg', 'line'); L.ln.setAttribute('stroke', '#FFB224'); L.ln.setAttribute('stroke-width', '5'); svg.appendChild(L.ln);
  L.dot = document.createElementNS('http://www.w3.org/2000/svg', 'circle'); L.dot.setAttribute('r', '11'); L.dot.setAttribute('fill', '#FFB224'); L.dot.setAttribute('stroke', '#0A0A0A'); L.dot.setAttribute('stroke-width', '4'); svg.appendChild(L.dot); });
const proj = p => { const v = new THREE.Vector3(...p).project(cam); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z]; };

/* ---------- camera ---------- */
const TOP_H = 3150, OVER = [[0, TOP_H, 70], [0, 0, 10]];           // straight down, north up: the map view
const MD_CAM = [[-430, 120, 150], [-150, 0, 520]];                  // Marine Drive from the Malabar Hill end, looking south along the curve
const KEYS = [
  [0, OVER[0], OVER[1]],
  [S(2) + .6, OVER[0], OVER[1]],
  [S(3), [140, 330, 760], [-20, 0, 470]],                             // down to the Fort shore
  [S(4) + .4, [330, 170, 650], [120, 0, 470]],                        // the harbour
  [S(5) + .3, [90, 55, 580], [-20, 8, 480]],                          // into the town
  [S(6), [G1C[0] + 220, 210, G1C[1] + 220], [G1C[0] + 10, 0, G1C[1] + 30]],                              // the next houses go where?
  [S(7) + .4, [G1C[0] + 105, 40, G1C[1] + 70], [G1C[0], 0, G1C[1]]],                          // low tide in the Pydhonie channel
  [S(9), [G1C[0] + 125, 95, G1C[1] + 95], [G1C[0], 0, G1C[1]]],
  [S(10) + .6, [G1C[0] + 105, 75, G1C[1] + 75], [G1C[0], 2, G1C[1]]],
  [S(11) + .3, [-60, 520, 180], [-260, 0, -110]],                     // the great gap
  [S(12) + .2, [-580, 110, -80], [-250, 0, -120]],                     // the sea pours in
  [E(12) + .3, [-540, 80, -190], [-240, 0, -120]],
  [S(13) + 1.6, [-350, 95, 60], [-270, 0, -130]],                     // stop the sea: along the wall line
  ...(() => { const [ax, az] = frontAt(S(14) + .2), [bx, bz] = frontAt(lerp(S(14), E(14), .5)); const dx = (WALL[1][0] - WALL[0][0]) / WLEN, dz = (WALL[1][1] - WALL[0][1]) / WLEN, nx = dz, nzz = -dx;   // along the wall, and its sea side
    return [
    [S(14), [ax - dx * 55 + nx * 30, 18, az - dz * 55 + nzz * 30], [ax + dx * 6, 2, az + dz * 6]],
    [lerp(S(14), E(14), .5), [bx - dx * 48 + nx * 26, 17, bz - dz * 48 + nzz * 26], [bx + dx * 10, 3, bz + dz * 10]],
    [lerp(S(14), E(14), .82), [-480, 140, 90], [-270, 0, -130]]]; })(),
  [S(15) + .3, [-470, 200, 40], [-230, 0, -120]],                      // behind the wall
  [E(16), [-520, 430, 120], [-220, 0, -120]],
  [S(17) + .2, [-520, 430, 120], [-220, 0, -120]],                     // (flash compare happens here)
  [E(18), [-420, 480, 160], [-200, 0, -100]],
  [S(19) + .4, OVER[0], OVER[1]],                                     // progress view
  [S(20) + .2, [300, 190, -220], [90, 12, -380]],                     // hills on Parel
  [S(22), [320, 240, -160], [-20, 0, -360]],
  [E(23) + .3, [300, 340, -80], [-60, 0, -330]],
  [S(24), [-150, 360, 1010], [-210, 0, 780]],                            // Colaba, golden light
  [S(25) + .4, [-60, 300, 900], [-160, 0, 700]],
  [S(27), [-40, 330, 860], [-120, 0, 660]],
  [S(28) + .6, [-60, 360, 900], [-150, 0, 690]],
  [S(29) + .3, OVER[0], OVER[1]],                                     // joined (flash compare)
  [S(31), [-560, 240, 280], [-190, 0, 400]],                          // Back Bay
  [S(32), MD_CAM[0], MD_CAM[1]],
  [S(34) - .3, [-470, 150, 170], [-160, 0, 500]],
  [S(34) + .4, OVER[0], OVER[1]],                                     // the whole story from above
  [S(36) + 1.6, OVER[0], OVER[1]],
  [S(37) - .2, [-275, 8, 300], [-170, 30, 620]],                     // low over the bay, looking at the skyline → the same view, for real
  [D, [-270, 9, 310], [-170, 30, 620]],
];
const CAMO = P.get('cam') ? P.get('cam').split(',').map(Number) : null;
function camAt(t) {
  if (CAMO) { cam.position.set(CAMO[0], CAMO[1], CAMO[2]); cam.lookAt(CAMO[3], CAMO[4], CAMO[5]); return; }
  let i = 0; while (i < KEYS.length - 2 && t > KEYS[i + 1][0]) i++;
  const [ta, pa, la] = KEYS[i], [tb, pb, lb] = KEYS[i + 1]; const k = ss((t - ta) / Math.max(.001, tb - ta));
  const dist = Math.hypot(pb[0] - pa[0], pb[2] - pa[2]); const lift = dist > 500 && pa[1] < 1500 && pb[1] < 1500 ? Math.sin(k * Math.PI) * Math.min(500, dist * .25) : 0;
  cam.position.set(lerp(pa[0], pb[0], k), lerp(pa[1], pb[1], k) + lift, lerp(pa[2], pb[2], k));
  cam.lookAt(lerp(la[0], lb[0], k), lerp(la[1], lb[1], k), lerp(la[2], lb[2], k));
}

/* ---------- then / now: the same camera flashes back to the earlier land for a second ---------- */
const FLASH = [
  { a: E(9) + .15, before: S(7) - .5, dur: .9 },                       // Pydhonie: water → land
  { a: S(17) + .1, before: S(11), dur: 1.2 },                          // behind the wall: sea → 400 acres
  { a: S(29) + .6, before: .5, dur: 1.2 },                             // seven islands → one island
];
const GROW = { a: S(34) + .7, b: Math.min(S(34) + 3.2, S(36) - .2) };                        // ending: islands → city in a rush
function stateTime(t) {
  for (const f of FLASH) { const u = t - f.a; if (u >= 0 && u < f.dur) { const ph = Math.floor(u / (f.dur / 4)); return ph % 2 === 0 ? f.before : t; } }
  if (t >= GROW.a - .45 && t < GROW.a) return .5;                     // the seven islands, at night
  if (t >= GROW.a && t < GROW.b) { const k = (t - GROW.a) / (GROW.b - GROW.a); return lerp(.5, S(33), Math.pow(k, 1.3)); }
  return t;
}

/* ---------- the India locator (2D, drawn over the 3D view at the start) ---------- */
const mapC = document.getElementById('map'), mx = mapC.getContext('2d');
const M43 = window.MB_MAP1843, m43 = new Image(); m43.src = M43.src; const srcEl = document.getElementById('src');
const SRC = { en: '1843 MAP OF THE ISLANDS · PUBLIC DOMAIN', te: '1843 నాటి దీవుల మ్యాప్ · PUBLIC DOMAIN' }[LANG];
const LL = G.ll, PX_LON = (H / 2) / (TOP_H * Math.tan(17 * Math.PI / 180)) * LL.kx, PX_LAT = PX_LON * LL.kz / LL.kx;
function drawMap(t) {
  const a0 = S(1) + .2, z1 = S(1) + 2.1, x0 = S(1) + 3.3, x1 = S(1) + 3.9, mA = S(1) + 2.0, mB = S(1) + 2.5;
  srcEl.style.opacity = 0; const vis = t < x1 ? 1 - ss(seg(t, x0, x1)) : 0; mapC.style.opacity = vis; if (vis <= 0) return;
  const k = Math.pow(ss(seg(t, a0, z1)), 1.6); const s0 = 34, s1 = PX_LON; const s = s0 * Math.pow(s1 / s0, k);
  const cIndia = [79.5, 21.5], cM = [LL.lon0, LL.lat0]; const f = 1 - Math.pow(s0 / s, 1.0) * (1 - 0) ; const w = clamp((Math.log(s) - Math.log(s0)) / (Math.log(s1) - Math.log(s0)));
  const cx = lerp(cIndia[0], cM[0], ss(Math.min(1, w * 3.2))), cy = lerp(cIndia[1], cM[1], ss(Math.min(1, w * 3.2)));
  const sx = s, sy = s * PX_LAT / PX_LON;
  const X = lon => W / 2 + (lon - cx) * sx, Y = lat => H / 2 - (lat - cy) * sy - (OVER[0][2] - OVER[1][2]) * 0;
  mx.fillStyle = '#123446'; mx.fillRect(0, 0, W, H);
  const path = polys => { mx.beginPath(); for (const p of polys) { p.forEach(([lo, la], i) => (i ? mx.lineTo(X(lo), Y(la)) : mx.moveTo(X(lo), Y(la)))); mx.closePath(); } };
  path(IN.land); mx.fillStyle = '#3d4a52'; mx.fill();
  path(IN.india); mx.fillStyle = '#e8dcc0'; mx.fill(); mx.lineWidth = 3; mx.strokeStyle = '#b9a77e'; mx.stroke();
  const fine = ss((w - .72) / .2); if (fine > 0) { mx.globalAlpha = fine; mx.fillStyle = '#123446'; mx.fillRect(0, 0, W, H); mx.beginPath();
      for (const p of G.OUTER) p.forEach(([x, z], i) => { const lo = LL.lon0 + x / LL.kx, la = LL.lat0 - z / LL.kz; i ? mx.lineTo(X(lo), Y(la)) : mx.moveTo(X(lo), Y(la)); });
      mx.fillStyle = '#a9a487'; mx.fill(); mx.globalAlpha = 1; }
  const cityA = ss(seg(t, z1 - .9, z1 - .2)); if (cityA > 0) { mx.beginPath(); CITY.forEach(([x, z], i) => { const lo = LL.lon0 + x / LL.kx, la = LL.lat0 - z / LL.kz; i ? mx.lineTo(X(lo), Y(la)) : mx.moveTo(X(lo), Y(la)); }); mx.closePath();
    mx.globalAlpha = Math.max(cityA, fine); mx.fillStyle = '#e8dcc0'; mx.fill(); mx.lineWidth = 8; mx.strokeStyle = '#FFD27A'; mx.setLineDash([22, 14]); mx.stroke(); mx.setLineDash([]); mx.globalAlpha = 1; }
  const mk = ss(seg(t, mA, mB)); srcEl.textContent = SRC; srcEl.style.opacity = mk * (1 - ss(seg(t, x0, x1)));
  if (mk > 0 && m43.complete) { const A = M43.A; const P0 = proj([A[0][2], 0, A[1][2]]), PX = proj([A[0][0] * m43.width + A[0][2], 0, A[1][0] * m43.width + A[1][2]]), PY = proj([A[0][1] * m43.height + A[0][2], 0, A[1][1] * m43.height + A[1][2]]);
    mx.save(); mx.globalAlpha = mk; mx.setTransform((PX[0] - P0[0]) / m43.width, (PX[1] - P0[1]) / m43.width, (PY[0] - P0[0]) / m43.height, (PY[1] - P0[1]) / m43.height, P0[0], P0[1]); mx.drawImage(m43, 0, 0); mx.restore(); }
  const pinA = 1 - ss(seg(t, z1 - 1.0, z1 - .4)); if (pinA > 0) { const px = X(72.84), py = Y(18.98); const r = 16 + 8 * Math.sin(t * 6);
    mx.globalAlpha = pinA; mx.fillStyle = '#FFB224'; mx.beginPath(); mx.arc(px, py, r, 0, 6.29); mx.fill(); mx.lineWidth = 6; mx.strokeStyle = '#0A0A0A'; mx.stroke();
    mx.font = LANG === 'te' ? "900 64px WhyTelugu" : "64px 'Archivo Black'"; mx.fillStyle = '#F4F1EA'; const right = px < 420; mx.textAlign = right ? 'left' : 'right'; mx.fillText(TX.mumbai, right ? px + 34 : px - 34, py + 20);
    if (w < .25) { mx.font = LANG === 'te' ? "900 56px WhyTelugu" : "52px 'Archivo Black'"; mx.textAlign = 'center'; mx.fillStyle = 'rgba(60,50,30,.75)'; mx.fillText(TX.india, X(79), Y(23)); }
    mx.globalAlpha = 1; }
}

/* ---------- frame ---------- */
function frame(tR) {
  const t = stateTime(tR);                         // the land's state (flashes, the final rush); camera, light, labels use real time
  camAt(tR); cam.updateMatrixWorld();
  const sdir = applyTOD(tR); WU.uT.value = tR;
  const look = new THREE.Vector3(); cam.getWorldDirection(look);
  const gpt = cam.position.clone().add(look.clone().multiplyScalar(cam.position.y / Math.max(.15, -look.y)));
  const cd = cam.position.distanceTo(gpt); scene.fog.near = cd * 1.2; scene.fog.far = cd * 5 + 600;
  const ext = clamp(cam.position.y * .75, 90, 1500); Object.assign(sun.shadow.camera, { left: -ext, right: ext, top: ext, bottom: -ext, near: 10, far: 7000 }); sun.shadow.camera.updateProjectionMatrix();
  sun.target.position.copy(gpt).setY(0); sun.position.copy(sun.target.position).addScaledVector(sdir, 3000);

  const lp = landProgress(t); const ty = tide(t); updateTerrain(t, lp, ty); water.position.y = ty;
  waterMat.color.copy(mixC(C('#3f8590'), C('#14284a'), NIGHT)); waterMat.color.lerp(C('#4a3a3c'), ss(seg(tR, S(37) - 1.2, S(37) - .3))); waterMat.color.lerp(C('#5b6b72'), ss(seg(tR, S(11), S(12))) * (1 - ss(seg(tR, E(13), S(14) + 1))));

  /* the surge through the breach */
  const surge = ss(seg(t, S(11) + .5, S(12) + .5)) * (1 - ss(seg(t, S(13) + 1, E(13) + .5)));
  FOAM.forEach((f, i) => { const u = ((f.o + t * f.sp) % 1); const x = WMID[0] - 160 + u * 280; const vis = surge * Math.pow(Math.sin(u * Math.PI), .6) * clamp((1 - wbAt(t)) * 1.5);
    setI(foamI, i, x, ty + .12, WMID[1] + f.z, (6 + 3 * Math.sin(u * 3.14)) * vis, 1, WSPAN * (.95 - u * .25) * vis, Math.sin(u * 6 + i) * .08); });
  foamI.instanceMatrix.needsUpdate = true;

  /* the wall */
  const wb = wbAt(t);
  for (let i = 0; i < NWS; i++) { const u = (i + .5) / NWS; const fromEnd = Math.min(u, 1 - u) * 2;
    const kc = eo(clamp((wb - fromEnd) * 10)), kf = eo(clamp((wb - .12 - fromEnd) * 10));
    const x = lerp(WALL[0][0], WALL[1][0], u), z = lerp(WALL[0][1], WALL[1][1], u), sl = WLEN / NWS * 1.03;
    setI(wallCore, i, x + .4, -3.2, z, kc, kc, sl * (kc > 0 ? 1 : 0), WANG); setI(wallFace, i, x, -3.4, z, kf, kf, sl * (kf > 0 ? 1 : 0), WANG); setI(wallTop, i, x, 5.9, z, 5.6 * kf, .4 * kf, sl * (kf > 0 ? 1 : 0), WANG); }
  wallCore.instanceMatrix.needsUpdate = wallFace.instanceMatrix.needsUpdate = wallTop.instanceMatrix.needsUpdate = true;
  const wash = seg(t, S(12) + .3, E(12) + .8);
  for (let i = 0; i < 40; i++) { const a = i / 40 * 6.28; const r = 5 + (i % 5) * 1.6; const k = t > S(12) - .2 && t < S(13) ? 1 - wash : 0; setI(pileI, i, WMID[0] + 40 + Math.cos(a) * r + wash * 30 * (i % 3), lerp(1.1, -2, wash), WMID[1] + Math.sin(a) * r, 2.4 * k, 1.6 * k, 2.4 * k, i); }
  pileI.instanceMatrix.needsUpdate = true;

  /* buildings */
  const towerK = ss(seg(t, S(29) + 1, S(32)));
  LOTS.forEach((l, i) => { const k = back(seg(t, l.on, l.on + .5)); const y = hAt(l.x, l.z); const ok = y > 1 && k > 0 ? 1 : 0;
    const isT = l.tower && towerK > 0; const h = isT ? lerp(l.h, l.th, towerK) : l.h; const kk = Math.min(k, 1.05) * ok;
    if (isT) { setI(towerI, i, l.x, y - .3, l.z, l.w * .9 * kk, h * k * ok, l.d * .9 * kk, l.ry); setI(bodyI, i, 0, -50, 0, 0, 0, 0); setI(roofI, i, 0, -50, 0, 0, 0, 0); }
    else { setI(towerI, i, 0, -50, 0, 0, 0, 0); setI(bodyI, i, l.x, y - .3, l.z, l.w * kk, h * k * ok, l.d * kk, l.ry);
      if (l.type === 'old') setI(roofI, i, l.x, y - .3 + h * k * ok, l.z, l.w * 1.08 * kk, 2.4 * kk, l.d * 1.08 * kk, l.ry); else setI(roofI, i, 0, -50, 0, 0, 0, 0); }
    const wk = NIGHT * ok * (k > .9 ? 1 : 0) * (i % 3 ? 1 : 0); setI(winI, i, l.x, y + h * (isT ? .55 : .5), l.z, l.w * (isT ? .92 : .72) * wk, h * (isT ? .8 : .4) * wk, l.d * (isT ? .92 : .72) * wk, l.ry); });
  bodyI.instanceMatrix.needsUpdate = roofI.instanceMatrix.needsUpdate = towerI.instanceMatrix.needsUpdate = winI.instanceMatrix.needsUpdate = true; winMat.opacity = .9 * NIGHT;
  AWN.forEach((a, i) => { const k = t > a.on ? 1 : 0; setI(awnI, i, a.x, hAt(a.x, a.z) + 1.3, a.z, 1.6 * k, k, 3.2 * k); }); awnI.instanceMatrix.needsUpdate = true;
  const hutK = 1 - ss(seg(t, S(23), S(26)));
  HUTS.forEach(([x, z, r], i) => setI(hutI, i, x, hAt(x, z) - .1, z, hutK, hutK, hutK, r)); hutI.instanceMatrix.needsUpdate = true;
  BEACH.forEach(([x, z, r], i) => { const y = hAt(x, z); const k = hutK; setI(beachI, i, x, Math.max(y, ty - .3) - .1, z, 1.6 * k, .8 * k, 5 * k, r, y > ty ? .25 : 0); }); beachI.instanceMatrix.needsUpdate = true;
  NETS.forEach(([x, z, r], i) => { const k = hutK * (hAt(x, z) > ty + .2 ? 1 : 0); setI(netI, i, x, hAt(x, z) + .12, z, 4 * k, 1, 2.4 * k, r); }); netI.instanceMatrix.needsUpdate = true;
  TREES.forEach(([x, z, h, early], i) => { const y = hAt(x, z); const dv = devT[Math.round((z - Z0) / STEP) * NX + Math.round((x - X0) / STEP)]; const k = early ? 1 : 1 - ss((t - dv) / 1.2);
    setI(trunkI, i, x, y + h * .25, z, k, h * .5 * k, k); setI(crownI, i, x, y + h * .62, z, h * .4 * k, h * .34 * k, h * .4 * k, i); }); trunkI.instanceMatrix.needsUpdate = crownI.instanceMatrix.needsUpdate = true;
  PALMS.forEach(([x, z, h], i) => { const y = hAt(x, z); setI(palmT, i, x, y + h / 2, z, 1, h, 1); setI(palmC, i, x, y + h, z, 1, 1, 1, i); }); palmT.instanceMatrix.needsUpdate = palmC.instanceMatrix.needsUpdate = true;

  /* harbour */
  const shipsOn = t > S(4) - .5 && t < S(31);
  SHIPS.forEach((s, i) => { const k = eo(seg(t, s.a, s.a + 2.5)); const vis = shipsOn && t > s.a ? 1 : 0; const x = lerp(s.sx, s.x, k), bob = Math.sin(t * 1.2 + i) * .15;
    setI(shipI, i, x, ty - .6 + bob, s.z, 5 * vis, 3.4 * vis, 19 * vis); setI(mastI, i * 2, x, ty + 2.6, s.z - 4, vis, 19 * vis, vis); setI(mastI, i * 2 + 1, x, ty + 2.6, s.z + 4, vis, 16 * vis, vis);
    setI(shipSail, i * 2, x, ty + 13, s.z - 4, 9 * vis, 8 * vis, 1, Math.PI / 2); setI(shipSail, i * 2 + 1, x, ty + 11, s.z + 4, 7 * vis, 7 * vis, 1, Math.PI / 2); });
  shipI.instanceMatrix.needsUpdate = mastI.instanceMatrix.needsUpdate = shipSail.instanceMatrix.needsUpdate = true;
  BOATS.forEach((b, i) => { const u = (b.o + t * b.sp) % 1, f = u * (b.r.length - 1), j = Math.min(b.r.length - 2, Math.floor(f)), k = f - j; const x = lerp(b.r[j][0], b.r[j + 1][0], k), z = lerp(b.r[j][1], b.r[j + 1][1], k);
    const wet = hAt(x, z) < ty - .3 ? 1 : 0; const vis = wet * (b.cargo ? (shipsOn && t > S(4) + 1 ? 1 : 0) : 1) * (t < S(32) ? 1 : 0); const ang = Math.atan2(b.r[j + 1][0] - b.r[j][0], b.r[j + 1][1] - b.r[j][1]);
    setI(boatI, i, x, ty - .2 + Math.sin(t * 2 + i) * .12, z, 1.8 * vis, 1 * vis, 5.5 * vis, ang); setI(sailI, i, x, ty + 3.2, z, 4 * vis, 4.8 * vis, 1, ang + Math.PI / 2); });
  boatI.instanceMatrix.needsUpdate = sailI.instanceMatrix.needsUpdate = true;
  const cr = Math.floor(48 * clamp(seg(t, S(4) + 1, S(11)))); for (let i = 0; i < 48; i++) { const k = i < cr && t < S(30) ? 1 : 0; setI(crateI, i, QUAY[0] - 8 - (i % 6) * 1.6, hAt(QUAY[0] - 8, QUAY[1]) + .5 + Math.floor(i / 24) * 1, QUAY[1] - 6 + Math.floor((i % 24) / 6) * 1.6, k, k, k); } crateI.instanceMatrix.needsUpdate = true;
  { const on = t > S(24) && t < S(28) + .5; ferry.visible = on; const u = seg(t, S(24), S(28)); const a = cen(ISL.owi), b = cen(ISL.colaba); ferry.position.set(lerp(a[0] + 30, b[0] + 40, u), ty - .2, lerp(a[1], b[1] - 40, u)); ferry.rotation.y = .6; }

  /* people and carts */
  const wadeK = ss(seg(t, S(7) + .6, S(7) + 1.4)) * (1 - ss(seg(t, S(8) + .3, E(8)))), fillK = ss(seg(t, S(8) + .8, E(8))) * (1 - ss(seg(t, S(10), S(10) + .6))),
        wallK = ss(seg(t, S(13) + .4, S(13) + 1)) * (1 - ss(seg(t, E(14), E(14) + .6))), digK = ss(seg(t, S(21), S(21) + .6)) * (1 - ss(seg(t, S(23) + 1, S(24)))),
        causeK = ss(seg(t, S(28), S(28) + .8)) * (1 - ss(seg(t, S(29) + 1, S(30)))), promK = ss(seg(t, S(32), S(33))), quayK = ss(seg(t, S(4) + 1, S(5))) * (t < S(11) ? 1 : 0);
  PPL.forEach((p, i) => { let x = 0, z = 0, k = 0, y = null;
    if (p.k === 'wade') { const u = (p.a + t * .03) % 1; x = G1C[0] + (u - .5) * 40; z = G1C[1] + (p.b - .5) * 50; k = wadeK; y = Math.max(hAt(x, z), ty - .9); }
    else if (p.k === 'fill') { x = G1C[0] + (p.a - .5) * 40; z = G1C[1] + (p.b - .5) * 60; k = fillK; }
    else if (p.k === 'wall') { const fr = clamp(wb, 0, 1) / 2; const u = p.a < .5 ? clamp(fr - p.b * .14, .005, .5) : clamp(1 - fr + p.b * .14, .5, .995); x = lerp(WALL[0][0], WALL[1][0], u) + (p.p / 6.28 - .5) * 4; z = lerp(WALL[0][1], WALL[1][1], u); k = wallK * (wb > .02 ? 1 : 0) * (i % 2); y = 6.1; }
    else if (p.k === 'dig') { const u = (((p.a + t * .05 * (p.b < .5 ? 1 : -1)) % 1) + 1) % 1; x = lerp(HILLC[0] - 30, -60, u * .9) + (p.b - .5) * 18; z = lerp(HILLC[1], -330, u * .9) + (p.b - .5) * 18; k = digK; }
    else if (p.k === 'cause') { const u = (((p.a + t * .025 * (p.b < .5 ? 1 : -1)) % 1) + 1) % 1; const f = u * 2, j = Math.min(1, Math.floor(f)); x = lerp(CAUSE_L[j][0], CAUSE_L[j + 1][0], f - j) + (p.b - .5) * 5; z = lerp(CAUSE_L[j][1], CAUSE_L[j + 1][1], f - j); k = causeK; }
    else if (p.k === 'prom') { const q = inl((((p.a + t * .004 * (p.b < .5 ? 1 : -1)) % 1) + 1) % 1, -3 - p.b * 2); x = q[0]; z = q[1]; k = promK; }
    else { x = QUAY[0] - 12 + p.a * 20; z = QUAY[1] - 15 + p.b * 30; k = quayK; }
    if (y === null) y = hAt(x, z); const ok = y > ty - 1 ? 1 : 0; setI(pplI, i, x, y + .5 + Math.abs(Math.sin(t * 6 + p.p)) * .07, z, k * ok, k * ok, k * ok); });
  pplI.instanceMatrix.needsUpdate = true;
  for (let i = 0; i < 50; i++) { const u = ((i * .137 + t * .9) % 1); const x = G1C[0] - 18 + (i % 10) * 4, z = G1C[1] - 25 + Math.floor(i / 10) * 12; setI(basketI, i, x, lerp(4.5, hAt(x, z) + .4, u), z, fillK, fillK, fillK, i); } basketI.instanceMatrix.needsUpdate = true;
  for (let i = 0; i < 30; i++) { const u = ((i / 30 + t * .06) % 1); const r = i % 2; const x = lerp(HILLC[0] - 40, -60, r ? 1 - u : u), z = lerp(HILLC[1] + (i % 3 - 1) * 10, -330, r ? 1 - u : u); setI(cartI, i, x, hAt(x, z), z, digK, digK, digK, Math.atan2(-60 - HILLC[0], -330 - HILLC[1])); } cartI.instanceMatrix.needsUpdate = true;

  /* Marine Drive */
  const roadK = ss(seg(t, S(31) + .5, E(31) + .3));
  for (let i = 0; i < NRS; i++) { const u0 = i / NRS, u1 = (i + 1) / NRS; const a = inl(u0, 4), b = inl(u1, 4), pa = inl(u0, -1.5), pb = inl(u1, -1.5); const vis = u0 < roadK ? 1 : 0;
    setI(roadI, i, (a[0] + b[0]) / 2, hAt((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) + .2, (a[1] + b[1]) / 2, 7 * vis, 1, Math.hypot(b[0] - a[0], b[1] - a[1]) * 1.06 * vis, Math.atan2(b[0] - a[0], b[1] - a[1]));
    setI(promI, i, (pa[0] + pb[0]) / 2, hAt((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2) + .25, (pa[1] + pb[1]) / 2, 3 * vis, 1, Math.hypot(pb[0] - pa[0], pb[1] - pa[1]) * 1.06 * vis, Math.atan2(pb[0] - pa[0], pb[1] - pa[1])); }
  roadI.instanceMatrix.needsUpdate = promI.instanceMatrix.needsUpdate = true;
  DECO.forEach((d, i) => { const k = back(seg(t, S(31) + .8 + d.u * 1.6, S(31) + 1.3 + d.u * 1.6)); const [x, z] = inl(d.u, 15); const [, , ang] = arcN(d.u); const y = hAt(x, z);
    setI(decoI, i * 2, x, y - .2, z, d.w * k, d.h * k, 8 * k, ang); setI(decoI, i * 2 + 1, x, y - .2 + d.h * k, z + 0, d.w * .7 * k, 1.4 * k, 6 * k, ang);
    const wk = NIGHT * k; setI(decoWin, i, x, y + d.h * .5, z, d.w * 1.02 * wk, d.h * .55 * wk, 8.1 * wk, ang); });
  decoI.instanceMatrix.needsUpdate = decoWin.instanceMatrix.needsUpdate = true;
  const lampOn = seg(tR, S(32) + .1, E(32) + 1.4);
  for (let i = 0; i < NL; i++) { const u = i / (NL - 1); const [x, z] = inl(u, .2); const k = (u < lampOn ? 1 : 0) * (roadK > .98 ? 1 : 0) * (NIGHT > .2 ? 1 : 0); const y = hAt(x, z) + 4.5; setI(lampI, i, x, y, z, k, k, k); setI(glowI, i, x, y, z, 13 * k, 13 * k, 1); }
  lampI.instanceMatrix.needsUpdate = glowI.instanceMatrix.needsUpdate = true; glowI.quaternion.copy(cam.quaternion);
  for (let i = 0; i < NCAR; i++) { const u = ((((i / NCAR) + tR * .012 * (i % 2 ? 1 : -1)) % 1) + 1) % 1; const [x, z] = inl(u, i % 2 ? 2.6 : 5.4); const k = NIGHT * (roadK > .98 ? 1 : 0); const [, , ang] = arcN(u); setI(carI, i, x, hAt(x, z) + .8, z, k, k, k, ang); }
  carI.instanceMatrix.needsUpdate = true;
  { const [x, z] = inl(.5, -40); refl.position.set(x, ty + .05, z); refl.scale.set(260, 1, 320); refl.material.opacity = .12 * NIGHT * lampOn; }

  /* overlays */
  const outK = Math.max(ss(seg(tR, S(1) + 3.3, S(1) + 3.9)) * (1 - seg(tR, S(2) + 1.2, S(3) + .2)), ss(seg(tR, S(19) + .2, S(19) + 1)) * (1 - seg(tR, S(20) - .4, S(20) + .2)),
    ss(seg(tR, S(29) + .2, S(29) + .8)) * (1 - seg(tR, S(30) - .2, S(30) + .5)), ss(seg(tR, GROW.a - .45, GROW.a)) * (1 - ss(seg(tR, S(36) + 1.4, S(36) + 2))));
  OUT.forEach(l => l.material.opacity = outK * .95);
  const cityK = Math.max(ss(seg(tR, S(1) + 3.4, S(1) + 4.0)) * (1 - seg(tR, S(2) + 1.4, S(3) + .3)), ss(seg(tR, S(29) + 1.9, S(29) + 2.4)) * (1 - seg(tR, S(30), S(30) + .6)));
  CITY_D.material.opacity = cityK; GF_CITY.material.opacity = .14 * Math.sin(Math.PI * seg(tR, lerp(S(2), E(2), .45), E(2) + .6));
  const ghost = (l, a, b, done) => { const k = eo(seg(tR, a, a + .8)) * (1 - ss(seg(tR, done, done + .6))); l.material.opacity = k; };
  ghost(GH_G1, S(8) + .2, E(8) + .8, E(9)); ghost(GH_WALL, S(13) + .4, S(13) + 1.5, E(13) + .6); ghost(GH_HILL, S(21) + .2, S(21) + 1.2, S(23)); ghost(GH_MARSH, S(21) + .5, S(21) + 1.2, S(23)); ghost(GH_ARROW, S(21) + .8, S(21) + 1.2, S(23)); ghost(GH_CAUSE, S(27) + .3, S(27) + 1.4, S(28) + .4);
  GF_G1.material.opacity = GH_G1.material.opacity * .22; GF_MARSH.material.opacity = GH_MARSH.material.opacity * .16;
  { const tr = eo(seg(tR, S(17) + 1.3, S(17) + 2.8)); TR_FLATS.geometry.setDrawRange(0, Math.floor(TR_N * tr / 6) * 6); TR_FLATS.material.opacity = (tr > 0 ? 1 : 0) * (1 - ss(seg(tR, S(18) + .4, S(18) + 1.4)));
    GF_FLATS.material.opacity = .26 * Math.sin(Math.PI * seg(tR, S(17) + 1.6, S(18) + .8));
    const rk = ss(seg(t, S(18) - .2, S(18) + 1.2)); for (let i = 0; i < NRD; i++) { const u0 = i / NRD, u1 = (i + 1) / NRD; const [x0, z0] = roadPt(u0), [x1, z1] = roadPt(u1); const vis = u0 < rk && t < S(30) ? 1 : 0;
      setI(road2I, i, (x0 + x1) / 2, hAt((x0 + x1) / 2, (z0 + z1) / 2) + .15, (z0 + z1) / 2, 5 * vis, 1, Math.hypot(x1 - x0, z1 - z0) * 1.05 * vis, Math.atan2(x1 - x0, z1 - z0)); } road2I.instanceMatrix.needsUpdate = true; }
  const ringClose = [E(9), E(14), E(23), E(23) + 1, S(28) + .8];
  const ringVis = Math.max(ss(seg(tR, S(2) + .2, S(2) + .9)) * (1 - seg(tR, S(2) + 1.4, S(3) + .2)), ss(seg(tR, S(19) + .2, S(19) + 1)) * (1 - seg(tR, S(20) - .4, S(20) + .2)));
  RINGS.forEach((r, i) => { const closed = t > ringClose[i]; r.material.opacity = ringVis * (closed ? 0 : .9); r.scale.setScalar(1 + .08 * Math.sin(tR * 5 + i)); });
  seaOver.material.opacity = .7 * ss(seg(tR, S(36), S(36) + .8)) * (1 - ss(seg(tR, S(37) - .6, S(37))));

  R.render(scene, cam);
  drawMap(tR);

  /* labels */
  const fr = clamp(wb, 0, 1) / 2;
  LBL.forEach(L => { const k = eo(seg(tR, L.a, L.a + .35)) * (1 - seg(tR, L.b - .3, L.b)); const [sx, sy, sz] = proj(L.p);
    const on = k > .01 && sz < 1 && sx > -150 && sx < W + 150 && sy > 0 && sy < H; L.el.style.display = on ? '' : 'none'; if (L.ln) L.ln.style.display = L.dot.style.display = on ? '' : 'none'; if (!on) return;
    if (L.mini) { L.el.style.left = clamp(sx, 120, W - 120) + 'px'; L.el.style.top = sy + 'px'; L.el.style.opacity = k; L.el.style.transform = `translate(-50%,-50%) scale(${.8 + .2 * k})`; return; }
    const hw = (L.el.offsetWidth || 500) / 2 + 40; const px = clamp(sx + (L.side || 0) * 230, hw, W - hw), py = clamp(sy - 170, 560, 1240);
    L.el.style.left = px + 'px'; L.el.style.top = py + 'px'; L.el.style.opacity = k; L.el.style.transform = `translate(-50%,-100%) scale(${.75 + .25 * k})`;
    const dy = clamp(sy, py + 10, 1320); L.ln.setAttribute('x1', px); L.ln.setAttribute('y1', py); L.ln.setAttribute('x2', sx); L.ln.setAttribute('y2', dy); L.ln.style.opacity = k;
    L.dot.setAttribute('cx', sx); L.dot.setAttribute('cy', dy); L.dot.style.opacity = k; });
  /* era chip — follows the land's state, so the flashes read as then/now */
  let yr = '1600s';
  if (t >= S(11)) yr = '1700s'; if (t >= lerp(S(14), E(14), .6)) yr = '1784'; if (t >= S(19)) yr = '1800s'; if (t >= S(28)) yr = '1838'; if (t >= S(30)) yr = TX.c20; if (tR >= S(36) + .2 && t === tR) yr = TX.today;
  const showYear = tR > S(2) + 1.2 && tR < S(37) - .3;
  yearD.style.opacity = showYear ? 1 : 0;
  yearB.textContent = yr; yearB.className = (LANG === 'te' && /[^\x00-\x7F]/.test(yr)) ? 'word' : ''; yearI.textContent = tR >= S(36) ? TX.shapes : TX.recon;
}

window.WHY_RENDER = { ready: false, duration: D, start: 0, cues: () => [], seek: t => { frame(t); return true; } };
Promise.all([document.fonts.ready, m43.decode().catch(() => {})]).then(() => { window.WHY_RENDER.ready = true; frame(+(P.get('t') || 0)); });
if (!RENDER) {
  const seek = document.getElementById('seek'); seek.max = D; seek.oninput = () => frame(+seek.value);
  let t0 = null, playing = false; const loop = () => { if (!playing) return; const t = ((performance.now() - t0) / 1000) % D; seek.value = t; frame(t); requestAnimationFrame(loop); };
  document.getElementById('play').onclick = () => { playing = !playing; t0 = performance.now() - seek.value * 1000; loop(); };
  const fit = () => { const s = Math.min(innerWidth / W, (innerHeight - 50) / H); document.getElementById('stage').style.transform = `scale(${s})`; }; fit(); addEventListener('resize', fit);
}
