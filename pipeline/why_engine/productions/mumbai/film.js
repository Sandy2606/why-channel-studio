/* WHY? · "Could you turn 7 islands into one city?" (Mumbai) — one Three.js world for EN and TE.
   The land is the main character: a heightfield whose shape changes with each decision (fill, wall, drain, hill-cut, causeway, Back Bay).
   Every beat is keyed to the voice: B.S[k] / B.E[k] = start / end of semantic script line k (media/beats.js).
   Decision device: a dashed amber "ghost" of each idea appears first, then the land changes for real.
   Geography is an ILLUSTRATIVE reconstruction (island shapes approximate). frame(t) is a pure function of t. */
import * as THREE from 'three';

const W = 1080, H = 1920;
const P = new URLSearchParams(location.search), RENDER = P.get('render') === '1';
const LANG = P.get('lang') === 'te' ? 'te' : 'en';
const B = window.MB_BEATS[LANG], D = B.D;
const S = k => B.S[String(k)] ?? B.S[String(Math.floor(k))], E = k => B.E[String(k)] ?? B.E[String(Math.floor(k))];
document.body.classList.add(LANG); if (RENDER) document.body.classList.add('render');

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

/* ---------- text ---------- */
const TX = {
  en: { recon: 'RECONSTRUCTION · ILLUSTRATIVE', shapes: 'ISLAND SHAPES APPROXIMATE', koli: 'KOLI VILLAGE', harbour: 'HARBOUR', pyd: 'PYDHONIE', pydSub: 'TODAY: A BAZAAR', breach: 'GREAT BREACH',
        hornby: 'HORNBY VELLARD', core: 'EARTH + CLAY CORE', face: 'STONE FACING', acres: '≈ 400 ACRES', colaba: 'COLABA', owi: "OLD WOMAN'S ISLAND", causeway: 'COLABA CAUSEWAY', marine: 'MARINE DRIVE', mumbai: 'MUMBAI',
        sea: 'ALL OF THIS WAS SEA', today: 'TODAY', c20: '1900s', simplified: 'SIMPLIFIED' },
  te: { recon: 'ఊహాచిత్రం · పునర్నిర్మాణం', shapes: 'దీవుల ఆకారాలు సుమారుగా', koli: 'కోలీ గ్రామం', harbour: 'ఓడరేవు', pyd: 'పైధోనీ', pydSub: 'ఇప్పుడు బజార్', breach: 'గ్రేట్ బ్రీచ్',
        hornby: 'హార్న్‌బీ వెల్లార్డ్', core: 'మట్టి + బంకమట్టి', face: 'రాతి కవచం', acres: '≈ 400 ఎకరాలు', colaba: 'కొలాబా', owi: 'చిన్న దీవి', causeway: 'కొలాబా కాజ్‌వే', marine: 'మెరైన్ డ్రైవ్', mumbai: 'ముంబై',
        sea: 'ఇదంతా ఒకప్పుడు సముద్రం', today: 'ఇప్పుడు', c20: '1900లు', simplified: 'సులభంగా చూపించాం' },
}[LANG];

/* ---------- renderer / scene ---------- */
const canvas = document.getElementById('c');
const R = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
R.setSize(W, H, false); R.setPixelRatio(1); R.toneMapping = THREE.ACESFilmicToneMapping; R.outputColorSpace = THREE.SRGBColorSpace;
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.localClippingEnabled = true;
const scene = new THREE.Scene(); scene.fog = new THREE.Fog(0xdde3e0, 900, 5200);
const cam = new THREE.PerspectiveCamera(34, W / H, 2, 12000);
const skyG = new THREE.SphereGeometry(9000, 32, 16); skyG.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(skyG.attributes.position.count * 3), 3));
const sky = new THREE.Mesh(skyG, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide, fog: false })); scene.add(sky);
const hemi = new THREE.HemisphereLight('#d6e6f7', '#6e6448', 1); scene.add(hemi);
const sun = new THREE.DirectionalLight('#ffe4bd', 3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0005; sun.shadow.normalBias = .8; scene.add(sun, sun.target);

/* time-of-day keys: [t, sunElev(deg), sunAz(deg), sunCol, sunI, hemiI, skyTop, skyHor, fog, exposure] */
const TOD = [
  [0, 9, 75, '#ffc89a', 2.2, .8, '#7b9cc4', '#f3cdb0', '#e8d4c4', 1.0],             // dawn
  [S(4), 38, 110, '#fff0da', 3.2, 1.05, '#6f9cc8', '#d9e4e6', '#dfe5e2', 1.02],     // day
  [S(10) + 1, 38, 120, '#fff0da', 3.2, 1.05, '#6f9cc8', '#d9e4e6', '#dfe5e2', 1.02],
  [S(11) + 1, 34, 130, '#e9edf2', 1.6, 1.25, '#6a7684', '#aab3bb', '#a9b1b8', 1.0],      // storm
  [E(13), 34, 130, '#e9edf2', 1.8, 1.2, '#6a7684', '#aab3bb', '#a9b1b8', 1.0],
  [S(14), 18, 215, '#ffd08a', 3.4, .95, '#7a98c0', '#f2d2a6', '#e6d6bf', 1.02],    // golden, clearing
  [S(16), 40, 170, '#fff0da', 3.2, 1.05, '#6f9cc8', '#d9e4e6', '#dfe5e2', 1.02],    // day
  [S(23), 40, 170, '#fff0da', 3.2, 1.05, '#6f9cc8', '#d9e4e6', '#dfe5e2', 1.02],
  [S(24), 14, 250, '#ffc07a', 3.0, .9, '#7a8fb8', '#f0c49a', '#e7cfb5', 1.0],      // late afternoon at Colaba
  [S(30), 6, 262, '#ff9e6a', 2.2, .75, '#4f6290', '#e9a682', '#c9a99a', .98],      // dusk
  [S(32), -6, 270, '#ff9e6a', .2, .38, '#0d1a33', '#2b3a5c', '#1f2a40', 1.05],     // night
  [D, -6, 270, '#ff9e6a', .2, .38, '#0d1a33', '#2b3a5c', '#1f2a40', 1.05],
];
let NIGHT = 0;
function applyTOD(t) {
  let i = 0; while (i < TOD.length - 2 && t > TOD[i + 1][0]) i++;
  const a = TOD[i], b = TOD[i + 1], k = ss((t - a[0]) / Math.max(.001, b[0] - a[0]));
  const el = lerp(a[1], b[1], k) * Math.PI / 180, az = lerp(a[2], b[2], k) * Math.PI / 180;
  const dir = new THREE.Vector3(Math.cos(el) * Math.sin(az), Math.sin(Math.max(el, .08)), -Math.cos(el) * Math.cos(az)).normalize();
  sun.color.copy(mixC(C(a[3]), C(b[3]), k)); sun.intensity = lerp(a[4], b[4], k); hemi.intensity = lerp(a[5], b[5], k);
  const top = mixC(C(a[6]), C(b[6]), k), hor = mixC(C(a[7]), C(b[7]), k), fog = mixC(C(a[8]), C(b[8]), k);
  scene.fog.color.copy(fog); R.toneMappingExposure = lerp(a[9], b[9], k);
  const pos = skyG.attributes.position, col = skyG.attributes.color;
  for (let j = 0; j < pos.count; j++) { const y = pos.getY(j) / 9000; const c = y < 0 ? fog : hor.clone().lerp(top, ss(y * 2.2)); col.setXYZ(j, c.r, c.g, c.b); }
  col.needsUpdate = true;
  NIGHT = ss(seg(t, S(32) - 2.5, S(32) + .6));
  return dir;
}

/* ---------- geography (illustrative) ---------- */
const ISL = {
  mahim: [[-300, -300], [-180, -320], [-120, -250], [-130, -100], [-170, 40], [-240, 60], [-300, -60]],
  parel: [[-80, -330], [60, -340], [200, -250], [260, -80], [240, 120], [160, 300], [40, 345], [-60, 320], [-95, 180], [-90, -60]],
  worli: [[-280, 130], [-210, 110], [-170, 200], [-160, 350], [-185, 470], [-250, 500], [-290, 380], [-300, 240]],
  mazagaon: [[300, 430], [380, 410], [420, 520], [390, 660], [320, 690], [285, 600]],
  bombay: [[-235, 625], [-120, 605], [40, 610], [150, 590], [235, 605], [245, 700], [225, 820], [205, 950], [195, 1100], [140, 1135], [70, 1085], [60, 960], [-20, 870], [-100, 860], [-140, 905], [-150, 1000], [-200, 1035], [-255, 965], [-265, 800], [-255, 700]],
  owi: [[110, 1172], [150, 1166], [162, 1214], [126, 1232], [104, 1206]],
  colaba: [[120, 1266], [172, 1262], [186, 1400], [180, 1560], [150, 1650], [120, 1600], [108, 1420]],
};
const inPoly = (x, z, p) => { let c = false; for (let i = 0, j = p.length - 1; i < p.length; j = i++) { const [xi, zi] = p[i], [xj, zj] = p[j]; if (((zi > z) !== (zj > z)) && (x < (xj - xi) * (z - zi) / (zj - zi) + xi)) c = !c; } return c; };
const segD = (x, z, a, b) => { const dx = b[0] - a[0], dz = b[1] - a[1]; const u = clamp(((x - a[0]) * dx + (z - a[1]) * dz) / (dx * dx + dz * dz)); return Math.hypot(x - a[0] - u * dx, z - a[1] - u * dz); };
const polyD = (x, z, p) => { let d = 1e9; for (let i = 0, j = p.length - 1; i < p.length; j = i++) d = Math.min(d, segD(x, z, p[j], p[i])); return inPoly(x, z, p) ? -d : d; };
/* soft mask of a polygon: 1 inside, fades over f units outside */
const pmask = (x, z, p, f = 10) => clamp(1 - Math.max(0, polyD(x, z, p)) / f);

/* reclamation areas */
const G1 = [[228, 600], [292, 596], [292, 700], [236, 700]];                      // Pydhonie / Umarkhadi channel (shallow)
const FLATS = [[-185, 372], [40, 352], [170, 312], [255, 400], [292, 596], [235, 605], [40, 610], [-120, 605], [-235, 620], [-238, 505], [-185, 470]];   // the Flats (incl. the water just behind the wall line) behind the Great Breach
const BREACH = [[-300, 490], [-180, 470], [-180, 630], [-300, 640]];               // the Great Breach (open to the west)
const MARSH = [[-175, -250], [-95, -260], [-90, 330], [-160, 360], [-210, 110], [-180, 40]];   // flats between Mahim, Worli and Parel
const MARSH2 = [[160, 300], [255, 330], [300, 430], [285, 600], [255, 400]];            // Parel–Mazagaon flats
const BACKBAY = [[-140, 905], [-60, 868], [10, 890], [48, 950], [62, 1040], [70, 1085], [40, 1110], [20, 1040], [5, 965], [-40, 920], [-110, 935]];  // Marine Drive strip
const DOCKS = [[230, 700], [280, 700], [262, 1100], [196, 1100], [212, 950]];
const CAUSE = [[150, 1125], [132, 1198], [146, 1268]];                               // Colaba causeway path
const WALL = [[-248, 500], [-236, 622]];                                                // Hornby Vellard line
const HILL = { x: -15, z: 165, r: 55, h: 26 };
const FIELDS = [[-226, 611], [-40, 607], [-28, 662], [-120, 676], [-214, 672]];   // low paddy fields on Bombay's north shore, behind the breach
const HAMLET = [-118, 648];
const ROADF = [[-205, 640], [-90, 560], [40, 500], [160, 455], [262, 470]];        // first road across the reclaimed Flats

/* ---------- terrain ---------- */
const X0 = -520, X1 = 620, Z0 = -380, Z1 = 1760, STEP = 6;
const NX = Math.round((X1 - X0) / STEP) + 1, NZ = Math.round((Z1 - Z0) / STEP) + 1;
const tg = new THREE.PlaneGeometry(X1 - X0, Z1 - Z0, NX - 1, NZ - 1); tg.rotateX(-Math.PI / 2); tg.translate((X0 + X1) / 2, 0, (Z0 + Z1) / 2);
const TP = tg.attributes.position, NV = TP.count;
const tcol = new Float32Array(NV * 3); tg.setAttribute('color', new THREE.BufferAttribute(tcol, 3));
const mFld = new Float32Array(NV), base = new Float32Array(NV), mG1 = new Float32Array(NV), mF = new Float32Array(NV), mM = new Float32Array(NV), mM2 = new Float32Array(NV), mBB = new Float32Array(NV), mDK = new Float32Array(NV), mC = new Float32Array(NV), mH = new Float32Array(NV), nz = new Float32Array(NV), orig = new Uint8Array(NV), hillB = new Float32Array(NV);
const hills = [[-215, 760, 45, 16], [-205, 930, 40, 14], [170, 640, 30, 9], [-235, 330, 30, 8], [-235, 200, 26, 6], [150, 1560, 22, 4], [330, 560, 30, 7], [-240, -180, 30, 7]];
for (let i = 0; i < NV; i++) {
  const x = TP.getX(i), z = TP.getZ(i);
  let d = 1e9; for (const k in ISL) d = Math.min(d, polyD(x, z, ISL[k]));
  const n = Math.sin(x * .031) * Math.cos(z * .027) * .5 + Math.sin(x * .09 + z * .07) * .25; nz[i] = n;
  let h = d < 0 ? 1.7 + Math.min(-d, 30) * .03 + n * .35 : Math.max(-7, 1.7 - d * .22 - Math.max(0, d - 15) * .12);
  for (const [hx, hz, hr, hh] of hills) { const q = Math.hypot(x - hx, z - hz) / hr; if (q < 1 && d < 4) h += hh * (Math.cos(q * Math.PI) * .5 + .5); }
  const fm = Math.max(pmask(x, z, FLATS, 14), pmask(x, z, MARSH, 12), pmask(x, z, MARSH2, 12)); if (d > -6) h = lerp(h, -.9 + n * .25, fm * (d > 0 ? 1 : .6));
  const g1 = pmask(x, z, G1, 8); h = lerp(h, -.6 + n * .15, g1);
  const br = pmask(x, z, BREACH, 10); h = lerp(h, -3, br * (1 - pmask(x, z, ISL.worli, 2)) * (1 - pmask(x, z, ISL.bombay, 2)));
  const fl = pmask(x, z, FIELDS, 10); h = lerp(h, .62 + n * .06, fl); mFld[i] = fl;
  base[i] = h; orig[i] = h > .3 ? 1 : 0;
  mG1[i] = pmask(x, z, G1, 6); mF[i] = pmask(x, z, FLATS, 6) * (1 - mG1[i]); mM[i] = pmask(x, z, MARSH, 8); mM2[i] = pmask(x, z, MARSH2, 8); mBB[i] = pmask(x, z, BACKBAY, 6); mDK[i] = pmask(x, z, DOCKS, 6);
  let cd = 1e9; for (let s = 0; s < CAUSE.length - 1; s++) cd = Math.min(cd, segD(x, z, CAUSE[s], CAUSE[s + 1])); mC[i] = clamp(1 - (cd - 5) / 5);
  const q = Math.hypot(x - HILL.x, z - HILL.z) / HILL.r; mH[i] = q < 1 ? Math.cos(q * Math.PI) * .5 + .5 : 0; hillB[i] = HILL.h * mH[i];
}
const terrain = new THREE.Mesh(tg, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .97, flatShading: false }));
terrain.receiveShadow = true; terrain.castShadow = true; scene.add(terrain);
const COLS = { bed: C('#2a5257'), mud: C('#7d7660'), wet: C('#857a5a'), sand: C('#bba679'), grass: C('#86a04e'), grass2: C('#6f8f3f'), hill: C('#5f7f3c'), rock: C('#8c826a'), fresh: C('#8f7d55'), paddy: C('#8fae4f'), mudwet: C('#5e5544'), urban: C('#c4b796') };
const HC = new THREE.Color();

