/* WHY? · Maps traffic — the 2D chapters after the city (one canvas, same dark map identity as the city's final map):
   P  "What if the traffic changes by then?" → USUAL (past weeks) vs LIVE (now) vs PREDICTED (when he arrives), machine learning,
      then the faster route (illustrative times) on the real OSM roads.
   B  Berlin 2020: a recreation of Simon Weckert's 99-phone handcart; the map shows a jam; the street is empty.
   E2 callback: the red road resolves into many phones; YOUR phone; it helps the others.
   All beats come from media/beats_tail.json (voice timings). Map data © OpenStreetMap contributors (ODbL). */
const Q = new URLSearchParams(location.search), RENDER = Q.get('render') === '1', LANG = Q.get('lang') || 'en', TEL = LANG === 'te';
if (RENDER) document.body.classList.add('render');
const W = 1080, H = 1920, cv = document.getElementById('c'), x = cv.getContext('2d');
const data = await (await fetch('media/city.json')).json(), alt = await (await fetch('media/city_alt.json')).json();
const BT = (await (await fetch('media/beats_tail.json')).json())[LANG];
await Promise.all([document.fonts.load("700 40px 'Space Mono'"), document.fonts.load("40px 'Archivo Black'"), document.fonts.load("900 40px 'WhyTelugu'")]);
const D = BT.end;
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), sm = v => { v = cl(v); return v * v * (3 - 2 * v); }, win = (t, a, b) => sm((t - a) / (b - a)), lerp = (a, b, k) => a + (b - a) * k;
const TF = TEL ? "900 {s}px 'WhyTelugu'" : "{s}px 'Archivo Black'", MF = "700 {s}px 'Space Mono'";
const font = (f, s) => f.replace('{s}', s);
const C = { bg: '#1b1f25', blk: '#2a3039', road: '#3f4753', res: '#2f353e', green: '#35c46a', red: '#e8392e', ora: '#ff9a2e', blue: '#4c8dff', cream: '#F4F1EA', amber: '#FFB224', grey: '#8a94a3' };
const X = TEL ? {
  now: 'ఇప్పుడు', later: 'తను చేరేసరికి?', usual: 'మామూలుగా (గత వారాలు)', live: 'లైవ్', pred: 'అంచనా', ml: 'మెషీన్ లెర్నింగ్',
  speed: 'వేగం (కి.మీ/గం)', tN: 'ఇప్పుడు', tA: 'తను చేరేసరికి', tm: ['+10 ని.', '+20 ని.', '+30 ని.'], viaJam: 'జామ్ మీదుగా · 32 ని.', faster: 'వేగమైన దారి · 26 ని.', ill: 'ఉదాహరణ మాత్రమే', berlin: 'బెర్లిన్ · 2020 · పునఃసృష్టి',
  phones: 'ఫోన్లు', credit: 'ఆధారం: సైమన్ వెకర్ట్, "Google Maps Hacks" (2020)', jamQ: 'ట్రాఫిక్ జామ్', noCars: 'కార్లు లేవు!', mapLbl: 'మ్యాప్‌లో', streetLbl: 'రోడ్డు మీద',
  you: 'మీ ఫోన్', osm: 'మ్యాప్ డేటా © OpenStreetMap contributors (ODbL)', t6: ['6 AM', '7', '8', '9', '10 AM'] } : {
  now: 'NOW', later: 'WHEN HE GETS THERE?', usual: 'USUAL (PAST WEEKS)', live: 'LIVE', pred: 'PREDICTED', ml: 'MACHINE LEARNING',
  speed: 'SPEED (KM/H)', tN: 'NOW', tA: 'WHEN HE ARRIVES', tm: ['+10 MIN', '+20 MIN', '+30 MIN'], viaJam: 'VIA THE JAM · 32 MIN', faster: 'FASTER ROUTE · 26 MIN', ill: 'ILLUSTRATIVE', berlin: 'BERLIN · 2020 · RECREATION',
  phones: 'PHONES', credit: 'Based on Simon Weckert, "Google Maps Hacks" (2020)', jamQ: 'TRAFFIC JAM', noCars: 'NO CARS!', mapLbl: 'ON THE MAP', streetLbl: 'ON THE STREET',
  you: 'YOUR PHONE', osm: 'MAP DATA © OPENSTREETMAP CONTRIBUTORS (ODbL)', t6: ['6 AM', '7', '8', '9', '10 AM'] };
