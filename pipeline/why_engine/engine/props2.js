/* WHY? engine — transport props (style A). Side views, origin = ground point under the object's centre.
     WHY.props.aircraft(par, D, {night, gear:true, livery, hold:true})  → {g, holdDoor:[x,y], update(t)}
     WHY.props.tug(par, D, {col})            baggage tractor
     WHY.props.cart(par, D, {bags:[cols]})   open baggage cart
     WHY.props.beltLoader(par, D, {len, ang}) → {g, top:[x,y], update(t, speed)}   inclined loading belt
     WHY.props.scanGun(par, D)               handheld barcode scanner (beam drawn by the scene) */
(function (W) {
  const WHY = W.WHY, { E, G, M, C, T } = WHY, BR = WHY.BRAND;
  const P = WHY.props;

  P.aircraft = function (par, D, o = {}) {
    const g = G(par), night = !!o.night, liv = o.livery || '#1F4F5D';
    const body = night ? '#C9D1DA' : '#F2F4F6', shade = night ? '#5E6A78' : '#B8C1CB';
    /* far wing + engine (behind body) */
    WHY.path(g, 'M120,-300 L-260,-250 L-330,-238 L-60,-262Z', { fill: C.shade(shade, .85) });
    /* landing gear */
    if (o.gear !== false) {
      [[-60, 1], [560, .8]].forEach(([x, s]) => { E('rect', { x: x - 8, y: -180 * s, width: 16, height: 150 * s, fill: '#4b525a' }, g); E('circle', { cx: x - 22, cy: -24 * s - 6, r: 26 * s, fill: '#15181b' }, g); E('circle', { cx: x + 22, cy: -24 * s - 6, r: 26 * s, fill: '#1d2125' }, g); E('circle', { cx: x + 22, cy: -24 * s - 6, r: 9 * s, fill: '#6d7680' }, g); });
    }
    /* fuselage */
    const fus = 'M-900,-330 C-860,-360 -760,-420 -640,-430 L620,-430 C760,-430 860,-390 900,-320 C910,-300 900,-262 860,-250 L-560,-250 C-700,-252 -820,-280 -900,-330Z';
    WHY.path(g, fus, { fill: D.lin([[0, C.mix(body, '#fff', .4)], [.45, body], [1, shade]]) });
    WHY.path(g, 'M-560,-262 L860,-262 C880,-262 892,-270 896,-280 L900,-262 C890,-254 876,-250 860,-250 L-560,-250Z', { fill: '#000', opacity: .12 });
    /* livery stripe + tail */
    WHY.path(g, 'M-880,-318 C-700,-300 -300,-292 860,-292 L870,-282 L-560,-276 C-700,-278 -820,-296 -890,-326Z', { fill: liv, opacity: .9 });
    WHY.path(g, 'M-640,-428 L-820,-640 L-720,-640 L-520,-430Z', { fill: D.lin([[0, C.mix(liv, '#fff', .15)], [1, C.shade(liv, .75)]], 0, 0, 1, 1) });
    WHY.path(g, 'M-760,-600 L-700,-600 L-640,-520 L-690,-520Z', { fill: BR.amber, opacity: .9 });
    WHY.path(g, 'M-780,-350 L-930,-300 L-900,-290 L-700,-335Z', { fill: C.shade(shade, .9) });
    /* windows + doors */
    const win = night ? '#FFE3A8' : '#3D5671';
    for (let x = -560; x < 640; x += 46) E('rect', { x, y: -390, width: 18, height: 26, rx: 9, fill: win, filter: night ? D.glow(4, '#FFD27A', .7) : undefined }, g);
    [[-600, -420], [680, -420]].forEach(([x]) => E('rect', { x: x - 26, y: -418, width: 52, height: 120, rx: 10, fill: 'none', stroke: shade, 'stroke-width': 3 }, g));
    WHY.path(g, 'M800,-392 L852,-372 L856,-356 L812,-360Z', { fill: night ? '#1d2a38' : '#22344A' });
    /* forward cargo hold door (open when hold:true) */
    const hdX = 330, hdY = -300;
    if (o.hold) { E('rect', { x: hdX - 70, y: hdY - 40, width: 140, height: 92, rx: 8, fill: '#151a1f' }, g); E('rect', { x: hdX - 70, y: hdY - 40, width: 140, height: 92, rx: 8, fill: D.rad([[0, '#FFDDA0', .5], [1, '#FFDDA0', 0]]) }, g); WHY.path(g, `M${hdX - 74},${hdY - 44} L${hdX + 74},${hdY - 44} L${hdX + 66},${hdY - 120} L${hdX - 66},${hdY - 120}Z`, { fill: shade }); }
    else E('rect', { x: hdX - 70, y: hdY - 40, width: 140, height: 92, rx: 8, fill: 'none', stroke: shade, 'stroke-width': 3 }, g);
    /* near wing + engine */
    WHY.path(g, 'M220,-290 L-200,-150 L-300,-140 L-40,-300Z', { fill: D.lin([[0, C.mix(body, '#fff', .2)], [1, shade]]) });
    const eng = G(g); WHY.tf(eng, 30, -205);
    WHY.path(eng, 'M-120,-38 C-120,-58 -80,-62 60,-58 C100,-56 110,-40 110,-20 C110,0 100,16 60,18 C-80,22 -120,18 -120,-2Z', { fill: D.lin([[0, '#E6EAEE'], [1, '#8B96A2']]) });
    E('ellipse', { cx: 104, cy: -20, rx: 10, ry: 34, fill: '#2b3036' }, eng);
    /* lights */
    const nav = E('circle', { cx: -300, cy: -142, r: 7, fill: '#38E07B', filter: D.glow(6, '#38E07B', 1) }, g);
    const bcn = E('circle', { cx: 100, cy: -436, r: 7, fill: '#FF3B30', filter: D.glow(8, '#FF3B30', 1) }, g);
    return { g, holdDoor: [hdX, hdY + 6], update(t) { WHY.op(bcn, (Math.sin(t * 6) > .6) ? 1 : .15); WHY.op(nav, .6 + .4 * Math.sin(t * 3)); } };
  };

  P.tug = function (par, D, o = {}) {
    const g = G(par), col = o.col || '#E1B12C';
    E('ellipse', { cx: 0, cy: 0, rx: 150, ry: 16, fill: '#000', opacity: .3 }, g);
    WHY.path(g, WHY.roundPoly([[-130, -40], [130, -40], [130, -110], [10, -110], [-30, -190], [-130, -190]], 14), { fill: D.lin([[0, C.mix(col, '#fff', .2)], [1, C.shade(col, .75)]]) });
    WHY.path(g, WHY.roundPoly([[-118, -120], [-36, -120], [-60, -178], [-118, -178]], 6), { fill: '#24323F' });
    E('rect', { x: -130, y: -44, width: 260, height: 10, fill: '#2a2a2a' }, g);
    [[-80, 1], [80, 1]].forEach(([x]) => { E('circle', { cx: x, cy: -26, r: 30, fill: '#16191c' }, g); E('circle', { cx: x, cy: -26, r: 11, fill: '#7d868f' }, g); });
    E('rect', { x: 124, y: -80, width: 10, height: 18, rx: 3, fill: '#FFF2C4' }, g);
    return { g };
  };

  P.cart = function (par, D, o = {}) {
    const g = G(par);
    E('ellipse', { cx: 0, cy: 0, rx: 190, ry: 14, fill: '#000', opacity: .28 }, g);
    E('rect', { x: -180, y: -70, width: 360, height: 18, fill: '#59616B' }, g);
    for (let x = -180; x <= 180; x += 60) E('rect', { x: x - 3, y: -190, width: 6, height: 122, fill: '#7B848E' }, g);
    E('rect', { x: -186, y: -196, width: 372, height: 10, rx: 4, fill: '#8B949E' }, g);
    [[-120], [120]].forEach(([x]) => { E('circle', { cx: x, cy: -26, r: 26, fill: '#16191c' }, g); E('circle', { cx: x, cy: -26, r: 9, fill: '#7d868f' }, g); });
    E('rect', { x: 180, y: -46, width: 60, height: 8, fill: '#3b4148' }, g);
    const load = G(g); (o.bags || ['#3A4150', '#7A2F3A', '#2F5E7A']).forEach((c, i) => { const b = G(load); WHY.props.bag(b, D, { col: c, w: 96, h: 120, kind: i % 2 ? 'soft' : 'hard', dep: 30 }); WHY.tf(b, -120 + i * 110, -70); });
    return { g, load, top: [0, -70] };
  };

  P.beltLoader = function (par, D, o = {}) {
    const g = G(par), len = o.len || 620, ang = o.ang || -24, r = M.rad(ang);
    E('ellipse', { cx: 40, cy: 0, rx: 260, ry: 16, fill: '#000', opacity: .3 }, g);
    WHY.path(g, WHY.roundPoly([[-200, -40], [220, -40], [220, -120], [-200, -120]], 12), { fill: D.lin([[0, '#F0C33C'], [1, '#B98E1E']]) });
    E('rect', { x: -170, y: -200, width: 100, height: 82, rx: 8, fill: '#24323F' }, g);
    [[-140], [170]].forEach(([x]) => { E('circle', { cx: x, cy: -26, r: 30, fill: '#16191c' }, g); E('circle', { cx: x, cy: -26, r: 11, fill: '#7d868f' }, g); });
    const x0 = -40, y0 = -130, ux = Math.cos(r), uy = Math.sin(r), x1 = x0 + ux * len, y1 = y0 + uy * len;
    const nx = -uy * 26, ny = ux * 26;
    WHY.poly(g, [[x0, y0], [x1, y1], [x1 - nx, y1 - ny], [x0 - nx, y0 - ny]], { fill: '#9AA3AD' });
    WHY.poly(g, [[x0, y0], [x1, y1], [x1 + nx * .4, y1 + ny * .4 - 30], [x0 + nx * .4, y0 + ny * .4 - 30]], { fill: '#26292E' });
    const st = G(g); const cl = D.clip(c => WHY.poly(c, [[x0, y0], [x1, y1], [x1 + nx * .4, y1 + ny * .4 - 30], [x0 + nx * .4, y0 + ny * .4 - 30]])); st.setAttribute('clip-path', cl);
    const lines = []; for (let i = 0; i < Math.ceil(len / 36) + 2; i++) lines.push(E('line', { stroke: '#3a3f46', 'stroke-width': 8 }, st));
    E('line', { x1: x0 + 60 * ux, y1: y0 + 60 * uy + 30, x2: x0 + 60 * ux, y2: -60, stroke: '#7B848E', 'stroke-width': 14 }, g);
    return { g, x0, y0, x1, y1, ux, uy, top: [x1, y1 - 30], surf: (k) => [x0 + ux * len * k, y0 + uy * len * k - 30], update(t, sp = 1) { const off = (t * 140 * sp) % 36; lines.forEach((l, i) => { const d = i * 36 - off; const a = [x0 + ux * d, y0 + uy * d]; WHY.attr(l, { x1: a[0], y1: a[1] + 4, x2: a[0] + nx * .4, y2: a[1] + ny * .4 - 34 }); }); } };
  };

  P.scanGun = function (par, D) {
    const g = G(par);
    WHY.path(g, 'M-6,-14 L46,-18 C54,-18 58,-12 58,-6 L58,4 C58,10 54,14 46,14 L14,14 L6,40 L-10,40 L-6,14 L-10,10Z', { fill: '#2B2F35' });
    E('rect', { x: 50, y: -12, width: 8, height: 22, rx: 2, fill: '#FF5A4F' }, g);
    E('rect', { x: 8, y: -8, width: 26, height: 10, rx: 2, fill: '#5FD0FF', opacity: .7 }, g);
    return { g, tip: [58, -1] };
  };
})(window);