/* ---------- state of the land at time t ---------- */
function landProgress(t) {
  return {
    g1: ss(seg(t, E(8) + .2, E(9) - .2)),                    // the channel fill
    drain: seg(t, lerp(S(16), E(16), .3), E(16) + 3.0),    // flats behind the wall dry out (front sweeps west → east, from the wall)
    fillF: ss(seg(t, S(17) - .4, S(18) + .3)),              // …and are filled
    hill: ss(seg(t, S(22) - .2, E(22) + .8)),               // hill cut ↔ marsh fill
    marsh2: ss(seg(t, S(23), E(23))),
    cause: seg(t, E(27) - .6, S(28) + .6),                  // causeway grows
    bb: ss(seg(t, S(31), E(31) + .2)),                      // Back Bay strip
    dk: ss(seg(t, S(30), E(30))),
  };
}
function updateTerrain(t, lp) {
  const urban = ss(seg(t, S(18), S(30))), settleF = ss(seg(t, S(18), S(19))), settleM = ss(seg(t, E(23), S(25)));
  for (let i = 0; i < NV; i++) {
    const x = TP.getX(i), z = TP.getZ(i); let h = base[i], fresh = 0;
    if (mG1[i] > 0) { const p = lp.g1; const hh = lerp(h, 1.5 + nz[i] * .2, mG1[i] * p); fresh = Math.max(fresh, mG1[i] * p); h = hh; }
    if (mF[i] > 0) { const u = clamp((x + 200) / 480); const dp = clamp((lp.drain * 1.3 - u) / .3); h = lerp(h, .7 + nz[i] * .5, mF[i] * dp); h = lerp(h, 1.4 + nz[i] * .25, mF[i] * lp.fillF); fresh = Math.max(fresh, mF[i] * Math.max(dp * .35, lp.fillF) * (1 - settleF * .8)); }
    if (mH[i] > 0) h -= hillB[i] * lp.hill * .85;
    if (mM[i] > 0) { const u = clamp((z + 260) / 620); const p = clamp((lp.hill * 1.3 - (1 - u) * .3) / .7); h = lerp(h, 1.4 + nz[i] * .2, mM[i] * p); fresh = Math.max(fresh, mM[i] * p * (1 - settleM * .8)); }
    if (mM2[i] > 0) { h = lerp(h, 1.4 + nz[i] * .2, mM2[i] * lp.marsh2); fresh = Math.max(fresh, mM2[i] * lp.marsh2 * (1 - settleM * .8)); }
    if (mC[i] > 0 && base[i] < 1.2) { const u = clamp((z - 1125) / 145); const p = clamp((lp.cause * 1.2 - u) / .2); h = Math.max(h, lerp(h, 1.6, mC[i] * p)); fresh = Math.max(fresh, mC[i] * p); }
    if (mBB[i] > 0) { const u = clamp((x + 140) / 210); const p = clamp((lp.bb * 1.3 - u * .3) / .7); h = lerp(h, 1.5, mBB[i] * p); fresh = Math.max(fresh, mBB[i] * p); }
    if (mDK[i] > 0) { h = lerp(h, 1.5, mDK[i] * lp.dk); fresh = Math.max(fresh, mDK[i] * lp.dk); }
    TP.setY(i, h);
    let c;
    if (h < -1.6) c = COLS.bed; else if (h < -.4) c = HC.copy(COLS.bed).lerp(COLS.mud, (h + 1.6) / 1.2); else if (h < .35) c = HC.copy(COLS.mud).lerp(COLS.wet, (h + .4) / .75); else if (h < 1.15) c = HC.copy(COLS.wet).lerp(COLS.sand, (h - .35) / .8);
    else if (h < 6) c = HC.copy(COLS.grass).lerp(COLS.grass2, clamp(.5 + nz[i])); else c = HC.copy(COLS.hill).lerp(COLS.rock, clamp((h - 12) / 10));
    if (mFld[i] > .3 && h > .35) c = HC.clone().lerp(COLS.paddy, mFld[i]);
    if (h > .35 && fresh > 0) c = HC.clone().lerp(COLS.fresh, fresh * .85);
    if (mF[i] > .2 && h > .2 && lp.fillF < 1) c = HC.clone().copy(c).lerp(COLS.mudwet, mF[i] * (1 - lp.fillF) * .9);
    if (h > 1.1 && !fresh && x > 40 && z > 610 && z < 1140 && inPoly(x, z, ISL.bombay)) c = HC.clone().lerp(COLS.urban, ss(seg(t, S(3), E(5))) * .55);
    tcol[i * 3] = c.r; tcol[i * 3 + 1] = c.g; tcol[i * 3 + 2] = c.b;
  }
  TP.needsUpdate = true; tg.attributes.color.needsUpdate = true; tg.computeVertexNormals();
}
/* height lookup on the current terrain (bilinear on the grid) */
function hAt(x, z) { const fx = clamp((x - X0) / STEP, 0, NX - 1.001), fz = clamp((z - Z0) / STEP, 0, NZ - 1.001); const ix = Math.floor(fx), iz = Math.floor(fz), ax = fx - ix, az = fz - iz;
  const g = (a, b) => TP.getY(b * NX + a); return lerp(lerp(g(ix, iz), g(ix + 1, iz), ax), lerp(g(ix, iz + 1), g(ix + 1, iz + 1), ax), az); }

