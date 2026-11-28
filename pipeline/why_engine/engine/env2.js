/* WHY? engine — more environments (style A unless noted).
     WHY.env.apron(par, D, st, {night, horizon})     dusk/night apron: sky, terminal skyline, markings, cones → {g, update(t)}
     WHY.env.cabinCutaway(par, D, st, {...})         side cutaway: cabin (bins, windows, seats, passengers) over the cargo hold
     WHY.env.carousel(par, D, st, {...})             arrivals hall + baggage carousel in perspective → {bagAt(u), update(t)}
     WHY.env.screening(par, D, st)                   dark screening room with monitor wall
     WHY.props.seat(par, D, {col})                   aircraft seat in profile
     WHY.props.xrayContents(par, D, {w, h, flag})    X-ray style bag contents (orange organic, green mixed, blue metal) */
(function (W) {
  const WHY = W.WHY, { E, G, M, C, T } = WHY, BR = WHY.BRAND;
  const EN = WHY.env;

  EN.apron = function (par, D, st, o = {}) {
    const g = G(par), night = !!o.night, hz = o.horizon || 1100, sky = G(g), far = G(g), ground = G(g);
    E('rect', { x: -1500, y: -800, width: 4100, height: hz + 900, fill: night ? D.lin([[0, '#060B18'], [.6, '#16233F'], [1, '#2E3C5C']]) : D.lin([[0, '#2B3A63'], [.45, '#8F7FA0'], [.75, '#F2A56B'], [1, '#FFD49A']]) }, sky);
    const r = WHY.rand(night ? 33 : 34);
    if (night) for (let i = 0; i < 70; i++) E('circle', { cx: r() * 3800 - 1300, cy: r() * (hz - 200) - 600, r: r() * 2 + .6, fill: '#fff', opacity: .3 + r() * .6 }, sky);
    else E('circle', { cx: 300, cy: hz - 120, r: 120, fill: D.rad([[0, '#FFF1C9', 1], [.5, '#FFD18A', .6], [1, '#FFB25E', 0]]) }, sky);
    /* terminal skyline + control tower */
    WHY.path(far, `M-1500,${hz} L-1500,${hz - 120} L-400,${hz - 120} L-300,${hz - 170} L900,${hz - 170} L1000,${hz - 120} L2600,${hz - 120} L2600,${hz}Z`, { fill: night ? '#1B2438' : '#4B4F68' });
    for (let x = -1400; x < 2600; x += 60) E('rect', { x, y: hz - 150, width: 30, height: 14, fill: night ? '#FFD27A' : '#E9B57A', opacity: night ? .7 : .35 }, far);
    E('rect', { x: 1480, y: hz - 420, width: 40, height: 300, fill: night ? '#1B2438' : '#4B4F68' }, far); WHY.path(far, `M1440,${hz - 420} L1560,${hz - 420} L1540,${hz - 480} L1460,${hz - 480}Z`, { fill: night ? '#2E3C5C' : '#5D6380' });
    E('circle', { cx: 1500, cy: hz - 490, r: 6, fill: '#FF3B30', filter: D.glow(6, '#FF3B30', 1) }, far);
    /* apron surface with markings */
    E('rect', { x: -1500, y: hz, width: 4100, height: 1600, fill: night ? D.lin([[0, '#1E232B'], [1, '#2D333C']]) : D.lin([[0, '#6F6B6A'], [1, '#4A4A4D']]) }, ground);
    E('rect', { x: -1500, y: hz, width: 4100, height: 40, fill: night ? '#FFD27A' : '#FFE3B5', opacity: night ? .08 : .2 }, ground);
    for (let x = -1500; x < 2600; x += 260) E('rect', { x, y: hz + 260, width: 150, height: 10, fill: '#E3C04A', opacity: .7 }, ground);
    E('rect', { x: -1500, y: hz + 520, width: 4100, height: 8, fill: '#E9ECEF', opacity: .5 }, ground);
    const lights = []; if (night) for (let x = -1500; x < 2600; x += 180) lights.push(E('circle', { cx: x, cy: hz + 30, r: 5, fill: '#5FA8FF', filter: D.glow(4, '#5FA8FF', 1) }, ground));
    return { g, sky, far, ground, hz, update(t) { lights.forEach((l, i) => WHY.op(l, .6 + .4 * Math.sin(t * 2 + i))); } };
  };

  WHY.props.seat = function (par, D, o = {}) {
    const g = G(par), col = o.col || '#2F4A5E';
    WHY.path(g, 'M-40,-330 C-34,-338 -16,-338 -12,-326 L10,-120 L-30,-110Z', { fill: D.lin([[0, C.mix(col, '#fff', .15)], [1, C.shade(col, .8)]], 0, 0, 1, 0) });
    WHY.path(g, WHY.roundPoly([[-34, -128], [110, -138], [116, -100], [-30, -92]], 14), { fill: C.mix(col, '#fff', .08) });
    E('rect', { x: -14, y: -96, width: 12, height: 96, fill: '#5d646b' }, g); E('rect', { x: 80, y: -98, width: 12, height: 98, fill: '#5d646b' }, g);
    E('rect', { x: -20, y: -170, width: 110, height: 14, rx: 7, fill: '#3b4148' }, g);
    E('rect', { x: -40, y: -334, width: 30, height: 40, rx: 8, fill: '#E9E4D8', opacity: .85 }, g);
    return { g, sit: [30, -128] };
  };

  /* side cutaway of a fuselage section: cabin above the floor, cargo hold below */
  EN.cabinCutaway = function (par, D, st, o = {}) {
    const g = G(par), top = o.top || 300, floor = o.floor || 1000, hold = o.hold || 1330, W2 = 1700, x0 = -310;
    const L = { back: G(g), hold: G(g), cabin: G(g), people: G(g), front: G(g) };
    E('rect', { x: -800, y: -400, width: 2700, height: 2800, fill: D.lin([[0, '#1C2433'], [1, '#2A3446']]) }, L.back);
    /* cabin shell */
    WHY.path(L.back, `M${x0},${floor} L${x0},${top + 160} C${x0},${top + 40} ${x0 + 100},${top} ${x0 + 260},${top} L${x0 + W2},${top} L${x0 + W2},${floor}Z`, { fill: D.lin([[0, '#EDE7DB'], [.7, '#E2DACB'], [1, '#CFC6B5']]) });
    for (let x = x0 + 160; x < x0 + W2; x += 230) { E('rect', { x, y: top + 200, width: 70, height: 110, rx: 34, fill: '#B9B1A2' }, L.back); E('rect', { x: x + 8, y: top + 208, width: 54, height: 94, rx: 27, fill: D.lin([[0, '#9CC6EA'], [1, '#5F8DB8']]) }, L.back); }
    WHY.path(L.back, `M${x0 + 120},${top + 30} L${x0 + W2},${top + 30} L${x0 + W2},${top + 170} L${x0 + 120},${top + 170}Z`, { fill: '#F5F1E8' });
    for (let x = x0 + 120; x < x0 + W2; x += 230) E('rect', { x, y: top + 162, width: 226, height: 8, fill: '#000', opacity: .08 }, L.back);
    E('rect', { x: x0 + 120, y: top + 176, width: W2, height: 6, fill: '#FFE6B0', opacity: .9, filter: D.glow(6, '#FFE6B0', .6) }, L.back);
    /* floor beam */
    E('rect', { x: x0 - 40, y: floor, width: W2 + 80, height: 40, fill: D.lin([[0, '#8E979F'], [1, '#5E666E']]) }, L.cabin);
    for (let x = x0; x < x0 + W2; x += 120) E('rect', { x, y: floor + 6, width: 4, height: 30, fill: '#000', opacity: .18 }, L.cabin);
    /* hold */
    WHY.path(L.hold, `M${x0},${floor + 40} L${x0 + W2},${floor + 40} L${x0 + W2},${hold} C${x0 + W2},${hold + 60} ${x0 + W2 - 200},${hold + 80} ${x0 + W2 - 400},${hold + 80} L${x0 + 300},${hold + 80} C${x0 + 120},${hold + 80} ${x0},${hold + 40} ${x0},${hold - 40}Z`, { fill: D.lin([[0, '#3A4250'], [1, '#262C36']]) });
    for (let x = x0 + 40; x < x0 + W2; x += 70) E('circle', { cx: x, cy: hold + 30, r: 9, fill: '#5d646b' }, L.hold);
    E('rect', { x: x0, y: hold + 40, width: W2, height: 10, fill: '#4a525c' }, L.hold);
    for (let x = x0 + 60; x < x0 + 700; x += 210) { WHY.path(L.hold, WHY.roundPoly([[x, hold + 26], [x + 180, hold + 26], [x + 180, floor + 90], [x + 40, floor + 90], [x, floor + 150]], 10), { fill: '#8A939C' }); E('rect', { x: x + 20, y: floor + 110, width: 140, height: 6, fill: '#000', opacity: .15 }, L.hold); }
    E('rect', { x: x0 + W2 - 230, y: floor + 80, width: 200, height: hold - floor - 60, fill: D.rad([[0, '#FFD9A0', .55], [1, '#FFD9A0', 0]]) }, L.hold);
    /* outer skin edges */
    WHY.path(L.front, `M${x0 - 20},${floor + 40} L${x0 - 20},${top + 160} C${x0 - 20},${top + 20} ${x0 + 90},${top - 20} ${x0 + 260},${top - 20} L${x0 + W2},${top - 20}`, { fill: 'none', stroke: '#9AA3AD', 'stroke-width': 26 });
    WHY.path(L.front, `M${x0 - 20},${floor + 40} L${x0 - 20},${hold - 40} C${x0 - 20},${hold + 60} ${x0 + 120},${hold + 100} ${x0 + 300},${hold + 100} L${x0 + W2},${hold + 100}`, { fill: 'none', stroke: '#9AA3AD', 'stroke-width': 26 });
    return { g, L, floor, hold, top, x0 };
  };

  EN.carousel = function (par, D, st, o = {}) {
    const g = G(par), cx = o.cx || 540, cy = o.cy || 1240, rx = o.rx || 560, ry = o.ry || 190;
    const L = { hall: G(g), backBags: G(g), deck: G(g), frontBags: G(g), people: G(g) };
    E('rect', { x: -600, y: -400, width: 2300, height: 2800, fill: D.lin([[0, '#C9CFD6'], [.45, '#E7E9EC'], [1, '#B9B4AA']]) }, L.hall);
    E('rect', { x: -600, y: 860, width: 2300, height: 1600, fill: D.lin([[0, '#BDB6A8'], [1, '#8F887B']]) }, L.hall);
    for (let x = -600; x < 1700; x += 260) E('rect', { x, y: 200, width: 14, height: 660, fill: '#9CA4AC' }, L.hall);
    E('rect', { x: -600, y: 160, width: 2300, height: 40, fill: '#7E878F' }, L.hall);
    /* feed wall with flaps + overhead belt display */
    E('rect', { x: cx - 210, y: 640, width: 420, height: 260, rx: 10, fill: '#5E666E' }, L.hall);
    E('rect', { x: cx - 160, y: 700, width: 320, height: 200, fill: '#111417' }, L.hall);
    for (let k = 0; k < 8; k++) E('rect', { x: cx - 160 + k * 40, y: 700, width: 38, height: 200, fill: '#22262b', stroke: '#0c0d0f', 'stroke-width': 2 }, L.hall);
    const disp = G(L.hall); E('rect', { x: cx - 260, y: 330, width: 520, height: 150, rx: 14, fill: '#0E1520', stroke: '#2A3442', 'stroke-width': 4 }, disp);
    E('rect', { x: cx - 252, y: 338, width: 120, height: 134, rx: 8, fill: BR.amber }, disp); T(disp, cx - 192, 440, o.belt || '3', { 'font-family': BR.fonts.head, 'font-size': 96, fill: BR.ink });
    T(disp, cx + 60, 432, o.route || 'DEL → DXB', { 'font-family': BR.fonts.head, 'font-size': 60, fill: BR.cream });
    E('rect', { x: cx - 4, y: 160, width: 8, height: 170, fill: '#6d757d' }, disp);
    /* carousel deck: outer lip, moving slats ring, centre island */
    E('ellipse', { cx, cy: cy + 26, rx: rx + 30, ry: ry + 26, fill: '#000', opacity: .2 }, L.deck);
    E('ellipse', { cx, cy, rx: rx + 18, ry: ry + 16, fill: '#7E878F' }, L.deck);
    const ring = G(L.deck); E('ellipse', { cx, cy: cy - 6, rx, ry, fill: '#3A3F46' }, ring);
    const slats = []; for (let i = 0; i < 48; i++) slats.push(E('line', { stroke: '#2A2E33', 'stroke-width': 3 }, ring));
    E('ellipse', { cx, cy: cy - 10, rx: rx * .62, ry: ry * .58, fill: D.lin([[0, '#C3CBD3'], [1, '#8E97A0']]) }, L.deck);
    E('ellipse', { cx, cy: cy - 14, rx: rx * .62, ry: ry * .58, fill: 'none', stroke: '#E8ECEF', 'stroke-width': 4, opacity: .6 }, L.deck);
    const lip = WHY.path(L.frontBags, '', { fill: '#8E979F' });
    const bagAt = (u, lift = 0) => { const a = u * Math.PI * 2; return { x: cx + Math.cos(a) * rx * .82, y: cy - 6 + Math.sin(a) * ry * .8 - lift, front: Math.sin(a) > 0, s: .85 + .25 * Math.sin(a) }; };
    return { g, L, cx, cy, rx, ry, bagAt, update(t) {
      slats.forEach((l, i) => { const a = (i / 48 + t * .03) * Math.PI * 2, c = Math.cos(a), s = Math.sin(a); WHY.attr(l, { x1: cx + c * rx * .64, y1: cy - 6 + s * ry * .6, x2: cx + c * rx, y2: cy - 6 + s * ry }); });
      const pts = []; for (let i = 0; i <= 40; i++) { const a = i / 40 * Math.PI; pts.push([cx + Math.cos(a) * (rx + 18), cy + Math.sin(a) * (ry + 16)]); } for (let i = 40; i >= 0; i--) { const a = i / 40 * Math.PI; pts.push([cx + Math.cos(a) * (rx + 18), cy + Math.sin(a) * (ry + 16) + 34]); }
      lip.setAttribute('d', 'M' + pts.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join('L') + 'Z');
    } };
  };

  EN.screening = function (par, D, st) {
    const g = G(par);
    E('rect', { x: -600, y: -400, width: 2300, height: 2800, fill: D.lin([[0, '#0E141C'], [1, '#1B2430']]) }, g);
    for (let i = 0; i < 3; i++) { const x = 140 + i * 300; E('rect', { x, y: 380, width: 260, height: 170, rx: 10, fill: '#0A0F15', stroke: '#2B3644', 'stroke-width': 6 }, g); E('rect', { x: x + 10, y: 390, width: 240, height: 150, rx: 6, fill: D.lin([[0, '#12304A'], [1, '#0B1D2E']]) }, g); }
    E('rect', { x: -600, y: 1180, width: 2300, height: 60, fill: '#3B4552' }, g); E('rect', { x: -600, y: 1240, width: 2300, height: 900, fill: '#141A22' }, g);
    E('ellipse', { cx: 540, cy: 900, rx: 700, ry: 520, fill: D.rad([[0, '#2F7FB8', .25], [1, '#2F7FB8', 0]]), style: 'mix-blend-mode:screen' }, g);
    return { g };
  };

  /* X-ray look contents inside a bag outline (w x h, origin top-left). flag: index of item to highlight red */
  WHY.props.xrayContents = function (par, D, o = {}) {
    const g = G(par), w = o.w || 300, h = o.h || 200, O = '#FF9A3D', Gn = '#4FD07E', B = '#3E8BFF';
    E('rect', { x: 0, y: 0, width: w, height: h, rx: 22, fill: 'none', stroke: '#CFE6FF', 'stroke-width': 4 }, g);
    E('rect', { x: w * .38, y: -22, width: w * .24, height: 26, rx: 10, fill: 'none', stroke: '#CFE6FF', 'stroke-width': 4 }, g);
    const items = [
      ['rect', { x: w * .06, y: h * .08, width: w * .5, height: h * .34, rx: 12 }, O],
      ['rect', { x: w * .06, y: h * .48, width: w * .36, height: h * .44, rx: 14 }, O],
      ['rect', { x: w * .6, y: h * .1, width: w * .34, height: h * .5, rx: 6 }, B],
      ['rect', { x: w * .46, y: h * .56, width: w * .18, height: h * .36, rx: 12 }, Gn],
      ['path', { d: `M${w * .7},${h * .7} C${w * .8},${h * .62} ${w * .92},${h * .8} ${w * .82},${h * .9}` }, B]
    ];
    const els = items.map(([tag, a, col]) => E(tag, Object.assign({ fill: tag === 'path' ? 'none' : col, 'fill-opacity': .55, stroke: col, 'stroke-width': tag === 'path' ? 8 : 3 }, a), g));
    return { g, els, w, h };
  };
})(window);
