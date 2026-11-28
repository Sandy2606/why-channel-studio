/* WHY? engine — mechanisms. Parts that move the way the real machine moves.
   Oblique 2.5D (depth axis at -28°, matches props '3q'):
     WHY.mech.beltOblique(par, D, {x, y, len, dep, h}) → {update(t, speed)}
     WHY.mech.flaps(par, D, {x, y, h, dep, n}) → {update(push)}      push 0..1 per strip
   Isometric (needs a WHY.Iso):
     WHY.mech.isoBox(par, iso, c, size, rotX, col)   rotated box with face culling + shading
     WHY.mech.tiltSorter(par, D, iso, {...})          track, carriers, tilting trays, actuators, chutes
     WHY.mech.scanArch(par, D, iso, {...})            barcode-reader arch with laser fan */
(function (W) {
  const WHY = W.WHY, { E, G, M, C } = WHY;
  const Mx = WHY.mech = {};
  const OB = (ang = -28) => [Math.cos(M.rad(ang)), Math.sin(M.rad(ang))];

  /* ---------- oblique belt conveyor ---------- */
  Mx.beltOblique = function (par, D, o) {
    const { x, y, len, dep = 150, h = 90 } = o, [cx, cy] = OB(), dx = cx * dep, dy = cy * dep, g = G(par);
    /* frame side (front) */
    WHY.poly(g, [[x, y], [x + len, y], [x + len, y + h], [x, y + h]], { fill: D.lin([[0, '#B9C0C8'], [.15, '#8E969F'], [1, '#5E656E']]) });
    for (let i = 0; i <= Math.floor(len / 160); i++) E('circle', { cx: x + 30 + i * 160, cy: y + h * .55, r: 6, fill: '#4b525a' }, g);
    E('rect', { x, y: y + h - 8, width: len, height: 8, fill: '#3f454c' }, g);
    /* belt top */
    const top = [[x, y], [x + len, y], [x + len + dx, y + dy], [x + dx, y + dy]];
    WHY.poly(g, top, { fill: '#26292E' });
    const stripes = G(g); const clip = D.clip(c => WHY.poly(c, top));
    stripes.setAttribute('clip-path', clip);
    const lines = []; for (let i = 0; i < Math.ceil(len / 46) + 3; i++) lines.push(E('line', { stroke: '#33373d', 'stroke-width': 10 }, stripes));
    /* guard lip (far) */
    WHY.poly(g, [[x + dx, y + dy - 18], [x + len + dx, y + dy - 18], [x + len + dx, y + dy], [x + dx, y + dy]], { fill: '#a7aeb6' });
    WHY.poly(g, [[x, y - 4], [x + len, y - 4], [x + len, y + 6], [x, y + 6]], { fill: '#cfd5db' });
    return { g, top, dx, dy, update(t, sp = 1) { const off = (t * 160 * sp) % 46; lines.forEach((l, i) => { const xx = x - 46 + i * 46 + off; WHY.attr(l, { x1: xx, y1: y, x2: xx + dx, y2: y + dy }); }); } };
  };

  /* ---------- rubber strip curtain in a wall plane (oblique) ---------- */
  Mx.flaps = function (par, D, o) {
    const { x, y, h = 300, dep = 150, n = 7 } = o, [cx, cy] = OB(), g = G(par), strips = [];
    for (let i = 0; i < n; i++) {
      const d0 = dep * i / n, d1 = dep * (i + 1) / n - 2;
      const s = WHY.path(g, '', { fill: i % 2 ? '#22262b' : '#2a2f35', stroke: '#15181b', 'stroke-width': 1.5, opacity: .93 });
      strips.push({ s, d0, d1 });
    }
    function shape(st, push) {
      const a = [x + cx * st.d0, y + cy * st.d0 - h], b = [x + cx * st.d1, y + cy * st.d1 - h];
      const sw = push * 70, bl = [a[0] + sw, a[1] + h - push * 30], br = [b[0] + sw, b[1] + h - push * 30];
      return `M${a[0]},${a[1]}L${b[0]},${b[1]}Q${b[0] + sw * .2},${b[1] + h * .6} ${br[0]},${br[1]}L${bl[0]},${bl[1]}Q${a[0] + sw * .2},${a[1] + h * .6} ${a[0]},${a[1]}Z`;
    }
    const up = (pushes) => strips.forEach((st, i) => st.s.setAttribute('d', shape(st, pushes[i] || 0)));
    up([]); return { g, update: up, n };
  };

  /* ---------- isometric rotated box with culling ---------- */
  const LIGHT = (() => { const v = [-.35, .15, 1], l = Math.hypot(...v); return v.map(a => a / l); })();
  Mx.isoBox = function (par, iso, c, size, rotX = 0, col = '#888', o = {}) {
    const g = G(par); const [w, d, h] = size; const r = M.rad(rotX), cs = Math.cos(r), sn = Math.sin(r);
    const piv = o.pivot || c; /* rotate around x-axis through pivot (y,z) */
    const V = [];
    for (const sx of [-1, 1]) for (const sy of [-1, 1]) for (const sz of [0, 1]) {
      let px = c[0] + sx * w / 2, py = c[1] + sy * d / 2, pz = c[2] + sz * h;
      const yy = py - piv[1], zz = pz - piv[2]; py = piv[1] + yy * cs - zz * sn; pz = piv[2] + yy * sn + zz * cs; V.push([px, py, pz]);
    }
    const idx = (sx, sy, sz) => (sx > 0 ? 4 : 0) + (sy > 0 ? 2 : 0) + (sz > 0 ? 1 : 0);
    const faces = [
      { v: [idx(-1, -1, 1), idx(1, -1, 1), idx(1, 1, 1), idx(-1, 1, 1)], n: [0, -sn, cs] },
      { v: [idx(-1, -1, 0), idx(-1, 1, 0), idx(1, 1, 0), idx(1, -1, 0)], n: [0, sn, -cs] },
      { v: [idx(-1, 1, 0), idx(-1, 1, 1), idx(1, 1, 1), idx(1, 1, 0)], n: [0, cs, sn] },
      { v: [idx(-1, -1, 0), idx(1, -1, 0), idx(1, -1, 1), idx(-1, -1, 1)], n: [0, -cs, -sn] },
      { v: [idx(1, -1, 0), idx(1, 1, 0), idx(1, 1, 1), idx(1, -1, 1)], n: [1, 0, 0] },
      { v: [idx(-1, -1, 0), idx(-1, -1, 1), idx(-1, 1, 1), idx(-1, 1, 0)], n: [-1, 0, 0] }
    ];
    const out = [];
    faces.forEach(fc => { if (fc.n[0] + fc.n[1] + fc.n[2] <= 0.001) return; const lum = .62 + .5 * Math.max(0, fc.n[0] * LIGHT[0] + fc.n[1] * LIGHT[1] + fc.n[2] * LIGHT[2]); out.push(WHY.poly(g, fc.v.map(i => iso.P(...V[i])), { fill: C.shade(col, lum), stroke: o.stroke || 'none', 'stroke-width': o.sw || 0, 'stroke-linejoin': 'round' })); });
    g._V = V; g._top = faces[0].v.map(i => V[i]);
    return g;
  };

  /* ---------- barcode scan arch over a track (iso) ---------- */
  Mx.scanArch = function (par, D, iso, o) {
    const { x, y0 = -140, y1 = 140, z = 200, H = 330 } = o, g = G(par), steel = '#7D8792';
    const back = G(g), front = G(o.front || g);
    Mx.isoBox(back, iso, [x, y0 - 18, 0], [40, 36, z + H], 0, steel);
    Mx.isoBox(front, iso, [x, (y0 + y1) / 2, z + H - 10], [70, y1 - y0 + 72, 60], 0, '#5E6874');
    if (!o.cantilever) Mx.isoBox(front, iso, [x, y1 + 18, 0], [40, 36, z + H], 0, steel); /* cantilever: reader hangs from the far post only, nothing in front of the action */
    const heads = [[x, y0 + 30, z + H - 10], [x, 0, z + H - 10], [x, y1 - 30, z + H - 10]];
    heads.forEach(hp => { const p = iso.P(...hp); E('circle', { cx: p[0], cy: p[1], r: 9, fill: '#ff4a3d', filter: D.glow(6, '#ff3b30', 1) }, front); });
    const lasers = G(o.front || g, { style: 'mix-blend-mode:screen' }); const beams = heads.map(() => E('polygon', { fill: '#ff3b30', opacity: 0 }, lasers));
    return { g, back, front, lasers, update(t, target, on) {
      beams.forEach((b, i) => { if (!target || on <= 0) { WHY.op(b, 0); return; } const h = iso.P(...heads[i]); const sw = Math.sin(t * 11 + i * 2) * 26; const a = [target[0] - 46 + sw, target[1] + 8], c2 = [target[0] + 46 + sw, target[1] - 8]; b.setAttribute('points', WHY.pts([h, a, c2])); WHY.op(b, on * (.32 + .1 * Math.sin(t * 30 + i))); });
    } };
  };

  /* ---------- tilt-tray sorter (iso) ----------
     Track runs along +x at height z. Each carrier: wheeled cart + tray plate on a pivot + pneumatic actuator.
     chutes: [{x, w, label}] on the +y side. Items ride on trays; when a tray tilts at its chute the item
     slides down the chute onto the collection belt. All positions are functions of time. */
  Mx.tiltSorter = function (par, D, iso, o) {
    const S = Object.assign({ x0: -900, x1: 2200, z: 210, trayW: 230, trayD: 250, pitch: 270, speed: 300, chuteLen: 520, chuteDrop: 210 }, o);
    const self0 = {}; const g = G(par), layers = { floor: G(g), chuteBack: G(g), track: G(g), carriers: G(g), items: G(g), chuteFront: G(g), labels: G(g) };
    /* floor shadow strip + track rails */
    iso.quad(layers.floor, [[S.x0, -S.trayD, 0], [S.x1, -S.trayD, 0], [S.x1, S.trayD, 0], [S.x0, S.trayD, 0]], { fill: '#000', opacity: .18, filter: D.blur(18) });
    for (let x = S.x0; x < S.x1; x += 420) { Mx.isoBox(layers.track, iso, [x, -60, 0], [30, 30, S.z - 60], 0, '#6C7580'); Mx.isoBox(layers.track, iso, [x, 60, 0], [30, 30, S.z - 60], 0, '#6C7580'); const a = iso.P(x, -60, 20), b = iso.P(x, 60, S.z - 80), c2 = iso.P(x, 60, 20), d2 = iso.P(x, -60, S.z - 80); E('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#5A626C', 'stroke-width': 6 }, layers.track); E('line', { x1: c2[0], y1: c2[1], x2: d2[0], y2: d2[1], stroke: '#5A626C', 'stroke-width': 6 }, layers.track); }
    { const a = iso.P(S.x0, 0, S.z - 74), b = iso.P(S.x1, 0, S.z - 74); self0.chain = E('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#1E2227', 'stroke-width': 9, 'stroke-dasharray': '14 6' }, layers.track); }
    /* motor/drive box at the start of the line */
    Mx.isoBox(layers.track, iso, [S.x0 + 160, -150, 0], [220, 120, 170], 0, '#3E6B8A'); Mx.isoBox(layers.track, iso, [S.x0 + 160, -150, 170], [120, 80, 40], 0, '#2E3338');
    Mx.isoBox(layers.track, iso, [(S.x0 + S.x1) / 2, -70, S.z - 70], [S.x1 - S.x0, 22, 26], 0, '#9AA3AD');
    Mx.isoBox(layers.track, iso, [(S.x0 + S.x1) / 2, 70, S.z - 70], [S.x1 - S.x0, 22, 26], 0, '#9AA3AD');
    /* chutes */
    (S.chutes || []).forEach(ch => {
      const y0 = S.trayD / 2 + 6, y1 = y0 + S.chuteLen, zT = S.z - 30, zB = zT - S.chuteDrop;
      iso.quad(layers.chuteBack, [[ch.x - ch.w / 2, y0, zT], [ch.x + ch.w / 2, y0, zT], [ch.x + ch.w / 2, y1, zB], [ch.x - ch.w / 2, y1, zB]], { fill: D.lin([[0, '#B8C0C9'], [1, '#8A939D']]) });
      for (let k = 1; k < 9; k++) { const yy = y0 + (y1 - y0) * k / 9, zz = zT + (zB - zT) * k / 9; const a = iso.P(ch.x - ch.w / 2 + 8, yy, zz + 2), b = iso.P(ch.x + ch.w / 2 - 8, yy, zz + 2); E('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#6f7882', 'stroke-width': 7, 'stroke-linecap': 'round' }, layers.chuteBack); }
      /* side walls */
      iso.quad(layers.chuteBack, [[ch.x - ch.w / 2, y0, zT], [ch.x - ch.w / 2, y1, zB], [ch.x - ch.w / 2, y1, zB + 60], [ch.x - ch.w / 2, y0, zT + 60]], { fill: '#6E7782' });
      iso.quad(layers.chuteFront, [[ch.x + ch.w / 2, y0, zT], [ch.x + ch.w / 2, y1, zB], [ch.x + ch.w / 2, y1, zB + 60], [ch.x + ch.w / 2, y0, zT + 60]], { fill: '#A7B0BA', opacity: .92 });
      /* collection belt at the bottom */
      Mx.isoBox(layers.chuteBack, iso, [ch.x + 300, y1 + 110, 0], [ch.w + 900, 230, zB - 6], 0, '#59626D'); for (let k = 0; k < 10; k++) { const a = iso.P(ch.x - 140 + k * 90, y1 - 4, zB - 6), b = iso.P(ch.x - 140 + k * 90, y1 + 224, zB - 6); E('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#3d444c', 'stroke-width': 5 }, layers.chuteBack); }
      ch._y0 = y0; ch._y1 = y1; ch._zT = zT; ch._zB = zB;
      [ch.x - ch.w / 2 - 30, ch.x + ch.w / 2 + 30].forEach(px => { Mx.isoBox(layers.chuteBack, iso, [px, y0 + 20, zT], [16, 16, 120], 0, '#2E3338'); const p = iso.P(px, y0 + 12, zT + 104); E('circle', { cx: p[0], cy: p[1], r: 6, fill: '#ff4a3d' }, layers.chuteBack); });
    });
    const carriers = [];
    function carrierX(i, t) { const L = S.x1 - S.x0; return S.x0 + ((((i * S.pitch + t * S.speed + (S.phase || 0)) % L) + L) % L); }

    const self = { g, layers, S, carriers, carrierX };
    /* draw one frame: items = [{i: carrier index, kind, col, tiltAt:{t,chute}}] */
    self.update = function (t, items = []) {
      layers.carriers.innerHTML = ''; layers.items.innerHTML = '';
      const n = Math.ceil((S.x1 - S.x0) / S.pitch);
      const list = [];
      for (let i = 0; i < n; i++) list.push({ i, x: carrierX(i, t) });
      list.sort((a, b) => a.x - b.x);
      for (const c of list) {
        const it = items.find(q => q.i === c.i);
        let tilt = 0, slide = -1;
        if (it && it.tilt) { const k = (t - it.tilt.t); tilt = k < 0 ? 0 : (k < .4 ? M.ease(k / .4) : (k < 1.6 ? 1 : 1 - M.ease((k - 1.6) / .45))) * 32; slide = it.tilt.slide ? it.tilt.slide(t) : -1; }
        /* carriage with wheels on the rails */
        Mx.isoBox(layers.carriers, iso, [c.x, 0, S.z - 70], [S.trayW - 40, 120, 40], 0, '#4B535C');
        [[-1, -70], [1, -70], [-1, 70], [1, 70]].forEach(([sx, y]) => { const p = iso.P(c.x + sx * (S.trayW / 2 - 40), y, S.z - 60); E('ellipse', { cx: p[0], cy: p[1], rx: 13, ry: 9, fill: '#16191c', stroke: '#6d7680', 'stroke-width': 2 }, layers.carriers); });
        /* actuator: cylinder from carriage to tray underside on the +y side */
        const ext = tilt / 32; const a0 = iso.P(c.x, 40, S.z - 34), a1 = iso.P(c.x, 92, S.z - 6 + ext * 64);
        E('line', { x1: a0[0], y1: a0[1], x2: M.lerp(a0[0], a1[0], .55), y2: M.lerp(a0[1], a1[1], .55), stroke: '#2b2f35', 'stroke-width': 16, 'stroke-linecap': 'round' }, layers.carriers);
        E('line', { x1: M.lerp(a0[0], a1[0], .5), y1: M.lerp(a0[1], a1[1], .5), x2: a1[0], y2: a1[1], stroke: '#d9dde2', 'stroke-width': 7, 'stroke-linecap': 'round' }, layers.carriers);
        /* pivot axle */
        const p0 = iso.P(c.x - S.trayW / 2 + 10, 0, S.z - 24), p1 = iso.P(c.x + S.trayW / 2 - 10, 0, S.z - 24);
        E('line', { x1: p0[0], y1: p0[1], x2: p1[0], y2: p1[1], stroke: '#1f2328', 'stroke-width': 10, 'stroke-linecap': 'round' }, layers.carriers);
        Mx.isoBox(layers.carriers, iso, [c.x - S.trayW / 2 + 8, 0, S.z - 44], [22, 34, 30], 0, '#A87A2A'); Mx.isoBox(layers.carriers, iso, [c.x + S.trayW / 2 - 8, 0, S.z - 44], [22, 34, 30], 0, '#A87A2A');
        /* tray plate (tilts toward +y) */
        Mx.isoBox(layers.carriers, iso, [c.x, 0, S.z - 24], [S.trayW, S.trayD, 14], -tilt, '#C2C9D1', { pivot: [c.x, 0, S.z - 24], stroke: '#8d96a0', sw: 1.5 });
        if (it) it.draw(layers.items, c.x, tilt, it.tilt ? t - it.tilt.t : null);
        c.it = it;
      }
      if (self0.chain) self0.chain.setAttribute('stroke-dashoffset', (-t * S.speed * .9).toFixed(1));
      return list;
    };
    return self;
  };
})(window);