/* ---------- water (tide) ---------- */
const waterMat = new THREE.MeshStandardMaterial({ color: '#3f7f8c', roughness: .22, metalness: .2, transparent: true, opacity: .9 });
const bed = new THREE.Mesh(new THREE.PlaneGeometry(14000, 14000), new THREE.MeshBasicMaterial({ color: '#1f4650' })); bed.rotation.x = -Math.PI / 2; bed.position.y = -7.5; scene.add(bed);
const water = new THREE.Mesh(new THREE.PlaneGeometry(14000, 14000), waterMat); water.rotation.x = -Math.PI / 2; water.receiveShadow = true; scene.add(water);
const CLOSE = lerp(S(14), E(14), .78);   // the moment the wall closes
function tide(t) {
  let y = .25 + .15 * Math.sin(t * .7);
  y = lerp(y, -1.35, ss(seg(t, S(7) - .2, S(7) + 1.6)) * (1 - ss(seg(t, S(10), S(11)))));   // low tide: the channel shows
  y = lerp(y, 1.05, ss(seg(t, S(12) - .2, S(12) + 2.6)) * (1 - ss(seg(t, CLOSE + .2, CLOSE + 3.5))));     // storm tide pours in, floods the fields; drops once the wall closes
  return y;
}
/* surge foam through the breach, spray on the wall */
const foamI = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#eef3f1', transparent: true, opacity: .5, depthWrite: false }), 260); scene.add(foamI);
const FOAM = []; for (let i = 0; i < 260; i++) FOAM.push({ z: 498 + rnd() * 120, o: rnd(), w: 5 + rnd() * 10, l: .7 + rnd() * 1.2, sp: .16 + rnd() * .1 });

/* ---------- instancing helpers ---------- */
const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), Sc = new THREE.Vector3(), EU = new THREE.Euler();
const setI = (im, i, x, y, z, sx, sy, sz, ry = 0, rz = 0) => { EU.set(0, ry, rz); Q.setFromEuler(EU); V.set(x, y, z); Sc.set(Math.max(sx, 1e-4), Math.max(sy, 1e-4), Math.max(sz, 1e-4)); M4.compose(V, Q, Sc); im.setMatrixAt(i, M4); };
const plain = c => new THREE.MeshStandardMaterial({ color: c, roughness: .9 });

/* ---------- houses / lots ---------- */
function facadeTex() { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, 128, 128);
  for (let k = 0; k < 600; k++) { x.fillStyle = `rgba(120,100,70,${rnd() * .06})`; x.fillRect(rnd() * 128, rnd() * 128, 3, 3); }
  x.fillStyle = 'rgba(110,85,55,.35)'; x.fillRect(0, 0, 128, 7); x.fillStyle = '#4a3a2c'; for (const wx of [18, 56, 94]) { x.fillRect(wx, 24, 16, 24); x.fillRect(wx, 78, 16, 24); }
  x.fillStyle = '#5a3f28'; x.fillRect(54, 94, 20, 34); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
function roofTex() { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); x.fillStyle = '#f2ece0'; x.fillRect(0, 0, 64, 64); x.strokeStyle = 'rgba(90,70,45,.5)'; x.lineWidth = 6; x.strokeRect(3, 3, 58, 58); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
const FAC = facadeTex(), ROOF = roofTex();
const hMats = (() => { const f = new THREE.MeshStandardMaterial({ map: FAC, roughness: .92 }), r = new THREE.MeshStandardMaterial({ map: ROOF, roughness: .95 }); return [f, f, r, r, f, f]; })();
const HCOL = ['#f1e7d3', '#e9dcc2', '#f3ebdb', '#e6d1a8', '#f0d9c6', '#dbe3d8', '#f1e2cd', '#ebd0b6', '#e0e5ea', '#f2d6a2', '#d9e7ef', '#efc9b8'];
const LOTS = [];
const finalLand = (x, z) => { for (const k in ISL) if (inPoly(x, z, ISL[k])) return k; if (inPoly(x, z, G1)) return 'g1'; if (inPoly(x, z, FLATS)) return 'flats'; if (inPoly(x, z, MARSH) || inPoly(x, z, MARSH2)) return 'marsh'; if (inPoly(x, z, BACKBAY)) return 'bb'; if (inPoly(x, z, DOCKS)) return 'docks'; return null; };
for (let x = -320; x < 440; x += 8) for (let z = -340; z < 1660; z += 8) {
  if (rnd() < .18) continue; const jx = x + (rnd() - .5) * 3, jz = z + (rnd() - .5) * 3; const zone = finalLand(jx, jz); if (!zone) continue;
  if (Math.abs(polyD(jx, jz, ISL[zone] || G1)) < 3 && ISL[zone]) continue;
  if (Math.hypot(jx - HILL.x, jz - HILL.z) < 60) continue;
  if (Math.hypot(jx - 185, jz - 880) < 38) continue;
  if (pmask(jx, jz, FIELDS, 14) > 0) continue;
  let rd = 1e9; for (let q = 0; q < ROADF.length - 1; q++) rd = Math.min(rd, segD(jx, jz, ROADF[q], ROADF[q + 1]));
  if (rd < 6) continue;
  let on = 1e9, h = 3 + rnd() * 4, w = 5 + rnd() * 2;
  const df = Math.hypot(jx - 140, jz - 1010);
  if (zone === 'bombay' && jx > 40) on = S(3) + (df / 420) * (E(5) - S(3)) + rnd() * .4;                       // the first town by the harbour
  else if (zone === 'bombay') on = S(10) + rnd() * (E(18) - S(10));
  else if (zone === 'g1') on = E(9) - .3 + rnd() * .8;
  else if (zone === 'flats') { if (rd > 90 && rnd() < .5) continue; const along = clamp((jx + 205) / 470); on = S(18) + .5 + along * 1.6 + rd / 14 + rnd() * .6; }
  else if (zone === 'marsh' || zone === 'parel' || zone === 'worli' || zone === 'mahim' || zone === 'mazagaon') on = S(23) + rnd() * (S(24) - S(23) + .5);
  else if (zone === 'colaba' || zone === 'owi') on = S(28) + rnd() * 1.5;
  else if (zone === 'bb' || zone === 'docks') on = S(31) + rnd() * 2;
  if (zone === 'bb' && rnd() < .55) continue;
  if ((zone === 'flats' || zone === 'marsh') && rnd() < .55) continue;
  const tower = (zone === 'bb' || (zone === 'bombay' && rnd() < .12) || rnd() < .04);
  LOTS.push({ x: jx, z: jz, w, d: 5 + rnd() * 2, h, ry: (rnd() - .5) * .3, on, zone, tower, th: tower ? 14 + rnd() * 26 : h + rnd() * 5 });
}
const houseI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), hMats, LOTS.length); houseI.castShadow = houseI.receiveShadow = true; scene.add(houseI);
LOTS.forEach((l, i) => houseI.setColorAt(i, C(HCOL[(rnd() * HCOL.length) | 0])));
/* night windows: one glowing cap per lot */
const winMat = new THREE.MeshBasicMaterial({ color: '#ffcf7a', transparent: true, opacity: 0, fog: false });
const winI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), winMat, LOTS.length); scene.add(winI);
/* Koli huts (present from the start) */
const HUTS = []; for (const [cx, cz, n] of [[-250, 300, 14], [150, 1480, 10], [360, 600, 10], [-250, -150, 10], [-150, 940, 6], [185, 880, 16], [-118, 648, 16]]) for (let i = 0; i < n; i++) HUTS.push([cx + (rnd() - .5) * 60, cz + (rnd() - .5) * 60]);
const hutI = new THREE.InstancedMesh(new THREE.ConeGeometry(3.4, 4.2, 6).translate(0, 2.1, 0), plain('#b08a52'), HUTS.length); hutI.castShadow = true; scene.add(hutI);
/* trees */
const TREES = []; for (let i = 0; i < 1800; i++) { const x = -320 + rnd() * 760, z = -340 + rnd() * 2000; const zn = finalLand(x, z); if (!zn || !ISL[zn] || pmask(x, z, FIELDS, 12) > 0) continue; TREES.push([x, z, 5 + rnd() * 6]); }
const trunkI = new THREE.InstancedMesh(new THREE.CylinderGeometry(.35, .5, 1, 5), plain('#6b5133'), TREES.length);
const crownI = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshStandardMaterial({ roughness: 1, flatShading: true }), TREES.length);
trunkI.castShadow = crownI.castShadow = true; scene.add(trunkI, crownI); TREES.forEach((tr, i) => crownI.setColorAt(i, new THREE.Color().setHSL(.25 + rnd() * .06, .4, .28 + rnd() * .1)));
const PALMS = []; for (let i = 0; i < 380; i++) { const k = Object.keys(ISL)[(rnd() * 7) | 0]; const p = ISL[k]; const a = p[(rnd() * p.length) | 0], b = p[((rnd() * p.length) | 0)]; const u = rnd(); const x = lerp(a[0], b[0], u * .3), z = lerp(a[1], b[1], u * .3); if (polyD(x, z, p) > -2 || pmask(x, z, FIELDS, 12) > 0) continue; PALMS.push([x, z, 7 + rnd() * 4]); }
const palmT = new THREE.InstancedMesh(new THREE.CylinderGeometry(.25, .4, 1, 5), plain('#7a5b3a'), PALMS.length), palmC = new THREE.InstancedMesh(new THREE.ConeGeometry(2.6, 1.2, 7), plain('#4f7d33'), PALMS.length); palmT.castShadow = palmC.castShadow = true; scene.add(palmT, palmC);

