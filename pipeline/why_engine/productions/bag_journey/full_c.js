/* Bag journey — full video, part C: statistic (C), search (C), reunion (A), two boarding passes (C), closing walk-away (A); assembly + cues. */
(function () {
  const { E, G, M, C, T } = WHY, BR = WHY.BRAND, SC = window.BAGSC;
  const SUIT = window.BAG_SUIT || '#E39A2D', NUM = '0345812976', ROUTE = 'DEL → DXB';
  const hero = (par, D, o = {}) => WHY.props.suitcase(par, D, Object.assign({ col: SUIT, w: 300, h: 440, dep: 120, tag: { number: NUM, route: ROUTE } }, o));
  const txt = (par, x, y, s, lang, size, fill, mono) => T(par, x, y, s, { 'font-family': mono ? (lang === 'te' ? BR.fonts.te : BR.fonts.mono) : WHY.info.font(lang), 'font-weight': lang === 'te' ? 900 : (mono ? 700 : 400), 'font-size': size, fill });

  /* ---------------- 15 · the surprise: fewer than 5 in 1,000 ---------------- */
  SC.sStat = K => ({
    name: '15 · Fewer than 5 in 1,000', style: 'C', start: K.l10 - .15, end: K.l11 + .4,
    build(ctx, R) {
      const { D, st } = ctx, s = {}, lang = ctx.lang; s.ink = WHY.info.inkPanel(R, D, st);
      s.top = [0, 1, 2].map(i => txt(R, 540, 190, SC.TX.stTop[lang][i], lang, lang === 'te' ? 40 : 38, '#CFCABF', true)); s.topW = s.top.map(t => t.getComputedTextLength());
      s.dots = []; const amb = new Set([47, 262, 518, 733, 951]);
      for (let r = 0; r < 25; r++) for (let c = 0; c < 40; c++) { const i = r * 40 + c; s.dots.push({ d: E('circle', { cx: 130 + c * 21, cy: 260 + r * 21, r: 4, fill: '#8F8A80', opacity: 0 }, R), a: amb.has(i), i }); }
      s.big = txt(R, 540, 975, SC.TX.stBig[lang], lang, lang === 'te' ? 116 : 112, BR.amber);
      s.mid = txt(R, 540, 1070, SC.TX.stMid[lang], lang, lang === 'te' ? 54 : 56, BR.cream);
      s.low = [0, 1, 2].map(i => txt(R, 0, 1150, SC.TX.stLow[lang][i], lang, lang === 'te' ? 44 : 40, '#D6D1C6', true)); s.lowW = s.low.map(t => t.getComputedTextLength());
      s.src = G(R); E('rect', { x: 150, y: 1210, width: 780, height: 62, rx: 31, fill: '#222', stroke: '#555', 'stroke-width': 2 }, s.src); txt(s.src, 540, 1251, SC.TX.source[lang], lang, lang === 'te' ? 28 : 26, '#DDD8CC', true);
      s.fin = WHY.look.finish(R, D, st, 'C');
      return s;
    },
    update(ctx, s, T, lt) {
      s.ink.update(T);
      /* top line builds word by word: 2025 · WORLDWIDE · ON AVERAGE */
      const parts = [K.year, K.world, K.avg], sep = ' · ', lens = s.topW, dot = 26, tot = lens.reduce((a, b) => a + b, 0) + dot * 2 * 2;
      let x = 540 - tot / 2; s.top.forEach((t, i) => { t.setAttribute('text-anchor', 'start'); t.setAttribute('x', x.toFixed(1)); WHY.op(t, M.p(T, parts[i] - .1, parts[i] + .2)); x += lens[i] + dot * 2; });
      const n = 1000 * M.p(T, K.l10 - .1, K.l10 + 1.6, M.smooth), ka = M.p(T, K.fewer - .5, K.fewer - .1);
      s.dots.forEach(o => { WHY.op(o.d, o.i < n ? 1 : 0); if (o.a) { o.d.setAttribute('fill', ka > 0 ? BR.amber : '#8F8A80'); o.d.setAttribute('r', (4 + 8 * ka * (1 + .15 * Math.sin(T * 5 + o.i))).toFixed(2)); } });
      [[s.big, K.fewer], [s.mid, K.thou]].forEach(([e, t0]) => { const p = M.p(T, t0 - .05, t0 + .4); WHY.op(e, p); e.setAttribute('transform', `translate(0,${((1 - p) * 40).toFixed(1)})`); });
      const lw = s.lowW, lt0 = lw.reduce((a, b) => a + b, 0) + 70 * 2; let lx = 540 - lt0 / 2;
      [K.delayed, K.damaged, K.lost].forEach((t0, i) => { const t = s.low[i]; t.setAttribute('text-anchor', 'start'); t.setAttribute('x', lx.toFixed(1)); WHY.op(t, M.p(T, t0 - .05, t0 + .25)); lx += lw[i] + 70; });
      WHY.op(s.src, M.p(T, K.thou + .5, K.thou + .9));
      s.fin.update(T);
    }
  });

  /* ---------------- 16 · the search begins with the same number ---------------- */
  SC.sSearch = K => ({
    name: '16 · The search', style: 'C', start: K.l11 + .4, end: K.l12 - .15,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; s.ink = WHY.info.inkPanel(R, D, st);
      const r = WHY.rand(12); s.nodes = []; for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2 + r() * .3, d = 330 + r() * 120; s.nodes.push({ x: 540 + Math.cos(a) * d, y: 760 + Math.sin(a) * d * 1.05, l: E('line', { stroke: BR.amber, 'stroke-width': 3, opacity: 0 }, R), c: E('circle', { r: 10, fill: '#5E6A78' }, R), k: r() }); }
      s.rings = [0, 1, 2].map(() => E('circle', { cx: 540, cy: 760, r: 100, fill: 'none', stroke: BR.amber, 'stroke-width': 5 }, R));
      s.ghost = G(R); WHY.props.bag(s.ghost, D, { col: '#5E6A78', w: 120, h: 160, kind: 'hard', dep: 0 });
      s.tg = G(R); s.tag = WHY.props.bagTag(s.tg, D, { size: 'big', number: NUM, route: ROUTE });
      s.chip = WHY.info.chip(R, SC.TX.search[ctx.lang], { lang: ctx.lang });
      s.fin = WHY.look.finish(R, D, st, 'C');
      return s;
    },
    update(ctx, s, T, lt) {
      s.ink.update(T);
      const gk = M.p(T, K.missing - .3, K.missing + .4); WHY.tf(s.ghost, 820, 470 - gk * 30, 1); WHY.op(s.ghost, M.win(T, K.missing - .3, K.missing, K.numW - .4, K.numW) * .7);
      WHY.tf(s.tg, 540, 760 - 640 * .62 * .5 - 60, .62); WHY.op(s.tag.glow, M.p(T, K.numW - .15, K.numW + .2) * (.88 + .1 * Math.sin(T * 8)));
      const on = M.p(T, K.numW, K.numW + .3);
      s.rings.forEach((r, i) => { const p = ((T * .55 + i / 3) % 1); r.setAttribute('r', (140 + p * 420).toFixed(1)); WHY.op(r, on * (1 - p) * .7); });
      s.nodes.forEach((n, i) => { const k = M.p(T, K.search - .2 + n.k * .6, K.search + .2 + n.k * .6); WHY.attr(n.c, { cx: n.x, cy: n.y, fill: k > .5 ? BR.amber : '#5E6A78' }); WHY.attr(n.l, { x1: 540, y1: 760, x2: M.lerp(540, n.x, k), y2: M.lerp(760, n.y, k) }); WHY.op(n.l, k * .7); });
      WHY.info.pop(s.chip, 540, 1230, T, K.search);
      s.fin.update(T);
    }
  });

  /* ---------------- 17 · next time you pick up your suitcase (reunion) ---------------- */
  SC.sReunion = K => ({
    name: '17 · The reunion', style: 'A', start: K.l12 - .15, end: K.flew - .45,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D); const L = cam.layer(1);
      s.car = WHY.env.carousel(L, D, st, { cy: 1300, rx: 760, ry: 230 });
      s.bags = []; const cols = ['#3A4150', '#6E2F3B', '#2F5E7A', '#5E5A3A', '#444B56'];
      for (let i = 0; i < 5; i++) { const b = G(s.car.L.backBags); WHY.props.bag(b, D, { col: cols[i], w: 150, h: 120, kind: i % 2 ? 'soft' : 'hard', dep: 40 }); s.bags.push({ b, u0: .9 + i / 7 }); }
      s.suitG = G(s.car.L.frontBags); s.suit = hero(s.suitG, D, { dep: 0, view: 'side' });
      s.trav = WHY.rig.person(s.car.L.people, D, WHY.rig.CAST.traveller, { x: 860, y: 1800, s: 1.25, dir: -1 });
      [[140, 'crowdD', 1]].forEach(([x, k, d]) => WHY.rig.person(s.car.L.people, D, WHY.rig.CAST[k], { x, y: 1780, s: 1.15, dir: d }).pose({ headA: -6 }));
      s.fin = WHY.look.finish(R, D, st, 'A');
      return s;
    },
    update(ctx, s, T, lt) {
      s.car.update(T);
      s.bags.forEach(o => { const p = s.car.bagAt((o.u0 + T * .03) % 1); (p.front ? s.car.L.frontBags : s.car.L.backBags).appendChild(o.b); WHY.tf(o.b, p.x, p.y, p.s * .8); });
      /* our case rides the front of the belt towards him, he grips and lifts it off */
      const grab = K.pick - .25, liftK = M.p(T, grab + .1, grab + .9, M.ease);
      const ride = M.keys(T, [[K.l12 - .15, .3], [grab, .2]], M.out), p = s.car.bagAt(ride);
      const off = [700, 1790];
      let x = M.lerp(p.x, off[0], liftK), y = M.lerp(p.y, off[1], liftK) - Math.sin(liftK * Math.PI) * 140, sc = M.lerp(.4, .6, liftK);
      WHY.tf(s.suit.g, x, y, sc);
      const handle = [x + sc * s.suit.carry[0], y + sc * s.suit.carry[1]];
      const reachK = M.p(T, grab - .5, grab, M.ease);
      const rest = s.trav.local(860 - 90, 1800 - 1.25 * 330);
      const tgt = s.trav.local(handle[0], handle[1] + 6), r = [M.lerp(rest[0], tgt[0], reachK), M.lerp(rest[1], tgt[1], reachK)];
      s.trav.pose({ reachF: r, handF: reachK > .8 ? 'grip' : 'relaxed', lean: 10 * reachK * (1 - liftK * .6), headA: 10 * reachK + (T > K.remember - .3 ? 8 : 0), look: .6, smile: liftK > .6 ? 1 : 0, breathe: T * 2, blink: WHY.rig.blink(T, 5) });
      s.suit.tagPivot.setAttribute('transform', `translate(${s.suit.tagAnchor[0]},${s.suit.tagAnchor[1]}) rotate(${(Math.sin(T * 3) * 6 * (1 - liftK) + Math.exp(-3 * Math.max(0, T - grab - .9)) * Math.sin((T - grab) * 9) * 12 * liftK).toFixed(2)})`);
      /* push in to the tag on "remember" */
      const pk = M.p(T, K.remember - .3, K.flew - .45, M.ease), tagW = [x + sc * s.suit.tagAnchor[0], y + sc * (s.suit.tagAnchor[1] + 60)];
      s.cam.set({ x: M.lerp(560, tagW[0], pk), y: M.lerp(1300, tagW[1], pk), zoom: M.lerp(1.0, 3.2, pk) }).handheld(T, .6 * (1 - pk));
      s.fin.update(T);
    }
  });

  /* ---------------- 18 · two boarding passes ---------------- */
  SC.sPasses = K => ({
    name: '18 · Two boarding passes', style: 'C', start: K.flew - .45, end: K.cl,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; s.ink = WHY.info.inkPanel(R, D, st);
      s.bpG = G(R); s.bp = WHY.props.boardingPass(s.bpG, D, {}); s.cBp = WHY.info.chip(R, SC.TX.bp[ctx.lang], { lang: ctx.lang });
      s.tgG = G(R); s.tag = WHY.props.bagTag(s.tgG, D, { size: 'big', number: NUM, route: ROUTE });
      s.link = WHY.path(R, '', { fill: 'none', stroke: BR.amber, 'stroke-width': 8, 'stroke-linecap': 'round' });
      s.cBt = WHY.info.chip(R, SC.TX.bt[ctx.lang], { lang: ctx.lang, bg: BR.amber, fg: BR.ink, bar: false, maxW: 1000 });
      s.fin = WHY.look.finish(R, D, st, 'C');
      return s;
    },
    update(ctx, s, T, lt) {
      s.ink.update(T);
      const bk = M.out(M.p(T, K.flew - .35, K.flew + .2)); WHY.tf(s.bpG, M.lerp(-1000, 80, bk), 260 + 6 * Math.sin(T * 1.6), 1); WHY.op(s.bpG, bk > 0 ? 1 : 0);
      WHY.info.pop(s.cBp, 540, 200, T, K.flew + .15);
      const tk = M.out(M.p(T, K.sticker - .35, K.sticker + .2)); WHY.tf(s.tgG, M.lerp(1500, 540, tk), 660 + 6 * Math.sin(T * 1.6 + 1.5), .82); WHY.op(s.tgG, tk > 0 ? 1 : 0);
      const lk = M.p(T, K.bp - .2, K.bp + .25); s.link.setAttribute('d', `M540,590 L540,${M.lerp(590, 660, lk)}`); WHY.op(s.link, lk > 0 ? 1 : 0);
      WHY.op(s.tag.glow, M.p(T, K.bp, K.bp + .4) * .9);
      WHY.info.pop(s.cBt, 540, 1290, T, K.bp - .1);
      s.fin.update(T);
    }
  });

  /* ---------------- 19 · closing: walking out with the suitcase (CTA added in the final edit) ---------------- */
  SC.sClose = K => ({
    name: '19 · Walking out', style: 'A', start: K.cl, end: 999,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D); const bg = cam.layer(1.8, { blur: true, k: 6, max: 5 }), L = cam.layer(1);
      E('rect', { x: -800, y: -600, width: 2700, height: 3200, fill: D.lin([[0, '#C9CFD6'], [.4, '#ECEDEF'], [1, '#BDB6A8']]) }, bg);
      E('rect', { x: 600, y: 200, width: 520, height: 680, rx: 6, fill: D.lin([[0, '#FFF6E0'], [1, '#FFE2B0']]) }, bg); for (let k = 0; k < 4; k++) E('rect', { x: 600 + k * 130, y: 200, width: 10, height: 680, fill: '#8E979F' }, bg);
      E('rect', { x: 560, y: 120, width: 600, height: 70, rx: 8, fill: '#1E4E5C' }, bg);
      [[100, 'crowdA', 1], [380, 'crowdB', -1]].forEach(([x, k, d]) => WHY.rig.person(bg, D, WHY.rig.CAST[k], { x, y: 880, s: .6, dir: d, lod: 'lite' }).pose({}));
      E('rect', { x: -800, y: 880, width: 2700, height: 1600, fill: D.lin([[0, '#C2BBAE'], [1, '#8F887B']]) }, L);
      E('rect', { x: 600, y: 882, width: 520, height: 500, fill: D.lin([[0, '#FFF1D6', .4], [1, '#FFF1D6', 0]]) }, L);
      s.sh = WHY.look.shadow(L, D, 0, 0, 160, 16, .3);
      s.suitG = G(L); s.suit = hero(s.suitG, D, { dep: 0, view: 'side', handle: 230 });
      s.trav = WHY.rig.person(L, D, WHY.rig.CAST.traveller, { x: 0, y: 880, s: .78, dir: 1 });
      s.fin = WHY.look.finish(R, D, st, 'A');
      return s;
    },
    update(ctx, s, T, lt) {
      const x = 200 + lt * 120;
      s.trav.place(x, 880, .78, 1);
      const sc = .5, tilt = 22, r = M.rad(tilt);
      const hp = s.trav.hand('B'), ht = s.suit.handleTop;
      const hx = sc * (ht[0] * Math.cos(r) - ht[1] * Math.sin(r)), hy = sc * (ht[0] * Math.sin(r) + ht[1] * Math.cos(r));
      const gx = x - 175, gy = 880;
      s.trav.pose({ walk: lt * 6, stride: .8, reachB: s.trav.local(gx + hx, gy + hy), handB: 'grip', headA: -2, smile: 1, blink: WHY.rig.blink(T, 4) });
      WHY.tf(s.suitG, gx, gy, sc, tilt); WHY.tf(s.sh, x - 40, 884);
      s.cam.set({ x: 560 + lt * 60, y: 900, zoom: 1.0 }).handheld(T, .5);
      s.fin.update(T);
    }
  });

  /* ---------------- assembly ---------------- */
  window.BAG_FULL_PRODUCTION = {
    id: 'bag_journey_full', title: 'Full video', stage: '9x16', langs: ['en', 'te'],
    data: window.BAG_DATA, audio: { en: 'audio/full_en.mp3', te: 'audio/full_te.mp3' },
    window: { en: [0, window.BAG_DATA.en.end], te: [0, window.BAG_DATA.te.end] },
    scenes(lang, ctx) {
      const KO = SC.openingKeys(ctx), KS = SC.sortingKeys(ctx), K = SC.fullKeys(ctx);
      const tag = SC.sTag(KO); tag.end = K.but - .15;
      const sort = SC.sSort(KS); sort.start = K.l7 - .3;
      return [SC.sHand(KO), SC.sHall(KO), SC.sTunnel(KO), tag, SC.sCT(K), SC.sOfficer(K), SC.sOwner(K), SC.sHighway(K), sort,
        SC.sHandler(K), SC.sApron(K), SC.sCabin(K), SC.sLand(K), SC.sUnload(K), SC.sBelt(K), SC.sStat(K), SC.sSearch(K), SC.sReunion(K), SC.sPasses(K), SC.sClose(K)];
    },
    cues(lang, ctx) {
      const K = SC.fullKeys(ctx), KO = SC.openingKeys(ctx), KS = SC.sortingKeys(ctx);
      const op = SC.openingCues ? SC.openingCues(ctx) : [], so = SC.sortingCues ? SC.sortingCues(ctx) : [];
      return op.concat(so).concat([
        { sfx: 'tick', at: K.but - 1.4, gain: .4 }, { sfx: 'tick', at: K.but - .6, gain: .4 },
        { sfx: 'woosh_air', at: K.but - .5, gain: .28 },
        { sfx: 'conveyor_belt_loop', at: K.but - .15, dur: K.odd - K.but, gain: .22, fadeIn: .3, fadeOut: .4 },
        { sfx: 'ct_scanner_spin', at: K.l4 - .1, gain: .55 }, { sfx: 'ct_scanner_spin_alt', at: K.l4 + 3.4, gain: .35 },
        { sfx: 'ui_pop', at: K.img - .1, gain: .25 }, { sfx: 'tick', at: K.expl + .4, gain: .35 }, { sfx: 'tick', at: K.expl + .8, gain: .35 }, { sfx: 'ui_bell', at: K.expl + 1.4, gain: .25 },
        { sfx: 'mouse_click', at: K.odd + .4, gain: .35 }, { sfx: 'ui_pop', at: K.officer - .05, gain: .22 },
        { sfx: 'paper_slide', at: K.owner - .1, gain: .3 },
        { sfx: 'amb_sorting_hall', at: K.l5 - .1, dur: K.l7 - K.l5, gain: .2, fadeIn: .4, fadeOut: .4 },
        { sfx: 'riser', at: K.turn - 1.6, gain: .14 }, { sfx: 'ui_pop', at: K.turn + .1, gain: .25 },
        { sfx: 'woosh_air', at: K.l6 - .3, gain: .25 }, { sfx: 'ticker_run', at: K.l6 + .2, dur: K.six - K.l6 + .2, gain: .18, fadeOut: .2 }, { sfx: 'sub_knock', at: K.six + .45, gain: .5 },
        { sfx: 'amb_sorting_hall_alt', at: K.l8 - .15, dur: K.drive - K.l8, gain: .18, fadeOut: .3 },
        { sfx: 'tag_scan_beep', at: K.scanW, gain: .55 }, { sfx: 'bag_onto_belt', at: K.drive - .25, gain: .6, align: 'hit' },
        { sfx: 'amb_apron_jet', at: K.drive - .15, dur: K.seat - K.drive + .2, gain: .3, fadeIn: .2, fadeOut: .4 },
        { sfx: 'conveyor_belt_loop_alt', at: K.drive + .6, dur: 1.4, gain: .2, fadeIn: .2, fadeOut: .3 },
        { sfx: 'airport_pa_chime', at: K.seat - .4, gain: .18 }, { sfx: 'bag_onto_belt_alt', at: K.beneath - .1, gain: .4, align: 'hit' }, { sfx: 'ui_pop', at: K.beneath + .15, gain: .2 },
        { sfx: 'amb_apron_jet_alt', at: K.l9 - .15, dur: K.belt - K.l9, gain: .3, fadeIn: .3, fadeOut: .5 },
        { sfx: 'woosh_deep', at: K.land - .4, gain: .3 }, { sfx: 'sub_knock', at: K.land + .25, gain: .45 },
        { sfx: 'tag_scan_beep_alt', at: K.scanned, gain: .55 },
        { sfx: 'carousel_loop', at: K.belt - .5, dur: K.l10 - K.belt + .6, gain: .32, fadeIn: .2, fadeOut: .4 }, { sfx: 'bag_onto_belt', at: K.belt + .3, gain: .45, align: 'hit' },
        { sfx: 'woosh_air', at: K.l10 - .4, gain: .2 }, { sfx: 'ui_pop', at: K.year, gain: .18 }, { sfx: 'sub_knock', at: K.fewer, gain: .5 },
        { sfx: 'riser', at: K.numW - 1.0, gain: .12 }, { sfx: 'sparkle_soft', at: K.search, gain: .25 }, { sfx: 'ui_pop', at: K.search + .05, gain: .2 },
        { sfx: 'carousel_loop_alt', at: K.l12 - .15, dur: K.flew - K.l12, gain: .3, fadeIn: .3, fadeOut: .4 }, { sfx: 'amb_airport_terminal_alt', at: K.l12 - .15, dur: K.flew - K.l12, gain: .14, fadeOut: .4 },
        { sfx: 'bag_onto_belt', at: K.pick + .65, gain: .5, align: 'hit' },
        { sfx: 'paper_slide', at: K.flew - .3, gain: .3 }, { sfx: 'paper_slide', at: K.sticker - .3, gain: .3 }, { sfx: 'ui_pop', at: K.bp, gain: .25 },
        { sfx: 'amb_airport_terminal', at: K.cl, dur: K.end - K.cl, gain: .12, fadeIn: .3, fadeOut: .8 }, { sfx: 'footsteps_soft_indoor', at: K.cl, dur: K.end - K.cl, gain: .18, fadeOut: .6 }
      ]);
    }
  };
})();