/* ---------- map projection (north up) framing the route, the jam and the alternative ---------- */
const PTS = data.route.concat(data.jam).map(p => p.slice(0, 2)).concat(alt.alt);
let bx0 = 1e9, bx1 = -1e9, bz0 = 1e9, bz1 = -1e9; for (const [a, b] of PTS) { bx0 = Math.min(bx0, a); bx1 = Math.max(bx1, a); bz0 = Math.min(bz0, b); bz1 = Math.max(bz1, b); }
const MC = { x: (bx0 + bx1) / 2, z: (bz0 + bz1) / 2 }, MS = Math.min((W - 160) / (bx1 - bx0), (H - 700) / (bz1 - bz0));
function mapView(cx, cz, s) { return { X: v => W / 2 + (v - cx) * s, Z: v => H / 2 + 60 + (v - cz) * s, s }; }
function drawMap(V, dim = 1) {
  x.fillStyle = C.bg; x.fillRect(0, 0, W, H);
  x.fillStyle = C.blk; for (const b of data.blds) { x.beginPath(); b.p.forEach((q, i) => i ? x.lineTo(V.X(q[0]), V.Z(q[1])) : x.moveTo(V.X(q[0]), V.Z(q[1]))); x.fill(); }
  x.lineCap = x.lineJoin = 'round';
  for (const r of data.roads) { const main = ['trunk', 'secondary', 'primary', 'tertiary'].includes(r.t); x.strokeStyle = main ? C.road : C.res; x.lineWidth = Math.max(main ? 4 : 1.5, r.w * V.s * .9); poly(V, r.p); x.stroke(); }
  if (dim < 1) { x.fillStyle = `rgba(10,10,10,${1 - dim})`; x.fillRect(0, 0, W, H); }
}
function poly(V, pts, k = 1) { const n = Math.max(2, Math.ceil(pts.length * k)); x.beginPath(); for (let i = 0; i < n && i < pts.length; i++) { const [a, b] = pts[i]; i ? x.lineTo(V.X(a), V.Z(b)) : x.moveTo(V.X(a), V.Z(b)); } }
const line = (V, pts, col, w, k = 1, a = 1) => { x.globalAlpha = a; x.strokeStyle = '#0a0d12'; x.lineWidth = w + 8; poly(V, pts, k); x.stroke(); x.strokeStyle = col; x.lineWidth = w; poly(V, pts, k); x.stroke(); x.globalAlpha = 1; };
const routeXZ = data.route.map(p => p.slice(0, 2)), jamXZ = data.jam.map(p => p.slice(0, 2));
const jamTail = jamXZ.slice(0, Math.ceil(jamXZ.length * .55));
function chip(txt, cx, cy, { f = TF, s = 32, col = C.cream, border = 'rgba(255,255,255,.18)', bg = 'rgba(10,11,13,.86)', a = 1, align = 'center' } = {}) {
  if (a <= .01) return; x.save(); x.globalAlpha = a; x.font = font(f, s); const w = x.measureText(txt).width + 48, h = s + 34;
  let lx = align === 'center' ? cx - w / 2 : align === 'left' ? cx : cx - w; lx = cl(lx, 30, W - 30 - w); const ly = cl(cy - h / 2, 120, H - 100 - h);
  x.fillStyle = bg; x.strokeStyle = border; x.lineWidth = 3; x.beginPath(); x.roundRect(lx, ly, w, h, 18); x.fill(); x.stroke();
  x.fillStyle = col; x.textBaseline = 'middle'; x.textAlign = 'left'; x.fillText(txt, lx + 24, ly + h / 2 + 2); x.restore(); return { lx, ly, w, h };
}
function dot(px, py, r, col, ring = true) { if (ring) { x.fillStyle = '#fff'; x.beginPath(); x.arc(px, py, r + 6, 0, 7); x.fill(); } x.fillStyle = col; x.beginPath(); x.arc(px, py, r, 0, 7); x.fill(); }
const along = (pts, k) => { let L = 0; const seg = []; for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); seg.push(d); L += d; } let s = cl(k) * L; for (let i = 0; i < seg.length; i++) { if (s <= seg[i]) { const u = s / (seg[i] || 1); return [lerp(pts[i][0], pts[i + 1][0], u), lerp(pts[i][1], pts[i + 1][1], u)]; } s -= seg[i]; } return pts[pts.length - 1]; };
const osm = a => { x.globalAlpha = a; x.font = font(TEL ? TF : MF, TEL ? 19 : 17); x.fillStyle = 'rgba(255,255,255,.8)'; x.textAlign = 'center'; x.fillText(X.osm, W / 2, H - 30); x.globalAlpha = 1; };
/* ---------- chapter P: prediction ---------- */
function chapterP(t) {
  const V = mapView(MC.x, MC.z, MS * lerp(1.0, 1.04, t / 20)); drawMap(V);
  const fr = win(t, BT.Pfast, BT.Pfast + .8);
  line(V, routeXZ, C.blue, 12, 1, 1 - .6 * fr); line(V, jamXZ, C.red, 16, 1, 1 - .5 * fr);
  const h = data.home, hx = V.X(h[0]), hz = V.Z(h[1]);
  /* P1: a ghost of Sandeep travels to the jam; "now" vs "when he gets there?" */
  const gk = win(t, .3, BT.P1d - .3) * (1 - fr), g = along(routeXZ, gk);
  if (t < BT.P2 + .6 && gk > 0) { x.globalAlpha = .55 * (1 - win(t, BT.P2, BT.P2 + .5)); dot(V.X(g[0]), V.Z(g[1]), 16, C.blue); x.globalAlpha = 1; }
  dot(hx, hz, 20, C.blue);
  const jm = jamTail[jamTail.length - 1], jx = V.X(jm[0]), jz = V.Z(jm[1]);
  chip(X.now, jx, jz - 120, { col: '#ff8a7a', border: C.red, a: win(t, .2, .5) * (1 - win(t, BT.P2, BT.P2 + .4)) });
  chip(X.later, jx, jz + 110, { col: C.amber, border: C.amber, a: win(t, BT.P1d * .55, BT.P1d * .75) * (1 - win(t, BT.P2, BT.P2 + .4)) });
  if (t > BT.P1d * .55 && t < BT.P2 + .4) { x.globalAlpha = (1 - win(t, BT.P2, BT.P2 + .4)); x.font = font("{s}px 'Archivo Black'", 150); x.fillStyle = C.amber; x.textAlign = 'center'; x.fillText('?', jx + 4, jz + 40 + 8 * Math.sin(t * 5)); x.globalAlpha = 1; }
  /* P2: the chart card — usual (past weeks) vs live (now) vs predicted (when he arrives) */
  const ck = win(t, BT.P2, BT.P2 + .5) * (1 - win(t, BT.Pfast - .2, BT.Pfast + .3));
  if (ck > .01) {
    x.save(); x.globalAlpha = ck; const cx0 = 60, cy0 = lerp(H, 520, ck), cw = W - 120, ch = 880;
    x.fillStyle = 'rgba(10,11,13,.94)'; x.strokeStyle = 'rgba(255,255,255,.16)'; x.lineWidth = 3; x.beginPath(); x.roundRect(cx0, cy0, cw, ch, 28); x.fill(); x.stroke();
    const gx0 = cx0 + 110, gx1 = cx0 + cw - 60, gy0 = cy0 + 150, gy1 = cy0 + ch - 230, T0 = 0, T1 = 30, V0 = 0, V1 = 50;
    const px = m => lerp(gx0, gx1, (m - T0) / (T1 - T0)), py = v => lerp(gy1, gy0, (v - V0) / (V1 - V0));
    x.strokeStyle = 'rgba(255,255,255,.12)'; x.lineWidth = 2; for (const v of [0, 20, 40]) { x.beginPath(); x.moveTo(gx0, py(v)); x.lineTo(gx1, py(v)); x.stroke(); }
    x.font = font(MF, 24); x.fillStyle = C.grey; x.textAlign = 'right'; for (const v of [0, 20, 40]) x.fillText(String(v), gx0 - 16, py(v) + 8);
    x.textAlign = 'center'; x.font = font(TF, 24); x.fillText(X.tN, px(0), gy1 + 44); X.tm.forEach((lb, i) => x.fillText(lb, px(10 * (i + 1)), gy1 + 44));
    x.textAlign = 'left'; x.font = font(TF, 26); x.fillStyle = C.grey; x.fillText(X.speed, gx0 - 60, cy0 + 70);
    const usual = m => 36 + 4 * Math.sin(m / 6) - 3 * Math.exp(-((m - 18) ** 2) / 30);
    const uk = win(t, BT.Ppast - .1, BT.Ppast + 1.0);   /* "past traffic patterns": the usual speed on this road at this hour */
    x.strokeStyle = '#b8c0cc'; x.lineWidth = 7; x.beginPath(); for (let m = 0; m <= 30 * uk; m += .2) { const X_ = px(m), Y_ = py(usual(m)); m === 0 ? x.moveTo(X_, Y_) : x.lineTo(X_, Y_); } x.stroke();
    const AR = 12, lk = win(t, BT.P2 + .3, BT.P2 + .8);
    if (lk > 0) { x.globalAlpha = ck * lk; dot(px(0), py(8), 16, C.red); x.globalAlpha = ck; }
    /* arrival marker */
    const ak = win(t, BT.Pml - .4, BT.Pml);
    if (ak > 0) { x.globalAlpha = ck * ak; x.strokeStyle = C.amber; x.lineWidth = 3; x.setLineDash([8, 10]); x.beginPath(); x.moveTo(px(AR), gy0 - 10); x.lineTo(px(AR), gy1); x.stroke(); x.setLineDash([]);
      x.font = font(TF, 24); x.fillStyle = C.amber; x.textAlign = 'center'; x.fillText(X.tA, px(AR), gy0 - 24); x.globalAlpha = ck; }
    const pf = m => 8 + 7 * (1 - Math.exp(-m / 9)) + 2.5 * (m / 30) ** 2;
    const pk = win(t, BT.Pml + .3, BT.Parr);   /* machine learning → speed predicted for when he arrives */
    if (pk > 0) { x.strokeStyle = C.amber; x.lineWidth = 7; x.setLineDash([18, 14]); x.beginPath(); for (let m = 0; m <= 30 * pk; m += .2) { const X_ = px(m), Y_ = py(pf(m)); m === 0 ? x.moveTo(X_, Y_) : x.lineTo(X_, Y_); } x.stroke(); x.setLineDash([]);
      if (pk * 30 > AR) dot(px(AR), py(pf(AR)), 14, C.amber); }
    /* legend, stacked */
    x.font = font(TF, 24); const leg = [[X.usual, '#b8c0cc', uk], [X.live, C.red, lk], [X.pred, C.amber, pk]];
    leg.forEach(([lb, col, a], i) => { const ly = gy1 + 100 + i * 40; x.globalAlpha = ck * cl(a * 3); x.fillStyle = col; x.fillRect(cx0 + 50, ly - 8, 40, 10); x.fillStyle = C.cream; x.textAlign = 'left'; x.fillText(lb, cx0 + 104, ly + 2); });
    x.restore();
    const mk = win(t, BT.Pml, BT.Pml + .4) * (1 - win(t, BT.Pfast - .3, BT.Pfast));
    if (mk > .01) { chip(X.ml, W / 2, 420, { col: C.amber, border: C.amber, a: mk * ck, s: 34 });
      x.save(); x.globalAlpha = mk * ck; x.strokeStyle = C.amber; x.lineWidth = 2; const nodes = [[-150, 0], [-60, -50], [-60, 50], [40, -70], [40, 0], [40, 70], [140, 0]];
      for (const [a, b] of [[0, 1], [0, 2], [1, 3], [1, 4], [2, 4], [2, 5], [3, 6], [4, 6], [5, 6]]) { x.globalAlpha = mk * ck * (.3 + .7 * (.5 + .5 * Math.sin(t * 7 + a + b))); x.beginPath(); x.moveTo(W / 2 + nodes[a][0], 300 + nodes[a][1]); x.lineTo(W / 2 + nodes[b][0], 300 + nodes[b][1]); x.stroke(); }
      x.globalAlpha = mk * ck; for (const [a, b] of nodes) { x.fillStyle = C.amber; x.beginPath(); x.arc(W / 2 + a, 300 + b, 9, 0, 7); x.fill(); } x.restore(); }
  }
  chip(X.ill, W / 2, 1810, { f: TEL ? TF : MF, s: 20, col: '#aab', a: ck });
  /* "And suggests a faster route": the alternative on real roads */
  if (fr > 0) {
    line(V, alt.alt, C.green, 16, win(t, BT.Pfast, BT.Pfast + 1.4));
    const d = alt.dest; dot(V.X(d[0]), V.Z(d[1]), 14, '#fff', false);
    const am = along(alt.alt, .62), jj = along(jamXZ, .4);
    chip(X.faster, V.X(am[0]) - 40, V.Z(am[1]) - 70, { col: '#7be59a', border: C.green, a: win(t, BT.Pfast + .9, BT.Pfast + 1.3), s: 30 });
    chip(X.viaJam, V.X(jj[0]) + 60, V.Z(jj[1]) + 90, { col: '#ff8a7a', border: C.red, a: win(t, BT.Pfast + .5, BT.Pfast + .9) * .9, s: 30 });
    chip(X.ill, W / 2, 1810, { f: TEL ? TF : MF, s: 20, col: '#aab', a: fr });
  }
  osm(1);
}
/* ---------- chapter B: Berlin 2020 (recreation) ---------- */
function street(ox, oy, sc, a = 1) {   /* a quiet city street seen from above at an angle: pavement, buildings, road */
  x.save(); x.globalAlpha = a; x.translate(ox, oy); x.scale(sc, sc);
  x.fillStyle = '#d9d2c4'; x.fillRect(-700, -1200, 1400, 2400);
  x.fillStyle = '#5b5f66'; x.fillRect(-170, -1200, 340, 2400);   /* road */
  x.fillStyle = '#c9c1b2'; x.fillRect(-230, -1200, 60, 2400); x.fillRect(170, -1200, 60, 2400);
  x.strokeStyle = '#f2efe6'; x.lineWidth = 8; x.setLineDash([60, 50]); x.beginPath(); x.moveTo(0, -1200); x.lineTo(0, 1200); x.stroke(); x.setLineDash([]);
  const cols = ['#e7c9a9', '#c9d6e3', '#efe4c8', '#d7b8b0', '#cfd9c4', '#e9dccc'];
  for (let i = -6; i < 6; i++) for (const sd of [-1, 1]) { x.fillStyle = cols[(i + 12 + (sd > 0 ? 3 : 0)) % cols.length]; x.fillRect(sd < 0 ? -700 : 240, i * 200 + 8, 460, 186); x.fillStyle = 'rgba(0,0,0,.12)'; x.fillRect(sd < 0 ? -250 : 240, i * 200 + 8, 10, 186); }
  x.restore();
}
function cartAndMan(cx, cy, sc, n, t) {
  x.save(); x.translate(cx, cy); x.scale(sc, sc);
  /* handcart (top view) with phones */
  x.fillStyle = 'rgba(0,0,0,.25)'; x.beginPath(); x.roundRect(-58, -82, 124, 176, 14); x.fill();
  x.fillStyle = '#c0392b'; x.beginPath(); x.roundRect(-62, -90, 124, 176, 14); x.fill(); x.fillStyle = '#8e2a20'; x.beginPath(); x.roundRect(-52, -80, 104, 156, 10); x.fill();
  for (let i = 0; i < n; i++) { const c = i % 9, r = Math.floor(i / 9) % 12, layer = Math.floor(i / 108); x.fillStyle = '#111'; x.fillRect(-48 + c * 10.5 + layer * 2, -76 + r * 12.6 + layer * 2, 9, 11.5); x.fillStyle = `hsl(${210 + (i * 7) % 30},80%,${55 + 10 * Math.sin(t * 6 + i)}%)`; x.fillRect(-47 + c * 10.5 + layer * 2, -75 + r * 12.6 + layer * 2, 7, 9); }
  x.strokeStyle = '#3a3a3a'; x.lineWidth = 6; x.beginPath(); x.moveTo(-30, -90); x.lineTo(-20, -150); x.moveTo(30, -90); x.lineTo(20, -150); x.moveTo(-24, -150); x.lineTo(24, -150); x.stroke();
  /* the man pulling it (top view: shoulders + head) */
  x.fillStyle = '#2f3b52'; x.beginPath(); x.ellipse(0, -185, 38, 22, 0, 0, 7); x.fill(); x.fillStyle = '#5a3d2b'; x.beginPath(); x.arc(0, -188, 15, 0, 7); x.fill();
  x.fillStyle = '#2f3b52'; const st = Math.sin(t * 6) * 10; x.fillRect(-26, -212 + st, 14, 22); x.fillRect(12, -212 - st, 14, 22);
  x.restore();
}
function chapterB(t) {
  const b1 = t - BT.B1, b2 = t - BT.B2;
  const split = win(b2, BT.B2w - .3, BT.B2w + .3);   /* "But there wasn't an actual jam!" */
  const toMap = win(b2, -.1, .5);                     /* "Google Maps showed a traffic jam." */
  const cy = lerp(H / 2, H * .72, split), sc = lerp(1.15, .62, split);
  const cartY = lerp(1300, 300, cl((t - BT.B1) / (BT.Bend - BT.B1)));
  /* the street (always the real thing) */
  x.save(); x.beginPath(); x.rect(0, split > 0 ? H * .5 : 0, W, H); x.clip();
  x.fillStyle = '#0A0A0A'; x.fillRect(0, 0, W, H); street(W / 2, cy, sc); const n = Math.min(99, Math.floor(win(b1, .8, BT.B1d - .4) * 99) + (b1 > BT.B1d - .4 ? 99 : 0));
  cartAndMan(W / 2 + 70 * sc, cy + (cartY - H / 2) * sc, sc * 1.25, Math.min(99, n), t);
  x.restore();
  /* the map version of the same street (top half once split, or full screen before) */
  if (toMap > .01) {
    x.save(); const top = split > 0 ? 0 : 0, hgt = split > 0 ? H * .5 : H; x.beginPath(); x.rect(0, top, W, hgt); x.clip(); x.globalAlpha = split > 0 ? 1 : toMap;
    x.fillStyle = C.bg; x.fillRect(0, top, W, hgt); const my = split > 0 ? H * .25 : H / 2, ms = split > 0 ? .62 : 1.15;
    x.fillStyle = C.blk; for (let i = -6; i < 6; i++) for (const sd of [-1, 1]) x.fillRect(W / 2 + (sd < 0 ? -700 : 240) * ms, my + (i * 200 + 8) * ms, 460 * ms, 186 * ms);
    x.fillStyle = C.road; x.fillRect(W / 2 - 170 * ms, top, 340 * ms, hgt);
    const rk = win(b2, .3, 1.2); x.fillStyle = C.red; x.fillRect(W / 2 - 60 * ms, my - 1200 * ms * rk, 120 * ms, 2400 * ms * rk);
    const cxy = my + (cartY - H / 2) * ms; dot(W / 2 + 70 * ms, cxy, 16, C.blue);
    x.globalAlpha = 1; chip(X.jamQ, W / 2, (split > 0 ? my - 40 : my - 416), { col: '#ff8a7a', border: C.red, a: win(b2, .9, 1.2), s: 40 });
    if (split > 0) chip(X.mapLbl, 40, top + 150, { col: C.cream, a: split, s: 26, align: 'left' });
    x.restore();
  }
  if (split > 0) { x.fillStyle = C.amber; x.fillRect(0, H * .5 - 4, W, 8); chip(X.streetLbl, 40, H * .5 + 70, { col: C.cream, a: split, s: 26, align: 'left' });
    const nk = win(b2, BT.B2w + .1, BT.B2w + .4); if (nk > .01) { x.save(); x.translate(W / 2, H * .76); x.rotate(-.08); x.scale(lerp(1.5, 1, nk), lerp(1.5, 1, nk)); x.globalAlpha = nk; chip(X.noCars, 0, 0, { col: '#0A0A0A', bg: C.amber, border: C.amber, s: 64 }); x.restore(); } }
  chip(X.berlin, W / 2, 170, { col: C.cream, border: C.amber, a: win(b1, .1, .5) * (1 - split), s: 34 });
  chip(`${Math.min(99, n)} ${X.phones}`, W / 2, 290, { f: MF, s: 46, col: '#9cc3ff', border: C.blue, a: win(b1, .8, 1.1) * (1 - toMap) });
  x.globalAlpha = .85; x.font = font(TEL ? "900 {s}px 'WhyTelugu'" : "700 {s}px 'Space Mono'", 20); x.fillStyle = C.cream; x.textAlign = 'center'; x.fillText(X.credit, W / 2, H - 30); x.globalAlpha = 1;
}
/* ---------- chapter E2: the callback — a red road is made of phones; yours helps the others ---------- */
const swarm = Array.from({ length: 140 }, (_, i) => ({ u: (i * .6180339) % 1, lane: (i % 3) - 1, sp: .006 + (i % 7) * .0007 }));
function chapterE(t) {
  const e = t - BT.E2, V = mapView(MC.x, MC.z, MS);
  const zk = sm(win(e, 0, BT.E2know)), jm = along(jamXZ, .35), z = lerp(1, 7.5, zk);
  const V2 = mapView(lerp(MC.x, jm[0], zk), lerp(MC.z, jm[1], zk), MS * z); drawMap(V2);
  const redA = 1 - win(e, BT.E2know - .6, BT.E2know + .2) * .75; line(V2, jamXZ, C.red, 16 * lerp(1, 4, zk), 1, redA); line(V2, routeXZ, C.blue, 12, 1, 1 - zk);
  /* inside the red line: phones moving slowly (the data that turned it red) */
  const sk = win(e, BT.E2know - .8, BT.E2know + .3);
  if (sk > .01) for (const p of swarm) { const q = along(jamXZ, (p.u + e * p.sp) % 1), dx = p.lane * 14; x.globalAlpha = sk; dot(V2.X(q[0]) + dx, V2.Z(q[1]), 7, C.red, true); }
  x.globalAlpha = 1;
  /* your phone: one dot turns blue; pings reach the others */
  const yk = win(e, BT.E2you - .1, BT.E2you + .3), you = along(jamXZ, .35), yx = V2.X(you[0]), yz = V2.Z(you[1]);
  if (yk > .01) { dot(yx, yz, 16 * yk + 4, C.blue); chip(X.you, yx, yz - 90, { col: '#cfe0ff', border: C.blue, a: yk, s: 32 }); }
  const hk = win(e, BT.E2help - .1, BT.E2help + .3);
  if (hk > .01) for (let i = 0; i < 3; i++) { const ph = ((e - BT.E2help + i * .5) % 1.5) / 1.5; x.globalAlpha = hk * (1 - ph); x.strokeStyle = '#7fb2ff'; x.lineWidth = 5; x.beginPath(); x.arc(yx, yz, 30 + ph * 420, 0, 7); x.stroke(); }
  x.globalAlpha = 1; osm(1);
}
function frame(t) {
  x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1;
  if (t < BT.B1 - .35) chapterP(t);
  else if (t < BT.E2 - .3) { chapterB(t); const fi = 1 - win(t, BT.B1 - .35, BT.B1 + .05); if (fi > 0) { x.fillStyle = `rgba(10,10,10,${fi})`; x.fillRect(0, 0, W, H); } }
  else chapterE(t);
  const fo = win(t, BT.B1 - .55, BT.B1 - .35) * (t < BT.B1 - .35 ? 1 : 0); if (fo > 0) { x.fillStyle = `rgba(10,10,10,${fo})`; x.fillRect(0, 0, W, H); }
  const fe = (t >= BT.E2 - .5 && t < BT.E2 - .3) ? win(t, BT.E2 - .5, BT.E2 - .3) : (t >= BT.E2 - .3 ? 1 - win(t, BT.E2 - .3, BT.E2 - .05) : 0); if (fe > 0) { x.fillStyle = `rgba(10,10,10,${fe})`; x.fillRect(0, 0, W, H); }
}
window.WHY_RENDER = { ready: true, duration: D, start: 0, cues: () => [], seek: t => { frame(t); return true; } };
frame(0);
if (!RENDER) { const s = document.getElementById('seek'); s.max = D; s.oninput = () => frame(+s.value); }
