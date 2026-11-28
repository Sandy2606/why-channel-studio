/* WHY? engine — props. Each prop: build once, returns {g, ...handles, update?(t)}.
   Hero objects keep ONE locked design per production (colour, number, route), set by options.
     WHY.props.suitcase(par, D, {view:'3q'|'side'|'back', col, tag:{number, route}})
     WHY.props.bagTag(par, D, {number, route, size:'small'|'big'})
     WHY.props.bag(par, D, {kind:'hard'|'soft'|'duffel', col, w, h, view})
     WHY.props.boardingPass(par, D, {from, to, name}) */
(function (W) {
  const WHY = W.WHY, { E, G, M, C, T } = WHY;
  const P = WHY.props = {};
  const BR = WHY.BRAND;

  P.barcode = function (par, x, y, w, h, col = '#151515', seed = 11) {
    const r = WHY.rand(seed); let xx = x; const g = G(par);
    while (xx < x + w - 2) { const bw = 1 + Math.floor(r() * 3), gap = 1 + Math.floor(r() * 2.4); const ww = Math.min(bw * w / 95, x + w - xx); E('rect', { x: xx.toFixed(2), y, width: ww.toFixed(2), height: h, fill: col }, g); xx += (bw + gap) * w / 95; }
    return g;
  };

  /* bag tag. small = hangs from a handle (strap loop at top); big = info panel version */
  P.bagTag = function (par, D, o = {}) {
    const g = G(par), big = o.size === 'big', w = big ? 380 : 54, h = big ? 640 : 92, s = w / 380;
    const body = G(g);
    if (!big) { WHY.path(g, `M0,-${26 * s * 7} Q${-14 * s * 7},-${8 * s * 7} 0,0 Q${14 * s * 7},-${8 * s * 7} 0,-${26 * s * 7}`, { fill: 'none', stroke: '#d8d2c6', 'stroke-width': 5 }); }
    WHY.tf(body, -w / 2, 0);
    E('rect', { x: 3 * s, y: 6 * s, width: w, height: h, rx: 10 * s, fill: '#000', opacity: .22, filter: big ? D.blur(10) : undefined }, body);
    E('rect', { x: 0, y: 0, width: w, height: h, rx: 10 * s, fill: D.lin([[0, '#FBF9F4'], [.6, '#F1EEE6'], [1, '#E4DFD4']], 0, 0, 1, 1) }, body);
    E('rect', { x: 0, y: 0, width: w, height: 54 * s, rx: 10 * s, fill: '#1B2433' }, body); E('rect', { x: 0, y: 30 * s, width: w, height: 24 * s, fill: '#1B2433' }, body);
    E('rect', { x: 0, y: 54 * s, width: w, height: 8 * s, fill: BR.amber }, body);
    E('circle', { cx: w / 2, cy: 27 * s, r: 11 * s, fill: '#0d1118', stroke: '#c9c3b6', 'stroke-width': 3 * s }, body);
    P.barcode(body, 40 * s, 92 * s, w - 80 * s, 250 * s);
    const glow = E('rect', { x: 26 * s, y: 372 * s, width: w - 52 * s, height: 64 * s, rx: 8 * s, fill: BR.amber, opacity: 0 }, body);
    if (big || o.text !== false) {
      T(body, w / 2, 418 * s, o.number || '0345812976', { 'font-family': BR.fonts.mono, 'font-weight': 700, 'font-size': 44 * s, fill: '#141414', 'letter-spacing': 1 * s });
      T(body, w / 2, 508 * s, o.route || 'DEL → DXB', { 'font-family': BR.fonts.head, 'font-size': 56 * s, fill: '#141414' });
    }
    for (let i = 0; i < 9; i++) E('circle', { cx: (30 + i * 40) * s, cy: 568 * s, r: 3.5 * s, fill: '#cfc8ba' }, body);
    E('rect', { x: 0, y: 590 * s, width: w, height: 50 * s, rx: 10 * s, fill: '#E6E1D6' }, body);
    return { g, body, glow, w, h };
  };

  /* hero suitcase — hard shell, vertical ribs, corner guards, 4 spinner wheels, top handle + tag.
     Origin: bottom centre of the front face. view '3q' adds a side face (depth to the right). */
  P.suitcase = function (par, D, o = {}) {
    const col = o.col || '#E39A2D', w = o.w || 300, h = o.h || 440, dep = o.view === 'side' ? 0 : (o.dep || 120), ang = o.ang || -28;
    const g = G(par), dx = Math.cos(M.rad(ang)) * dep, dy = Math.sin(M.rad(ang)) * dep;
    const f = WHY.look.faces(col), dk = C.shade(col, .62);
    /* wheels (behind) */
    const wheel = (x, y, back) => { const wg = G(g); E('rect', { x: x - 9, y: y - 30, width: 18, height: 22, rx: 4, fill: '#1e1e1e' }, wg); E('circle', { cx: x, cy: y - 2, r: 15, fill: back ? '#141414' : '#202020' }, wg); E('circle', { cx: x, cy: y - 2, r: 6, fill: '#555' }, wg); return wg; };
    wheel(-w / 2 + 34 + dx, -10 + dy, true); wheel(w / 2 - 34 + dx, -10 + dy, true);
    /* side face */
    if (dep) {
      WHY.path(g, WHY.roundPoly([[w / 2, -h], [w / 2 + dx, -h + dy], [w / 2 + dx, -14 + dy], [w / 2, -14]], 18), { fill: D.lin([[0, C.shade(col, .78)], [1, C.shade(col, .6)]], 0, 0, 1, 0) });
      WHY.path(g, `M${w / 2 + dx * .5},${-h + dy * .5 + 8}L${w / 2 + dx * .5},${-14 + dy * .5}`, { stroke: '#2a2a2a', 'stroke-width': 7, 'stroke-linecap': 'round', opacity: .8 }); /* zip */
      WHY.path(g, WHY.roundPoly([[-w / 2, -h], [w / 2, -h], [w / 2 + dx, -h + dy], [-w / 2 + dx, -h + dy]], 18), { fill: f.top });
    }
    /* front face */
    const front = G(g);
    WHY.path(front, WHY.roundPoly([[-w / 2, -h], [w / 2, -h], [w / 2, -14], [-w / 2, -14]], 30), { fill: D.lin([[0, C.mix(col, '#fff', .2)], [.35, col], [1, C.shade(col, .82)]], 0, 0, 1, .4) });
    const ribs = 6; for (let i = 1; i <= ribs; i++) { const x = -w / 2 + i * w / (ribs + 1); E('rect', { x: x - 5, y: -h + 26, width: 10, height: h - 66, rx: 5, fill: C.shade(col, .78) }, front); E('rect', { x: x - 5, y: -h + 26, width: 3, height: h - 66, rx: 1.5, fill: '#fff', opacity: .28 }, front); }
    [[-w / 2 + 4, -h + 4], [w / 2 - 34, -h + 4], [w / 2 - 34, -48], [-w / 2 + 4, -48]].forEach(([x, y]) => E('rect', { x, y, width: 30, height: 30, rx: 10, fill: '#2a2a2a', opacity: .8 }, front));
    E('rect', { x: -w / 2 + 6, y: -h + 6, width: w - 12, height: 26, rx: 13, fill: '#fff', opacity: .14 }, front);
    E('rect', { x: -w / 2 + 10, y: -h * .52, width: w - 20, height: 9, rx: 4, fill: '#232323', opacity: .55 }, front);
    WHY.path(front, `M${-w / 2 + 14},${-h + 40}Q${-w / 2 + 8},${-h * .5} ${-w / 2 + 14},-40`, { fill: 'none', stroke: '#fff', 'stroke-opacity': .35, 'stroke-width': 5, 'stroke-linecap': 'round' });
    /* front wheels */
    wheel(-w / 2 + 34, -6); wheel(w / 2 - 34, -6);
    /* telescoping handle (retracted: two stubs + grip) */
    const tele = G(g); const tx = dx * .5, ty = dy * .5;
    const ext = o.handle || 0; /* telescoping handle extension (units) */
    E('rect', { x: -64 + tx, y: -h - 22 - ext + ty, width: 12, height: 26 + ext, fill: '#262626' }, tele); E('rect', { x: 52 + tx, y: -h - 22 - ext + ty, width: 12, height: 26 + ext, fill: '#262626' }, tele);
    if (ext) { E('rect', { x: -61 + tx, y: -h - 22 - ext + ty, width: 4, height: 26 + ext, fill: '#555' }, tele); E('rect', { x: 55 + tx, y: -h - 22 - ext + ty, width: 4, height: 26 + ext, fill: '#555' }, tele); }
    E('rect', { x: -76 + tx, y: -h - 38 - ext + ty, width: 152, height: 22, rx: 11, fill: '#1a1a1a' }, tele);
    /* top carry handle */
    const hx = -10 + dx * .5, hy = -h + dy * .5;
    WHY.path(g, `M${hx - 52},${hy}Q${hx - 50},${hy - 34} ${hx},${hy - 34}Q${hx + 50},${hy - 34} ${hx + 52},${hy}`, { fill: 'none', stroke: '#1d1d1d', 'stroke-width': 16, 'stroke-linecap': 'round' });
    /* tag hangs from the handle; swing via tagPivot rotation */
    const tagPivot = G(g); WHY.tf(tagPivot, hx + 26, hy - 30);
    const tag = P.bagTag(tagPivot, D, Object.assign({ size: 'small', text: false }, o.tag || {})); WHY.tf(tag.g, 0, 26, 1.2);
    return { g, front, tagPivot, tag, w, h, dx, dy, tagAnchor: [hx + 26, hy - 30], handleTop: [tx, -h - 28 - (o.handle || 0) + ty], carry: [hx, hy - 34] };
  };

  /* generic luggage for crowds and belts */
  P.bag = function (par, D, o = {}) {
    const col = o.col || '#3A4150', w = o.w || 200, h = o.h || 280, kind = o.kind || 'hard', g = G(par), dep = o.dep === undefined ? w * .35 : o.dep, ang = -28;
    const dx = Math.cos(M.rad(ang)) * dep, dy = Math.sin(M.rad(ang)) * dep;
    if (kind === 'duffel') {
      E('ellipse', { cx: dx * .3, cy: -h * .45, rx: w * .62, ry: h * .45, fill: C.shade(col, .7) }, g);
      WHY.path(g, `M${-w * .6},${-h * .3}Q${-w * .6},${-h * .9} 0,${-h * .92}Q${w * .6},${-h * .9} ${w * .6},${-h * .3}Q${w * .6},0 0,0Q${-w * .6},0 ${-w * .6},${-h * .3}Z`, { fill: D.lin([[0, C.mix(col, '#fff', .15)], [1, C.shade(col, .8)]]) });
      WHY.path(g, `M${-w * .3},${-h * .85}Q0,${-h * 1.35} ${w * .3},${-h * .85}`, { fill: 'none', stroke: C.shade(col, .5), 'stroke-width': 12 });
      return { g };
    }
    if (dep) { WHY.path(g, WHY.roundPoly([[w / 2, -h], [w / 2 + dx, -h + dy], [w / 2 + dx, dy], [w / 2, 0]], 12), { fill: C.shade(col, .66) }); WHY.path(g, WHY.roundPoly([[-w / 2, -h], [w / 2, -h], [w / 2 + dx, -h + dy], [-w / 2 + dx, -h + dy]], 12), { fill: C.mix(col, '#fff', .14) }); }
    WHY.path(g, WHY.roundPoly([[-w / 2, -h], [w / 2, -h], [w / 2, 0], [-w / 2, 0]], kind === 'soft' ? 30 : 20), { fill: D.lin([[0, C.mix(col, '#fff', .12)], [1, C.shade(col, .82)]], 0, 0, 1, .5) });
    if (kind === 'soft') { E('rect', { x: -w / 2 + 16, y: -h * .62, width: w - 32, height: h * .44, rx: 16, fill: C.shade(col, .86) }, g); E('line', { x1: -w / 2 + 20, y1: -h * .62, x2: w / 2 - 20, y2: -h * .62, stroke: '#111', 'stroke-width': 3, opacity: .5 }, g); }
    else for (let i = 1; i < 4; i++) E('rect', { x: -w / 2 + i * w / 4 - 3, y: -h + 18, width: 6, height: h - 36, rx: 3, fill: C.shade(col, .75) }, g);
    WHY.path(g, `M${-26 + dx * .5},${-h + dy * .5}Q${dx * .5},${-h - 26 + dy * .5} ${26 + dx * .5},${-h + dy * .5}`, { fill: 'none', stroke: '#151515', 'stroke-width': 9 });
    return { g };
  };

  P.boardingPass = function (par, D, o = {}) {
    const g = G(par), w = 900, h = 330;
    E('rect', { x: 6, y: 10, width: w, height: h, rx: 26, fill: '#000', opacity: .25, filter: D.blur(12) }, g);
    E('rect', { x: 0, y: 0, width: w, height: h, rx: 26, fill: '#F1EEE7' }, g);
    E('rect', { x: 0, y: 0, width: w, height: 74, rx: 26, fill: '#1B2433' }, g); E('rect', { x: 0, y: 44, width: w, height: 30, fill: '#1B2433' }, g);
    T(g, 32, 50, 'BOARDING PASS', { 'text-anchor': 'start', 'font-family': BR.fonts.mono, 'font-weight': 700, 'font-size': 30, fill: BR.cream });
    T(g, 40, 212, o.from || 'DEL', { 'text-anchor': 'start', 'font-family': BR.fonts.head, 'font-size': 96, fill: BR.ink });
    T(g, w - 40, 212, o.to || 'DXB', { 'text-anchor': 'end', 'font-family': BR.fonts.head, 'font-size': 96, fill: BR.ink });
    T(g, 40, 292, 'PASSENGER · ' + (o.name || 'R. VARMA'), { 'text-anchor': 'start', 'font-family': BR.fonts.mono, 'font-weight': 700, 'font-size': 28, fill: '#555' });
    return { g, w, h };
  };
})(window);