/* ---------- boats, ships ---------- */
const hullG = new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0);
const NB = 26; const boatI = new THREE.InstancedMesh(hullG, plain('#6e4b2c'), NB), sailI = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshStandardMaterial({ color: '#efe6d2', side: THREE.DoubleSide }), NB); boatI.castShadow = true; scene.add(boatI, sailI);
const BOATS = []; const routes = [[[-150, 480], [-60, 400], [100, 380]], [[300, 700], [270, 640], [240, 560]], [[210, 1130], [200, 1220], [210, 1300]], [[-300, 0], [-200, 60], [-130, 140]], [[-120, 1050], [-30, 990], [30, 1060]], [[420, 900], [330, 950], [260, 1040]]];
for (let i = 0; i < NB; i++) BOATS.push({ r: routes[i % routes.length], o: rnd(), sp: .02 + rnd() * .02 });
const NS = 7; const shipI = new THREE.InstancedMesh(hullG, plain('#4a3222'), NS), mastI = new THREE.InstancedMesh(new THREE.CylinderGeometry(.4, .5, 1, 6).translate(0, .5, 0), plain('#3d2a1a'), NS * 2), shipSail = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshStandardMaterial({ color: '#f3ede0', side: THREE.DoubleSide }), NS * 2);
shipI.castShadow = mastI.castShadow = true; scene.add(shipI, mastI, shipSail);
const SHIPS = []; for (let i = 0; i < NS; i++) SHIPS.push({ x: 330 + rnd() * 160, z: 780 + i * 55 + rnd() * 20, a: S(4) + i * .35, sx: 700 + rnd() * 200 });
/* the overcrowded ferry */
const ferry = new THREE.Group(); scene.add(ferry);
{ const hb = new THREE.Mesh(new THREE.BoxGeometry(14, 2.4, 5).translate(0, 1.2, 0), plain('#6e4b2c')); hb.castShadow = true; ferry.add(hb);
  for (let i = 0; i < 16; i++) { const p = new THREE.Mesh(new THREE.CapsuleGeometry(.6, 1.6, 2, 6), plain(['#f4f1ea', '#b8462e', '#2f5d8a', '#d9a233'][i % 4])); p.position.set(-5.5 + (i % 8) * 1.5, 3.4, (i < 8 ? -1 : 1) * 1.2); p.castShadow = true; ferry.add(p); } }

/* ---------- people (workers, waders, walkers, promenade) ---------- */
const NP = 700; const pplI = new THREE.InstancedMesh(new THREE.CapsuleGeometry(.22, .6, 2, 6), new THREE.MeshStandardMaterial({ roughness: .8 }), NP); pplI.castShadow = true; scene.add(pplI);
const CL = ['#efe9dc', '#e4dccb', '#efe9dc', '#9c4a34', '#3e5f7e', '#c99a3e', '#e4dccb', '#4d4a44'];
const PPL = []; for (let i = 0; i < NP; i++) { PPL.push({ k: i < 90 ? 'wade' : i < 190 ? 'fill' : i < 300 ? 'wall' : i < 400 ? 'dig' : i < 480 ? 'cause' : i < 600 ? 'prom' : i < 660 ? 'field' : 'town', a: rnd(), b: rnd(), p: rnd() * 6.28 }); pplI.setColorAt(i, C(CL[(rnd() * CL.length) | 0])); }
const basketI = new THREE.InstancedMesh(new THREE.BoxGeometry(.6, .4, .6), plain('#8a6a42'), 60); scene.add(basketI);
const cartI = new THREE.InstancedMesh(new THREE.BoxGeometry(1.6, .8, 1).translate(0, .4, 0), plain('#7d5a35'), 24); cartI.castShadow = true; scene.add(cartI);

/* ---------- the wall (Hornby Vellard): core + stone facing, built from both ends ---------- */
const NWS = 48;
const trap = (b, tp, h, off = 0) => { const sh = new THREE.Shape(); sh.moveTo(-b / 2 + off, 0); sh.lineTo(b / 2 + off, 0); sh.lineTo(tp / 2 + off, h); sh.lineTo(-tp / 2 + off, h); sh.closePath(); const g = new THREE.ExtrudeGeometry(sh, { depth: 1, bevelEnabled: false }); g.translate(0, 0, -.5); return g; };
const stoneTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); x.fillStyle = '#8f8c84'; x.fillRect(0, 0, 128, 128);
  for (let r = 0; r < 8; r++) for (let k = 0; k < 6; k++) { const v = 120 + rnd() * 50 | 0; x.fillStyle = `rgb(${v},${v - 4},${v - 12})`; x.fillRect(k * 22 + (r % 2) * 11 - 11, r * 16 + 1, 20, 14); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; })();
const wallFace = new THREE.InstancedMesh(trap(17, 7, 9.4), new THREE.MeshStandardMaterial({ map: stoneTex, roughness: .9 }), NWS),
      wallCore = new THREE.InstancedMesh(trap(13, 5.2, 9.8), new THREE.MeshStandardMaterial({ color: '#8b6a45', roughness: 1, flatShading: true }), NWS),
      wallTop = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), plain('#b5ab98'), NWS);
const wallFoam = new THREE.Mesh(new THREE.PlaneGeometry(4, 1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#f2f6f4', transparent: true, opacity: 0, depthWrite: false })); scene.add(wallFoam);
wallCore.castShadow = wallFace.castShadow = wallTop.castShadow = true; scene.add(wallCore, wallFace, wallTop);
const wbAt = t => 1.12 * ss(seg(t, S(13) + .4, lerp(S(14), E(14), .78)));
const frontAt = t => { const fr = clamp(wbAt(t), 0, 1) / 2; return [lerp(WALL[0][0], WALL[1][0], fr), lerp(WALL[0][1], WALL[1][1], fr)]; };
const WLEN = Math.hypot(WALL[1][0] - WALL[0][0], WALL[1][1] - WALL[0][1]), WANG = Math.atan2(WALL[1][0] - WALL[0][0], WALL[1][1] - WALL[0][1]);
/* earlier attempt that washes away (TE line "however much earth we throw, the waves wash it away") */
const pileI = new THREE.InstancedMesh(new THREE.DodecahedronGeometry(1, 0), plain('#8b6a45'), 40); scene.add(pileI);

/* ---------- the struggle: spray bursts on the sea face, baskets on heads, stranded boats, the first road ---------- */
const NSP = 110; const sprayI = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshStandardMaterial({ color: '#f4f8f7', roughness: .6, transparent: true, opacity: .6, depthWrite: false }), NSP); scene.add(sprayI);
const SPR = []; for (let i = 0; i < NSP; i++) SPR.push({ u: rnd(), ph: rnd(), sp: .5 + rnd() * .4, r: .22 + rnd() * .4, dz: (rnd() - .5) * 4 });
const headI = new THREE.InstancedMesh(new THREE.BoxGeometry(.55, .28, .55), plain('#8a6a42'), 60); headI.castShadow = true; scene.add(headI);
const STR = [[-120, 520], [10, 470], [120, 420], [-40, 560], [200, 520], [60, 545]];   // boats left on the mud when the water goes
const strI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), plain('#6e4b2c'), STR.length); strI.castShadow = true; scene.add(strI);
const NRD = 40; const road2I = new THREE.InstancedMesh(new THREE.BoxGeometry(1, .3, 1), plain('#8a7a62'), NRD); road2I.receiveShadow = true; scene.add(road2I);
const roadPt = u => { const n = ROADF.length - 1, f = clamp(u) * n, i = Math.min(n - 1, Math.floor(f)), k = f - i; return [lerp(ROADF[i][0], ROADF[i + 1][0], k), lerp(ROADF[i][1], ROADF[i + 1][1], k)]; };
const NCT = 10; const cart2I = new THREE.InstancedMesh(new THREE.BoxGeometry(1.6, .8, 1).translate(0, .4, 0), plain('#7d5a35'), NCT); cart2I.castShadow = true; scene.add(cart2I);

