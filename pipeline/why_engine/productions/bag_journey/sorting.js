/* Bag journey — sorting-machine sequence (line 7): tag read → tray tilts → suitcase down its chute,
   the bag right behind it carries on to another flight. Isometric 2.5D, one continuous camera. */
(function () {
  const { E, G, M, C, T } = WHY, BR = WHY.BRAND;
  const TXT = { read: { en: 'TAG READ', te: 'ట్యాగ్ రీడ్' }, yours: { en: 'YOUR FLIGHT', te: 'మీ ఫ్లైట్' }, other: { en: 'ANOTHER FLIGHT', te: 'వేరే ఫ్లైట్' } };
  const SUIT = '#E39A2D', NUM = '0345812976';
  function keys(ctx) {
    const en = ctx.lang === 'en', f = p => ctx.find(p, 45);
    return {
      l7: ctx.line(6).words[0][1],
      reads: en ? f(w => w === 'reads') : f(w => w === 'ట్యాగ్'),
      tag: en ? f(w => w.startsWith('tag')) : f(w => w.startsWith('చదువుతుంది')),
      tray: en ? f(w => w === 'tray') : f(w => w === 'ట్రే'),
      tilt: ctx.ev.tilt, turns: en ? f(w => w === 'turns') : f(w => w === 'వైపు'),
      behind: en ? f(w => w === 'behind') : f(w => w === 'వెనకే'), another: ctx.ev.another
    };
  }
  const CH = 600, SPEED = 300, PITCH = 270;

  /* suitcase lying on its back, as an iso box with handle + tag on top */
  function drawSuit(par, iso, cx, cy, cz, rot, pivot, col, hero) {
    const g = G(par);
    const box = WHY.mech.isoBox(g, iso, [cx, cy, cz], [176, 122, 64], rot, col, { pivot });
    const top = box._top; /* 4 world points of the top face */
    const at = (u, v, h = 0) => { const a = top[0], b = top[1], d = top[3]; const r = M.rad(rot), up = [0, -Math.sin(r), Math.cos(r)]; return iso.P(a[0] + (b[0] - a[0]) * u + (d[0] - a[0]) * v + up[0] * h, a[1] + (b[1] - a[1]) * u + (d[1] - a[1]) * v + up[1] * h, a[2] + (b[2] - a[2]) * u + (d[2] - a[2]) * v + up[2] * h); };
    /* ribs */
    for (let k = 1; k < 5; k++) { const p0 = at(k / 5, .08), p1 = at(k / 5, .92); E('line', { x1: p0[0], y1: p0[1], x2: p1[0], y2: p1[1], stroke: C.shade(col, .8), 'stroke-width': 4 }, g); }
    const h0 = at(.32, .5, 2), h1 = at(.68, .5, 2), hm = at(.5, .5, 16);
    WHY.path(g, `M${h0[0]},${h0[1]}Q${hm[0]},${hm[1]} ${h1[0]},${h1[1]}`, { fill: 'none', stroke: '#1b1b1b', 'stroke-width': 7, 'stroke-linecap': 'round' });
    let tagPt = null;
    if (hero !== undefined) {
      const t0 = at(.62, .5, 4), t1 = at(.86, .5, 4), t2 = at(.86, .5, 52), t3 = at(.62, .5, 52);
      WHY.poly(g, [t0, t1, t2, t3], { fill: '#F4F1EA', stroke: '#bdb6a8', 'stroke-width': 1 });
      for (let k = 0; k < 9; k++) { const u = .64 + k * .022, p0 = at(u, .5, 22), p1 = at(u, .5, 46); E('line', { x1: p0[0], y1: p0[1], x2: p1[0], y2: p1[1], stroke: '#151515', 'stroke-width': k % 3 ? 1.6 : 3 }, g); }
      const b0 = at(.62, .5, 52), b1 = at(.86, .5, 52), b2 = at(.86, .5, 58), b3 = at(.62, .5, 58); WHY.poly(g, [b0, b1, b2, b3], { fill: '#1B2433' });
      tagPt = at(.74, .5, 34);
    }
    g._tag = tagPt; return g;
  }

  const sSort = K => ({
    name: '1 · Read, tilt, route', start: K.l7 - .45, end: 999,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D);
      const bg = cam.layer(1.7, { blur: true, k: 8, max: 6 }), L = cam.layer(1), fg = cam.layer(.6, { blur: true, k: 9, max: 12 });
      s.iso = new WHY.Iso(129, 718, 1, 30); const iso = s.iso;
      /* hall: deep blue-grey, steel girders, background conveyors, hanging lights */
      E('rect', { x: -1200, y: -1400, width: 3500, height: 4800, fill: D.lin([[0, '#2A3340'], [.5, '#46505C'], [1, '#2E353E']]) }, bg);
      const bi = new WHY.Iso(-200, 300, .7, 30);
      for (let k = 0; k < 7; k++) { WHY.mech.isoBox(bg, bi, [k * 520 - 600, -900, 0], [40, 40, 1300], 0, '#3A434E'); }
      WHY.mech.isoBox(bg, bi, [600, -900, 1260], [4200, 40, 40], 0, '#46505B');
      [[-700, 520, '#3d4651'], [-400, 880, '#38414b'], [-1100, 300, '#424b56']].forEach(([y, z, c]) => { WHY.mech.isoBox(bg, bi, [700, y, z], [4400, 120, 30], 0, c); for (let x = -1200; x < 2600; x += 330) WHY.mech.isoBox(bg, bi, [x, y + 20, z + 30], [120, 80, 70], 0, ['#6d4a3a', '#3e5a6e', '#5a5a3e', '#555c66'][Math.abs(x / 330) % 4 | 0]); });
      for (let k = 0; k < 6; k++) { const p = bi.P(k * 600 - 500, -300, 1500); E('ellipse', { cx: p[0], cy: p[1] + 300, rx: 240, ry: 420, fill: D.rad([[0, '#FFE7BD', .22], [1, '#FFE7BD', 0]]), style: 'mix-blend-mode:screen' }, bg); E('rect', { x: p[0] - 50, y: p[1] - 8, width: 100, height: 16, rx: 6, fill: '#FFF2D8' }, bg); }
      /* floor */
      iso.quad(L, [[-1800, -900, 0], [3200, -900, 0], [3200, 1500, 0], [-1800, 1500, 0]], { fill: D.lin([[0, '#3A414A'], [1, '#2B3138']]) });
      for (let x = -1800; x < 3200; x += 400) { const a = iso.P(x, -900, 0), b = iso.P(x, 1500, 0); E('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#000', 'stroke-opacity': .12, 'stroke-width': 2 }, L); }
      iso.quad(L, [[-1800, 820, 1], [3200, 820, 1], [3200, 860, 1], [-1800, 860, 1]], { fill: '#C9A227', opacity: .7 });
      /* second sorter line in the background (same component, shifted 650 units back) */
      s.iso2 = new WHY.Iso(129 + 650 * .866, 718 - 650 * .5, 1, 30);
      s.sorter2 = WHY.mech.tiltSorter(G(L, { opacity: .8 }), D, s.iso2, { x0: -2000, x1: -2000 + 16 * PITCH, z: 260, pitch: PITCH, speed: 380 });
      [[-200, 700], [700, 300], [1500, 900]].forEach(([x, y]) => { const p = iso.P(x, y, 0); WHY.look.pool(L, D, p[0], p[1], 420, 200, '#FFE7BD', .22); });
      s.archBack = G(L);
      s.sorter = WHY.mech.tiltSorter(L, D, iso, { x0: -1400, x1: -1400 + 13 * PITCH, z: 210, trayW: 230, trayD: 250, pitch: PITCH, speed: SPEED, chuteLen: 540, chuteDrop: 140, chutes: [{ x: CH, w: 300 }, { x: CH + 1080, w: 300 }], phase: 0 });
      /* phase so carrier 6 is exactly at the chute when the tray tilts */
      const Lp = 13 * PITCH, tl = K.tilt - (K.l7 - .45);
      s.sorter.S.phase = (((CH - s.sorter.S.x0 - 8 * PITCH - tl * SPEED) % Lp) + Lp) % Lp;
      s.behindI = 8 - Math.max(1, Math.round((K.behind - .15 - K.tilt) / (PITCH / SPEED)));
      s.archFront = G(L);
      s.archX = CH - (K.tilt - K.tag - .1) * SPEED;
      s.arch = WHY.mech.scanArch(s.archBack, D, iso, { x: s.archX, y0: -150, y1: 150, z: 210, H: 300, front: s.archFront });
      s.ui = G(R);
      s.lr = WHY.info.leader(s.ui); s.cRead = WHY.info.chip(s.ui, TXT.read[ctx.lang], { lang: ctx.lang });
      s.arY = WHY.path(s.ui, '', { fill: 'none', stroke: BR.amber, 'stroke-width': 12, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
      s.arO = WHY.path(s.ui, '', { fill: 'none', stroke: BR.cream, 'stroke-width': 14, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
      s.lo = WHY.info.leader(s.ui, BR.cream);
      s.ly = WHY.info.leader(s.ui); s.cYours = WHY.info.chip(s.ui, TXT.yours[ctx.lang], { lang: ctx.lang });
      s.cOther = WHY.info.chip(s.ui, TXT.other[ctx.lang], { lang: ctx.lang, accent: BR.cream });
      /* foreground: blurred girder + cable */
      E('rect', { x: -60, y: -200, width: 120, height: 2400, fill: '#20262d' }, fg); WHY.path(fg, 'M-100,1650 Q500,1520 1200,1780', { fill: 'none', stroke: '#15191e', 'stroke-width': 30 });
      s.fin = WHY.look.finish(R, D, st, { vignette: .55, grain: .07 });
      return s;
    },
    update(ctx, s, T, lt) {
      const iso = s.iso, S = s.sorter.S, slideT0 = K.tilt + .22, slideD = .85;
      const ourI = 8, behindI = s.behindI, aheadI = 9, t0 = K.l7 - .45;
      const slide = t => M.clamp((t - slideT0) / slideD);
      let tagScreen = null, ourPos = null;
      const items = [
        { i: ourI, tilt: { t: K.tilt - t0, slide: tt => (tt + t0 >= slideT0 ? slide(tt + t0) : -1) }, draw(par, cx, tilt, sl) {
          const zt = S.z - 24 + 7;
          let g;
          if (sl === null || sl < 0) g = drawSuit(par, iso, cx, 0, zt, -tilt, [cx, 0, S.z - 24], SUIT, true);
          else { /* slide down the chute, then ride the collection belt */
            const k = M.in(Math.min(sl, 1)); const ch = S.chutes[0];
            const y = M.lerp(40, ch._y1 - 40, k), z = M.lerp(ch._zT + 8, ch._zB + 8, k);
            const after = Math.max(0, T - (slideT0 + slideD)); const yb = y + (sl >= 1 ? Math.min(after * 260, 110) : 0), zb = sl >= 1 ? M.lerp(z, ch._zB - 4, Math.min(after * 3, 1)) : z;
            const xb = cx = CH + (sl >= 1 ? after * 120 : 0);
            g = drawSuit(par, iso, xb, yb, zb, sl >= 1 ? -22 * (1 - Math.min(after * 3, 1)) : -22, [xb, yb, zb], SUIT, true);
          }
          tagScreen = g._tag; ourPos = iso.P(cx, 0, S.z);
        } },
        { i: behindI, draw(par, cx, tilt) { drawSuit(par, iso, cx, 0, S.z - 17, -tilt, [cx, 0, S.z - 24], '#2E3440'); } },
        { i: aheadI, draw(par, cx, tilt) { drawSuit(par, iso, cx, 0, S.z - 17, -tilt, [cx, 0, S.z - 24], '#6E2F3B'); } },
        { i: 11, draw(par, cx, tilt) { drawSuit(par, iso, cx, 0, S.z - 17, -tilt, [cx, 0, S.z - 24], '#3E6E8C'); } },
        { i: behindI - 2, draw(par, cx, tilt) { drawSuit(par, iso, cx, 0, S.z - 17, -tilt, [cx, 0, S.z - 24], '#5E5A3A'); } }
      ];
      s.sorter2.update(T, [1, 3, 4, 7, 9, 12, 14].map((i, j) => ({ i, draw(par, cx) { drawSuit(par, s.iso2, cx, 0, 260 - 17, 0, [cx, 0, 236], ['#3E6E8C', '#6E2F3B', '#5E5A3A', '#444B56', '#2F5E7A', '#7A5A2F', '#4B3E6E'][j]); } })));
      s.sorter.update(T - (K.l7 - .45), items);
      /* scan arch lasers on our tag while it passes */
      const onK = M.win(T, K.reads - .2, K.reads, K.tag + .35, K.tag + .6);
      s.arch.update(T, tagScreen, onK);
      /* camera: track our suitcase, settle on the chute, then drift back to the next tray */
      const ox = s.sorter.carrierX(ourI, T - t0), ourX = (T < slideT0 ? ox : CH);
      const follow = iso.P(ourX, 0, S.z);
      const chuteC = iso.P(CH, 250, 120), nextC = iso.P(s.sorter.carrierX(behindI, T - (K.l7 - .45)), 0, S.z);
      const a = M.p(T, K.tray - .3, K.tilt + .3, M.ease), b = M.p(T, K.behind - .7, K.another + .1, M.ease);
      let cx = M.lerp(follow[0], chuteC[0], a), cy = M.lerp(follow[1] + 120, chuteC[1], a);
      cx = M.lerp(cx, (chuteC[0] + nextC[0]) / 2 + 40, b); cy = M.lerp(cy, (chuteC[1] + nextC[1]) / 2, b);
      const z = M.lerp(M.lerp(1.75, 1.3, a), 1.12, b);
      s.cam.set({ x: cx, y: cy - 60, zoom: z }).handheld(T, .5);
      /* labels (screen space, pinned to world points) */
      if (tagScreen) {
        const tp = s.cam.toScreen(...tagScreen);
        const rk = M.p(T, K.reads + .05, K.reads + .4);
        WHY.info.setLeader(s.lr, tp[0], tp[1], tp[0] + 40, 470, rk * M.win(T, K.reads, K.reads + .05, K.tray - .2, K.tray));
        WHY.info.pop(s.cRead, tp[0] + 40, 420, T, K.reads + .3); if (T > K.tray) WHY.op(s.cRead, 1 - M.p(T, K.tray - .2, K.tray + .1));
      }
      const cb = s.cam.toScreen(...iso.P(CH, 600, 60));
      const yk = M.p(T, K.tilt + .4, K.tilt + .8);
      WHY.info.pop(s.cYours, M.clamp(cb[0] + 330, 560, 760), M.clamp(cb[1] + 40, 1050, 1250), T, K.tilt + .55);
      const c0 = s.cam.toScreen(...iso.P(CH, 140, S.z)), c1 = s.cam.toScreen(...iso.P(CH, 520, 60));
      const ah = (p, q, k) => { const x = M.lerp(p[0], q[0], k), y = M.lerp(p[1], q[1], k), a = Math.atan2(q[1] - p[1], q[0] - p[0]); return `M${p[0]},${p[1]}L${x},${y}M${x - 34 * Math.cos(a - .5)},${y - 34 * Math.sin(a - .5)}L${x},${y}L${x - 34 * Math.cos(a + .5)},${y - 34 * Math.sin(a + .5)}`; };
      s.arY.setAttribute('d', ah(c0, c1, Math.max(yk, .01)));  WHY.op(s.arY, yk > 0 ? .95 : 0);
      const ok = M.p(T, K.another - .35, K.another + .3);
      const bxn = s.sorter.carrierX(behindI, T - t0); const n0 = s.cam.toScreen(...iso.P(bxn + 140, 0, S.z + 150)), n1 = s.cam.toScreen(...iso.P(bxn + 620, 0, S.z + 150));
      s.arO.setAttribute('d', ah(n0, n1, Math.max(ok, .01))); WHY.op(s.arO, ok > 0 ? .95 : 0);
      const bs = s.cam.toScreen(...iso.P(bxn, 0, S.z + 70)); const ocx = M.clamp(bs[0] + 40, 330, 740), ocy = M.clamp(bs[1] - 330, 280, 900); WHY.info.setLeader(s.lo, ocx, ocy + 50, bs[0], bs[1] - 20, M.p(T, K.another + .1, K.another + .45)); WHY.info.pop(s.cOther, M.clamp(bs[0] + 40, 330, 740), M.clamp(bs[1] - 330, 280, 900), T, K.another);
      s.fin.update(T);
    }
  });

  WHY.production({
    id: 'bag_journey_sorting', title: 'Sorting', stage: '9x16', langs: ['en', 'te'],
    data: window.BAG_DATA, audio: { en: 'audio/sorting_en.mp3', te: 'audio/sorting_te.mp3' },
    window: { en: [50.05, 58.6], te: [57.97, 66.7] },
    scenes(lang, ctx) { const K = keys(ctx); return [sSort(K)]; },
    cues(lang, ctx) {
      const K = keys(ctx), w = ctx.win;
      return [
        { sfx: 'amb_sorting_hall', at: w[0], dur: w[1] - w[0], gain: .2, fadeIn: .3, fadeOut: .5 },
        { sfx: 'conveyor_belt_loop', at: w[0], dur: w[1] - w[0], gain: .22, fadeIn: .3, fadeOut: .5 },
        { sfx: 'tag_scan_beep', at: K.tag + .05, gain: .55 },
        { sfx: 'tray_tilt', at: K.tilt + .3, gain: .8, align: 'hit' },
        { sfx: 'bag_slide_chute', at: K.tilt + 1.07, gain: .7, align: 'hit' },
        { sfx: 'ui_pop', at: K.tilt + .55, gain: .2 },
        { sfx: 'woosh_air', at: K.another - .75, gain: .22 },
        { sfx: 'ui_pop', at: K.another, gain: .2 }
      ];
    }
  });
})();
