/* Bag journey — sorting-machine sequence (line 7), style B (isometric technical).
   Tag read → our tray tilts on its hinge → suitcase slides along the tray, down the chute, onto the belt.
   The bag on the very next tray stays level and carries on. Final frame keeps both routes in view. */
(function () {
  const { E, G, M, C } = WHY, BR = WHY.BRAND;
  const TXT = { read: { en: 'TAG READ', te: 'ట్యాగ్ రీడ్' }, yours: { en: 'YOUR FLIGHT', te: 'మీ ఫ్లైట్' }, other: { en: 'ANOTHER FLIGHT', te: 'వేరే ఫ్లైట్' } };
  const SUIT = window.BAG_SUIT || '#E39A2D', NEXT = '#2E3440';
  function keys(ctx) {
    const en = ctx.lang === 'en', f = p => ctx.find(p, 45);
    return {
      l7: ctx.line(6).words[0][1],
      reads: en ? f(w => w === 'reads') : f(w => w === 'ట్యాగ్'),
      tag: en ? f(w => w.startsWith('tag')) : f(w => w.startsWith('చదువుతుంది')),
      tray: en ? f(w => w === 'tray') : f(w => w === 'ట్రే'),
      tilt: ctx.ev.tilt, behind: en ? f(w => w === 'behind') : f(w => w === 'వెనకే'), another: ctx.ev.another
    };
  }
  const CH = 600, PITCH = 400, N = 10, OUR = 6, BEHIND = 5;

  function drawSuit(par, iso, cx, cy, cz, rot, col, hero) {
    const g = G(par);
    const box = WHY.mech.isoBox(g, iso, [cx, cy, cz], [176, 122, 64], rot, col, { pivot: [cx, cy, cz] });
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
  }

  const sSort = K => ({
    name: '1 · Read, tilt, route', style: 'B', start: K.l7 - .3, end: 999,
    build(ctx, R) {
      const { D, st } = ctx, s = {}; const cam = s.cam = new WHY.Camera(R, st, D);
      const bg = cam.layer(1.7, { blur: true, k: 8, max: 6 }), L = cam.layer(1);
      s.speed = PITCH / Math.max(1.6, K.behind - .1 - K.tilt);
      s.iso = new WHY.Iso(129, 718, 1, 30); const iso = s.iso;
      E('rect', { x: -1200, y: -1400, width: 3500, height: 4800, fill: D.lin([[0, '#2A3340'], [.5, '#46505C'], [1, '#2E353E']]) }, bg);
      const bi = new WHY.Iso(-200, 300, .7, 30);
      for (let k = 0; k < 7; k++) WHY.mech.isoBox(bg, bi, [k * 520 - 600, -900, 0], [40, 40, 1300], 0, '#3A434E');
      WHY.mech.isoBox(bg, bi, [600, -900, 1260], [4200, 40, 40], 0, '#46505B');
      [[-700, 520, '#3d4651'], [-400, 880, '#38414b'], [-1100, 300, '#424b56']].forEach(([y, z, c]) => { WHY.mech.isoBox(bg, bi, [700, y, z], [4400, 120, 30], 0, c); for (let x = -1200; x < 2600; x += 330) WHY.mech.isoBox(bg, bi, [x, y + 20, z + 30], [120, 80, 70], 0, ['#6d4a3a', '#3e5a6e', '#5a5a3e', '#555c66'][Math.abs(x / 330) % 4 | 0]); });
      for (let k = 0; k < 6; k++) { const p = bi.P(k * 600 - 500, -300, 1500); E('ellipse', { cx: p[0], cy: p[1] + 300, rx: 240, ry: 420, fill: D.rad([[0, '#FFE7BD', .22], [1, '#FFE7BD', 0]]), style: 'mix-blend-mode:screen' }, bg); E('rect', { x: p[0] - 50, y: p[1] - 8, width: 100, height: 16, rx: 6, fill: '#FFF2D8' }, bg); }
      iso.quad(L, [[-1800, -900, 0], [3200, -900, 0], [3200, 1500, 0], [-1800, 1500, 0]], { fill: D.lin([[0, '#3A414A'], [1, '#2B3138']]) });
      for (let x = -1800; x < 3200; x += 400) { const a = iso.P(x, -900, 0), b = iso.P(x, 1500, 0); E('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#000', 'stroke-opacity': .12, 'stroke-width': 2 }, L); }
      iso.quad(L, [[-1800, 900, 1], [3200, 900, 1], [3200, 940, 1], [-1800, 940, 1]], { fill: '#C9A227', opacity: .7 });
      s.iso2 = new WHY.Iso(129 + 650 * .866, 718 - 650 * .5, 1, 30);
      s.sorter2 = WHY.mech.tiltSorter(G(L, { opacity: .75 }), D, s.iso2, { x0: -2000, x1: -2000 + 16 * 270, z: 260, pitch: 270, speed: 300 });
      [[-200, 700], [700, 300], [1500, 900]].forEach(([x, y]) => { const p = iso.P(x, y, 0); WHY.look.pool(L, D, p[0], p[1], 420, 200, '#FFE7BD', .22); });
      s.archBack = G(L);
      s.sorter = WHY.mech.tiltSorter(L, D, iso, { x0: -1400, x1: -1400 + N * PITCH, z: 210, trayW: 230, trayD: 250, pitch: PITCH, speed: s.speed, chuteLen: 540, chuteDrop: 140, chutes: [{ x: CH, w: 300 }, { x: CH + 1200, w: 300 }] });
      const Lp = N * PITCH, tl = K.tilt - (K.l7 - .3);
      s.sorter.S.phase = (((CH - s.sorter.S.x0 - OUR * PITCH - tl * s.speed) % Lp) + Lp) % Lp;
      s.archFront = G(L);
      s.archX = CH - (K.tilt - K.tag - .1) * s.speed;
      s.arch = WHY.mech.scanArch(s.archBack, D, iso, { x: s.archX, y0: -150, y1: 150, z: 210, H: 300, front: s.archFront, cantilever: true });
      s.hinge = G(R); s.hRing = E('circle', { r: 34, fill: 'none', stroke: BR.amber, 'stroke-width': 6, filter: D.glow(6, BR.amber, .9) }, s.hinge);
      s.hArc = WHY.path(s.hinge, '', { fill: 'none', stroke: BR.amber, 'stroke-width': 10, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
      s.ui = G(R);
      s.arY = WHY.path(s.ui, '', { fill: 'none', stroke: BR.amber, 'stroke-width': 12, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
      s.arO = WHY.path(s.ui, '', { fill: 'none', stroke: BR.cream, 'stroke-width': 14, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
      s.lr = WHY.info.leader(s.ui); s.cRead = WHY.info.chip(s.ui, TXT.read[ctx.lang], { lang: ctx.lang });
      s.ly = WHY.info.leader(s.ui); s.cYours = WHY.info.chip(s.ui, TXT.yours[ctx.lang], { lang: ctx.lang });
      s.lo = WHY.info.leader(s.ui, BR.cream); s.cOther = WHY.info.chip(s.ui, TXT.other[ctx.lang], { lang: ctx.lang, accent: BR.cream });
      s.fin = WHY.look.finish(R, D, st, { vignette: .5, grain: .07 });
      return s;
    },
    update(ctx, s, T, lt) {
      const iso = s.iso, S = s.sorter.S, t0 = K.l7 - .3, tl = T - t0, ch = S.chutes[0];
      let tagScreen = null, ourW = null, nextW = null;
      const segTray = 118, segChute = Math.hypot(ch._y1 - 60 - (S.trayD / 2 + 6), ch._zT - ch._zB), total = segTray + segChute;
      function ourDraw(par, cx, tilt, k) {
        const pz = S.z - 24 + 7;
        let y = 0, z = pz, rot = -tilt, x = cx;
        const sl = k === null ? 0 : M.in(M.clamp((k - .28) / .95));
        if (sl > 0) {
          const d = sl * total, th = M.rad(tilt);
          if (d < segTray) { y = d * Math.cos(th); z = pz - d * Math.sin(th); rot = -tilt; }
          else { const u = (d - segTray) / segChute; y = M.lerp(S.trayD / 2 + 6, ch._y1 - 60, u); z = M.lerp(ch._zT + 6, ch._zB + 6, u); rot = -M.lerp(tilt, 14.5, M.clamp(u * 3)); x = CH; }
        }
        if (k !== null && sl >= 1) { const a = k - 1.23; y = ch._y1 - 60 + Math.min(a * 300, 170); z = M.lerp(ch._zB + 6, ch._zB - 6, M.clamp(a * 4)); rot = -14.5 * (1 - M.clamp(a * 4)); x = CH + Math.max(0, a - .4) * 90; }
        const g = drawSuit(par, iso, x, y, z, rot, SUIT, true); tagScreen = g._tag; ourW = [x, y, z];
      }
      const items = [
        { i: OUR, tilt: { t: K.tilt - t0 }, draw: ourDraw },
        { i: BEHIND, draw(par, cx, tilt) { drawSuit(par, iso, cx, 0, S.z - 17, -tilt, NEXT); nextW = [cx, 0, S.z]; } },
        { i: OUR + 1, draw(par, cx, tilt) { drawSuit(par, iso, cx, 0, S.z - 17, -tilt, '#6E2F3B'); } },
        { i: 3, draw(par, cx, tilt) { drawSuit(par, iso, cx, 0, S.z - 17, -tilt, '#5E5A3A'); } },
        { i: 8, draw(par, cx, tilt) { drawSuit(par, iso, cx, 0, S.z - 17, -tilt, '#3E6E8C'); } }
      ];
      s.sorter2.update(T, [1, 3, 4, 7, 9, 12, 14].map((i, j) => ({ i, draw(par, cx) { drawSuit(par, s.iso2, cx, 0, 243, 0, ['#3E6E8C', '#6E2F3B', '#5E5A3A', '#444B56', '#2F5E7A', '#7A5A2F', '#4B3E6E'][j]); } })));
      s.sorter.update(tl, items);
      s.arch.update(T, tagScreen, M.win(T, K.reads - .2, K.reads, K.tag + .35, K.tag + .6));
      const ox = s.sorter.carrierX(OUR, tl), follow = iso.P(T < K.tilt ? ox : CH, 0, S.z);
      const chuteC = iso.P(CH, 230, 140);
      const a = M.p(T, K.tray - .3, K.tilt + .2, M.ease), b = M.p(T, K.tilt + .7, K.behind + .1, M.ease);
      let cx = M.lerp(follow[0], chuteC[0], a), cy = M.lerp(follow[1] + 100, chuteC[1], a);
      if (ourW && nextW) { const p1 = iso.P(...ourW), p2 = iso.P(...nextW); cx = M.lerp(cx, (p1[0] + p2[0]) / 2 + 30, b); cy = M.lerp(cy, (p1[1] + p2[1]) / 2 + 20, b); }
      const z = M.lerp(M.lerp(1.7, 1.3, a), .86, b);
      if (ourW) { const op2 = iso.P(...ourW); const sx = 540 + (op2[0] - cx) * z, sy = 960 + (op2[1] - (cy - 40)) * z; if (sx < 170) cx = op2[0] - (170 - 540) / z; if (sx > 910) cx = op2[0] - (910 - 540) / z; if (sy > 1330) cy = op2[1] + 40 - (1330 - 960) / z; }
      s.cam.set({ x: cx, y: cy - 40, zoom: z }).handheld(T, .4);
      const hp = s.cam.toScreen(...iso.P(CH + S.trayW / 2 - 8, 0, S.z - 30)), hk = M.win(T, K.tilt - .15, K.tilt + .05, K.tilt + 1.3, K.tilt + 1.6);
      WHY.attr(s.hRing, { cx: hp[0], cy: hp[1], r: 30 + 6 * Math.sin(T * 8) }); WHY.op(s.hinge, hk);
      const ak = M.p(T, K.tilt - .05, K.tilt + .4), R0 = 78, a0 = -150, a1 = a0 + 110 * ak, rr = d => M.rad(d);
      const ex = hp[0] + R0 * Math.cos(rr(a1)), ey = hp[1] + R0 * Math.sin(rr(a1)), tg = rr(a1 + 90);
      s.hArc.setAttribute('d', `M${hp[0] + R0 * Math.cos(rr(a0))},${hp[1] + R0 * Math.sin(rr(a0))}A${R0},${R0} 0 0 1 ${ex},${ey}M${ex - 26 * Math.cos(tg - .5)},${ey - 26 * Math.sin(tg - .5)}L${ex},${ey}L${ex - 26 * Math.cos(tg + .5)},${ey - 26 * Math.sin(tg + .5)}`);
      if (tagScreen) { const tp = s.cam.toScreen(...tagScreen); WHY.info.setLeader(s.lr, tp[0], tp[1], tp[0] + 40, 470, M.p(T, K.reads + .05, K.reads + .4) * (1 - M.p(T, K.tray - .2, K.tray))); WHY.info.pop(s.cRead, tp[0] + 40, 420, T, K.reads + .3); if (T > K.tray - .2) WHY.op(s.cRead, 1 - M.p(T, K.tray - .2, K.tray + .1)); }
      const ah = (p, q, k) => { const x = M.lerp(p[0], q[0], k), y = M.lerp(p[1], q[1], k), an = Math.atan2(q[1] - p[1], q[0] - p[0]); return `M${p[0]},${p[1]}L${x},${y}M${x - 34 * Math.cos(an - .5)},${y - 34 * Math.sin(an - .5)}L${x},${y}L${x - 34 * Math.cos(an + .5)},${y - 34 * Math.sin(an + .5)}`; };
      const yk = M.p(T, K.tilt + .45, K.tilt + .9);
      const c0 = s.cam.toScreen(...iso.P(CH, 150, S.z)), c1 = s.cam.toScreen(...iso.P(CH, 560, 60));
      s.arY.setAttribute('d', ah(c0, c1, Math.max(yk, .01))); WHY.op(s.arY, yk > 0 ? .95 : 0);
      if (ourW) { const op_ = s.cam.toScreen(...iso.P(ourW[0], ourW[1], ourW[2] + 70)); const yx = M.clamp(op_[0] + 380, 330, 760), yy = M.clamp(op_[1] - 20, 600, 1260); WHY.info.setLeader(s.ly, yx - s.cYours._w / 2 + 10, yy, op_[0] + 30, op_[1], M.p(T, K.tilt + 1.3, K.tilt + 1.6)); WHY.info.pop(s.cYours, yx, yy, T, K.tilt + 1.25); }
      if (nextW) {
        const ok = M.p(T, K.another - .4, K.another + .3), n0 = s.cam.toScreen(...iso.P(nextW[0] + 130, 0, S.z + 150)), n1 = s.cam.toScreen(...iso.P(nextW[0] + 600, 0, S.z + 150));
        s.arO.setAttribute('d', ah(n0, n1, Math.max(ok, .01))); WHY.op(s.arO, ok > 0 ? .95 : 0);
        const bs = s.cam.toScreen(...iso.P(nextW[0], 0, S.z + 70)); const ocx = M.clamp(bs[0] - 40, 330, 740), ocy = M.clamp(bs[1] - 300, 260, 900);
        WHY.info.setLeader(s.lo, ocx, ocy + 50, bs[0], bs[1] - 20, M.p(T, K.another + .1, K.another + .45)); WHY.info.pop(s.cOther, ocx, ocy, T, K.another);
      }
      s.fin.update(T);
    }
  });

  window.BAGSC = Object.assign(window.BAGSC || {}, { sortingKeys: keys, sSort });
  window.BAGSC.sortingCues = ctx => { const K = keys(ctx), w0 = K.l7 - .3, w1 = ctx.line(7).words[0][1]; return [
    { sfx: 'amb_sorting_hall', at: w0, dur: w1 - w0, gain: .2, fadeIn: .3, fadeOut: .4 }, { sfx: 'conveyor_belt_loop', at: w0, dur: w1 - w0, gain: .2, fadeIn: .3, fadeOut: .4 },
    { sfx: 'tag_scan_beep', at: K.tag + .05, gain: .55 }, { sfx: 'tray_tilt', at: K.tilt + .35, gain: .8, align: 'hit' }, { sfx: 'bag_slide_chute', at: K.tilt + 1.23, gain: .7, align: 'hit' },
    { sfx: 'ui_pop', at: K.tilt + 1.25, gain: .2 }, { sfx: 'woosh_air', at: K.another - .75, gain: .22 }, { sfx: 'ui_pop', at: K.another, gain: .2 }]; };
  if (!window.BAG_FULL) WHY.production({
    id: 'bag_journey_sorting', title: 'Sorting', stage: '9x16', langs: ['en', 'te'],
    data: window.BAG_DATA, audio: { en: 'audio/sorting_en.mp3', te: 'audio/sorting_te.mp3' },
    window: { en: [50.05, 58.6], te: [57.97, 66.7] },
    scenes(lang, ctx) { const K = keys(ctx); return [sSort(K)]; },
    cues(lang, ctx) {
      const K = keys(ctx), w = ctx.win;
      return [
        { sfx: 'amb_sorting_hall', at: w[0], dur: w[1] - w[0], gain: .2, fadeIn: .3, fadeOut: .5 },
        { sfx: 'conveyor_belt_loop', at: w[0], dur: w[1] - w[0], gain: .2, fadeIn: .3, fadeOut: .5 },
        { sfx: 'tag_scan_beep', at: K.tag + .05, gain: .55 },
        { sfx: 'tray_tilt', at: K.tilt + .35, gain: .8, align: 'hit' },
        { sfx: 'bag_slide_chute', at: K.tilt + 1.23, gain: .7, align: 'hit' },
        { sfx: 'ui_pop', at: K.tilt + 1.25, gain: .2 },
        { sfx: 'woosh_air', at: K.another - .75, gain: .22 },
        { sfx: 'ui_pop', at: K.another, gain: .2 }
      ];
    }
  });
})();