/* ---------- Marine Drive: road + streetlights (the Queen's Necklace) ---------- */
const ARC = [[-132, 912], [-60, 884], [4, 904], [36, 958], [50, 1035], [56, 1092]];
const arcPt = u => { const n = ARC.length - 1, f = clamp(u) * n, i = Math.min(n - 1, Math.floor(f)), k = f - i; return [lerp(ARC[i][0], ARC[i + 1][0], k), lerp(ARC[i][1], ARC[i + 1][1], k)]; };
const NL = 90; const lampI = new THREE.InstancedMesh(new THREE.SphereGeometry(1.1, 8, 6), new THREE.MeshBasicMaterial({ color: '#ffd38a', fog: false }), NL); scene.add(lampI);
const glowI = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#ffb84d', transparent: true, opacity: .35, depthWrite: false, fog: false }), NL); scene.add(glowI);
const roadI = new THREE.InstancedMesh(new THREE.BoxGeometry(1, .3, 1), plain('#55524e'), 60); roadI.receiveShadow = true; scene.add(roadI);
const NCAR = 70; const carI = new THREE.InstancedMesh(new THREE.BoxGeometry(2.4, 1, 1.3), new THREE.MeshBasicMaterial({ color: '#fff3d6', fog: false }), NCAR); scene.add(carI);

/* ---------- amber overlays: island outlines, ghosts, gap markers, the old sea ---------- */
/* thick flat ribbons (GL lines are 1 px): w = width in world units; dashed = alternate dashes of length dl */
const amberLine = (pts, closed, dashed, y = 3, w = 9, dl = 14) => {
  const P2 = pts.slice(); if (closed) P2.push(P2[0]);
  const runs = []; if (!dashed) runs.push(P2); else { let acc = 0, on = true, cur = [P2[0]];
    for (let i = 0; i < P2.length - 1; i++) { let [x0, z0] = P2[i]; const [x1, z1] = P2[i + 1]; let L = Math.hypot(x1 - x0, z1 - z0);
      while (L > 0) { const step = Math.min(L, dl - acc); const k = step / Math.hypot(x1 - x0, z1 - z0 || 1e-9); const nx = x0 + (x1 - x0) * (step / L), nz = z0 + (z1 - z0) * (step / L);
        if (on) cur.push([nx, nz]); x0 = nx; z0 = nz; L -= step; acc += step;
        if (acc >= dl - 1e-6) { acc = 0; if (on) runs.push(cur); on = !on; cur = [[x0, z0]]; } } }
    if (on && cur.length > 1) runs.push(cur); }
  const pos = [];
  for (const r of runs) for (let i = 0; i < r.length - 1; i++) { const [x0, z0] = r[i], [x1, z1] = r[i + 1]; const L = Math.hypot(x1 - x0, z1 - z0) || 1; const nx = -(z1 - z0) / L * w / 2, nz = (x1 - x0) / L * w / 2;
    const e = w / 2 / L, ex = (x1 - x0) * e, ez = (z1 - z0) * e;
    const A = [x0 - ex + nx, y, z0 - ez + nz], B2 = [x0 - ex - nx, y, z0 - ez - nz], Cc = [x1 + ex + nx, y, z1 + ez + nz], D2 = [x1 + ex - nx, y, z1 + ez - nz]; pos.push(...A, ...B2, ...Cc, ...B2, ...D2, ...Cc); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: '#FFB224', transparent: true, opacity: 0, depthTest: false, depthWrite: false, fog: false, side: THREE.DoubleSide }));
  m.renderOrder = 10; scene.add(m); return m; };
const OUT = Object.values(ISL).map(p => amberLine(p, true, false, 4, 10));
const GH_G1 = amberLine(G1, true, true, 3, 1.0, 4), GH_WALL = amberLine([[WALL[0][0] - 6, WALL[0][1] - 8], [WALL[1][0] - 6, WALL[1][1] + 8]], false, true, 8, 2.4, 7), GH_HILL = amberLine(Array.from({ length: 40 }, (_, i) => [HILL.x + Math.cos(i / 40 * 6.28) * HILL.r, HILL.z + Math.sin(i / 40 * 6.28) * HILL.r]), true, true, 30, 4, 14), GH_MARSH = amberLine(MARSH, true, true, 4, 4, 16), GH_CAUSE = amberLine(CAUSE, false, true, 4, 2.4, 7), GH_ARROW = amberLine([[HILL.x - 30, HILL.z], [-130, 120]], false, true, 22, 4, 14);
const ghostFill = (poly, y) => { const sh = new THREE.Shape(poly.map(([x, z]) => new THREE.Vector2(x, -z))); const g = new THREE.ShapeGeometry(sh); g.rotateX(-Math.PI / 2); g.translate(0, y, 0);
  const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: '#FFB224', transparent: true, opacity: 0, depthTest: false, depthWrite: false, fog: false })); m.renderOrder = 9; scene.add(m); return m; };
