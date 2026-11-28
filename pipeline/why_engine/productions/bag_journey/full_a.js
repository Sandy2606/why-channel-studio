/* Bag journey — full video, part A: keys, CT scanner (B), officer (A), owner inspection (A), highway + 6,000/hour (B + C). */
(function () {
  const { E, G, M, C, T } = WHY, BR = WHY.BRAND, SC = window.BAGSC = window.BAGSC || {};
  const SUIT = window.BAG_SUIT || '#E39A2D';
  SC.TX = {
    xray: { en: '3D X-RAY CHECK', te: '3D ఎక్స్‌రే చెక్' }, officer: { en: 'OFFICER TAKES A LOOK', te: 'ఆఫీసర్ పరిశీలన' },
    which: { en: 'WHICH WAY?', te: 'ఏ దారి?' }, bph: { en: 'BAGS / HOUR', te: 'బ్యాగులు / గంట' }, delhi: { en: 'DELHI · TERMINAL 1', te: 'ఢిల్లీ · టెర్మినల్ 1' },
    src6: { en: 'SOURCE · INTERNATIONAL AIRPORT REVIEW, 2022', te: 'మూలం · INTERNATIONAL AIRPORT REVIEW, 2022' },
    scanLoad: { en: 'SCANNED · LOADING', te: 'స్కాన్ · లోడింగ్' }, scanArr: { en: 'SCANNED · ARRIVED', te: 'స్కాన్ · చేరింది' },
    you: { en: 'YOU', te: 'మీరు' }, ysuit: { en: 'YOUR SUITCASE', te: 'మీ సూట్‌కేస్' },
    stTop: { en: ['2025', 'WORLDWIDE', 'ON AVERAGE'], te: ['2025', 'ప్రపంచవ్యాప్తంగా', 'సగటున'] }, stBig: { en: 'FEWER THAN 5', te: '5 కంటే తక్కువ' },
    stMid: { en: 'BAGS PER 1,000 PASSENGERS', te: 'ప్రతి 1,000 మంది ప్రయాణికులకి' }, stLow: { en: ['DELAYED', 'DAMAGED', 'LOST'], te: ['ఆలస్యం', 'పాడైనవి', 'పోయినవి'] },
    source: { en: 'SOURCE · SITA BAGGAGE IT INSIGHTS 2026', te: 'మూలం · SITA BAGGAGE IT INSIGHTS 2026' }, search: { en: 'THE SEARCH STARTS HERE', te: 'వెతకడం ఇక్కడి నుంచే' },
    bp: { en: 'YOUR BOARDING PASS', te: 'మీ బోర్డింగ్ పాస్' }, bt: { en: "YOUR SUITCASE'S BOARDING PASS", te: 'మీ సూట్‌కేస్ బోర్డింగ్ పాస్' }
  };
  SC.fullKeys = function (ctx) {
    const en = ctx.lang === 'en', f = (p, a = 0) => ctx.find(p, a), L = i => ctx.line(i).words[0][1], ev = ctx.ev;
    const K = {
      but: ev.but, machine: en ? f(w => w.startsWith('machine')) : f(w => w === 'మెషీన్'), l4: L(3),
      img: en ? f(w => w === '3D') : f(w => w.startsWith('3D')), expl: en ? f(w => w.startsWith('explosives')) : f(w => w === 'పేలుడు'),
      odd: en ? f(w => w.startsWith('odd')) : f(w => w === 'తేడాగా'), officer: ev.officer, owner: ev.owner,
      l5: L(4), highway: en ? f(w => w.startsWith('highway')) : f(w => w === 'హైవే'), nobody: en ? f(w => w.startsWith('nobody')) : f(w => w === 'ఎవరూ'), turn: ev.turn,
      l6: L(5), six: ev.six, l7: L(6), l8: L(7),
      scanW: en ? f(w => w === 'scan', 55) : f(w => w === 'స్కాన్', 60), drive: en ? f(w => w === 'drive') : f(w => w === 'విమానం', 60),
      seat: en ? f(w => w.startsWith('seat')) : f(w => w === 'సీటు'), yourS: en ? f(w => w === 'your', 63.5) : f(w => w === 'మీ', 72.5),
      beneath: en ? f(w => w === 'beneath') : f(w => w === 'కిందే'),
      l9: L(8), land: en ? f(w => w.startsWith('land')) : f(w => w === 'దిగాక'), unload: ev.unload, scanned: en ? f(w => w === 'scanned') : f(w => w === 'స్కాన్', 79), belt: ev.belt,
      l10: L(9), year: en ? f(w => w.startsWith('2025')) : f(w => w.startsWith('2025')), world: en ? f(w => w.startsWith('world')) : f(w => w.startsWith('ప్రపంచ')), avg: en ? f(w => w.startsWith('average')) : f(w => w.startsWith('సగటున')),
      fewer: ev.fewer, thou: f(w => w.startsWith('1,000'), 70), delayed: en ? f(w => w.startsWith('delayed')) : f(w => w.startsWith('ఆలస్య')), damaged: en ? f(w => w.startsWith('damaged')) : f(w => w.startsWith('పాడైనవి')), lost: en ? f(w => w.startsWith('lost')) : f(w => w === 'పోయినవి'),
      l11: L(10), missing: en ? f(w => w.startsWith('missing')) : f(w => w.startsWith('కనిపించకపోయినా')), numW: en ? f(w => w === 'number', 80) : f(w => w.startsWith('నంబర్'), 95), search: en ? f(w => w === 'search') : f(w => w === 'వెతకడం'),
      l12: L(11), pick: en ? f(w => w === 'pick') : f(w => w.startsWith('తీసుకునేటప్పుడు')), remember: en ? f(w => w.startsWith('remember')) : f(w => w.startsWith('గుర్తుపెట్టుకోండి')),
      flew: ev.flew, sticker: en ? f(w => w.startsWith('sticker'), 85) : f(w => w.startsWith('స్టిక్కర్'), 100), bp: ev.bp,
      cl: ctx.data.cl_start, end: ctx.data.end
    };
    return K;
  };

  /* ---------------- 5 · CT scanner (B): exterior → cutaway → 3D image → checks ---------------- */
  SC.sCT = K => ({
    name: '5 · CT scanner', style: 'B', start: K.but - .15, end: K.odd - .25,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D);
      const bg = cam.layer(1.6, { blur: true, k: 8, max: 6 }), L = cam.layer(1);
      E('rect', { x: -1400, y: -1400, width: 3900, height: 4800, fill: D.lin([[0, '#26303C'], [.5, '#3E4855'], [1, '#262C34']]) }, bg);
      const bi = new WHY.Iso(-100, 500, .7, 30);
      for (let k = 0; k < 6; k++) WHY.mech.isoBox(bg, bi, [k * 560 - 700, -1000, 0], [40, 40, 1300], 0, '#3A434E');
      for (let k = 0; k < 5; k++) { const p = bi.P(k * 700 - 600, -400, 1500); E('ellipse', { cx: p[0], cy: p[1] + 300, rx: 260, ry: 460, fill: D.rad([[0, '#BFE3FF', .14], [1, '#BFE3FF', 0]]), style: 'mix-blend-mode:screen' }, bg); }
      s.iso = new WHY.Iso(540, 1260, 1, 30); const iso = s.iso;
      iso.quad(L, [[-2200, -1200, 0], [2200, -1200, 0], [2200, 1400, 0], [-2200, 1400, 0]], { fill: D.lin([[0, '#3C434C'], [1, '#2A3037']]) });
      for (let x = -2200; x < 2200; x += 400) { const a = iso.P(x, -1200, 0), b = iso.P(x, 1400, 0); E('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#000', 'stroke-opacity': .1, 'stroke-width': 2 }, L); }
      iso.quad(L, [[-2200, 420, 1], [2200, 420, 1], [2200, 460, 1], [-2200, 460, 1]], { fill: '#C9A227', opacity: .6 });
      s.ct = WHY.mech.ctScanner(L, D, iso, { x: 0, z: 210 });
      s.bagL = G(s.ct.inner.parentNode); s.ct.inner.parentNode.insertBefore(s.bagL, s.ct.housing);
      /* 3D image panel (screen space) */
      s.pan = G(R); E('rect', { x: 120, y: 230, width: 840, height: 500, rx: 28, fill: '#06121D', opacity: .92, stroke: '#2E5E80', 'stroke-width': 3 }, s.pan);
      s.chip = WHY.info.chip(s.pan, SC.TX.xray[ctx.lang], { lang: ctx.lang }); WHY.tf(s.chip, 540, 230);
      s.vol = G(s.pan); WHY.tf(s.vol, 300, 340);
      s.xr = WHY.props.xrayContents(s.vol, D, { w: 480, h: 300 });
      s.volClip = E('rect', { x: -40, y: 340, width: 560, height: 0 }, null); const cp = D.clip(c => c.appendChild(s.volClip)); s.vol.setAttribute('clip-path', cp);
      s.slices = G(s.pan); for (let k = 0; k < 9; k++) E('line', { x1: 280, x2: 800, stroke: '#5FD0FF', 'stroke-width': 2, opacity: .5 }, s.slices);
      s.sweep = E('rect', { x: 280, y: 330, width: 10, height: 330, fill: '#4FD07E', filter: D.glow(8, '#4FD07E', 1) }, s.pan);
      s.checks = s.xr.els.map(() => WHY.path(s.pan, '', { fill: 'none', stroke: '#4FD07E', 'stroke-width': 7, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }));
      s.bigCheck = G(s.pan); E('circle', { cx: 880, cy: 640, r: 46, fill: '#4FD07E' }, s.bigCheck); WHY.path(s.bigCheck, 'M858,642 L874,658 L904,624', { fill: 'none', stroke: '#06121D', 'stroke-width': 10, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
      s.fin = WHY.look.finish(R, D, st, 'B');
      return s;
    },
    update(ctx, s, T, lt) {
      const iso = s.iso, x = M.keys(T, [[K.but - .15, -1500], [K.l4 + .7, -40], [K.expl, 40], [K.odd - .25, 700]], M.smooth);
      s.bagL.innerHTML = ''; WHY.props.isoSuitcase(s.bagL, iso, [x, 0, 217], 0, SUIT, true);
      const cut = M.p(T, K.l4 - .1, K.l4 + .6), spin = M.p(T, K.l4, K.l4 + .8);
      s.ct.update(T, cut, spin);
      const bp = iso.P(x, 0, 250), mc = iso.P(0, 0, 330);
      const k1 = M.p(T, K.machine - 1.6, K.machine - .2, M.ease);
      s.cam.set({ x: M.lerp(bp[0] + 120, mc[0], k1), y: M.lerp(bp[1] + 60, mc[1] - 120, k1) + 160 * M.p(T, K.img - .4, K.img + .3), zoom: M.lerp(1.15, 1.0, k1) * M.lerp(1, .92, M.p(T, K.img - .4, K.img + .3)) }).handheld(T, .3);
      /* 3D panel */
      const pk = M.p(T, K.img - .3, K.img + .2); WHY.op(s.pan, pk); WHY.tf(s.pan, 0, (1 - M.out(pk)) * -40);
      const build = M.p(T, K.img, K.img + 1.6, M.smooth);
      s.volClip.setAttribute('y', (340 - 360 * build).toFixed(1)); s.volClip.setAttribute('height', (360 * build + 40).toFixed(1));
      [...s.slices.children].forEach((l, i) => { const yy = 640 - i * 34; WHY.attr(l, { y1: yy, y2: yy }); WHY.op(l, build > i / 9 && build < 1 ? .6 : 0); });
      WHY.tf(s.vol, 300 + Math.sin(T * .9) * 10, 340, 1, 0, 1 - .04 * Math.abs(Math.sin(T * .9)));
      const sw = M.p(T, K.expl, K.expl + 1.3, M.ease); s.sweep.setAttribute('x', (290 + 500 * sw).toFixed(1)); WHY.op(s.sweep, M.win(T, K.expl - .05, K.expl + .05, K.expl + 1.25, K.expl + 1.4));
      s.xr.els.forEach((el, i) => { const bb = el.getBBox(), cx_ = 300 + bb.x + bb.width / 2, cy_ = 340 + bb.y + bb.height / 2, ok = sw * 1.05 > (bb.x + bb.width / 2) / 480;
        s.checks[i].setAttribute('d', ok ? `M${cx_ - 14},${cy_} L${cx_ - 3},${cy_ + 12} L${cx_ + 16},${cy_ - 12}` : ''); });
      const ck = M.clamp((T - K.expl - 1.35) / .35); WHY.op(s.bigCheck, ck > 0 ? 1 : 0); s.bigCheck.setAttribute('transform', `translate(880,640) scale(${M.back(ck).toFixed(3)}) translate(-880,-640)`);
      s.fin.update(T);
    }
  });

  /* ---------------- 6 · officer takes a closer look (A) ---------------- */
  SC.sOfficer = K => ({
    name: '6 · Officer', style: 'A', start: K.odd - .25, end: K.owner - .3,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D); const bg = cam.layer(1.5, { blur: true, k: 6, max: 5 }), L = cam.layer(1);
      WHY.env.screening(bg, D, st);
      /* big monitor with the flagged scan */
      E('rect', { x: 40, y: 500, width: 700, height: 470, rx: 18, fill: '#0A0F15', stroke: '#2B3644', 'stroke-width': 10 }, L);
      E('rect', { x: 56, y: 516, width: 668, height: 438, rx: 8, fill: D.lin([[0, '#0F2A40'], [1, '#081826']]) }, L);
      E('rect', { x: 360, y: 970, width: 60, height: 120, fill: '#2a3038' }, L); E('rect', { x: 260, y: 1080, width: 260, height: 20, rx: 8, fill: '#2a3038' }, L);
      const xg = G(L); WHY.tf(xg, 170, 610); s.xr = WHY.props.xrayContents(xg, D, { w: 440, h: 280 });
      s.box = E('rect', { x: 170 + 440 * .6 - 12, y: 610 + 280 * .1 - 12, width: 440 * .34 + 24, height: 280 * .5 + 24, rx: 8, fill: 'none', stroke: '#FF4A3D', 'stroke-width': 6 }, L);
      E('rect', { x: -200, y: 1100, width: 1500, height: 46, fill: '#3B4552' }, L); E('rect', { x: -200, y: 1146, width: 1500, height: 900, fill: '#161C24' }, L);
      E('ellipse', { cx: 420, cy: 760, rx: 520, ry: 380, fill: D.rad([[0, '#3E9BDB', .18], [1, '#3E9BDB', 0]]), style: 'mix-blend-mode:screen' }, L);
      s.off = WHY.rig.person(L, D, WHY.rig.CAST.officer, { x: 900, y: 1860, s: 1.35, dir: -1 });
      E('ellipse', { cx: 760, cy: 900, rx: 260, ry: 300, fill: D.rad([[0, '#6FC3FF', .2], [1, '#6FC3FF', 0]]), style: 'mix-blend-mode:screen' }, L);
      s.chip = WHY.info.chip(R, SC.TX.officer[ctx.lang], { lang: ctx.lang });
      s.fin = WHY.look.finish(R, D, st, 'A');
      return s;
    },
    update(ctx, s, T, lt) {
      const blink = (Math.sin(T * 10) > 0) ? 1 : .35; WHY.op(s.box, M.p(lt, .15, .35) * blink); WHY.op(s.xr.els[2], 1); s.xr.els[2].setAttribute('stroke', '#FF4A3D');
      const lean = M.p(lt, .2, 1.0); const tgt = s.off.local(170 + 440 * .77, 610 + 280 * .35);
      s.off.pose({ lean: 10 * lean, headA: 6 + 6 * lean, reachF: lean > .3 ? [M.lerp(60, tgt[0], M.p(lt, .4, 1.1)), M.lerp(-420, tgt[1], M.p(lt, .4, 1.1))] : undefined, handF: 'point', breathe: T * 2, look: .6, blink: WHY.rig.blink(T, 4) });
      s.cam.set({ x: 560 - lt * 12, y: 960, zoom: 1.04 + lt * .03 }).handheld(T, .6);
      WHY.info.pop(s.chip, 560, 330, T, K.officer - .1);
      s.fin.update(T);
    }
  });

  /* ---------------- 7 · owner called to open the bag (A) ---------------- */
  SC.sOwner = K => ({
    name: '7 · Owner opens it', style: 'A', start: K.owner - .3, end: K.l5 - .12,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D); const bg = cam.layer(1.6, { blur: true, k: 7, max: 6 }), L = cam.layer(1);
      E('rect', { x: -600, y: -400, width: 2300, height: 2800, fill: D.lin([[0, '#B9C2CB'], [1, '#E3E7EA']]) }, bg);
      for (let x = -400; x < 1600; x += 300) E('rect', { x, y: 200, width: 180, height: 500, fill: '#9AA5B0', opacity: .5 }, bg);
      [[150, 'crowdA', 1], [950, 'crowdB', -1]].forEach(([x, k, d]) => WHY.rig.person(bg, D, WHY.rig.CAST[k], { x, y: 1100, s: .7, dir: d, lod: 'lite' }).pose({}));
      E('rect', { x: -600, y: 1120, width: 2300, height: 1000, fill: D.lin([[0, '#BDB6A8'], [1, '#8F887B']]) }, L);
      s.off = WHY.rig.person(L, D, WHY.rig.CAST.officer, { x: 230, y: 1800, s: 1.25, dir: 1 });
      s.own = WHY.rig.person(L, D, WHY.rig.CAST.crowdC, { x: 860, y: 1800, s: 1.25, dir: -1 });
      /* steel inspection bench */
      E('rect', { x: 120, y: 1300, width: 840, height: 30, rx: 8, fill: D.lin([[0, '#E9EDF0'], [1, '#AEB6BE']]) }, L); [[160], [900]].forEach(([x]) => E('rect', { x, y: 1330, width: 20, height: 470, fill: '#8E979F' }, L));
      /* open grey case: base + lid hinged at the back */
      s.case = G(L); WHY.path(s.case, WHY.roundPoly([[350, 1300], [730, 1300], [730, 1210], [350, 1210]], 16), { fill: '#3F464F' });
      E('rect', { x: 368, y: 1218, width: 344, height: 26, rx: 8, fill: '#C9A27A' }, s.case); E('rect', { x: 380, y: 1196, width: 140, height: 30, rx: 10, fill: '#7A8FB0' }, s.case); E('rect', { x: 540, y: 1192, width: 150, height: 34, rx: 10, fill: '#D9D2C4' }, s.case);
      s.lid = WHY.path(L, '', { fill: '#4A525C' });
      s.pouch = G(L); WHY.path(s.pouch, WHY.roundPoly([[-50, -28], [50, -28], [50, 28], [-50, 28]], 12), { fill: '#2F6A86' }); E('rect', { x: -40, y: -4, width: 80, height: 6, fill: '#1c2a33' }, s.pouch);
      s.fin = WHY.look.finish(R, D, st, 'A');
      return s;
    },
    update(ctx, s, T, lt) {
      const open = M.p(lt, .05, .55, M.ease), a = M.lerp(0, -105, open), r = M.rad(a);
      const hx = 350, hy = 1210, w = 380; s.lid.setAttribute('d', `M${hx},${hy} L${hx + w * Math.cos(r)},${hy + w * Math.sin(r)} L${hx + w * Math.cos(r) + 22 * Math.sin(r)},${hy + w * Math.sin(r) - 22 * Math.cos(r)} L${hx + 22 * Math.sin(r)},${hy - 22 * Math.cos(r)}Z`);
      const lift = M.p(lt, .6, 1.2, M.ease), px = M.lerp(615, 470, lift), py = M.lerp(1206, 1000, lift);
      WHY.tf(s.pouch, px, py, 1, -10 * lift); WHY.op(s.pouch, lift > .01 ? 1 : 0);
      s.own.place(860 - M.p(lt, 0, .5) * 40, 1800, 1.25, -1); s.own.pose({ reachF: s.own.local(700, 1240 - 30 * (1 - open)), handF: 'grip', lean: 8, headA: 8, breathe: T * 2, blink: WHY.rig.blink(T, 7) });
      s.off.pose({ reachF: s.off.local(lift > .01 ? px - 40 : 600, lift > .01 ? py + 10 : 1230), handF: 'grip', lean: 10, headA: 10, look: .4, breathe: T * 2.2, blink: WHY.rig.blink(T, 3) });
      s.cam.set({ x: 540, y: 1150 - lt * 20, zoom: 1.18 + lt * .04 }).handheld(T, .7);
      s.fin.update(T);
    }
  });

  /* ---------------- 8 · the highway + 6,000 an hour (B, then C over it) ---------------- */
  SC.sHighway = K => ({
    name: '8 · The highway', style: 'B', start: K.l5 - .12, end: K.l7 - .3,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D); const L = s.L = cam.layer(1);
      E('rect', { x: -2500, y: -2500, width: 6000, height: 6000, fill: D.lin([[0, '#2B3440'], [.5, '#3F4955'], [1, '#262C34']]) }, L);
      s.iso = new WHY.Iso(540, 900, 1, 30); const iso = s.iso;
      iso.quad(L, [[-2400, -1800, 0], [2400, -1800, 0], [2400, 1800, 0], [-2400, 1800, 0]], { fill: D.lin([[0, '#39404A'], [1, '#272C33']]) });
      for (let x = -2400; x < 2400; x += 400) { const a = iso.P(x, -1800, 0), b = iso.P(x, 1800, 0); E('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#000', 'stroke-opacity': .1, 'stroke-width': 2 }, L); }
      const net = s.net = [];
      const add = (pts, o = {}) => { const c = WHY.mech.isoConveyor(L, D, iso, pts, o); c.bagsL = G(L); net.push(c); return c; };
      add([[-2200, -700, 600], [2200, -700, 600]]);
      add([[-2200, 0, 260], [600, 0, 260], [2200, 0, 260]]); s.main = net[1];
      add([[600, 0, 260], [600, 1500, 260]]); s.branch = net[2];
      add([[-2200, 700, 80], [400, 700, 80], [1200, 1400, 80]]);
      add([[-300, -1800, 600], [-300, -200, 600], [-300, 1800, 600]]);
      add([[1200, -1800, 420], [1200, -500, 420], [1600, -100, 120], [2200, 400, 120]]);
      s.lamps = G(L); for (let k = 0; k < 7; k++) { const p = iso.P(-1800 + k * 600, -1400, 1500); E('ellipse', { cx: p[0], cy: p[1] + 300, rx: 260, ry: 460, fill: D.rad([[0, '#FFE7BD', .16], [1, '#FFE7BD', 0]]), style: 'mix-blend-mode:screen' }, s.lamps); }
      s.cols = ['#3E6E8C', '#6E2F3B', '#5E5A3A', '#444B56', '#2F5E7A', '#7A5A2F', '#4B3E6E', '#2E3440'];
      s.ui = G(R); s.q = G(s.ui); E('circle', { r: 70, fill: BR.ink, opacity: .9 }, s.q); T(s.q, 0, 40, '?', { 'font-family': BR.fonts.head, 'font-size': 110, fill: BR.amber });
      s.ring = E('ellipse', { fill: 'none', stroke: BR.amber, 'stroke-width': 6 }, s.ui);
      s.chip = WHY.info.chip(s.ui, SC.TX.which[ctx.lang], { lang: ctx.lang });
      /* 6,000 card */
      s.dim = E('rect', { x: 0, y: 0, width: st.W, height: st.H, fill: BR.ink, opacity: 0 }, R);
      s.card = G(R); E('rect', { x: 100, y: 520, width: 880, height: 560, rx: 44, fill: '#0E0E0E', opacity: .94, stroke: '#333', 'stroke-width': 2 }, s.card); E('rect', { x: 100, y: 570, width: 14, height: 460, rx: 4, fill: BR.amber }, s.card);
      s.num = T(s.card, 540, 760, '0', { 'font-family': BR.fonts.head, 'font-size': 210, fill: BR.amber });
      T(s.card, 540, 870, SC.TX.bph[ctx.lang], { 'font-family': WHY.info.font(ctx.lang), 'font-weight': ctx.lang === 'te' ? 900 : 400, 'font-size': 76, fill: BR.cream });
      T(s.card, 540, 960, SC.TX.delhi[ctx.lang], { 'font-family': ctx.lang === 'te' ? BR.fonts.te : BR.fonts.mono, 'font-weight': 700, 'font-size': 44, fill: '#D6D1C6' });
      T(s.card, 540, 1040, SC.TX.src6[ctx.lang], { 'font-family': ctx.lang === 'te' ? BR.fonts.te : BR.fonts.mono, 'font-weight': 700, 'font-size': 24, fill: '#9B968C' });
      s.fin = WHY.look.finish(R, D, st, 'B');
      return s;
    },
    update(ctx, s, T, lt) {
      const iso = s.iso;
      s.net.forEach((c, i) => { c.update(T, 1 + i * .1); c.bagsL.innerHTML = ''; const n = Math.floor(c.len / 420); for (let j = 0; j < n; j++) { const u = (j / n + T * (90 + i * 12) / c.len) % 1; const p = c.at(u); WHY.props.isoSuitcase(c.bagsL, iso, [p[0], p[1], p[2] + 4], 0, s.cols[(i * 3 + j) % s.cols.length], false, [140, 100, 54]); } });
      /* our bag: along the main line, slowing at the junction for "turn" */
      const ou = M.keys(T, [[K.l5 - .12, .05], [K.turn - .2, 600 / 4400 + .48], [K.l7, .62]], M.smooth);
      const op = s.main.at(ou); s.main.bagsL.appendChild(WHY.props.isoSuitcase(G(s.main.bagsL), iso, [op[0], op[1], op[2] + 4], 0, SUIT, true));
      const sp = iso.P(op[0], op[1], op[2]), jn = iso.P(600, 0, 260);
      const rise = M.p(T, K.l5 - .1, K.highway, M.ease), tk = M.p(T, K.turn - 1.0, K.turn - .1, M.ease);
      let cx = M.lerp(sp[0], 540, rise), cy = M.lerp(sp[1], 900, rise), z = M.lerp(1.8, .78, rise);
      cx = M.lerp(cx, jn[0], tk); cy = M.lerp(cy, jn[1] + 60, tk); z = M.lerp(z, 1.15, tk);
      const out6 = M.p(T, K.l6 - .2, K.l6 + .6, M.ease); z = M.lerp(z, .7, out6);
      s.cam.set({ x: cx, y: cy, zoom: z }).handheld(T, .3);
      const ss = s.cam.toScreen(...sp); WHY.attr(s.ring, { cx: ss[0], cy: ss[1], rx: 90 * z, ry: 52 * z }); WHY.op(s.ring, (1 - rise * .4) * (1 - out6));
      const js = s.cam.toScreen(...iso.P(600, 0, 520)); WHY.info.pop(s.q, js[0], js[1], T, K.turn - .15); if (T > K.l6 - .3) WHY.op(s.q, 1 - out6);
      WHY.info.pop(s.chip, js[0], js[1] - 150, T, K.turn + .1); if (T > K.l6 - .3) WHY.op(s.chip, 1 - out6);
      /* 6,000 an hour */
      WHY.op(s.dim, .5 * out6); WHY.op(s.card, out6); if (out6 > 0) s.L.setAttribute('filter', ctx.D.blur(Math.round(out6 * 6))); else s.L.removeAttribute('filter');
      const nk = M.p(T, K.l6 + .2, K.six + .45, M.out); s.num.textContent = Math.round(6000 * nk).toLocaleString('en-US');
      WHY.tf(s.card, 0, (1 - M.out(out6)) * 60);
      s.fin.update(T);
    }
  });
})();
