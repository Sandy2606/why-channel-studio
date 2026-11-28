/* Bag journey — upgraded opening (lines 1–3a). Scenes keyed to the real voice words.
   1 Hand-over (oblique 2.5D counter)  → whip up →  2 The hall (one-point perspective, x-ray floor)
   → dive →  3 Into the tunnel (tracking shot, push-in to the tag)  →  4 The tag (info panel). */
(function () {
  const { E, G, M, C, T } = WHY, BR = WHY.BRAND;
  const TXT = { digits: { en: '10-DIGIT NUMBER', te: '10 అంకెల నంబర్' }, pass: { en: 'PASSENGER', te: 'ప్రయాణికుడు' }, flight: { en: 'FLIGHT', te: 'ఫ్లైట్' }, example: { en: 'EXAMPLE', te: 'ఉదాహరణ' } };
  const NUM = '0345812976', ROUTE = 'DEL → DXB', SUIT = window.BAG_SUIT || '#E39A2D';

  function keys(ctx) {
    const en = ctx.lang === 'en', f = (p, a) => ctx.find(p, a);
    const K = {
      gone: en ? f(w => w.startsWith('gone')) : f(w => w.startsWith('పోతుంది')),
      thousands: en ? f(w => w === 'thousands') : f(w => w === 'వేల'),
      yours: en ? f(w => w === 'yours') : f(w => w === 'బ్యాగ్'),
      plane: en ? f(w => w === 'plane') : f(w => w.startsWith('విమానంలోకే')),
      l2: ctx.line(1).words[0][1], follow: en ? f(w => w === 'follow') : f(w => w.startsWith('వెళ్దాం')),
      journey: en ? f(w => w === 'journey') : f(w => w === 'ప్రయాణం'),
      never: en ? f(w => w === 'never') : f(w => w.startsWith('పట్టించుకోని')),
      sticker: en ? f(w => w.startsWith('sticker')) : f(w => w.startsWith('స్టిక్కర్')),
      l3: ctx.line(2).words[0][1], barcode: en ? f(w => w === 'barcode') : f(w => w.startsWith('బార్')),
      num: ctx.ev.num, name: ctx.ev.name, flightW: ctx.ev.flight, but: ctx.ev.but
    };
    K.thisw = K.sticker - (en ? .44 : .3);
    K.aEnd = en ? 2.3 : 2.55;
    return K;
  }

  /* ---------------- 1 · hand-over at the counter ---------------- */
  const sHand = K => ({
    name: '1 · Hand-over', style: 'A', start: 0, end: K.aEnd,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D);
      const bg = cam.layer(2.4, { blur: true, k: 7, max: 9 }), back = cam.layer(1.3, { blur: true, k: 5, max: 5 }), mid = cam.layer(1), fg = cam.layer(.62, { blur: true, k: 9, max: 14 });
      /* background hall: warm daylight, window band, bokeh, people */
      E('rect', { x: -400, y: -600, width: 1900, height: 3200, fill: D.lin([[0, '#6B7480'], [.35, '#B9B3A6'], [.6, '#D8CDB8'], [1, '#8A8378']]) }, bg);
      E('rect', { x: -400, y: 260, width: 1900, height: 420, fill: D.lin([[0, '#F7E7C8'], [1, '#FFF6E2']]) }, bg);
      for (let x = -400; x < 1500; x += 170) E('rect', { x, y: 260, width: 14, height: 420, fill: '#5A6470' }, bg);
      const r = WHY.rand(4); for (let i = 0; i < 14; i++) E('circle', { cx: r() * 1300 - 100, cy: 120 + r() * 220, r: 30 + r() * 50, fill: '#FFF1D6', opacity: .35 + r() * .3 }, bg);
      s.bgPeople = [];
      [[60, 'crowdA', 1], [250, 'crowdC', -1], [470, 'crowdD', 1], [760, 'crowdB', -1], [1000, 'crowdA', -1], [1180, 'crowdC', 1]].forEach(([x, k, d], i) => { const p = WHY.rig.person(bg, D, WHY.rig.CAST[k], { x, y: 1180, s: .62, dir: d }); s.bgPeople.push({ p, i, d, x }); });
      E('rect', { x: -400, y: 600, width: 1900, height: 700, fill: '#B8B0A2', opacity: .45 }, bg);
      /* hanging sign */
      const sg = G(bg); E('rect', { x: 380, y: 120, width: 420, height: 110, rx: 10, fill: '#1E4E5C' }, sg); T(sg, 590, 192, 'CHECK-IN', { 'font-family': BR.fonts.head, 'font-size': 54, fill: BR.cream });
      /* agent behind the desk (further back) */
      E('rect', { x: 330, y: 1120, width: 800, height: 90, fill: '#D9DFE4' }, back); E('rect', { x: 330, y: 1100, width: 800, height: 24, fill: '#EEF2F5' }, back);
      s.agent = WHY.rig.person(back, D, WHY.rig.CAST.agent, { x: 560, y: 1600, s: 1.02, dir: 1 });
      E('ellipse', { cx: 700, cy: 860, rx: 160, ry: 200, fill: D.rad([[0, '#7FD3F0', .32], [1, '#7FD3F0', 0]]), style: 'mix-blend-mode:screen' }, back);
      const mon = G(back); E('rect', { x: 760, y: 860, width: 190, height: 130, rx: 8, fill: '#141A22' }, mon); E('rect', { x: 772, y: 872, width: 166, height: 106, rx: 4, fill: D.lin([[0, '#2F6A86'], [1, '#183a4c']]) }, mon); E('rect', { x: 840, y: 990, width: 30, height: 50, fill: '#2a2f36' }, mon);
      E('rect', { x: 330, y: 1150, width: 800, height: 60, fill: '#AEB7C0' }, back);
      /* MID: back wall with the bag opening on its side face (oblique) */
      const cx = Math.cos(M.rad(-28)), cy = Math.sin(M.rad(-28)), WX = 250, BY = 1300;
      const WP = (d, y) => [WX + cx * d, y + cy * d];
      WHY.poly(mid, [WP(0, -200), WP(520, -200), WP(520, 2200), WP(0, 2200)], { fill: D.lin([[0, '#C7CED5'], [1, '#9EA7B1']], 0, 0, 1, 0) });
      WHY.poly(mid, [WP(0, BY), WP(190, BY), WP(190, BY - 330), WP(0, BY - 330)], { fill: '#0B0D10' });
      WHY.poly(mid, [WP(0, BY - 330), WP(190, BY - 330), WP(190, BY - 360), WP(0, BY - 360)], { fill: '#6E7882' });
      WHY.poly(mid, [WP(0, BY - 360), WP(190, BY - 360), WP(190, BY - 380), WP(0, BY - 380)], { fill: BR.amber });
      /* portal frame round the opening (brushed steel) + hazard strip + backlit pictogram */
      WHY.poly(mid, [WP(-6, BY + 6), WP(200, BY + 6), WP(200, BY - 400), WP(-6, BY - 400)], { fill: 'none', stroke: '#E4E9ED', 'stroke-width': 14 });
      for (let k = 0; k < 6; k++) WHY.poly(mid, [WP(k * 34, BY + 26), WP(k * 34 + 17, BY + 26), WP(k * 34 + 34, BY + 52), WP(k * 34 + 17, BY + 52)], { fill: '#1d1d1d' });
      WHY.poly(mid, [WP(0, BY + 26), WP(204, BY + 26), WP(204, BY + 52), WP(0, BY + 52)], { fill: BR.amber, opacity: .9 }); 
      for (let k = 0; k < 6; k++) WHY.poly(mid, [WP(k * 34, BY + 26), WP(k * 34 + 14, BY + 26), WP(k * 34 + 28, BY + 52), WP(k * 34 + 14, BY + 52)], { fill: '#1d1d1d' });
      const pic = G(mid); WHY.poly(pic, [WP(40, BY - 470), WP(160, BY - 470), WP(160, BY - 420), WP(40, BY - 420)], { fill: '#13202B' });
      WHY.poly(pic, [WP(84, BY - 462), WP(112, BY - 462), WP(112, BY - 428), WP(84, BY - 428)], { fill: '#FFF4D6', filter: D.glow(4, '#FFF4D6', .8) });
      /* wall front face: vertical cladding panels with joints */
      E('rect', { x: -300, y: -200, width: WX + 300, height: 2400, fill: D.lin([[0, '#9DA7B1'], [.7, '#BCC4CB'], [1, '#CDD3D9']], 0, 0, 1, 0) }, mid);
      for (let x = -280; x < WX; x += 92) { E('rect', { x, y: -200, width: 3, height: 2400, fill: '#000', opacity: .1 }, mid); E('rect', { x: x + 3, y: -200, width: 2, height: 2400, fill: '#fff', opacity: .16 }, mid); }
      for (let y = 160; y < 1800; y += 420) E('rect', { x: -300, y, width: WX + 300, height: 3, fill: '#000', opacity: .08 }, mid);
      E('rect', { x: -300, y: 1700, width: WX + 300, height: 100, fill: D.lin([[0, '#6F7983'], [1, '#59626B']]) }, mid);
      E('rect', { x: WX - 8, y: -200, width: 8, height: 2400, fill: D.lin([[0, '#F4F6F8'], [1, '#B9C1C8']], 0, 0, 1, 0) }, mid);
      WHY.look.pool(mid, D, WX - 120, 700, 260, 900, '#FFF1D8', .16);
      /* belt conveyor + counter body */
      s.belt = WHY.mech.beltOblique(mid, D, { x: WX, y: BY, len: 640, dep: 190, h: 70 });
      E('rect', { x: WX, y: BY + 70, width: 640, height: 410, fill: D.lin([[0, '#E3E7EA'], [.05, '#D2D8DD'], [1, '#B4BCC4']]) }, mid);
      E('rect', { x: WX, y: BY + 70, width: 640, height: 10, fill: '#FFFFFF', opacity: .6 }, mid);
      for (let i = 0; i < 5; i++) E('rect', { x: WX + 20 + i * 126, y: BY + 140, width: 4, height: 600, fill: '#000', opacity: .05 }, mid);
      E('rect', { x: WX, y: BY + 200, width: 640, height: 8, fill: BR.amber }, mid);
      /* scale display on a post */
      const sd = G(mid); E('rect', { x: 840, y: 1180, width: 14, height: 120, fill: '#5d646b' }, sd); E('rect', { x: 790, y: 1120, width: 120, height: 70, rx: 10, fill: '#11161C' }, sd); s.scaleBar = E('rect', { x: 806, y: 1150, width: 4, height: 14, rx: 3, fill: BR.amber }, sd);
      /* suitcase (hero, locked design) */
      s.suitL = G(mid); s.suitClip = D.clip(c => E('rect', { x: WX + 38, y: -500, width: 2000, height: 3000 }, c)); s.suitL.setAttribute('clip-path', s.suitClip);
      s.shadow = WHY.look.shadow(s.suitL, D, 0, 0, 170, 26, .5);
      s.suit = WHY.props.suitcase(s.suitL, D, { col: SUIT, w: 300, h: 440, dep: 120, tag: { number: NUM, route: ROUTE } });
      s.flaps = WHY.mech.flaps(mid, D, { x: WX + cx * 8, y: BY + cy * 8, h: 320, dep: 180, n: 7 });
      /* traveller */
      /* floor plane + warm key light */
      E('rect', { x: -300, y: 1800, width: 1700, height: 400, fill: D.lin([[0, '#B9B1A2'], [1, '#8F887B']]) }, mid);
      E('rect', { x: WX, y: 1780, width: 640, height: 24, fill: '#6F7780' }, mid);
      E('rect', { x: WX, y: 1804, width: 640, height: 160, fill: D.lin([[0, '#DCE1E6', .35], [1, '#DCE1E6', 0]]) }, mid);
      [[1000, 120], [140, 90], [560, 60]].forEach(([x, w]) => E('rect', { x: x - w / 2, y: 1806, width: w, height: 120, fill: D.lin([[0, '#fff', .18], [1, '#fff', 0]]), filter: D.blur(6) }, mid));
      WHY.look.pool(mid, D, 620, 1300, 520, 120, '#FFF2D8', .35);
      s.travShadow = WHY.look.shadow(mid, D, 1000, 1804, 190, 26, .45);
      s.trav = WHY.rig.person(mid, D, WHY.rig.CAST.traveller, { x: 1000, y: 1800, s: 1.42, dir: -1 });
      E('rect', { x: -300, y: -300, width: 1700, height: 2400, fill: D.lin([[0, '#FFE7BC', .16], [.5, '#FFE7BC', 0]], 1, 0, 0, 1), style: 'mix-blend-mode:screen', 'pointer-events': 'none' }, mid);
      /* foreground: blurred stanchion + belt tape */
      E('rect', { x: 40, y: 1250, width: 34, height: 900, rx: 12, fill: '#B5BCC3' }, fg); E('rect', { x: 40, y: 1290, width: 1200, height: 40, fill: '#2B4C9A' }, fg); E('circle', { cx: 57, cy: 1250, r: 30, fill: '#D5DADF' }, fg);
      s.fin = WHY.look.finish(R, D, st, { vignette: .5, grain: .07 });
      s.WX = WX; s.BY = BY; s.cx = cx; s.cy = cy;
      return s;
    },
    update(ctx, s, T, lt) {
      const tGo = .55, tDur = 1.3;
      const k = M.p(lt, tGo, tGo + tDur, M.ease);
      const bx = M.lerp(650, 70, k) + s.cx * 40, held = lt < .26;
      const by = s.BY + s.cy * 40 - (held ? M.lerp(46, 0, M.p(lt, 0, .26, M.in)) : (lt < .45 ? Math.sin((lt - .26) / .19 * Math.PI) * 4 : 0));
      const bs = .9; WHY.tf(s.suit.g, bx, by, bs, held ? M.lerp(-3, 0, lt / .26) : 0);
      WHY.tf(s.shadow, bx + 40, by - 2, 1); s.shadow.setAttribute('opacity', held ? .5 : 1);
      const acc = Math.exp(-2.2 * Math.max(0, lt - tGo)) * Math.sin(Math.max(0, lt - tGo) * 8);
      s.suit.tagPivot.setAttribute('transform', `translate(${s.suit.tagAnchor[0]},${s.suit.tagAnchor[1]}) rotate(${(acc * 16 + Math.sin(lt * 3) * 2).toFixed(2)})`);
      s.belt.update(lt, lt > tGo ? M.clamp((lt - tGo) * 3) : 0);
      /* flaps: each strip pushed while the bag passes */
      const left = bx - 150 * bs, right = bx + 150 * bs + 50;
      const pushes = []; for (let i = 0; i < s.flaps.n; i++) { const sx = s.WX + s.cx * (8 + i * 26); let p = 0; if (left < sx && right > sx) p = M.clamp((sx - left) / 70); else if (right <= sx) { const tt = Math.max(0, lt - (tGo + tDur * .92)); p = Math.exp(-3 * tt) * Math.cos(tt * 9) * .7; } pushes.push(-p); }
      s.flaps.update(pushes);
      /* traveller: holds the top handle, lets go, steps back a touch */
      const hx = bx + bs * 160, hy = by - bs * 230;
      const rest = s.trav.local(1000 - 120, 1800 - 1.42 * 330);
      const hold = s.trav.local(hx, hy), rel = M.p(lt, .32, 1.1, M.ease);
      const tgt = [M.lerp(hold[0], rest[0], rel), M.lerp(hold[1], rest[1], rel)];
      s.trav.place(1000 + M.p(lt, .5, 1.6) * 30, 1800, 1.42, -1);
      s.trav.pose({ reachF: tgt, reachB: [tgt[0] - 40, tgt[1] + 60], handF: rel < .3 ? 'grip' : 'relaxed', lean: M.lerp(12, 3, rel), headA: M.lerp(14, 6, rel) - M.p(lt, .9, 1.9) * 6, look: M.p(lt, .8, 1.6), breathe: lt * 2.4, blink: WHY.rig.blink(lt, 5) });
      /* agent glances and taps */
      s.agent.pose({ armF: [M.lerp(20, 62, M.win(lt, .3, .45, .7, .9)), M.lerp(20, 70, M.win(lt, .3, .45, .7, .9))], handF: 'point', headA: 6 + Math.sin(lt) * 2, breathe: lt * 2, smile: 1, blink: WHY.rig.blink(lt, 9) });
      s.scaleBar.setAttribute('width', (4 + 80 * M.win(lt, .26, .4, 1.4, 1.9)).toFixed(1));
      s.bgPeople.forEach(o => { o.p.place(o.x + o.d * lt * 40, 1180, .62, o.d); o.p.pose({ walk: lt * 5 + o.i, stride: .8 }); });
      /* camera: slow push, then whip up into the hall */
      const w = M.p(lt, K.aEnd - .34, K.aEnd, M.in);
      s.cam.set({ x: 560 - lt * 10, y: 1020 - w * 1100, zoom: M.lerp(1.05, 1.13, M.clamp(lt / 2)) + w * .1 }).handheld(lt, .8);
      if (w > .02) s.cam.root.setAttribute('filter', ctx.D.blurXY(0, Math.round(w * 40))); else s.cam.root.removeAttribute('filter');
      s.fin.update(lt);
    }
  });

  /* ---------------- 2 · the hall ---------------- */
  const sHall = K => ({
    name: '2 · The hall', style: 'A', start: K.aEnd, end: K.l2 - .15,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D); const L = cam.layer(1);
      s.hall = WHY.env.terminalHall(L, D, st, { hero: { X: -560, Z: 1750 }, vx: 540, vy: 800, F: 950, camH: 560, seed: 21 });
      const pp = s.pp = s.hall.pp, X = s.hall.L.xray;
      /* x-ray floor: darken + reveal the conveyor network under the hall */
      s.xr = G(X); const fl = [pp.P(-2200, 0, 420), pp.P(2200, 0, 420), pp.P(2200, 0, 9800), pp.P(-2200, 0, 9800)];
      s.revealC = pp.P(-1000, 0, 2350); let mc; s.xr.setAttribute('mask', D.mask(m => { mc = E('circle', { cx: s.revealC[0], cy: s.revealC[1], r: 0, fill: '#fff', filter: D.blur(30) }, m); })); s.maskC = mc;
      WHY.poly(s.xr, fl, { fill: '#04101B', opacity: .9 });
      s.rim = E('circle', { cx: s.revealC[0], cy: s.revealC[1], r: 0, fill: 'none', stroke: '#7FD3F0', 'stroke-width': 6, opacity: 0, filter: D.glow(8, '#7FD3F0', 1) }, X);
      const net = s.net = [];
      const line = (a, b) => { net.push({ a, b, len: Math.hypot(b[0] - a[0], b[1] - a[1]) }); const w = 30; const dx = b[0] - a[0], dz = b[1] - a[1], l = Math.hypot(dx, dz), nx = -dz / l * w, nz = dx / l * w; pp.quad(s.xr, [[a[0] + nx, 0, a[1] + nz], [b[0] + nx, 0, b[1] + nz], [b[0] - nx, 0, b[1] - nz], [a[0] - nx, 0, a[1] - nz]], { fill: '#123049', stroke: '#6FD0FF', 'stroke-opacity': .85, 'stroke-width': 2.5, filter: D.glow(3, '#6FD0FF', .6) }); };
      [-700, -300, 100, 500, 900].forEach(x => line([x, 900], [x, 9600]));
      [2350, 3300, 4700, 6400, 8200].forEach(z => line([-1900, z], [1900, z]));
      s.bags = G(s.xr); s.bagEls = []; const r = WHY.rand(5);
      net.forEach((ln, i) => { const n = Math.floor(ln.len / 260); for (let j = 0; j < n; j++) s.bagEls.push({ ln, u0: j / n + r() * .02, col: ['#5C7896', '#7B8794', '#8B6C5C', '#56707a'][Math.floor(r() * 4)], el: E('polygon', { fill: '#BFE6FF', opacity: .95 }, s.bags) }); });
      /* our bag path: counter → main line X=-300 → away */
      { const pts = []; for (let u = 0; u <= 1.0001; u += .02) { const d = u * 3900; const X = d < 700 ? -1000 + d : -300, Z = d < 700 ? 2350 : 2350 + d - 700; pts.push(pp.P(X, 1, Z)); } s.route = WHY.path(s.xr, 'M' + pts.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join('L'), { fill: 'none', stroke: BR.amber, 'stroke-width': 12, 'stroke-linecap': 'round', filter: D.glow(8, BR.amber, 1) }); s.routeL = s.route.getTotalLength(); s.route.setAttribute('stroke-dasharray', s.routeL); s.route.setAttribute('stroke-dashoffset', s.routeL); }
      s.our = E('polygon', { fill: SUIT, filter: D.glow(6, BR.amber, .9) }, s.xr);
      s.ring = E('ellipse', { fill: 'none', stroke: BR.amber, 'stroke-width': 6 }, X); s.ring2 = E('ellipse', { fill: 'none', stroke: BR.amber, 'stroke-width': 3 }, X);
      /* threads: traveller ↔ bag ↔ plane */
      const top = G(R); s.top = top;
      s.th1 = WHY.path(top, '', { fill: 'none', stroke: BR.amber, 'stroke-width': 5, 'stroke-dasharray': '14 12', 'stroke-linecap': 'round' });
      s.th2 = WHY.path(top, '', { fill: 'none', stroke: BR.amber, 'stroke-width': 5, 'stroke-dasharray': '14 12', 'stroke-linecap': 'round' });
      s.tail = G(top); const tp = pp.P(-50, 260, 9800), ts = pp.k(9800) * 3.4; WHY.tf(s.tail, tp[0], tp[1] + 260 * pp.k(9800), ts); WHY.path(s.tail, 'M-120,0 L-40,-150 L10,-150 L-10,0Z', { fill: 'none', stroke: BR.amber, 'stroke-width': 3 / ts * 2, filter: D.glow(4, BR.amber, 1) });
      s.tailPt = [tp[0] - 20 * ts, tp[1] + 260 * pp.k(9800) - 80 * ts];
      s.heroP = s.hall.people.find(q => q.sp.hero).p;
      /* foreground travellers crossing close to camera (soft focus) */
      const near = s.near = cam.layer(.8, { blur: true, k: 10, max: 7 }); s.nearP = [];
      [[-200, 1990, .62, 1, 'crowdB', '#2F5E7A', 0], [1250, 2060, .7, -1, 'crowdD', '#7A2F3A', 2], [520, 2150, .78, 1, 'crowdC', null, 4]].forEach(([x, y, sc, d, k, col, ph]) => {
        const g = G(near); const sh = WHY.look.shadow(g, D, 0, 0, 120, 18, .35); const p = WHY.rig.person(g, D, WHY.rig.CAST[k], {}); let b = null; if (col) { b = G(g); WHY.props.bag(b, D, { col, w: 170, h: 250, kind: 'hard' }); }
        s.nearP.push({ g, sh, p, b, x, y, sc, d, ph });
      });
      const tr = s.trolley = G(near); E('rect', { x: -10, y: -300, width: 14, height: 300, fill: '#8d959d' }, tr); E('rect', { x: 0, y: -40, width: 330, height: 16, fill: '#8d959d' }, tr); E('circle', { cx: 30, cy: -10, r: 16, fill: '#222' }, tr); E('circle', { cx: 300, cy: -10, r: 16, fill: '#222' }, tr);
      const b1 = G(tr); WHY.props.bag(b1, D, { col: '#444B56', w: 260, h: 200, kind: 'soft' }); WHY.tf(b1, 160, -42); const b2 = G(tr); WHY.props.bag(b2, D, { kind: 'duffel', col: '#6B5A3E', w: 200, h: 120 }); WHY.tf(b2, 150, -242);
      s.fin = WHY.look.finish(R, D, st, { vignette: .55, grain: .07 });
      return s;
    },
    update(ctx, s, T, lt) {
      const pp = s.pp, dur = (K.l2 - .15) - K.aEnd;
      s.hall.update(T);
      s.nearP.forEach(o => { const x = o.x + o.d * lt * 150; o.p.place(x, o.y, o.sc, o.d); o.p.pose({ walk: lt * 5.5 + o.ph, stride: 1 }); WHY.tf(o.sh, x, o.y); if (o.b) WHY.tf(o.b, x + o.d * 170 * o.sc, o.y, o.sc * 1.2); });
      WHY.tf(s.trolley, 760 - lt * 60, 2090, .9);
      /* x-ray reveal */
      const xk = M.p(T, K.thousands - .25, K.thousands + .6, M.smooth);
      WHY.op(s.xr, xk > 0 ? 1 : 0); const rr = 2600 * M.p(T, K.thousands - .3, K.thousands + 1.1, M.out); s.maskC.setAttribute('r', rr.toFixed(0)); WHY.attr(s.rim, { r: rr.toFixed(0) }); WHY.op(s.rim, M.win(T, K.thousands - .3, K.thousands - .1, K.thousands + .7, K.thousands + 1.1) * .8);
      WHY.op(s.hall.L.crowd, 1 - .6 * xk); WHY.op(s.hall.L.counters, 1 - .35 * xk); WHY.op(s.near, 1 - .5 * xk);
      const tt = T * .055;
      s.bagEls.forEach(b => { const u = (b.u0 + tt * 260 / b.ln.len) % 1; const x = M.lerp(b.ln.a[0], b.ln.b[0], u), z = M.lerp(b.ln.a[1], b.ln.b[1], u), w = 26; b.el.setAttribute('points', WHY.pts([pp.P(x - w, 2, z - w), pp.P(x + w, 2, z - w), pp.P(x + w, 2, z + w), pp.P(x - w, 2, z + w)])); });
      /* our bag along its route */
      const ou = M.clamp((T - K.aEnd) / 7);
      let ox, oz; const d1 = 700, d2 = 3200, u = ou * (d1 + d2) * .55;
      if (u < d1) { ox = -1000 + u; oz = 2350; } else { ox = -300; oz = 2350 + (u - d1); }
      const w = 30;
      s.our.setAttribute('points', WHY.pts([pp.P(ox - w, 3, oz - w), pp.P(ox + w, 3, oz - w), pp.P(ox + w, 3, oz + w), pp.P(ox - w, 3, oz + w)]));
      const op_ = pp.P(ox, 0, oz), k = pp.k(oz);
      s.route.setAttribute('stroke-dashoffset', (s.routeL * (1 - M.p(T, K.yours - .3, K.l2 - .9, M.smooth))).toFixed(1));
      const rk = M.p(T, K.yours - .15, K.yours + .35, M.out);
      WHY.attr(s.ring, { cx: op_[0], cy: op_[1], rx: (110 + 20 * Math.sin(T * 6)) * k * rk + .01, ry: (110 + 20 * Math.sin(T * 6)) * k * rk * .35 + .01 }); WHY.op(s.ring, rk * xk);
      const ph = (T * 1.2) % 1; WHY.attr(s.ring2, { cx: op_[0], cy: op_[1], rx: (110 + 260 * ph) * k + .01, ry: (110 + 260 * ph) * k * .35 + .01 }); WHY.op(s.ring2, rk * xk * (1 - ph));
      /* camera: crane back from the traveller, then dive into our bag */
      const hero = s.heroP, hx = hero.x, hy = hero.y - 400 * hero.s;
      const pull = M.p(lt, 0, 2.1, M.ease), dive = M.p(T, K.l2 - .8, K.l2 - .15, M.in);
      const whipIn = 1 - M.p(lt, 0, .32, M.out);
      const sp = s.cam.toScreen(op_[0], op_[1]);
      let cx = M.lerp(hx, 540, pull), cy = M.lerp(hy, 960, pull), z = M.lerp(2.6, 1.0, pull);
      cx = M.lerp(cx, op_[0], dive); cy = M.lerp(cy, op_[1], dive); z = M.lerp(z, 4.2, dive);
      s.cam.set({ x: cx, y: cy + whipIn * 700 + 150 * xk * (1 - dive), zoom: z * (1 + .08 * xk * (1 - dive)) }).handheld(T, .6);
      const bl = Math.max(whipIn * 36, dive * 18);
      if (bl > .5) s.cam.root.setAttribute('filter', whipIn > dive ? ctx.D.blurXY(0, Math.round(bl)) : ctx.D.blur(Math.round(bl))); else s.cam.root.removeAttribute('filter');
      /* threads (screen space) */
      const a = s.cam.toScreen(hx, hy + 120 * hero.s), b = s.cam.toScreen(op_[0], op_[1]), c = s.cam.toScreen(...s.tailPt);
      const tk = M.p(T, K.plane - .55, K.plane + .2, M.ease) * (1 - dive);
      const curve = (p, q, bend) => `M${p[0]},${p[1]}Q${(p[0] + q[0]) / 2 + bend},${Math.min(p[1], q[1]) - 160} ${q[0]},${q[1]}`;
      s.th1.setAttribute('d', curve(a, c, -120)); s.th2.setAttribute('d', curve(b, c, 120));
      [s.th1, s.th2].forEach(th => { const L = 1400; th.setAttribute('stroke-dasharray', `14 12`); th.setAttribute('stroke-dashoffset', (-T * 40).toFixed(1)); WHY.op(th, tk); });
      s.th1.style.clipPath = ''; WHY.op(s.tail, tk);
      s.fin.update(T);
    }
  });

  /* ---------------- 3 · into the tunnel → the sticker ---------------- */
  const sTunnel = K => ({
    name: '3 · Into the tunnel', style: 'A', start: K.l2 - .15, end: K.l3,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D);
      const L = s.L = cam.layer(1, {}); const SL = cam.layer(1);
      s.tn = WHY.env.bagTunnel(L, D, st, { vx: 540, vy: 560, F: 2000, camH: 230 });
      const pp = s.pp = s.tn.pp;
      /* bags ahead on the same belt */
      const r = WHY.rand(9); s.ahead = [];
      [[1250, -40, '#3A4150'], [2000, 30, '#7A2F3A'], [2900, -20, '#2F5E7A'], [4100, 40, '#5E5A2F'], [5600, -10, '#444B56']].forEach(([Z, X, col]) => { const g = G(s.tn.L.bags); WHY.props.bag(g, D, { col, w: 260, h: 340, kind: r() < .5 ? 'hard' : 'soft', dep: 0 }); s.ahead.unshift({ g, Z, X }); });
      s.ahead.forEach(a => { const [x, y] = pp.P(a.X, 0, a.Z), k = pp.k(a.Z); WHY.look.shadow(s.tn.L.belt, D, x, y, 40 * k, 9 * k, .55); WHY.tf(a.g, x, y, 55 * k / 260 * 1.05); a.g.setAttribute('opacity', (1 - M.clamp((a.Z - 2000) / 6000) * .6).toFixed(2)); });
      /* a bag dropping in from a side chute (shows the network feeding in) */
      s.drop = G(s.tn.L.bags); WHY.props.bag(s.drop, D, { col: '#6B3E7A', w: 240, h: 300, kind: 'hard', dep: 0 });
      /* hero suitcase from behind (front face + top), with tag */
      s.Zs = 560; const [sx, sy] = pp.P(0, 0, s.Zs), k = pp.k(s.Zs); s.sk = 55 * k / 300; s.sx = sx; s.sy = sy;
      s.shadow = WHY.look.shadow(SL, D, sx, sy - 4, 150 * s.sk * 1.4, 30 * s.sk, .6);
      s.suit = WHY.props.suitcase(SL, D, { col: SUIT, w: 300, h: 440, dep: 70, ang: -90, tag: { number: NUM, route: ROUTE } });
      s.lamp = E('rect', { x: -150, y: -440, width: 300, height: 430, rx: 30, fill: '#FFE9C4', style: 'mix-blend-mode:screen', opacity: 0 }, s.suit.front);
      /* big tag (match cut) + bokeh + ink panel */
      s.over = G(R);
      s.bokeh = G(s.over); const rb = WHY.rand(3); for (let i = 0; i < 16; i++) E('circle', { cx: rb() * 1080, cy: rb() * 1300, r: 40 + rb() * 90, fill: rb() < .7 ? '#FFE3B0' : '#9fb3c6', opacity: .18 + rb() * .2, filter: D.blur(8) }, s.bokeh);
      s.ink = WHY.info.inkPanel(s.over, D, st);
      s.bigTag = G(s.over); s.big = WHY.props.bagTag(s.bigTag, D, { size: 'big', number: NUM, route: ROUTE });
      s.fin = WHY.look.finish(R, D, st, { vignette: .6, grain: .07 });
      return s;
    },
    update(ctx, s, T, lt) {
      const sp = 260; s.tn.update(T, sp);
      /* drop-in bag at "journey" */
      const dk = M.p(T, K.journey - .2, K.journey + .7, M.in), dz = 1600 - M.p(T, K.journey + .7, K.l3, M.smooth) * 0;
      const [dx0, dy0] = s.pp.P(M.lerp(520, 60, M.p(T, K.journey - .2, K.journey + .5, M.out)), M.lerp(520, 0, dk), dz), kk = s.pp.k(dz);
      WHY.tf(s.drop, dx0, dy0, 55 * kk / 240, M.lerp(-30, 0, dk)); WHY.op(s.drop, M.p(T, K.journey - .3, K.journey - .1));
      /* suitcase vibrates on the belt; lamps sweep over it */
      const vib = Math.sin(T * 47) * 1.2;
      WHY.tf(s.suit.g, s.sx, s.sy + vib * .5, s.sk);
      s.lamp.setAttribute('opacity', (s.tn.lampLight(T, s.Zs, sp) * .45).toFixed(3));
      const sw = Math.sin(T * 2.4) * 7 + Math.sin(T * 5.3) * 2;
      s.suit.tagPivot.setAttribute('transform', `translate(${s.suit.tagAnchor[0]},${s.suit.tagAnchor[1]}) rotate(${sw.toFixed(2)})`);
      /* camera: emerge from the dive blur, track, then push in to the tag */
      const tagW = [s.sx + s.sk * (s.suit.tagAnchor[0]), s.sy + s.sk * (s.suit.tagAnchor[1] + 60)];
      const emerge = 1 - M.p(lt, 0, .45, M.out);
      const push = M.p(T, K.never - .4, K.thisw + .05, M.ease);
      s.cam.set({ x: M.lerp(540, tagW[0], push), y: M.lerp(900 - emerge * 160, tagW[1], push), zoom: M.lerp(1 + emerge * .6, 6.2, push), rot: emerge * -3 }).handheld(T, .7 * (1 - push));
      const blurT = Math.max(emerge * 18, push * 9);
      if (blurT > .5) s.L.setAttribute('filter', ctx.D.blur(Math.round(blurT))); else s.L.removeAttribute('filter');
      if (emerge > .02) s.cam.root.setAttribute('filter', ctx.D.blur(Math.round(emerge * 14))); else s.cam.root.removeAttribute('filter');
      /* match cut to the big tag, then the ink panel */
      const mc = M.p(T, K.thisw - .12, K.thisw + .18, M.smooth);
      WHY.op(s.over, mc); WHY.op(s.bokeh, 1); WHY.op(s.suit.tagPivot, 1 - mc);
      if (mc > .02) s.cam.root.setAttribute('filter', ctx.D.blur(Math.round(4 + mc * 14)));
      const inkK = M.p(T, K.l3 - .5, K.l3 - .05, M.smooth); WHY.op(s.ink.g, inkK); s.ink.update(T);
      const swing = (1 - inkK) * (Math.sin(T * 2.4) * 7 + Math.sin(T * 5.3) * 2);
      const scl = M.lerp(1.25, 1.05, M.p(T, K.thisw, K.l3, M.ease));
      s.bigTag.setAttribute('transform', `translate(540,${M.lerp(220, 300, M.p(T, K.thisw, K.l3))}) rotate(${swing.toFixed(2)}) scale(${scl.toFixed(3)})`);
      s.fin.update(T);
    }
  });

  /* ---------------- 4 · the tag ---------------- */
  const sTag = K => ({
    name: '4 · The tag', style: 'C', start: K.l3, end: 99,
    build(ctx, R) {
      const { D, st } = ctx, s = {};
      s.ink = WHY.info.inkPanel(R, D, st);
      s.tg = G(R); s.tag = WHY.props.bagTag(s.tg, D, { size: 'big', number: NUM, route: ROUTE });
      s.scan = E('rect', { x: -170, y: 0, width: 340, height: 10, rx: 5, fill: BR.amber, filter: D.glow(10, BR.amber, 1), opacity: 0 }, s.tag.body); s.scan.setAttribute('x', 20);
      s.lead = WHY.info.leader(R); s.dot = WHY.info.dot(R);
      s.chip = WHY.info.chip(R, TXT.digits[ctx.lang], { lang: ctx.lang });
      s.l2 = WHY.info.leader(R); s.l3 = WHY.info.leader(R);
      s.pc = WHY.info.card(R, TXT.pass[ctx.lang], 'R. VARMA', { lang: ctx.lang, icon: 'person', w: 560, note: TXT.example[ctx.lang] });
      s.fc = WHY.info.card(R, TXT.flight[ctx.lang], ROUTE, { lang: ctx.lang, icon: 'plane', w: 560 });
      WHY.op(s.pc, 0); WHY.op(s.fc, 0);
      s.fin = WHY.look.finish(R, D, st, { vignette: .55, grain: .06 });
      return s;
    },
    update(ctx, s, T, lt) {
      s.ink.update(T);
      const mv = K.name ? M.p(T, K.name - .75, K.name - .15, M.ease) : 0;
      const sc = M.lerp(1.05 + M.p(T, K.l3, K.l3 + 3, M.smooth) * .04, .74, mv), top = M.lerp(300 - M.p(T, K.l3, K.l3 + 3) * 10, 330, mv), tx_ = M.lerp(540, 250, mv);
      s.tg.setAttribute('transform', `translate(${tx_},${top}) scale(${sc.toFixed(4)})`);
      const sk = M.p(T, K.barcode, K.barcode + .9, M.ease); s.scan.setAttribute('y', (92 + 250 * sk).toFixed(1)); WHY.op(s.scan, M.win(T, K.barcode - .05, K.barcode + .05, K.barcode + .8, K.barcode + .95));
      const g = M.p(T, K.num - .12, K.num + .25); WHY.op(s.tag.glow, g * (.88 + .1 * Math.sin(T * 8)));
      const ny = top + 436 * sc;
      const nx = tx_ + 150 * sc * (mv > 0 ? 1 : 0);
      const chx = M.lerp(540, 760, mv), chy = M.lerp(1130, 300, mv);
      WHY.info.setLeader(s.lead, M.lerp(540, nx, mv), ny, M.lerp(540, chx - s.chip._w / 2, mv), M.lerp(1060, chy, mv), M.p(T, K.num, K.num + .35));
      WHY.attr(s.dot, { cx: M.lerp(540, nx, mv), cy: ny }); WHY.op(s.dot, M.p(T, K.num, K.num + .1));
      WHY.info.pop(s.chip, chx, chy, T, K.num + .28);
      if (K.name) {
        const cx0 = 500; WHY.info.setLeader(s.l2, nx, ny, cx0, 640, M.p(T, K.name - .05, K.name + .3)); WHY.info.setLeader(s.l3, nx, ny, cx0, 980, M.p(T, K.flightW - .05, K.flightW + .3));
        const pk = M.clamp((T - K.name - .15) / .4), fk = M.clamp((T - K.flightW - .15) / .4);
        WHY.tf(s.pc, cx0 + (1 - M.out(pk)) * 60, 540, 1); WHY.op(s.pc, pk); WHY.tf(s.fc, cx0 + (1 - M.out(fk)) * 60, 880, 1); WHY.op(s.fc, fk);
      }
      s.fin.update(T);
    }
  });

  window.BAGSC = Object.assign(window.BAGSC || {}, { openingKeys: keys, sHand, sHall, sTunnel, sTag });
  const PROD = ({
    id: 'bag_journey_opening', title: 'Opening', stage: '9x16', langs: ['en', 'te'],
    data: window.BAG_DATA, audio: { en: 'audio/opening_en.mp3', te: 'audio/opening_te.mp3' },
    window: { en: [0, 18.6], te: [0, 20.5] },
    scenes(lang, ctx) { const K = keys(ctx); return [sHand(K), sHall(K), sTunnel(K), sTag(K)]; },
    cues(lang, ctx) {
      const K = keys(ctx);
      return [
        { sfx: 'amb_airport_terminal', at: 0, dur: K.l2 + .3, gain: .16, fadeOut: .7 },
        { sfx: 'bag_onto_belt', at: .27, gain: .8, align: 'hit' },
        { sfx: 'conveyor_belt_loop', at: .5, dur: K.aEnd - .4, gain: .35, fadeIn: .2, fadeOut: .4 },
        { sfx: 'bag_through_flaps', at: 1.2, gain: .75, align: 'hit' },
        { sfx: 'woosh_air', at: K.aEnd - .55, gain: .35 },
        { sfx: 'airport_pa_chime', at: K.aEnd + .5, gain: .2 },
        { sfx: 'riser', at: K.thousands - 2.2, gain: .12 },
        { sfx: 'ui_pop', at: K.yours - .1, gain: .25 },
        { sfx: 'marker', at: K.plane - .5, gain: .25 },
        { sfx: 'woosh_tunnel', at: K.l2 - .9, gain: .35 },
        { sfx: 'conveyor_belt_loop', at: K.l2 - .2, dur: K.l3 - K.l2 + .4, gain: .42, fadeIn: .3, fadeOut: .5 },
        { sfx: 'amb_sorting_hall', at: K.l2 - .2, dur: K.l3 - K.l2 + .4, gain: .14, fadeIn: .4, fadeOut: .5 },
        { sfx: 'bag_onto_belt', at: K.journey + .5, gain: .45, align: 'hit' },
        { sfx: 'swoosh_slow', at: K.never - .3, gain: .18 },
        { sfx: 'woosh_air', at: K.thisw - .55, gain: .3 },
        { sfx: 'tag_scan_beep', at: K.barcode, gain: .45 },
        { sfx: 'sub_knock', at: K.num, gain: .5 },
        { sfx: 'ui_pop', at: K.num + .28, gain: .25 }
      ];
    }
  });
  window.BAGSC.openingCues = ctx => PROD.cues(ctx.lang, ctx);
  if (!window.BAG_FULL) WHY.production(PROD);
})();
