/* WHY? engine — environments in one-point perspective.
   WHY.Persp(vx, vy, F, camH): world (X lateral, Y up, Z depth, cm) → screen. scale(Z) = F/Z.
   Builders return {g, update(t, ...)}; heavy static detail is drawn once, moving parts per frame.
     WHY.env.terminalHall(par, D, st, opts)  check-in hall: glass wall, counters, boards, crowd, light shafts
     WHY.env.bagTunnel(par, D, st, opts)     baggage tunnel: belt, rails, lamps, ribs, cable trays, merge belt
   People are placed with WHY.env.personAt(persp, X, Z) → {x, y, s} for rig.person. */
(function (W) {
  const WHY = W.WHY, { E, G, M, C, T } = WHY;
  const EN = WHY.env = {};
  WHY.Persp = class {
    constructor(vx, vy, F, camH) { Object.assign(this, { vx, vy, F, camH }); }
    P(X, Y, Z) { const k = this.F / Z; return [this.vx + X * k, this.vy + (this.camH - Y) * k]; }
    k(Z) { return this.F / Z; }
    quad(par, ps, a) { return WHY.poly(par, ps.map(p => this.P(...p)), a); }
  };
  EN.personAt = (pp, X, Z, heightCm = 172) => { const [x, y] = pp.P(X, 0, Z); return { x, y, s: heightCm * pp.k(Z) / 760 }; };

  /* ---------------- terminal check-in hall ---------------- */
  EN.terminalHall = function (par, D, st, o = {}) {
    const pp = new WHY.Persp(o.vx || 540, o.vy || 700, o.F || 950, o.camH || 980), g = G(par), Zf = 9800, Wd = 2200, Hc = 1900;
    const L = { back: G(g), walls: G(g), floor: G(g), xray: G(g), counters: G(g), crowd: G(g), shafts: G(g), boards: G(g) };
    /* glass curtain wall with morning sky and apron */
    const bw = [pp.P(-Wd, Hc, Zf), pp.P(Wd, Hc, Zf), pp.P(Wd, 0, Zf), pp.P(-Wd, 0, Zf)];
    WHY.poly(L.back, bw, { fill: D.lin([[0, '#A9C7E0'], [.55, '#E7DCC6'], [.8, '#F3D3A2'], [1, '#C9B28F']]) });
    const hz = pp.P(0, 260, Zf)[1];
    for (let i = 0; i < 3; i++) { const cx = pp.P(-1500 + i * 1450, 0, Zf)[0], s = pp.k(Zf); const tg = G(L.back); WHY.tf(tg, cx, hz, s * 3.4); WHY.path(tg, 'M-120,0 L-40,-150 L10,-150 L-10,0Z M-160,0 L240,0 L230,-26 L-150,-30Z', { fill: '#7C8796', opacity: .85 }); }
    WHY.poly(L.back, [pp.P(-Wd, 260, Zf), pp.P(Wd, 260, Zf), pp.P(Wd, 0, Zf), pp.P(-Wd, 0, Zf)], { fill: '#9AA2A8', opacity: .55 });
    for (let x = -Wd; x <= Wd; x += 440) { const a = pp.P(x, Hc, Zf), b = pp.P(x, 0, Zf); E('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#4A5664', 'stroke-width': 5 }, L.back); }
    for (let y = 0; y <= Hc; y += 480) { const a = pp.P(-Wd, y, Zf), b = pp.P(Wd, y, Zf); E('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#4A5664', 'stroke-width': 4 }, L.back); }
    /* ceiling: slatted with skylight strips */
    WHY.quadPP = (ps, a, par2) => pp.quad(par2, ps, a);
    pp.quad(L.walls, [[-Wd, Hc, 500], [Wd, Hc, 500], [Wd, Hc, Zf], [-Wd, Hc, Zf]], { fill: D.lin([[0, '#5B636D'], [1, '#C7CCD1']]) });
    for (let z = 700; z < Zf; z += 900) { pp.quad(L.walls, [[-Wd, Hc, z], [Wd, Hc, z], [Wd, Hc, z + 60], [-Wd, Hc, z + 60]], { fill: '#E9EDF0', opacity: M.lerp(.7, .3, z / Zf) }); }
    [-700, 700].forEach(x => pp.quad(L.walls, [[x - 160, Hc - 2, 600], [x + 160, Hc - 2, 600], [x + 160, Hc - 2, Zf], [x - 160, Hc - 2, Zf]], { fill: '#FFF7E6', opacity: .85 }));
    /* side walls */
    pp.quad(L.walls, [[-Wd, Hc, 500], [-Wd, Hc, Zf], [-Wd, 0, Zf], [-Wd, 0, 500]], { fill: D.lin([[0, '#6F7781'], [1, '#B9BEC3']], 0, 0, 1, 0) });
    pp.quad(L.walls, [[Wd, Hc, 500], [Wd, Hc, Zf], [Wd, 0, Zf], [Wd, 0, 500]], { fill: D.lin([[0, '#AFB5BA'], [1, '#7C848D']], 0, 0, 1, 0) });
    /* polished floor */
    pp.quad(L.floor, [[-Wd, 0, 420], [Wd, 0, 420], [Wd, 0, Zf], [-Wd, 0, Zf]], { fill: D.lin([[0, '#C9C2B4'], [.5, '#B7AF9F'], [1, '#8F887B']], 0, 1, 0, 0) });
    for (let x = -Wd; x <= Wd; x += 300) { const a = pp.P(x, 0, 420), b = pp.P(x, 0, Zf); E('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#000', 'stroke-opacity': .06, 'stroke-width': 2 }, L.floor); }
    for (let z = 500; z < Zf; z *= 1.16) { const a = pp.P(-Wd, 0, z), b = pp.P(Wd, 0, z); E('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#000', 'stroke-opacity': .05, 'stroke-width': 2 }, L.floor); }
    [-700, 700].forEach(x => pp.quad(L.floor, [[x - 200, 0, 600], [x + 200, 0, 600], [x + 200, 0, Zf], [x - 200, 0, Zf]], { fill: '#fff', opacity: .16, filter: D.blur(10) }));
    /* hanging departure boards (generic rows, no real flight data) */
    [[700, 3200], [-200, 6200]].forEach(([x, z]) => {
      const bg = G(L.boards), a = pp.P(x - 420, 1500, z), b = pp.P(x + 420, 1000, z);
      E('line', { x1: a[0] + 20, y1: pp.P(0, Hc, z)[1], x2: a[0] + 20, y2: a[1], stroke: '#333', 'stroke-width': 2 }, bg); E('line', { x1: b[0] - 20, y1: pp.P(0, Hc, z)[1], x2: b[0] - 20, y2: a[1], stroke: '#333', 'stroke-width': 2 }, bg);
      E('rect', { x: a[0], y: a[1], width: b[0] - a[0], height: b[1] - a[1], rx: 4, fill: '#0E1520', stroke: '#2A3442', 'stroke-width': 3 }, bg);
      const rows = 7, rh = (b[1] - a[1]) / (rows + 1.5);
      E('rect', { x: a[0] + 6, y: a[1] + 6, width: b[0] - a[0] - 12, height: rh * .9, fill: '#FFB224' }, bg);
      for (let r = 0; r < rows; r++) { const yy = a[1] + rh * (1.4 + r); [[.04, .18], [.25, .5], [.58, .72], [.8, .95]].forEach(([u0, u1], j) => E('rect', { x: M.lerp(a[0], b[0], u0), y: yy, width: (b[0] - a[0]) * (u1 - u0), height: rh * .5, rx: 2, fill: j === 3 && r % 3 === 0 ? '#ffd27a' : '#cfd8e3', opacity: .75 }, bg)); }
    });
    /* check-in counter islands along the left (modules every 900 cm of depth) */
    const counters = [], staff = [];
    for (let z = Zf - 900; z >= 900; z -= 760) counters.push(z);
    counters.forEach(z => {
      const cg = G(L.counters), X = -1050, d0 = z, d1 = z + 560;
      /* back panel with sign */
      pp.quad(cg, [[X - 120, 900, d0], [X - 120, 900, d1], [X - 120, 0, d1], [X - 120, 0, d0]], { fill: '#2F4F5E' });
      pp.quad(cg, [[X - 118, 860, d0 + 40], [X - 118, 860, d1 - 40], [X - 118, 690, d1 - 40], [X - 118, 690, d0 + 40]], { fill: '#E9EEF1' });
      pp.quad(cg, [[X - 116, 690, d0 + 40], [X - 116, 690, d1 - 40], [X - 116, 670, d1 - 40], [X - 116, 670, d0 + 40]], { fill: '#FFB224' });
      /* desk */
      pp.quad(cg, [[X + 140, 112, d0], [X + 140, 112, d0 + 300], [X + 140, 0, d0 + 300], [X + 140, 0, d0]], { fill: '#CBD3DA' });
      pp.quad(cg, [[X - 60, 112, d0], [X + 140, 112, d0], [X + 140, 112, d0 + 300], [X - 60, 112, d0 + 300]], { fill: '#EEF2F5' });
      pp.quad(cg, [[X + 140, 112, d0], [X - 60, 112, d0], [X - 60, 0, d0], [X + 140, 0, d0]], { fill: '#B7C0C8' });
      /* belt + scale beside desk */
      pp.quad(cg, [[X + 120, 46, d0 + 310], [X + 120, 46, d1], [X + 120, 0, d1], [X + 120, 0, d0 + 310]], { fill: '#8C959E' });
      pp.quad(cg, [[X - 80, 46, d0 + 310], [X + 120, 46, d0 + 310], [X + 120, 46, d1], [X - 80, 46, d1]], { fill: '#2A2E33' });
      /* monitor */
      pp.quad(cg, [[X + 40, 190, d0 + 60], [X + 40, 190, d0 + 210], [X + 40, 120, d0 + 210], [X + 40, 120, d0 + 60]], { fill: '#141A22' });
      staff.push({ X: X - 10, Z: d0 + 150 });
    });
    /* staff behind every other desk */
    staff.forEach((s, i) => { if (i % 2) return; const pa = EN.personAt(pp, s.X, s.Z, 166); const p = WHY.rig.person(L.counters, D, WHY.rig.CAST.agent, { x: pa.x, y: pa.y, s: pa.s, dir: 1, lod: 'lite' }); p.pose({ armF: [30, 50] }); });
    /* structural roof beams (fewer, heavier elements instead of many slats) */
    for (let z = 1400; z < Zf; z += 1800) { pp.quad(L.walls, [[-Wd, Hc - 10, z], [Wd, Hc - 10, z], [Wd, Hc - 130, z], [-Wd, Hc - 130, z]], { fill: '#8E979F', opacity: .9 }); }
    /* floor reflections of the glass wall and boards */
    pp.quad(L.floor, [[-Wd, 0, Zf - 2600], [Wd, 0, Zf - 2600], [Wd, 0, Zf], [-Wd, 0, Zf]], { fill: '#F3E3C4', opacity: .22, filter: D.blur(8) });
    /* queue stanchions with belt tape */
    for (let z = 1600; z < 8000; z += 520) { const a = pp.P(-700, 0, z), b = pp.P(-700, 95, z), s = pp.k(z); E('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#9AA2AA', 'stroke-width': Math.max(1.5, 5 * s) }, L.counters); const n = pp.P(-700, 90, z + 520); E('line', { x1: b[0], y1: b[1], x2: n[0], y2: n[1], stroke: '#2B4C9A', 'stroke-width': Math.max(1, 4 * s) }, L.counters); }
    /* pillars on the right */
    for (let z = 1800; z < Zf; z += 2200) { pp.quad(L.counters, [[1500, Hc, z], [1500, Hc, z + 160], [1500, 0, z + 160], [1500, 0, z]], { fill: '#D7DBDF' }); pp.quad(L.counters, [[1340, Hc, z], [1500, Hc, z], [1500, 0, z], [1340, 0, z]], { fill: '#BFC5CB' }); }
    /* light shafts from the skylights */
    const shafts = [];
    [[-700, 2400], [700, 4200], [-700, 6200], [700, 1500]].forEach(([x, z], i) => { const top = pp.P(x, Hc, z), bot = pp.P(x - 500, 0, z - 600); const s = pp.k(z); const sh = WHY.poly(L.shafts, [[top[0] - 110 * s, top[1]], [top[0] + 110 * s, top[1]], [bot[0] + 220 * s, bot[1]], [bot[0] - 120 * s, bot[1]]], { fill: D.lin([[0, '#FFF3D6', .2], [.8, '#FFF3D6', .04], [1, '#FFF3D6', 0]]), filter: D.blur(22), style: 'mix-blend-mode:screen' }); shafts.push(sh); });

    /* crowd: deterministic travellers with luggage; walkers move along Z */
    const castKeys = ['crowdA', 'crowdB', 'crowdC', 'crowdD', 'crowdB', 'crowdA'];
    const r = WHY.rand(o.seed || 21), people = [];
    const spots = [];
    for (let i = 0; i < 44; i++) spots.push({ X: M.lerp(-850, 1300, r()), Z: M.lerp(1250, 8600, Math.pow(r(), 1.3)), walk: r() < .45, sp: M.lerp(60, 110, r()), dir: r() < .5 ? 1 : -1, ph: r() * 6.28, bag: r() < .7, col: ['#3A4150', '#7A2F3A', '#2F5E7A', '#5E5A2F', '#444B56', '#6B3E7A'][Math.floor(r() * 6)], cast: castKeys[Math.floor(r() * castKeys.length)] });
    /* queue at our counter (front) */
    if (o.hero) spots.push({ X: o.hero.X, Z: o.hero.Z, hero: true, dir: -1, bag: false });
    spots.sort((a, b) => b.Z - a.Z);
    spots.forEach(sp => {
      const pg = G(L.crowd); const shadow = E('ellipse', { fill: '#000', opacity: .18 }, pg);
      const p = WHY.rig.person(pg, D, sp.hero ? WHY.rig.CAST.traveller : WHY.rig.CAST[sp.cast], { lod: sp.Z > 2600 ? 'lite' : 'full' });
      let b = null; if (sp.bag) { b = G(pg); WHY.props.bag(b, D, { col: sp.col, w: 150, h: 220, kind: ['hard', 'soft', 'hard'][Math.floor(sp.X) & 1 ? 1 : 0] }); }
      people.push({ sp, p, b, shadow });
    });
    function update(t) {
      people.forEach(({ sp, p, b, shadow }) => {
        let X = sp.X, Z = sp.Z;
        if (sp.walk) { X = sp.X + sp.dir * ((t * sp.sp) % 1600) - sp.dir * 800; }
        const pa = EN.personAt(pp, X, Z, sp.hero ? 176 : 168);
        const dir = sp.walk ? sp.dir : (sp.dir || 1);
        p.place(pa.x, pa.y, pa.s, dir); p.pose(sp.walk ? { walk: t * 5.2 + sp.ph, stride: .9 } : { headA: Math.sin(t * .6 + sp.ph) * 4, blink: WHY.rig.blink(t, sp.ph * 10) });
        shadow.setAttribute('cx', pa.x); shadow.setAttribute('cy', pa.y); shadow.setAttribute('rx', 70 * pa.s * 2); shadow.setAttribute('ry', 14 * pa.s * 2);
        if (b) WHY.tf(b, pa.x + dir * 130 * pa.s * 2.1, pa.y, pa.s * 1.9);
      });
      shafts.forEach((s, i) => s.setAttribute('opacity', (.8 + .2 * Math.sin(t * .7 + i)).toFixed(3)));
    }
    return { g, L, pp, update, people, counters };
  };

  /* ---------------- baggage tunnel ---------------- */
  EN.bagTunnel = function (par, D, st, o = {}) {
    const pp = new WHY.Persp(o.vx || 540, o.vy || 820, o.F || 900, o.camH || 560), g = G(par);
    const Zn = 260, Zf = 9000, XW = 620, YC = 760, YF = -360, BW = 175;
    const L = { shell: G(g), far: G(g), ribs: G(g), belt: G(g), stripes: G(g), lamps: G(g), merge: G(g), bags: G(g) };
    pp.quad(L.shell, [[-XW, YC, Zn], [XW, YC, Zn], [XW, YC, Zf], [-XW, YC, Zf]], { fill: D.lin([[0, '#1B1F25'], [1, '#2C323A']]) });
    pp.quad(L.shell, [[-XW, YC, Zn], [-XW, YC, Zf], [-XW, YF, Zf], [-XW, YF, Zn]], { fill: D.lin([[0, '#2A3038'], [1, '#3E454E']], 0, 0, 1, 0) });
    pp.quad(L.shell, [[XW, YC, Zn], [XW, YC, Zf], [XW, YF, Zf], [XW, YF, Zn]], { fill: D.lin([[0, '#424952'], [1, '#2A3038']], 0, 0, 1, 0) });
    pp.quad(L.shell, [[-XW, YF, Zn], [XW, YF, Zn], [XW, YF, Zf], [-XW, YF, Zf]], { fill: D.lin([[0, '#30353C'], [1, '#1F2328']], 0, 1, 0, 0) });
    /* far glow (the next hall) */
    const fa = pp.P(-XW, YC, Zf), fb = pp.P(XW, YF, Zf);
    E('rect', { x: fa[0], y: fa[1], width: fb[0] - fa[0], height: fb[1] - fa[1], fill: '#F5D9A6', opacity: .8 }, L.far);
    E('circle', { cx: pp.vx, cy: (fa[1] + fb[1]) / 2, r: 260, fill: D.rad([[0, '#FFE2AE', .55], [1, '#FFE2AE', 0]]) }, L.far);
    /* cable tray + pipes along the left wall (static, perspective lines) */
    [[-XW + 20, 520, '#59616B', 22], [-XW + 20, 470, '#6E5A3C', 10], [XW - 20, 600, '#5F6770', 16]].forEach(([x, y, c, w]) => { const a = pp.P(x, y, Zn), b = pp.P(x, y, Zf); WHY.poly(L.shell, [a, b, [b[0], b[1] + 1], [a[0], a[1] + w * 2.2]], { fill: c }); });
    /* belt bed (static geometry) */
    pp.quad(L.belt, [[-BW - 30, -10, Zn], [BW + 30, -10, Zn], [BW + 30, -10, Zf], [-BW - 30, -10, Zf]], { fill: '#15181C' });
    pp.quad(L.belt, [[-BW, 0, Zn], [BW, 0, Zn], [BW, 0, Zf], [-BW, 0, Zf]], { fill: D.lin([[0, '#2B2F35'], [1, '#202328']], 0, 1, 0, 0) });
    [-1, 1].forEach(sd => { pp.quad(L.belt, [[sd * BW, 0, Zn], [sd * BW, 0, Zf], [sd * BW, 70, Zf], [sd * BW, 70, Zn]], { fill: sd < 0 ? '#9AA3AD' : '#6F7883' }); pp.quad(L.belt, [[sd * BW, 70, Zn], [sd * (BW + 22), 70, Zn], [sd * (BW + 22), 70, Zf], [sd * BW, 70, Zf]], { fill: '#C9D0D7' }); pp.quad(L.belt, [[sd * (BW + 22), 70, Zn], [sd * (BW + 22), 70, Zf], [sd * (BW + 22), -220, Zf], [sd * (BW + 22), -220, Zn]], { fill: sd < 0 ? '#59616A' : '#4A515A' }); });
    /* moving elements */
    const nR = 26, SP = 420, ribs = [], lamps = [], stripes = [], legs = [];
    for (let i = 0; i < nR; i++) {
      ribs.push({ l: WHY.poly(L.ribs, [], { fill: '#3B424B' }), r: WHY.poly(L.ribs, [], { fill: '#4C545E' }), c: WHY.poly(L.ribs, [], { fill: '#2A3037' }) });
      const lg = G(L.lamps); lamps.push({ g: lg, pool: E('ellipse', { fill: D.rad([[0, '#FFE9C4', .55], [1, '#FFE9C4', 0]]), style: 'mix-blend-mode:screen' }, lg), cage: E('rect', { fill: '#FFF4DC', rx: 3 }, lg), halo: E('ellipse', { fill: D.rad([[0, '#FFE9C4', .7], [1, '#FFE9C4', 0]]) }, lg) });
      legs.push(WHY.poly(L.ribs, [], { fill: '#2f353c' }));
    }
    for (let i = 0; i < 70; i++) stripes.push(WHY.poly(L.stripes, [], { fill: '#2E3238' }));
    function update(t, speed = 240) {
      const off = (t * speed);
      for (let i = 0; i < nR; i++) {
        let z = Zn + ((i * SP - off) % (nR * SP) + nR * SP) % (nR * SP); if (z < Zn + 5) z += nR * SP;
        const R = ribs[i], d = 40;
        R.l.setAttribute('points', WHY.pts([pp.P(-XW, YC, z), pp.P(-XW, YC, z + d), pp.P(-XW, YF, z + d), pp.P(-XW, YF, z)]).replace(/NaN/g, 0));
        R.l.setAttribute('points', WHY.pts([pp.P(-XW + 50, YC, z), pp.P(-XW, YC, z), pp.P(-XW, YF, z), pp.P(-XW + 50, YF, z)]));
        R.r.setAttribute('points', WHY.pts([pp.P(XW - 50, YC, z), pp.P(XW, YC, z), pp.P(XW, YF, z), pp.P(XW - 50, YF, z)]));
        R.c.setAttribute('points', WHY.pts([pp.P(-XW, YC - 50, z), pp.P(XW, YC - 50, z), pp.P(XW, YC, z), pp.P(-XW, YC, z)]));
        const haze = M.clamp((z - 1500) / 7000); [R.l, R.r, R.c].forEach(n => n.setAttribute('opacity', (1 - haze * .7).toFixed(2)));
        legs[i].setAttribute('points', WHY.pts([pp.P(-BW - 10, -10, z), pp.P(-BW + 10, -10, z), pp.P(-BW + 10, YF, z), pp.P(-BW - 10, YF, z)]));
        if (i % 2 === 0) {
          const lp = lamps[i]; lp.g.style.display = '';
          const c = pp.P(0, YC - 70, z), k = pp.k(z); WHY.attr(lp.cage, { x: c[0] - 70 * k, y: c[1] - 10 * k, width: 140 * k, height: 20 * k });
          WHY.attr(lp.halo, { cx: c[0], cy: c[1], rx: 220 * k, ry: 90 * k }); const pc = pp.P(0, 0, z + 120); WHY.attr(lp.pool, { cx: pc[0], cy: pc[1], rx: 300 * k, ry: 110 * k });
          lp.g.setAttribute('opacity', (1 - haze * .6).toFixed(2));
        } else lamps[i].g.style.display = 'none';
      }
      const sp = 70; for (let i = 0; i < stripes.length; i++) { let z = Zn + ((i * sp - off) % (stripes.length * sp) + stripes.length * sp) % (stripes.length * sp); stripes[i].setAttribute('points', WHY.pts([pp.P(-BW, 1, z), pp.P(BW, 1, z), pp.P(BW, 1, z + 9), pp.P(-BW, 1, z + 9)])); }
    }
    /* light factor on an object at depth Z (0..1) from the nearest lamp */
    function lampLight(t, Z, speed = 240) { const off = t * speed; let best = 0; for (let i = 0; i < nR; i += 2) { let z = Zn + ((i * SP - off) % (nR * SP) + nR * SP) % (nR * SP); best = Math.max(best, Math.exp(-Math.pow((z + 120 - Z) / 260, 2))); } return best; }
    return { g, L, pp, update, lampLight, BW };
  };
})(window);