const GF_G1 = ghostFill(G1, 3), GF_MARSH = ghostFill(MARSH, 4), GF_FLATS = ghostFill(FLATS, 3);
const TR_FLATS = amberLine(FLATS, true, false, 4, 4.5); const TR_N = TR_FLATS.geometry.attributes.position.count;
const RINGS = [[260, 648], [-246, 560], [-130, 140], [272, 470], [138, 1200]].map(([x, z]) => { const m = new THREE.Mesh(new THREE.RingGeometry(16, 22, 48), new THREE.MeshBasicMaterial({ color: '#FFB224', transparent: true, opacity: 0, depthTest: false, fog: false, side: THREE.DoubleSide })); m.rotation.x = -Math.PI / 2; m.position.set(x, 5, z); m.renderOrder = 11; scene.add(m); return m; });
/* "was sea" overlay: amber where today's land was water at the start */
const seaTex = (() => { const c = document.createElement('canvas'); c.width = 256; c.height = 480; const x = c.getContext('2d'); const img = x.createImageData(256, 480);
  for (let j = 0; j < 480; j++) for (let i = 0; i < 256; i++) { const wx = X0 + (i + .5) / 256 * (X1 - X0), wz = Z0 + (j + .5) / 480 * (Z1 - Z0); const z = finalLand(wx, wz); const was = z && !ISL[z]; const k = (j * 256 + i) * 4; img.data[k] = 255; img.data[k + 1] = 178; img.data[k + 2] = 36; img.data[k + 3] = was ? 150 : 0; }
  x.putImageData(img, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const seaOver = new THREE.Mesh(new THREE.PlaneGeometry(X1 - X0, Z1 - Z0), new THREE.MeshBasicMaterial({ map: seaTex, transparent: true, opacity: 0, depthTest: false, fog: false }));
seaOver.rotation.x = -Math.PI / 2; seaOver.position.set((X0 + X1) / 2, 6, (Z0 + Z1) / 2); seaOver.renderOrder = 9; scene.add(seaOver);

/* ---------- overlay labels ---------- */
const ui = document.getElementById('ui'), svg = document.getElementById('lines'), yearB = document.querySelector('#year b'), yearI = document.querySelector('#year i');
const LBL = [
  { t: TX.koli, p: [185, 5, 880], a: S(3) + .6, b: S(4) + .3 },
  { t: TX.harbour, p: [380, 4, 900], a: S(4) + .3, b: S(5) },
  { t: TX.pyd, s: TX.pydSub, p: [262, 6, 650], a: S(10) + .3, b: S(11) },
  { t: TX.breach, p: [-245, 2, 560], a: S(11) + 1.2, b: S(13) },
  { t: TX.face, p: 'face', a: S(14) - .5, b: lerp(S(14), E(14), .5), side: -1 },
  { t: TX.core, p: 'core', a: S(14) - .2, b: lerp(S(14), E(14), .5), side: 1 },
  { t: TX.hornby, s: '1784', p: [-242, 8, 561], a: lerp(S(14), E(14), .55), b: S(15) + 1 },
  { t: TX.acres, p: [40, 8, 500], a: S(17) + 1.6, b: S(18) + .8 },
  { t: TX.colaba, p: [150, 8, 1380], a: S(24) + .4, b: S(25) + 1 },
  { t: TX.owi, p: [132, 6, 1200], a: S(26), b: S(27) + .5 },
  { t: TX.causeway, s: '1838', p: [138, 6, 1200], a: S(28), b: S(29) },
  { t: TX.marine, p: [40, 10, 1000], a: S(33), b: S(34) + 1 },
  { t: TX.mumbai, p: [0, 40, 700], a: S(36) + .3, b: S(37) },
  { t: TX.sea, p: [40, 30, 480], a: S(37) + .2, b: B.cl + .2 },
];
LBL.forEach(L => { L.el = document.createElement('div'); L.el.className = 'pill'; L.el.innerHTML = L.t + (L.s ? `<small>${L.s}</small>` : ''); ui.appendChild(L.el);
  L.ln = document.createElementNS('http://www.w3.org/2000/svg', 'line'); L.ln.setAttribute('stroke', '#FFB224'); L.ln.setAttribute('stroke-width', '5'); svg.appendChild(L.ln);
  L.dot = document.createElementNS('http://www.w3.org/2000/svg', 'circle'); L.dot.setAttribute('r', '11'); L.dot.setAttribute('fill', '#FFB224'); L.dot.setAttribute('stroke', '#0A0A0A'); L.dot.setAttribute('stroke-width', '4'); svg.appendChild(L.dot); });
const proj = p => { const v = new THREE.Vector3(...p).project(cam); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z]; };

/* ---------- camera ---------- */
const OVER = [[40, 3150, 1780], [20, 0, 640]];          // the progress view (all seven islands)
const KEYS = [
  [0, [60, 3500, 2000], [20, 0, 640]],
  [S(1), OVER[0], OVER[1]],
  [S(3), [330, 260, 1260], [120, 0, 960]],
  [S(4) + .4, [520, 150, 1060], [300, 0, 920]],
  [S(5) + .3, [210, 40, 980], [150, 8, 900]],
  [S(6), [420, 150, 820], [260, 0, 650]],
  [S(7) + .4, [330, 32, 720], [258, 0, 650]],
  [S(9), [360, 90, 760], [258, 0, 646]],
  [S(10) + .6, [330, 70, 700], [258, 2, 640]],
  [S(11) + .3, [-30, 120, 790], [-235, 0, 560]],
  [S(12) + .2, [-30, 10, 684], [-235, 0, 598]],
  [E(12) + 1.6, [-20, 13, 694], [-235, 0, 596]],
  [S(13) + 1.2, [-226, 9, 664], [-248, 3, 560]],
  [lerp(S(13), E(13), .85), [-232, 13, 650], [-246, 3, 545]],
  ...(() => { const [ax, az] = frontAt(S(14) + 1), [bx, bz] = frontAt(lerp(S(14), E(14), .5)); return [
    [S(14), [ax - 26, 12, az + 34], [ax + 2, 2, az - 4]],
    [lerp(S(14), E(14), .5), [bx - 30, 16, bz + 40], [bx + 2, 3, bz - 2]],
    [CLOSE - 1.6, [-284, 9, 585], [-243, 3, 560]],
    [CLOSE + .4, [-288, 10, 583], [-243, 4, 559]],
    [E(14) + 1.8, [-318, 30, 612], [-232, 3, 556]]]; })(),
  [S(15) + .3, [-272, 26, 590], [-200, 0, 545]],
  [E(15) + .8, [-236, 22, 572], [-120, 0, 520]],
  [lerp(S(16), E(16), .5), [-222, 18, 566], [-80, 0, 515]],
  [E(16) + 3.0, [-195, 46, 575], [-10, 0, 500]],
  [S(17) + 2.4, [-380, 560, 820], [30, 0, 480]],
  [S(18) + .6, [-250, 230, 700], [40, 0, 490]],
  [E(18) + 1.4, [-170, 170, 650], [60, 0, 480]],
  [S(19) + .4, OVER[0], OVER[1]],
  [S(20) + .2, [120, 140, 300], [-20, 12, 170]],
  [S(22), [150, 170, 330], [-70, 0, 140]],
  [E(22) + .8, [130, 260, 420], [-80, 0, 120]],
  [S(24), [330, 160, 1330], [150, 0, 1240]],
  [S(25) + .4, [240, 22, 1210], [150, 2, 1200]],
  [S(27), [300, 140, 1260], [140, 0, 1200]],
  [S(28) + .6, [260, 100, 1300], [140, 0, 1200]],
  [S(29) + .3, OVER[0], OVER[1]],
  [S(31), [-160, 260, 1250], [-20, 0, 980]],
  [S(32), [-60, 34, 1150], [-40, 8, 920]],
  [S(34), [-90, 60, 1170], [0, 8, 960]],
  [S(36), [40, 2400, 1700], [20, 0, 660]],
  [D, [40, 3000, 1800], [20, 0, 640]],
];
const CAMO = P.get('cam') ? P.get('cam').split(',').map(Number) : null;
function camAt(t) {
  if (CAMO) { cam.position.set(CAMO[0], CAMO[1], CAMO[2]); cam.lookAt(CAMO[3], CAMO[4], CAMO[5]); return; }
  let i = 0; while (i < KEYS.length - 2 && t > KEYS[i + 1][0]) i++;
  const [ta, pa, la] = KEYS[i], [tb, pb, lb] = KEYS[i + 1]; const k = ss((t - ta) / Math.max(.001, tb - ta));
  const dist = Math.hypot(pb[0] - pa[0], pb[2] - pa[2]); const lift = dist > 400 ? Math.sin(k * Math.PI) * Math.min(600, dist * .25) : 0;
  cam.position.set(lerp(pa[0], pb[0], k), lerp(pa[1], pb[1], k) + lift, lerp(pa[2], pb[2], k));
  cam.lookAt(lerp(la[0], lb[0], k), lerp(la[1], lb[1], k), lerp(la[2], lb[2], k));
}

/* ---------- frame ---------- */
function frame(t) {
  camAt(t); cam.updateMatrixWorld();
  const sdir = applyTOD(t);
  const look = new THREE.Vector3(); cam.getWorldDirection(look);
  const gpt = cam.position.clone().add(look.clone().multiplyScalar(cam.position.y / Math.max(.15, -look.y)));
  const cd = cam.position.distanceTo(gpt); scene.fog.near = cd * 1.1; scene.fog.far = cd * 4.5 + 400;
  const ext = clamp(cam.position.y * .75, 90, 1400); Object.assign(sun.shadow.camera, { left: -ext, right: ext, top: ext, bottom: -ext, near: 10, far: 6000 }); sun.shadow.camera.updateProjectionMatrix();
  sun.target.position.copy(gpt).setY(0); sun.position.copy(sun.target.position).addScaledVector(sdir, 2500);

  const lp = landProgress(t); updateTerrain(t, lp);
  const ty = tide(t); water.position.y = ty;
  waterMat.color.copy(mixC(C('#3f7f8c'), C('#0e1d33'), NIGHT)); waterMat.color.lerp(C('#56656e'), ss(seg(t, S(11), S(12))) * (1 - ss(seg(t, E(13), S(14) + 1))));

  /* surge foam through the breach (before the wall), spray at the wall after */
  const surge = ss(seg(t, S(11) + .3, S(12) + .3)) * (1 - ss(seg(t, CLOSE - .1, CLOSE + .3)));
  const gapHalf = (1 - clamp(wbAt(t), 0, 1)) * WLEN / 2 + 2, gapMid = (WALL[0][1] + WALL[1][1]) / 2;
  FOAM.forEach((f, i) => { const u = ((f.o + t * f.sp * (1 + .8 * ss(seg(t, S(12), S(12) + 2)))) % 1); const x = -340 + u * 330; const vis = surge * Math.sin(u * Math.PI);
    const z = gapMid + (f.z - 558) / 62 * Math.min(60, gapHalf * (x < -230 ? 1 : 1 + (x + 230) / 60)); setI(foamI, i, x, ty + .15, z + Math.sin(u * 9 + i) * 3, f.l * vis, 1, f.w * vis * clamp(gapHalf / 30, .35, 1)); });
  foamI.instanceMatrix.needsUpdate = true;

  /* the wall: built from both ends toward the middle; cutaway = we see the end face */
  /* earth-and-clay core leads, the stone facing follows; both ends grow toward the middle, the gap closes on "completed in 1784" */
  const wb = wbAt(t);
  for (let i = 0; i < NWS; i++) { const u = (i + .5) / NWS; const fromEnd = Math.min(u, 1 - u) * 2;
    const kc = eo(clamp((wb - fromEnd) * 10)), kf = eo(clamp((wb - .12 - fromEnd) * 10));
    const x = lerp(WALL[0][0], WALL[1][0], u), z = lerp(WALL[0][1], WALL[1][1], u), sl = WLEN / NWS * 1.03;
    setI(wallCore, i, x + .4, -3.2, z, kc, kc, sl * (kc > 0 ? 1 : 0), WANG); setI(wallFace, i, x, -3.4, z, kf, kf, sl * (kf > 0 ? 1 : 0), WANG); setI(wallTop, i, x, 6.1, z, 6.6 * kf, .4 * kf, sl * (kf > 0 ? 1 : 0), WANG); }
  { const k = ss(seg(t, E(14), E(14) + 1)) * (1 - ss(seg(t, S(16), E(16)))); wallFoam.material.opacity = k * (.45 + .3 * Math.sin(t * 3));
    wallFoam.position.set((WALL[0][0] + WALL[1][0]) / 2 - 9.5, tide(t) + .12, (WALL[0][1] + WALL[1][1]) / 2); wallFoam.scale.set(1 + .3 * Math.sin(t * 2.1), 1, WLEN); wallFoam.rotation.y = WANG; }
  wallCore.instanceMatrix.needsUpdate = wallFace.instanceMatrix.needsUpdate = wallTop.instanceMatrix.needsUpdate = true;
  /* the earth pile that the waves wash away (line 12) */
  const wash = seg(t, lerp(S(12), E(12), .6), E(12) + 1.2);
  for (let i = 0; i < 40; i++) { const a = i / 40 * 6.28; const r = 6 + (i % 5) * 2; const grow = ss(seg(t, S(11) - 1, S(12) + .3)); const k = t > S(11) - 1 && t < S(13) ? grow * (1 - wash) : 0; setI(pileI, i, -150 + Math.cos(a) * r + wash * 30 * (i % 3), lerp(.9, -2, wash), 606 + Math.sin(a) * r * .6 + wash * 12, 2.4 * k, 1.6 * k, 2.4 * k, i); }
  pileI.instanceMatrix.needsUpdate = true;

  /* waves hit the building front, then the whole sea face once it is closed */
  { const closed = t > CLOSE; const on = t > S(13) && t < E(16) + 1;
    SPR.forEach((p, i) => { let u, z, x; const fr = clamp(wb, 0, 1) / 2;
      if (!closed) { const side = i % 2; u = side ? fr - p.u * .08 : 1 - fr + p.u * .08; } else u = p.u;
      x = lerp(WALL[0][0], WALL[1][0], clamp(u)) - 9.5; z = lerp(WALL[0][1], WALL[1][1], clamp(u)) + p.dz;
      const ph = ((t * p.sp + p.ph) % 1); const k = (on && wb > .02 ? 1 : 0) * Math.sin(ph * Math.PI) * (closed ? 1.25 - .5 * ss(seg(t, E(14) + 1, E(16))) : 1);
      const k2 = k * k; setI(sprayI, i, x - ph * 1.2, ty + ph * 14 * p.r, z, p.r * k2, p.r * k2 * 2.2, p.r * k2); }); sprayI.instanceMatrix.needsUpdate = true; }
  /* stranded boats: afloat on the lagoon, then left on the mud as it drains */
  STR.forEach(([x, z], i) => { const yG = hAt(x, z), aground = yG > ty - .2; const k = t > S(11) && t < S(18) + 1 ? 1 : 0; const y = aground ? yG - .1 : ty - .2 + Math.sin(t * 1.6 + i) * .12;
    setI(strI, i, x, y, z, 2.2 * k, 1.1 * k, 6.5 * k, i * 1.3, aground ? .32 : 0); }); strI.instanceMatrix.needsUpdate = true;
  /* the first road across the new land, then carts */
  { const rk = ss(seg(t, S(18) - .3, S(18) + 1.4)); for (let i = 0; i < NRD; i++) { const u0 = i / NRD, u1 = (i + 1) / NRD; const [x0, z0] = roadPt(u0), [x1, z1] = roadPt(u1); const vis = u0 < rk && t < S(30) ? 1 : 0;
      setI(road2I, i, (x0 + x1) / 2, hAt((x0 + x1) / 2, (z0 + z1) / 2) + .15, (z0 + z1) / 2, 5 * vis, 1, Math.hypot(x1 - x0, z1 - z0) * 1.05 * vis, Math.atan2(x1 - x0, z1 - z0)); }
    road2I.instanceMatrix.needsUpdate = true;
    for (let i = 0; i < NCT; i++) { const u = ((i / NCT + t * .02 * (i % 2 ? 1 : -1)) % 1 + 1) % 1; const [x, z] = roadPt(u); const [x2, z2] = roadPt(Math.min(1, u + .01)); const k = rk > .95 && t < S(24) ? 1 : 0;
      setI(cart2I, i, x + (i % 2 ? 1.2 : -1.2), hAt(x, z) + .2, z, k, k, k, Math.atan2(x2 - x, z2 - z)); } cart2I.instanceMatrix.needsUpdate = true; }

  /* lots */
  const towerK = ss(seg(t, S(30), S(32)));
  LOTS.forEach((l, i) => { const k = back(seg(t, l.on, l.on + .5)); let h = l.h; if (l.tower) h = lerp(l.h, l.th, towerK);
    const y = hAt(l.x, l.z); const ok = y > 1 ? 1 : 0; setI(houseI, i, l.x, y - .3, l.z, l.w * Math.min(k, 1.05) * ok, h * k * ok, l.d * Math.min(k, 1.05) * ok, l.ry);
    const wk = NIGHT * ok * (k > .9 ? 1 : 0) * ((i % 3) ? 1 : .0); setI(winI, i, l.x, y + h * .6, l.z, l.w * .7 * wk, h * .5 * wk, l.d * .7 * wk, l.ry); });
  houseI.instanceMatrix.needsUpdate = winI.instanceMatrix.needsUpdate = true; winMat.opacity = .85 * NIGHT;
  HUTS.forEach(([x, z], i) => { const k = 1 - seg(t, S(23), S(24)); setI(hutI, i, x, hAt(x, z) - .2, z, k, k, k, i); }); hutI.instanceMatrix.needsUpdate = true;
  TREES.forEach(([x, z, h], i) => { const y = hAt(x, z); setI(trunkI, i, x, y + h * .25, z, 1, h * .5, 1); setI(crownI, i, x, y + h * .62, z, h * .42, h * .36, h * .42, i); }); trunkI.instanceMatrix.needsUpdate = crownI.instanceMatrix.needsUpdate = true;
  PALMS.forEach(([x, z, h], i) => { const y = hAt(x, z); setI(palmT, i, x, y + h / 2, z, 1, h, 1); setI(palmC, i, x, y + h, z, 1, 1, 1, i); }); palmT.instanceMatrix.needsUpdate = palmC.instanceMatrix.needsUpdate = true;

  /* boats and ships */
  BOATS.forEach((b, i) => { const u = (b.o + t * b.sp) % 1; const f = u * (b.r.length - 1), j = Math.min(b.r.length - 2, Math.floor(f)), k = f - j; const x = lerp(b.r[j][0], b.r[j + 1][0], k), z = lerp(b.r[j][1], b.r[j + 1][1], k);
    const dry = hAt(x, z) > ty - .3 ? 0 : 1; const vis = dry * (t < S(32) ? 1 : 0); const ang = Math.atan2(b.r[j + 1][0] - b.r[j][0], b.r[j + 1][1] - b.r[j][1]);
    setI(boatI, i, x, ty - .2 + Math.sin(t * 2 + i) * .15, z, 2.4 * vis, 1.3 * vis, 7 * vis, ang); setI(sailI, i, x, ty + 4, z, 5 * vis, 6 * vis, 1, ang + Math.PI / 2); });
  boatI.instanceMatrix.needsUpdate = sailI.instanceMatrix.needsUpdate = true;
  SHIPS.forEach((s, i) => { const k = eo(seg(t, s.a, s.a + 2.5)); const vis = t > s.a && t < S(32) ? 1 : 0; const x = lerp(s.sx, s.x, k);
    setI(shipI, i, x, ty - .6, s.z, 6 * vis, 4 * vis, 22 * vis); setI(mastI, i * 2, x, ty + 3, s.z - 5, vis, 22 * vis, vis); setI(mastI, i * 2 + 1, x, ty + 3, s.z + 5, vis, 18 * vis, vis);
    setI(shipSail, i * 2, x, ty + 15, s.z - 5, 11 * vis, 10 * vis, 1, Math.PI / 2); setI(shipSail, i * 2 + 1, x, ty + 13, s.z + 5, 9 * vis, 8 * vis, 1, Math.PI / 2); });
  shipI.instanceMatrix.needsUpdate = mastI.instanceMatrix.needsUpdate = shipSail.instanceMatrix.needsUpdate = true;
  /* the ferry capsizes mid-line 25 */
  { const on = t > S(24) && t < S(27) + .5; ferry.visible = on; const cap = ss(seg(t, lerp(S(25), E(25), .55), E(25) + .4)); const fx = lerp(205, 180, seg(t, S(24), S(26)));
    ferry.position.set(fx, ty - .3 - cap * 2.5, 1235 + Math.sin(t * 1.5) * .5); ferry.rotation.set(0, .4, cap * 1.9 + Math.sin(t * 2.3) * .04); }

  /* people */
  const wadeK = ss(seg(t, S(7) + .6, S(7) + 1.4)) * (1 - ss(seg(t, S(8) + .3, E(8)))), fillK = ss(seg(t, S(8) + .8, E(8))) * (1 - ss(seg(t, S(10), S(10) + .6))),
        wallK = ss(seg(t, S(13) + .4, S(13) + 1)) * (1 - ss(seg(t, S(15) + .4, S(15) + 1.2))), digK = ss(seg(t, S(21), S(21) + .6)) * (1 - ss(seg(t, S(23) + 1, S(24)))),
        causeK = ss(seg(t, S(28), S(28) + .8)) * (1 - ss(seg(t, S(29) + 1, S(30)))), promK = ss(seg(t, S(32), S(33)));
  PPL.forEach((p, i) => { let x = 0, z = 0, k = 0, y = null;
    if (p.k === 'wade') { const u = (p.a + t * .03) % 1; x = lerp(238, 288, u); z = 610 + p.b * 85; k = wadeK; y = Math.max(hAt(x, z), ty - .9); }
    else if (p.k === 'fill') { x = 232 + p.a * 58; z = 600 + p.b * 100; k = fillK; }
    else if (p.k === 'wall') { const fr = clamp(wb, 0, 1) / 2; const lane = (p.p / 6.28 - .5) * 4; const walk = ((p.b + t * .07) % 1);
      const u = p.a < .5 ? clamp(fr * walk, .005, .5) : clamp(1 - fr * walk, .5, .995); x = lerp(WALL[0][0], WALL[1][0], u) + lane; z = lerp(WALL[0][1], WALL[1][1], u); k = wallK * (wb > .02 ? 1 : 0) * (i % 2);
      y = 6.3 + (t > CLOSE && t < CLOSE + 2.2 ? Math.abs(Math.sin((t - CLOSE) * 9 + p.p)) * .9 : 0);
      const hb = (i >> 1) % 60; if (i % 2) setI(headI, hb, x, y + 1.25, z, k * (walk < .9 ? 1 : 0), k, k, p.p); }
    else if (p.k === 'field') { const flee = ss(seg(t, S(12) + .6 + p.b * 1.2, S(12) + 3.5 + p.b)); const dump = t < S(12) + .5 + p.b * 1.2;
      const sx = -205 + p.a * 170, sz = 612 + p.b * 50; x = dump && p.a < .45 ? lerp(sx, -150, .7) + Math.sin(t * 2 + p.p) * 2 : sx + flee * 25; z = lerp(sz, 700 + p.b * 25, flee);
      k = t > S(11) - 1.5 && t < S(15) ? 1 : 0; y = Math.max(hAt(x, z), ty - .5); }
    else if (p.k === 'dig') { const u = (((p.a + t * .05 * (p.b < .5 ? 1 : -1)) % 1) + 1) % 1; x = lerp(HILL.x - 20, -130, u * .9) + (p.b - .5) * 18; z = lerp(HILL.z, 120, u * .9) + (p.b - .5) * 18; k = digK; }
    else if (p.k === 'cause') { const u = (((p.a + t * .025 * (p.b < .5 ? 1 : -1)) % 1) + 1) % 1; const f = u * 2, j = Math.min(1, Math.floor(f)); x = lerp(CAUSE[j][0], CAUSE[j + 1][0], f - j) + (p.b - .5) * 5; z = lerp(CAUSE[j][1], CAUSE[j + 1][1], f - j); k = causeK; }
    else if (p.k === 'prom') { const [ax, az] = arcPt((((p.a + t * .004 * (p.b < .5 ? 1 : -1)) % 1) + 1) % 1); x = ax + 8 + p.b * 4; z = az - 4; k = promK; }
    else { x = 70 + p.a * 130; z = 820 + p.b * 280; k = ss(seg(t, S(4), S(5))) * (t < S(11) ? 1 : 0); }
    if (y === null) y = hAt(x, z); const ok = y > ty - 1 ? 1 : 0; setI(pplI, i, x, y + .52 + Math.abs(Math.sin(t * 6 + p.p)) * .08, z, k * ok, k * ok, k * ok); });
  pplI.instanceMatrix.needsUpdate = true; headI.instanceMatrix.needsUpdate = true;
  for (let i = 0; i < 60; i++) { const u = ((i * .137 + t * .9) % 1); const x = 236 + (i % 10) * 5.4, z = 606 + Math.floor(i / 10) * 15; const k = fillK; setI(basketI, i, x, lerp(5, hAt(x, z) + .5, u), z, k, k, k, i); } basketI.instanceMatrix.needsUpdate = true;
  for (let i = 0; i < 24; i++) { const u = ((i / 24 + t * .06) % 1); const back_ = i % 2; const x = lerp(HILL.x - 25, -140, back_ ? 1 - u : u), z = lerp(HILL.z + (i % 3 - 1) * 10, 110, back_ ? 1 - u : u); setI(cartI, i, x, hAt(x, z), z, digK, digK, digK, Math.atan2(-125, -55)); } cartI.instanceMatrix.needsUpdate = true;

  /* Marine Drive road, lamps (switch on one by one at "Look familiar?"), car lights */
  const roadK = ss(seg(t, S(31) + .6, E(31) + .3));
  for (let i = 0; i < 60; i++) { const u0 = i / 60, u1 = (i + 1) / 60; const [x0, z0] = arcPt(u0), [x1, z1] = arcPt(u1); const vis = u0 < roadK ? 1 : 0; setI(roadI, i, (x0 + x1) / 2, hAt((x0 + x1) / 2, (z0 + z1) / 2) + .2, (z0 + z1) / 2, 7 * vis, 1, Math.hypot(x1 - x0, z1 - z0) * 1.05 * vis, Math.atan2(x1 - x0, z1 - z0)); }
  roadI.instanceMatrix.needsUpdate = true;
  const lampOn = seg(t, S(32) + .2, E(32) + 1.6);
  for (let i = 0; i < NL; i++) { const u = i / (NL - 1); const [x, z] = arcPt(u); const k = (u < lampOn ? 1 : 0) * (roadK > .98 ? 1 : 0); const y = hAt(x, z) + 6; setI(lampI, i, x - 3, y, z + 2, k, k, k); setI(glowI, i, x - 3, y, z + 2, 9 * k, 9 * k, 1); glowI.getMatrixAt(i, M4); }
  lampI.instanceMatrix.needsUpdate = glowI.instanceMatrix.needsUpdate = true; glowI.lookAt(cam.position);
  for (let i = 0; i < NCAR; i++) { const u = ((((i / NCAR) + t * .012 * (i % 2 ? 1 : -1)) % 1) + 1) % 1; const [x, z] = arcPt(u); const k = NIGHT * (roadK > .98 ? 1 : 0); setI(carI, i, x + (i % 2 ? 1.8 : -1.8), hAt(x, z) + .9, z, k, k, k, Math.atan2(arcPt(Math.min(1, u + .01))[0] - x, arcPt(Math.min(1, u + .01))[1] - z)); }
  carI.instanceMatrix.needsUpdate = true;

  /* amber overlays */
  const outK = Math.max(eo(seg(t, S(0) + .3, S(1) + .6)) * (1 - seg(t, S(2) + .5, S(3))), ss(seg(t, S(19) + .2, S(19) + 1)) * (1 - seg(t, S(20) - .4, S(20) + .2)), ss(seg(t, S(29) + .4, S(29) + 1.2)) * (1 - seg(t, S(30) - .2, S(30) + .5)), ss(seg(t, S(36), S(36) + 1)));
  OUT.forEach(l => l.material.opacity = outK * .95);
  const ghost = (l, a, b, done) => { const k = eo(seg(t, a, a + .8)) * (1 - ss(seg(t, done, done + .6))); l.material.opacity = k; };
  ghost(GH_G1, S(8) + .2, E(8) + .8, E(9)); ghost(GH_WALL, S(13) + .4, S(13) + 1.5, E(13) + .6); ghost(GH_HILL, S(21) + .2, S(21) + 1.2, S(23)); ghost(GH_MARSH, S(21) + .5, S(21) + 1.2, S(23)); ghost(GH_ARROW, S(21) + .8, S(21) + 1.2, S(23)); ghost(GH_CAUSE, S(27) + .3, S(27) + 1.4, S(28) + .4);
  { const tr = eo(seg(t, S(17) - .2, S(17) + 2.2)); TR_FLATS.geometry.setDrawRange(0, Math.floor(TR_N * tr / 6) * 6); TR_FLATS.material.opacity = (tr > 0 ? 1 : 0) * (1 - ss(seg(t, S(18) + .6, S(18) + 1.6)));
    GF_FLATS.material.opacity = .28 * Math.sin(Math.PI * seg(t, S(17) + 1.2, S(18) + 1.2)); }
  GF_G1.material.opacity = GH_G1.material.opacity * .22; GF_MARSH.material.opacity = GH_MARSH.material.opacity * .18;
  const ringClose = [E(9), E(13) + 1, E(22) + .8, E(23), S(28) + .6];
  const ringVis = Math.max(1 - seg(t, S(2) + .5, S(3)), ss(seg(t, S(19) + .2, S(19) + 1)) * (1 - seg(t, S(20) - .4, S(20) + .2)), ss(seg(t, S(29) + .4, S(29) + 1.2)) * (1 - seg(t, S(30) - .2, S(30) + .5))) * (t > S(0) + .8 ? 1 : 0);
  RINGS.forEach((r, i) => { const closed = t > ringClose[i]; const pulse = 1 + .08 * Math.sin(t * 5 + i); r.material.opacity = ringVis * (closed ? .0 : .9); r.scale.setScalar(pulse); });
  seaOver.material.opacity = .75 * ss(seg(t, S(37) - .2, S(37) + 1.2));

  R.render(scene, cam);

  /* labels */
  const fr = clamp(wb, 0, 1) / 2, fx = lerp(WALL[0][0], WALL[1][0], fr), fz = lerp(WALL[0][1], WALL[1][1], fr);
  const ANCH = { face: [fx - 6, 1.5, fz - 2], core: [fx + .5, 5.5, fz + 1] };
  LBL.forEach(L => { const k = eo(seg(t, L.a, L.a + .35)) * (1 - seg(t, L.b - .3, L.b)); const [sx, sy, sz] = proj(typeof L.p === 'string' ? ANCH[L.p] : L.p);
    const on = k > .01 && sz < 1 && sx > -150 && sx < W + 150 && sy > 0 && sy < H; L.el.style.display = L.ln.style.display = L.dot.style.display = on ? '' : 'none'; if (!on) return;
    const hw = (L.el.offsetWidth || 500) / 2 + 40; const px = clamp(sx + (L.side || 0) * 230, hw, W - hw), py = clamp(sy - 170, 560, 1240);
    L.el.style.left = px + 'px'; L.el.style.top = py + 'px'; L.el.style.opacity = k; L.el.style.transform = `translate(-50%,-100%) scale(${.75 + .25 * k})`;
    const dy = clamp(sy, py + 10, 1320); L.ln.setAttribute('x1', px); L.ln.setAttribute('y1', py); L.ln.setAttribute('x2', sx); L.ln.setAttribute('y2', dy); L.ln.style.opacity = k;
    L.dot.setAttribute('cx', sx); L.dot.setAttribute('cy', dy); L.dot.style.opacity = k; });
  /* era chip */
  let yr = '1600s';
  if (t >= S(11)) yr = '1700s'; if (t >= lerp(S(14), E(14), .6)) yr = '1784'; if (t >= S(19)) yr = '1800s'; if (t >= S(28)) yr = '1838'; if (t >= S(30)) yr = TX.c20; if (t >= S(36)) yr = TX.today;
  yearB.textContent = yr; yearB.className = (LANG === 'te' && /[^\x00-\x7F]/.test(yr)) ? 'word' : ''; yearI.textContent = t >= S(36) ? TX.shapes : TX.recon;
}

window.WHY_RENDER = { ready: false, duration: D, start: 0, cues: () => [], seek: t => { frame(t); return true; } };
document.fonts.ready.then(() => { window.WHY_RENDER.ready = true; frame(+(P.get('t') || 0)); });
if (!RENDER) {
  const seek = document.getElementById('seek'); seek.max = D; seek.oninput = () => frame(+seek.value);
  let t0 = null, playing = false; const loop = () => { if (!playing) return; const t = ((performance.now() - t0) / 1000) % D; seek.value = t; frame(t); requestAnimationFrame(loop); };
  document.getElementById('play').onclick = () => { playing = !playing; t0 = performance.now() - seek.value * 1000; loop(); };
  const fit = () => { const s = Math.min(innerWidth / W, (innerHeight - 50) / H); document.getElementById('stage').style.transform = `scale(${s})`; }; fit(); addEventListener('resize', fit);
}
