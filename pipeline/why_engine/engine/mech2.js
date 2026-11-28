/* WHY? engine — more mechanisms (style B, isometric).
     WHY.props.isoSuitcase(par, iso, [x,y,z], rot, col, hero)   suitcase lying flat (tag on top when hero)
     WHY.mech.isoConveyor(par, D, iso, pts, {w, col})           belt along a 3D polyline: legs, side, moving surface → {at(u), len, update(t)}
     WHY.mech.ctScanner(par, D, iso, {x, z})                     CT baggage scanner: housing, tunnel, curtains, rotating gantry
                                                                   (X-ray source, detector arc, fan beam) → {update(t, cut, spin), ringX} */
(function (W) {
  const WHY = W.WHY, { E, G, M, C } = WHY, BR = WHY.BRAND;

  WHY.props.isoSuitcase = function (par, iso, c, rot, col, hero, size = [176, 122, 64]) {
    const g = G(par);
    const box = WHY.mech.isoBox(g, iso, c, size, rot, col, { pivot: c });
    const top = box._top, r = M.rad(rot), upv = [0, -Math.sin(r), Math.cos(r)];
    const at = (u, v, h = 0) => { const a = top[0], b = top[1], d = top[3]; return iso.P(a[0] + (b[0] - a[0]) * u + (d[0] - a[0]) * v + upv[0] * h, a[1] + (b[1] - a[1]) * u + (d[1] - a[1]) * v + upv[1] * h, a[2] + (b[2] - a[2]) * u + (d[2] - a[2]) * v + upv[2] * h); };
    for (let k = 1; k < 5; k++) { const p0 = at(k / 5, .08), p1 = at(k / 5, .92); E('line', { x1: p0[0], y1: p0[1], x2: p1[0], y2: p1[1], stroke: C.shade(col, .8), 'stroke-width': 4 }, g); }
    const h0 = at(.32, .5, 2), h1 = at(.68, .5, 2), hm = at(.5, .5, 16);
    WHY.path(g, `M${h0[0]},${h0[1]}Q${hm[0]},${hm[1]} ${h1[0]},${h1[1]}`, { fill: 'none', stroke: '#1b1b1b', 'stroke-width': 7, 'stroke-linecap': 'round' });
    let tagPt = null;
    if (hero) {
      WHY.poly(g, [at(.62, .5, 4), at(.86, .5, 4), at(.86, .5, 52), at(.62, .5, 52)], { fill: '#F4F1EA', stroke: '#bdb6a8', 'stroke-width': 1 });
      for (let k = 0; k < 9; k++) { const u = .64 + k * .022, p0 = at(u, .5, 22), p1 = at(u, .5, 46); E('line', { x1: p0[0], y1: p0[1], x2: p1[0], y2: p1[1], stroke: '#151515', 'stroke-width': k % 3 ? 1.6 : 3 }, g); }
      WHY.poly(g, [at(.62, .5, 52), at(.86, .5, 52), at(.86, .5, 58), at(.62, .5, 58)], { fill: '#1B2433' });
      tagPt = at(.74, .5, 34);
    }
    g._tag = tagPt; return g;
  };

  WHY.mech.isoConveyor = function (par, D, iso, pts, o = {}) {
    const g = G(par), w = o.w || 150, col = o.col || '#5B636D', th = 26;
    const segs = []; let len = 0;
    for (let i = 0; i < pts.length - 1; i++) { const a = pts[i], b = pts[i + 1], l = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]); segs.push({ a, b, l, s: len }); len += l; }
    const legs = G(g), body = G(g), top = G(g);
    segs.forEach(sg => {
      const dx = sg.b[0] - sg.a[0], dy = sg.b[1] - sg.a[1], lh = Math.hypot(dx, dy) || 1, nx = -dy / lh * w / 2, ny = dx / lh * w / 2;
      const A1 = [sg.a[0] + nx, sg.a[1] + ny, sg.a[2]], A2 = [sg.a[0] - nx, sg.a[1] - ny, sg.a[2]], B1 = [sg.b[0] + nx, sg.b[1] + ny, sg.b[2]], B2 = [sg.b[0] - nx, sg.b[1] - ny, sg.b[2]];
      const side = (nx + ny) > 0 ? [A1, B1] : [A2, B2];
      iso.quad(body, [side[0], side[1], [side[1][0], side[1][1], side[1][2] - th], [side[0][0], side[0][1], side[0][2] - th]], { fill: C.shade(col, .7) });
      const endF = (dx + dy) > 0 ? [B1, B2] : [A1, A2]; iso.quad(body, [endF[0], endF[1], [endF[1][0], endF[1][1], endF[1][2] - th], [endF[0][0], endF[0][1], endF[0][2] - th]], { fill: C.shade(col, .58) });
      iso.quad(top, [A1, B1, B2, A2], { fill: '#2A2E34' });
      iso.quad(top, [A1, B1, [B1[0] - nx * .12, B1[1] - ny * .12, B1[2]], [A1[0] - nx * .12, A1[1] - ny * .12, A1[2]]], { fill: '#A7B0BA' });
      for (let d = 0; d < sg.l; d += 380) { const k = d / sg.l, p = [M.lerp(sg.a[0], sg.b[0], k), M.lerp(sg.a[1], sg.b[1], k), M.lerp(sg.a[2], sg.b[2], k)]; if (p[2] > 40) [1, -1].forEach(sd => { const q0 = iso.P(p[0] + nx * sd * .8, p[1] + ny * sd * .8, p[2] - th), q1 = iso.P(p[0] + nx * sd * .8, p[1] + ny * sd * .8, 0); E('line', { x1: q0[0], y1: q0[1], x2: q1[0], y2: q1[1], stroke: '#4E5660', 'stroke-width': 10 }, legs); }); }
    });
    const center = 'M' + pts.map(p => iso.P(p[0], p[1], p[2] + 1)).map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join('L');
    const stripe = WHY.path(top, center, { fill: 'none', stroke: '#3A3F46', 'stroke-width': w * .5, 'stroke-dasharray': '6 30' });
    const at = u => { const d = M.clamp(u) * len; for (const sg of segs) if (d <= sg.s + sg.l + 1e-6) { const k = (d - sg.s) / sg.l; return [M.lerp(sg.a[0], sg.b[0], k), M.lerp(sg.a[1], sg.b[1], k), M.lerp(sg.a[2], sg.b[2], k)]; } return pts[pts.length - 1]; };
    return { g, len, at, update(t, sp = 1) { stripe.setAttribute('stroke-dashoffset', (-t * 120 * sp).toFixed(1)); } };
  };

  WHY.mech.ctScanner = function (par, D, iso, o = {}) {
    const x = o.x || 0, zb = o.z || 210, HW = 300, HD = 280, HH = 560, g = G(par);
    const back = G(g), inner = G(g), housing = G(g), front = G(g);
    /* belt through the machine */
    WHY.mech.isoBox(back, iso, [x, 0, zb - 40], [1700, 200, 40], 0, '#4A525C');
    iso.quad(back, [[x - 850, -95, zb + 1], [x + 850, -95, zb + 1], [x + 850, 95, zb + 1], [x - 850, 95, zb + 1]], { fill: '#2A2E34' });
    for (let k = -800; k <= 800; k += 400) [-80, 80].forEach(yy => { const a = iso.P(x + k, yy, zb - 40), b = iso.P(x + k, yy, 0); E('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#4E5660', 'stroke-width': 10 }, back); });
    /* gantry ring (axis along x) */
    const ringX = x, zc = zb + 150, R1 = 250, R2 = 205;
    const ringPts = (r, n = 64) => { const a = []; for (let i = 0; i <= n; i++) { const th = i / n * Math.PI * 2; a.push(iso.P(ringX, Math.cos(th) * r, zc + Math.sin(th) * r)); } return a; };
    const ringD = 'M' + ringPts(R1).map(p => p.join(',')).join('L') + 'Z M' + ringPts(R2).reverse().map(p => p.join(',')).join('L') + 'Z';
    const ring = WHY.path(inner, ringD, { fill: '#6F7A86', 'fill-rule': 'evenodd', stroke: '#9AA6B2', 'stroke-width': 2 });
    const fan = E('polygon', { fill: '#7FD3FF', opacity: .28, style: 'mix-blend-mode:screen' }, inner);
    const det = WHY.path(inner, '', { fill: 'none', stroke: '#5FD0FF', 'stroke-width': 16, 'stroke-linecap': 'round' });
    const src = E('polygon', { fill: BR.amber }, inner);
    /* housing (drawn over; goes see-through for the cutaway) */
    const hb = WHY.mech.isoBox(housing, iso, [x, 0, 0], [HW * 2, HD * 2, HH], 0, '#D5DBE1');
    iso.quad(housing, [[x + HW + 1, -150, zb], [x + HW + 1, 150, zb], [x + HW + 1, 150, zb + 300], [x + HW + 1, -150, zb + 300]], { fill: '#111418' });
    iso.quad(housing, [[x - HW, HD + 1, 300], [x + HW, HD + 1, 300], [x + HW, HD + 1, 360], [x - HW, HD + 1, 360]], { fill: '#2D5E7A' });
    iso.quad(housing, [[x + 120, HD + 1, 420], [x + 260, HD + 1, 420], [x + 260, HD + 1, 500], [x + 120, HD + 1, 500]], { fill: '#13202B' });
    const led = E('circle', { r: 7, fill: '#38E07B', filter: D.glow(5, '#38E07B', 1) }, housing); { const p = iso.P(x + 190, HD + 2, 460); WHY.attr(led, { cx: p[0], cy: p[1] }); }
    /* lead curtain strips on the exit face */
    for (let k = 0; k < 8; k++) { const y0 = -150 + k * 37.5; iso.quad(front, [[x + HW + 4, y0, zb + 300], [x + HW + 4, y0 + 35, zb + 300], [x + HW + 4, y0 + 35, zb + 20], [x + HW + 4, y0, zb + 20]], { fill: k % 2 ? '#2B3036' : '#353B42', opacity: .92 }); }
    const self = { g, inner, housing, front, ringX, zc, update(t, cut = 0, spin = 0) {
      WHY.op(housing, 1 - .82 * cut); WHY.op(front, 1 - .9 * cut); WHY.op(inner, cut > 0 ? 1 : 0);
      const th = t * 9 * spin, P = a => [Math.cos(a) * (R2 - 6), zc + Math.sin(a) * (R2 - 6)];
      const s = P(th), sp = iso.P(ringX, s[0], s[1]);
      src.setAttribute('points', WHY.pts([iso.P(ringX - 30, s[0] * 1.08, s[1] - 18), iso.P(ringX + 30, s[0] * 1.08, s[1] - 18), iso.P(ringX + 30, s[0] * 1.08, s[1] + 18), iso.P(ringX - 30, s[0] * 1.08, s[1] + 18)]));
      const arc = []; for (let i = -6; i <= 6; i++) { const q = P(th + Math.PI + i * .09); arc.push(iso.P(ringX, q[0], q[1])); }
      det.setAttribute('d', 'M' + arc.map(p => p.join(',')).join('L'));
      fan.setAttribute('points', WHY.pts([sp, ...arc])); WHY.op(fan, spin > .05 ? .3 : 0);
    } };
    return self;
  };
})(window);
