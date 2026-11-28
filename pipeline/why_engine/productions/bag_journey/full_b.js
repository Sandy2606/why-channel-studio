/* Bag journey — full video, part B (style A): handler scan, apron + belt loader, cabin-to-hold reveal, landing, unload, carousel. */
(function () {
  const { E, G, M, C, T } = WHY, BR = WHY.BRAND, SC = window.BAGSC;
  const SUIT = window.BAG_SUIT || '#E39A2D', NUM = '0345812976', ROUTE = 'DEL → DXB';
  const hero = (par, D, o = {}) => WHY.props.suitcase(par, D, Object.assign({ col: SUIT, w: 300, h: 440, dep: 120, tag: { number: NUM, route: ROUTE } }, o));
  const beam = (par) => E('polygon', { fill: '#FF3B30', opacity: 0, style: 'mix-blend-mode:screen' }, par);
  const setBeam = (b, p, q, k) => { WHY.attr(b, { points: WHY.pts([p, [q[0] - 30, q[1] - 18], [q[0] + 30, q[1] + 18]]) }); WHY.op(b, k * .5); };

  /* ---------------- 9 · handlers scan it again (make-up area) ---------------- */
  SC.sHandler = K => ({
    name: '9 · Scanned again', style: 'A', start: K.l8 - .15, end: K.drive - .15,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D); const bg = cam.layer(1.8, { blur: true, k: 7, max: 6 }), L = cam.layer(1);
      E('rect', { x: -800, y: -600, width: 2700, height: 3200, fill: D.lin([[0, '#2E3743'], [1, '#4A5360']]) }, bg);
      for (let k = 0; k < 6; k++) { E('rect', { x: -400 + k * 380, y: 200, width: 30, height: 900, fill: '#3A434E' }, bg); E('ellipse', { cx: -250 + k * 380, cy: 300, rx: 120, ry: 40, fill: '#FFE7BD', opacity: .25 }, bg); }
      for (let k = 0; k < 4; k++) { const c = WHY.props.cart(bg, D, { bags: ['#444B56', '#2F5E7A', '#6E2F3B'] }); WHY.tf(c.g, -200 + k * 460, 1150, .7); }
      E('rect', { x: -800, y: 1500, width: 2700, height: 900, fill: D.lin([[0, '#4E555D'], [1, '#33383E']]) }, L);
      E('rect', { x: -800, y: 1700, width: 2700, height: 12, fill: '#E3C04A', opacity: .7 }, L);
      s.belt = WHY.mech.beltOblique(L, D, { x: -300, y: 1180, len: 860, dep: 180, h: 80 });
      E('rect', { x: -300, y: 1260, width: 860, height: 240, fill: D.lin([[0, '#6F7983'], [1, '#4E565F']]) }, L);
      s.cart = WHY.props.cart(L, D, { bags: ['#3A4150', '#7A2F3A'] }); WHY.tf(s.cart.g, 840, 1640, 1.1);
      s.suit = hero(L, D); s.hand = WHY.rig.person(L, D, WHY.rig.CAST.handler, { x: 860, y: 1780, s: 1.3, dir: -1 });
      s.gunG = G(L); s.gun = WHY.props.scanGun(s.gunG, D); s.beam = beam(L);
      s.chip = WHY.info.chip(R, SC.TX.scanLoad[ctx.lang], { lang: ctx.lang });
      s.fin = WHY.look.finish(R, D, st, 'A');
      return s;
    },
    update(ctx, s, T, lt) {
      s.belt.update(T, T < K.scanW ? 1 : 0);
      const lift = M.p(T, K.scanW + .3, K.drive - .25, M.ease);
      const onBelt = [M.keys(T, [[K.l8 - .15, 120], [K.scanW - .2, 460]], M.out), 1172];
      const cartTop = [840 - 60, 1640 - 1.1 * 70 - 4];
      let sx = onBelt[0], sy = onBelt[1];
      if (lift > 0) { sx = M.lerp(onBelt[0], cartTop[0], lift); sy = M.lerp(onBelt[1], cartTop[1], lift) - Math.sin(lift * Math.PI) * 120; }
      WHY.tf(s.suit.g, sx, sy, .62, lift * -6);
      const tag = [sx + .62 * s.suit.tagAnchor[0], sy + .62 * (s.suit.tagAnchor[1] + 50)];
      const scanK = M.win(T, K.scanW - .25, K.scanW - .1, K.scanW + .35, K.scanW + .5);
      /* handler: gun up at the tag, then both hands lift the case onto the cart */
      if (lift <= 0) { s.hand.pose({ reachF: s.hand.local(tag[0] + 120, tag[1] + 10), handF: 'grip', reachB: s.hand.local(760, 1440), lean: 8, headA: 8, look: .5, breathe: T * 2, blink: WHY.rig.blink(T, 6) }); }
      else { const hp = [sx + 40, sy - 200]; s.hand.pose({ reachF: s.hand.local(hp[0], hp[1]), reachB: s.hand.local(hp[0] - 60, hp[1] + 40), handF: 'grip', lean: 14 - lift * 8, headA: 6, crouch: Math.sin(lift * Math.PI) * 40, breathe: T * 2 }); }
      const hf = s.hand.hand('F'); WHY.tf(s.gunG, hf[0] - 40, hf[1] - 10, 1.3, 180); WHY.op(s.gunG, lift > .15 ? 0 : 1);
      setBeam(s.beam, [hf[0] - 110, hf[1] - 12], tag, scanK);
      WHY.info.pop(s.chip, 540, 380, T, K.scanW + .15);
      s.cam.set({ x: 560, y: 1240, zoom: 1.08 + lt * .02 }).handheld(T, .7);
      s.fin.update(T);
    }
  });

  /* ---------------- 10 · out to your plane (apron at dusk) ---------------- */
  SC.sApron = K => ({
    name: '10 · Out to the plane', style: 'A', start: K.drive - .15, end: K.seat - .6,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D);
      const far = cam.layer(3), mid = cam.layer(1), near = cam.layer(.6, { blur: true, k: 9, max: 10 });
      s.ap = WHY.env.apron(far, D, st, { horizon: 1100 });
      E('rect', { x: -1500, y: 1100, width: 5200, height: 1500, fill: D.lin([[0, '#6F6B6A'], [1, '#3F3F43']]) }, mid);
      for (let x = -1500; x < 3700; x += 300) E('rect', { x, y: 1500, width: 170, height: 12, fill: '#E3C04A', opacity: .75 }, mid);
      s.plane = WHY.props.aircraft(mid, D, { hold: true }); WHY.tf(s.plane.g, 1900, 1420, .95);
      s.loader = WHY.props.beltLoader(mid, D, { len: 560, ang: -22 }); WHY.tf(s.loader.g, 1820 - 300, 1520, 1);
      s.tug = WHY.props.tug(mid, D, {}); s.cart = WHY.props.cart(mid, D, { bags: ['#444B56', '#7A2F3A'] });
      s.suit = hero(mid, D, { dep: 90 });
      for (let k = 0; k < 6; k++) { const cg = G(near); WHY.path(cg, 'M-30,0 L30,0 L12,-90 L-12,-90Z', { fill: '#F06A2A' }); E('rect', { x: -22, y: -60, width: 44, height: 12, fill: '#fff' }, cg); WHY.tf(cg, -300 + k * 700, 1900, 1.4); }
      s.fin = WHY.look.finish(R, D, st, { vignette: .5, grain: .07, grade: '#FF9A4A', gradeK: .08 });
      return s;
    },
    update(ctx, s, T, lt) {
      const dur = (K.seat - .6) - (K.drive - .15), k1 = M.p(lt, 0, dur * .5, M.ease), k2 = M.p(lt, dur * .45, dur, M.ease);
      const tx = M.lerp(200, 1250, k1);
      WHY.tf(s.tug.g, tx + 420, 1560, .9); WHY.tf(s.cart.g, tx, 1560, .9);
      s.loader.update(T, 1); s.plane.update(T); s.ap.update(T);
      const lp = s.loader, L0 = [1520, 1520];
      let bx = tx + 40, by = 1560 - 90 * .9 - 20, sc = .34;
      if (k2 > 0) { const q = lp.surf(M.lerp(.05, .98, k2)); bx = L0[0] + q[0]; by = L0[1] + q[1] - 2; }
      WHY.tf(s.suit.g, bx, by, sc, k2 > 0 ? -22 : 0); WHY.op(s.suit.g, k2 > .97 ? 1 - (k2 - .97) / .03 : 1);
      s.cam.set({ x: M.lerp(tx + 200, 1700, k2), y: M.lerp(1300, 1200, k2), zoom: M.lerp(1.15, 1.0, k2) }).handheld(T, .5);
      s.fin.update(T);
    }
  });

  /* ---------------- 11 · finding your seat / right beneath you (cabin-to-hold reveal) ---------------- */
  SC.sCabin = K => ({
    name: '11 · Cabin and hold', style: 'A', start: K.seat - .6, end: K.l9 - .15,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D); const L = cam.layer(1);
      s.cab = WHY.env.cabinCutaway(L, D, st, { top: 260, floor: 980, hold: 1330 });
      s.seatX = [-120, 230, 580, 930, 1280]; s.pax = [];
      const ks = ['crowdA', 'crowdB', null, 'crowdD', 'crowdC'];
      s.seatX.forEach((x, i) => { const se = WHY.props.seat(s.cab.L.cabin, D, {}); WHY.tf(se.g, x, 980, 1.25); if (ks[i]) { const p = WHY.rig.person(s.cab.L.people, D, WHY.rig.CAST[ks[i]], { x: x + 40, y: 980 - 128 * 1.25 + 192 * .9, s: .9, dir: 1 }); p.pose({ free: true, crouch: 190, legF: [84, 92], legB: [80, 90], lean: -6, armF: [8, 78], headA: -2 }); s.pax.push(p); } });
      s.trav = WHY.rig.person(s.cab.L.people, D, WHY.rig.CAST.traveller, { x: 0, y: 980, s: .9, dir: 1 });
      /* hold: other bags + ours sliding in from the cargo door */
      [[-60, '#3A4150'], [110, '#2F5E7A'], [820, '#6E2F3B']].forEach(([x, c]) => { const b = G(s.cab.L.hold); WHY.props.bag(b, D, { col: c, w: 150, h: 200, kind: 'hard' }); WHY.tf(b, x, 1330, 1); });
      s.suit = hero(s.cab.L.hold, D, { dep: 90 });
      s.ui = G(R); s.line = WHY.path(s.ui, '', { fill: 'none', stroke: BR.amber, 'stroke-width': 6, 'stroke-dasharray': '16 12' });
      s.cYou = WHY.info.chip(s.ui, SC.TX.you[ctx.lang], { lang: ctx.lang }); s.cSuit = WHY.info.chip(s.ui, SC.TX.ysuit[ctx.lang], { lang: ctx.lang });
      s.fin = WHY.look.finish(R, D, st, 'A');
      return s;
    },
    update(ctx, s, T, lt) {
      const sx = s.seatX[2] + 40, seatY = 980 - 128 * 1.25;
      const walk = M.p(T, K.seat - .6, K.seat + .15, M.smooth), sit = M.p(T, K.seat + .1, K.seat + .75, M.ease);
      const x = M.lerp(sx - 520, sx, walk);
      if (sit <= 0) { s.trav.place(x, 980, .9, 1); s.trav.pose({ walk: T * 6, stride: .8 * (1 - walk * .3), headA: -2, blink: WHY.rig.blink(T, 5) }); }
      else { s.trav.place(sx, M.lerp(980, seatY + 192 * .9, sit), .9, 1); s.trav.pose({ free: sit > .5, crouch: 190 * sit, legF: [84 * sit, 92 * sit], legB: [80 * sit, 90 * sit], lean: -6 * sit, armF: [M.lerp(6, 8, sit), M.lerp(12, 78, sit)], headA: -2 + 8 * M.p(T, K.beneath - .3, K.beneath + .3), smile: sit > .9 ? 1 : 0, breathe: T * 2, blink: WHY.rig.blink(T, 5) }); }
      s.pax.forEach((p, i) => p.pose({ free: true, crouch: 190, legF: [84, 92], legB: [80, 90], lean: -6, armF: [8, 78], headA: -2 + Math.sin(T + i) * 2, breathe: T * 2 + i, blink: WHY.rig.blink(T, i + 11) }));
      const hk = M.p(T, K.yourS - .2, K.beneath - .1, M.ease);
      const holdX = M.lerp(1500, sx - 20, hk);
      WHY.tf(s.suit.g, holdX, 1330, .5, 0);
      const down = M.p(T, K.yourS - .5, K.yourS + .5, M.ease);
      s.cam.set({ x: M.lerp(sx + 60, 560, down), y: M.lerp(700, 980, down), zoom: M.lerp(1.35, 1.0, down) }).handheld(T, .5);
      const a = s.cam.toScreen(sx + 30, seatY - 260), b = s.cam.toScreen(holdX + 10, 1330 - 230);
      const lk = M.p(T, K.beneath - .15, K.beneath + .35);
      s.line.setAttribute('d', `M${a[0]},${a[1] + 40} L${b[0]},${M.lerp(a[1] + 40, b[1], lk)}`); WHY.op(s.line, lk > 0 ? 1 : 0); s.line.setAttribute('stroke-dashoffset', (-T * 30).toFixed(1));
      WHY.info.pop(s.cYou, a[0], a[1] - 30, T, K.beneath - .2); WHY.info.pop(s.cSuit, b[0] + 190, b[1] + 150, T, K.beneath + .15);
      s.fin.update(T);
    }
  });

  /* ---------------- 12 · when you land (night) ---------------- */
  SC.sLand = K => ({
    name: '12 · Landing', style: 'A', start: K.l9 - .15, end: K.unload - .4,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D); const far = cam.layer(2.5), mid = cam.layer(1);
      s.ap = WHY.env.apron(far, D, st, { night: true, horizon: 1150 });
      E('rect', { x: -1200, y: 1300, width: 3600, height: 900, fill: D.lin([[0, '#20252D'], [1, '#14171C']]) }, mid);
      s.rl = G(mid); s.lights = []; for (let i = 0; i < 26; i++) s.lights.push(E('circle', { r: 7, fill: i % 2 ? '#FFFFFF' : '#FFD27A', filter: D.glow(6, '#FFE6B0', 1) }, s.rl));
      s.mark = []; for (let i = 0; i < 12; i++) s.mark.push(E('rect', { y: 1400, width: 160, height: 12, fill: '#E9ECEF', opacity: .6 }, mid));
      s.planeG = G(mid); s.plane = WHY.props.aircraft(s.planeG, D, { night: true, gear: true });
      s.puff = G(mid); for (let i = 0; i < 6; i++) E('circle', { cx: i * 30 - 60, cy: -i * 4, r: 30 + i * 8, fill: '#C9CFD6', opacity: .5 }, s.puff);
      s.fin = WHY.look.finish(R, D, st, { vignette: .6, grain: .07, grade: '#3E6BFF', gradeK: .06 });
      return s;
    },
    update(ctx, s, T, lt) {
      const td = K.land + .25, sp = 900;
      s.lights.forEach((l, i) => { const x = ((i * 160 - T * sp) % 4160 + 4160) % 4160 - 1200; WHY.attr(l, { cx: x, cy: 1320 }); });
      s.mark.forEach((m, i) => m.setAttribute('x', (((i * 360 - T * sp) % 4320 + 4320) % 4320 - 1200).toFixed(1)));
      const dk = M.p(T, K.l9 - .15, td, M.out), y = M.lerp(950, 1320, dk), pitch = M.lerp(-6, 0, M.p(T, td - .2, td + .5));
      WHY.tf(s.planeG, 560, y + Math.sin(T * 7) * (dk < 1 ? 2 : 0), .78, pitch);
      s.plane.update(T); s.ap.update(T);
      const pk = M.p(T, td, td + .9); WHY.tf(s.puff, 540 - 36 - pk * 260, 1316, .6 + pk); WHY.op(s.puff, T > td ? (1 - pk) * .9 : 0);
      s.cam.set({ x: 560, y: M.lerp(980, 1160, dk), zoom: 1.12 }).handheld(T, dk < 1 ? .8 : 1.2);
      s.fin.update(T);
    }
  });

  /* ---------------- 13 · unloaded, scanned once more (night apron) ---------------- */
  SC.sUnload = K => ({
    name: '13 · Unloaded and scanned', style: 'A', start: K.unload - .4, end: K.belt - .5,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D); const far = cam.layer(2.5), mid = cam.layer(1);
      s.ap = WHY.env.apron(far, D, st, { night: true, horizon: 1050 });
      E('rect', { x: -1400, y: 1250, width: 3900, height: 1000, fill: D.lin([[0, '#262B33'], [1, '#191C22']]) }, mid);
      E('ellipse', { cx: 600, cy: 1500, rx: 700, ry: 160, fill: D.rad([[0, '#FFE2A8', .35], [1, '#FFE2A8', 0]]), style: 'mix-blend-mode:screen' }, mid);
      s.plane = WHY.props.aircraft(mid, D, { night: true, hold: true }); WHY.tf(s.plane.g, 960, 1320, .95);
      s.loader = WHY.props.beltLoader(mid, D, { len: 560, ang: -22 }); WHY.tf(s.loader.g, 1272 - 560 * Math.cos(M.rad(-22)) + 40 - 0, 1430, 1);
      s.loaderX = 1272 - 560 * Math.cos(M.rad(-22)) + 40; s.loaderY = 1430;
      s.others = []; for (let i = 0; i < 2; i++) { const b = G(mid); WHY.props.bag(b, D, { col: ['#3A4150', '#2F5E7A'][i], w: 120, h: 150, kind: 'hard', dep: 30 }); s.others.push(b); }
      s.suit = hero(mid, D, { dep: 90 });
      s.hand = WHY.rig.person(mid, D, WHY.rig.CAST.handler, { x: 360, y: 1640, s: 1.05, dir: 1 });
      s.gunG = G(mid); WHY.props.scanGun(s.gunG, D); s.beam = beam(mid);
      s.chip = WHY.info.chip(R, SC.TX.scanArr[ctx.lang], { lang: ctx.lang });
      s.fin = WHY.look.finish(R, D, st, { vignette: .6, grain: .07, grade: '#3E6BFF', gradeK: .05 });
      return s;
    },
    update(ctx, s, T, lt) {
      s.loader.update(T, -1); s.plane.update(T); s.ap.update(T);
      const lp = s.loader, ox = s.loaderX, oy = s.loaderY;
      const down = M.p(T, K.unload - .4, K.scanned - .3, M.smooth); const q = lp.surf(M.lerp(.95, .02, down));
      const bx = ox + q[0], by = oy + q[1];
      WHY.tf(s.suit.g, bx, by, .36, -22 * (1 - M.p(T, K.scanned - .4, K.scanned - .2)));
      s.others.forEach((b, i) => { const qq = lp.surf(((M.lerp(.95, .02, down) + .3 + i * .3) % 1)); WHY.tf(b, ox + qq[0], oy + qq[1], .8, -22); });
      const tag = [bx + .36 * s.suit.tagAnchor[0], by + .36 * (s.suit.tagAnchor[1] + 40)];
      s.hand.pose({ reachF: s.hand.local(tag[0] - 110, tag[1] + 10), handF: 'grip', lean: 6, headA: 4, look: .4, breathe: T * 2, blink: WHY.rig.blink(T, 8) });
      const hf = s.hand.hand('F'); WHY.tf(s.gunG, hf[0] - 6, hf[1] - 6, 1.1);
      setBeam(s.beam, [hf[0] + 58, hf[1] - 6], tag, M.win(T, K.scanned - .2, K.scanned - .05, K.scanned + .45, K.scanned + .6));
      WHY.info.pop(s.chip, 540, 420, T, K.scanned + .1);
      s.cam.set({ x: M.lerp(760, 600, M.p(lt, 0, 1.5)), y: 1330, zoom: 1.12 }).handheld(T, .6);
      s.fin.update(T);
    }
  });

  /* ---------------- 14 · sent to the belt for your flight (arrivals carousel) ---------------- */
  SC.sBelt = K => ({
    name: '14 · Belt for your flight', style: 'A', start: K.belt - .5, end: K.l10 - .15,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D); const L = cam.layer(1);
      s.car = WHY.env.carousel(L, D, st, {});
      s.bags = []; const cols = ['#3A4150', '#6E2F3B', '#2F5E7A', '#5E5A3A', '#444B56', '#4B3E6E'];
      for (let i = 0; i < 6; i++) { const b = G(s.car.L.backBags); WHY.props.bag(b, D, { col: cols[i], w: 150, h: 120, kind: i % 2 ? 'soft' : 'hard', dep: 40 }); s.bags.push({ b, u0: i / 7 }); }
      s.suit = hero(s.car.L.backBags, D, { dep: 90 });
      [[30, 'crowdA', 1], [170, 'crowdB', 1], [920, 'crowdD', -1], [1060, 'traveller', -1]].forEach(([x, k, d], i) => WHY.rig.person(s.car.L.people, D, WHY.rig.CAST[k], { x, y: 1760 + (i % 2) * 40, s: .9, dir: d }).pose({ armF: [10, 20], headA: -6 }));
      s.fin = WHY.look.finish(R, D, st, 'A');
      return s;
    },
    update(ctx, s, T, lt) {
      s.car.update(T);
      s.bags.forEach(o => { const p = s.car.bagAt((o.u0 + T * .03) % 1); (p.front ? s.car.L.frontBags : s.car.L.backBags).appendChild(o.b); WHY.tf(o.b, p.x, p.y, p.s * .8); });
      const drop = M.p(T, K.belt - .5, K.belt + .3, M.ease);
      const ex = [540, 900], p = s.car.bagAt(.75 + M.p(T, K.belt + .2, K.l10, M.smooth) * .08);
      const x = M.lerp(ex[0], p.x, drop), y = M.lerp(ex[1], p.y, drop) - Math.sin(drop * Math.PI) * 30;
      WHY.tf(s.suit.g, x, y, .44 * (drop > .5 ? p.s : 1));
      s.cam.set({ x: 540, y: M.lerp(980, 1060, lt / 2), zoom: 1.0 + lt * .02 }).handheld(T, .5);
      s.fin.update(T);
    }
  });
})();
