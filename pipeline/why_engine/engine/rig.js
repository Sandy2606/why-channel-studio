/* WHY? engine — adult character rig v2 (style A: premium illustrated people).
   3/4 side view, ~7.5 heads tall, origin = ground point between the feet, facing +x. Height ≈ 760 at s=1.
     const p = WHY.rig.person(parent, D, WHY.rig.CAST.traveller, {x, y, s, dir, lod:'full'|'lite'});
     p.pose({ walk, stride, lean, headA, neckA, breathe, armF:[shoulder,elbow], armB, legF:[thigh,knee], legB,
              reachF:[x,y], reachB, handF:'open'|'grip'|'point'|'relaxed', handB, blink, talk, smile, look });
     p.place(x, y, s, dir);  p.hand('F') → world point of the front hand;  p.local(wx, wy) → local coords.
   Look: every body part is a smooth curved shape with a cel shadow (away from the light) and a thin
   rim light (towards it). Light comes from the upper left of the WORLD whichever way the person faces.
   'lite' drops shading and face detail for small crowd figures. Add people to CAST, never one-offs. */
(function (W) {
  const WHY = W.WHY, { E, G, M, C } = WHY;
  const R = WHY.rig = {};

  R.CAST = {
    traveller: { body: 'm', skin: '#B47C55', hair: '#17120F', hairStyle: 'side', beard: true, top: '#22324D', topStyle: 'overshirt', inner: '#ECE8E0', pants: '#7A7468', shoe: '#ECE9E2', sole: '#A39D92', watch: true },
    agent: { body: 'f', skin: '#C38E66', hair: '#1D140E', hairStyle: 'bun', top: '#1F4F5D', topStyle: 'blazer', inner: '#F3F0EA', scarf: '#FFB224', pants: '#1D3A44', shoe: '#1a1a1a', sole: '#111', lanyard: true, lips: '#9A4B45' },
    officer: { body: 'm', skin: '#A46E48', hair: '#14100D', hairStyle: 'crop', top: '#27344C', topStyle: 'uniform', inner: '#27344C', pants: '#27344C', shoe: '#141414', sole: '#0c0c0c', cap: '#1B2438' },
    handler: { body: 'm', skin: '#986442', hair: '#17110D', hairStyle: 'crop', beard: true, top: '#2E3338', topStyle: 'hivis', inner: '#2E3338', pants: '#2E3338', shoe: '#1a1a1a', sole: '#111', vest: '#D7F23A' },
    crowdA: { body: 'f', skin: '#BE8860', hair: '#28190F', hairStyle: 'long', top: '#7A5A8A', topStyle: 'sweater', inner: '#7A5A8A', pants: '#3B3E48', shoe: '#2a2a2a', sole: '#111', lips: '#8E4A44' },
    crowdB: { body: 'm', skin: '#D0A07A', hair: '#3A2A1E', hairStyle: 'side', top: '#5E6E52', topStyle: 'overshirt', inner: '#ddd', pants: '#2F3440', shoe: '#5a4636', sole: '#2b221a' },
    crowdC: { body: 'm', skin: '#8C5C3C', hair: '#111', hairStyle: 'crop', beard: true, top: '#A9542E', topStyle: 'sweater', inner: '#A9542E', pants: '#4A4F58', shoe: '#ddd', sole: '#999' },
    crowdD: { body: 'f', skin: '#B37C54', hair: '#140f0c', hairStyle: 'bun', top: '#C7B79A', topStyle: 'blazer', inner: '#fff', pants: '#6A5A48', shoe: '#2a2a2a', sole: '#111', lips: '#8E4A44' }
  };

  const add = (a, b) => [a[0] + b[0], a[1] + b[1]];
  const down = (L, ang) => [Math.sin(M.rad(ang)) * L, Math.cos(M.rad(ang)) * L];
  const up = (L, ang) => [Math.sin(M.rad(ang)) * L, -Math.cos(M.rad(ang)) * L];
  const q = v => v[0].toFixed(1) + ',' + v[1].toFixed(1);

  R.limb = function (p0, p1, w0, w1) {
    const dx = p1[0] - p0[0], dy = p1[1] - p0[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L, r0 = w0 / 2, r1 = w1 / 2, f = v => v.toFixed(1);
    const a = [p0[0] + nx * r0, p0[1] + ny * r0], b = [p1[0] + nx * r1, p1[1] + ny * r1], c = [p1[0] - nx * r1, p1[1] - ny * r1], d = [p0[0] - nx * r0, p0[1] - ny * r0];
    return `M${f(a[0])},${f(a[1])}L${f(b[0])},${f(b[1])}A${f(r1)},${f(r1)} 0 0 0 ${f(c[0])},${f(c[1])}L${f(d[0])},${f(d[1])}A${f(r0)},${f(r0)} 0 0 0 ${f(a[0])},${f(a[1])}Z`;
  };
  /* anatomical limb: smooth outline with a muscle bulge on each side at 35% */
  R.limb2 = function (p0, p1, w0, w1, bf = 0, bb = 0) {
    const dx = p1[0] - p0[0], dy = p1[1] - p0[1], L = Math.hypot(dx, dy) || 1, ux = dx / L, uy = dy / L, nx = -uy, ny = ux;
    const P = (t, side, w) => [p0[0] + ux * L * t + nx * side * w, p0[1] + uy * L * t + ny * side * w];
    const r0 = w0 / 2, r1 = w1 / 2, wm = M.lerp(r0, r1, .35);
    const pts = [P(-.05, 0, 0), P(0, 1, r0 * .92), P(.35, 1, wm + bf), P(.75, 1, M.lerp(r0, r1, .75)), P(1, 1, r1 * .95), P(1.04, 0, 0), P(1, -1, r1 * .95), P(.75, -1, M.lerp(r0, r1, .75)), P(.35, -1, wm + bb), P(0, -1, r0 * .92)];
    return WHY.smooth(pts, true, .9);
  };
  R.ik = function (root, tgt, l1, l2, bend = 1) {
    let dx = tgt[0] - root[0], dy = tgt[1] - root[1], d = Math.hypot(dx, dy); d = M.clamp(d, Math.abs(l1 - l2) + 1, l1 + l2 - .5);
    const base = Math.atan2(dx, dy) * 180 / Math.PI;
    const a = Math.acos(M.clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)) * 180 / Math.PI;
    const b = Math.acos(M.clamp((l1 * l1 + l2 * l2 - d * d) / (2 * l1 * l2), -1, 1)) * 180 / Math.PI;
    return [base - bend * a, bend * (180 - b)];
  };

  R.person = function (par, D, c, o = {}) {
    const f = c.body === 'f', lite = o.lod === 'lite', g = G(par), inner = G(g);
    const S = { hip: f ? 372 : 382, torso: f ? 222 : 236, neck: 30, ua: f ? 138 : 148, fa: f ? 120 : 128, th: f ? 182 : 188, sh: f ? 176 : 182 };
    const skinS = C.shade(c.skin, .78), skinL = C.mix(c.skin, '#fff3e6', .22);
    const pal = col => ({ shade: C.shade(col, .7), light: C.mix(col, '#fff4e4', .22) });
    let dirNow = o.dir || 1; const shifts = [];
    function setShift(lu, bu, k) { const d = dirNow; lu.setAttribute('transform', `translate(${(-7 * k * d).toFixed(1)},${(-5 * k).toFixed(1)})`); bu.setAttribute('transform', `translate(${(-4 * k * d).toFixed(1)},${(-3 * k).toFixed(1)})`); }
    /* a shaded part: path in defs, drawn as cel shadow + rim light + base, clipped to itself */
    function part(parent, col, opt = {}) {
      const p = E('path', { id: D.id('pt') }, D.d), href = '#' + p.getAttribute('id'), pl = pal(col), g2 = G(parent);
      if (lite || opt.flat) { E('use', { href, fill: col }, g2); return p; }
      E('use', { href, fill: opt.shade || pl.shade }, g2);
      const cid = D.id('cp'), cp = E('clipPath', { id: cid }, D.d); E('use', { href }, cp);
      const cg = G(g2, { 'clip-path': `url(#${cid})` });
      const lu = E('use', { href, fill: opt.light || pl.light }, cg), bu = E('use', { href, fill: col }, cg);
      const k = opt.k || 1; shifts.push({ lu, bu, k }); setShift(lu, bu, k);
      return p;
    }
    const line = (parent, col, w, op = 1) => E('path', { fill: 'none', stroke: col, 'stroke-width': w, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', opacity: op }, parent);
    const el = {};
    /* ---- far side ---- */
    el.armB_u = part(inner, C.shade(c.top, .78)); el.armB_f = part(inner, C.shade(c.top, .76)); el.handB = part(inner, skinS, { flat: true });
    el.legB_t = part(inner, C.shade(c.pants, .78)); el.legB_s = part(inner, C.shade(c.pants, .76));
    el.shoeB = part(inner, C.shade(c.shoe, .78), { flat: true }); el.soleB = E('path', { fill: c.sole }, inner);
    /* ---- near leg, torso ---- */
    el.legF_t = part(inner, c.pants); el.legF_s = part(inner, c.pants);
    el.knee = line(inner, C.shade(c.pants, .6), 3, .7);
    el.shoeF = part(inner, c.shoe, { k: .6 }); el.soleF = E('path', { fill: c.sole }, inner); el.lace = line(inner, C.shade(c.shoe, .7), 2.5, .8);
    el.neck = part(inner, c.skin, { shade: skinS });
    el.torso = part(inner, c.top, { k: 1.4 });
    el.inner = E('path', { fill: c.inner }, inner); el.innerSh = E('path', { fill: '#000', opacity: .12 }, inner);
    el.fold = line(inner, C.shade(c.top, .6), 3, .75); el.seam = line(inner, C.shade(c.top, .55), 2.5, .8);
    if (c.vest) { el.vest = part(inner, c.vest, { k: 1.2 }); el.vestBand = E('path', { fill: '#E9ECEF' }, inner); }
    if (c.scarf) el.scarf = part(inner, c.scarf, { k: .7 });
    if (c.lanyard) { el.lanyard = line(inner, '#C9372C', 5); el.badge = E('path', { fill: '#F4F1EA', stroke: '#999', 'stroke-width': 1.5 }, inner); }
    /* ---- head: drawn once in a group that the pose moves ---- */
    const head = G(inner); el.head = head; const hg = G(head, { transform: 'scale(.84)' });
    const hairBack = { bun: 'M-34,-30 C-58,-34 -66,-6 -50,10 C-40,18 -30,10 -30,0Z', long: 'M-44,-30 C-64,10 -58,60 -40,104 L-8,104 C-22,64 -18,20 -12,-10Z' }[c.hairStyle];
    if (hairBack) WHY.path(hg, hairBack, { fill: c.hair });
    const faceD = f ? 'M-40,-20 C-42,-62 -4,-74 22,-64 C40,-56 46,-40 45,-24 L46,-15 C46,-10 47,-6 49,-2 L57,12 C58,16 56,18 52,18 L49,19 C50,23 52,25 51,27 C50,30 49,31 50,34 C48,38 45,42 45,46 C44,52 37,56 28,56 C14,56 2,52 -8,44 C-16,38 -22,32 -26,26 C-38,22 -44,4 -40,-20Z'
      : 'M-40,-20 C-42,-62 -4,-74 22,-64 C40,-56 46,-38 46,-22 L47,-14 C46,-10 47,-6 50,-2 L60,14 C61,17 58,19 54,19 L50,20 C51,24 53,26 52,28 C50,30 49,32 51,34 C49,38 46,42 47,46 C46,54 38,58 28,58 C14,58 0,54 -10,44 C-18,36 -22,30 -26,26 C-38,22 -44,4 -40,-20Z';
    if (lite) WHY.path(hg, faceD, { fill: c.skin });
    else {
      const fid = D.id('fc'); E('path', { id: fid, d: faceD }, D.d); E('use', { href: '#' + fid, fill: skinS }, hg);
      const fcp = D.id('fcp'), cp = E('clipPath', { id: fcp }, D.d); E('use', { href: '#' + fid }, cp);
      const fg = G(hg, { 'clip-path': `url(#${fcp})` });
      el.faceL = E('use', { href: '#' + fid, fill: skinL }, fg); el.faceB = E('use', { href: '#' + fid, fill: c.skin }, fg);
      shifts.push({ lu: el.faceL, bu: el.faceB, k: 1.6 }); setShift(el.faceL, el.faceB, 1.6);
      E('ellipse', { cx: 10, cy: 40, rx: 30, ry: 10, fill: '#000', opacity: .08 }, fg);
      E('ellipse', { cx: 32, cy: 24, rx: 10, ry: 6, fill: '#d2725f', opacity: .12 }, fg);
      if (c.beard) WHY.path(fg, 'M-24,22 C-20,50 2,60 28,58 C40,56 46,48 47,40 C42,44 36,46 28,44 C16,44 6,40 -2,30 C-10,24 -18,22 -24,22Z', { fill: c.hair, opacity: .5 });
      WHY.path(hg, 'M-22,-8 C-12,-12 -8,2 -10,12 C-12,22 -18,24 -24,20 C-26,10 -26,0 -22,-8Z', { fill: c.skin });
      WHY.path(hg, 'M-19,-2 C-14,-2 -13,6 -15,12 C-16,15 -19,15 -20,12', { fill: 'none', stroke: skinS, 'stroke-width': 3, 'stroke-linecap': 'round' });
      const eg = G(hg); const almond = 'M26,-4 C30,-9 38,-9 42,-4 C38,0 30,1 26,-4Z';
      WHY.path(eg, almond, { fill: '#F3EEE8' });
      const ecp = D.id('ecp'), ec = E('clipPath', { id: ecp }, D.d); WHY.path(ec, almond);
      const ig = G(eg, { 'clip-path': `url(#${ecp})` }); el.iris = E('circle', { cx: 36, cy: -4, r: 4.4, fill: '#3A2416' }, ig); E('circle', { cx: 37, cy: -4, r: 2.2, fill: '#0d0806' }, ig); E('circle', { cx: 38.2, cy: -5.4, r: 1.1, fill: '#fff' }, ig);
      el.lidC = WHY.path(eg, '', { fill: c.skin });
      el.lid = WHY.path(eg, 'M25,-4 C30,-10 38,-10 43,-5', { fill: 'none', stroke: c.hair, 'stroke-width': f ? 3.2 : 2.6, 'stroke-linecap': 'round' });
      if (f) WHY.path(eg, 'M41,-6 L46,-9 M42,-5 L47,-6', { stroke: c.hair, 'stroke-width': 1.8, 'stroke-linecap': 'round' });
      WHY.path(hg, f ? 'M24,-15 C30,-19 38,-19 45,-15' : 'M23,-14 C30,-18 39,-18 46,-14', { fill: 'none', stroke: c.hair, 'stroke-width': f ? 3.5 : 5, 'stroke-linecap': 'round' });
      WHY.path(hg, f ? 'M49,14 C51,16 52,17 50,18' : 'M52,15 C54,17 55,18 53,19', { fill: 'none', stroke: C.shade(c.skin, .6), 'stroke-width': 2.2, 'stroke-linecap': 'round' });
      WHY.path(hg, f ? 'M44,32 C47,30 49,30 50,32' : 'M44,32 C47,31 50,31 51,33', { fill: 'none', stroke: c.lips || C.shade(c.skin, .62), 'stroke-width': f ? 3.4 : 2.6, 'stroke-linecap': 'round' });
      el.mouth = WHY.path(hg, '', { fill: 'none', stroke: C.shade(c.skin, .5), 'stroke-width': 2.2, 'stroke-linecap': 'round' });
      WHY.path(hg, 'M-6,50 C6,56 20,58 30,57', { fill: 'none', stroke: skinS, 'stroke-width': 2, opacity: .5 });
    }
    const hairD = { side: 'M-44,-6 C-50,-58 -8,-76 22,-66 C42,-58 50,-40 48,-26 C40,-36 30,-42 14,-40 C8,-38 4,-30 0,-28 C-8,-26 -16,-24 -22,-16 C-28,-8 -32,2 -34,10 C-40,8 -44,2 -44,-6Z',
      bun: 'M-44,-4 C-50,-58 -6,-74 22,-66 C44,-58 50,-36 47,-22 C38,-38 20,-44 2,-40 C-12,-36 -22,-26 -30,-12 C-34,-4 -36,4 -36,10 C-41,8 -44,2 -44,-4Z',
      crop: 'M-42,-6 C-46,-56 -6,-72 20,-66 C40,-60 48,-44 47,-30 C38,-44 24,-48 6,-46 C-10,-44 -22,-36 -30,-24 C-34,-14 -36,-4 -36,6 C-40,4 -42,0 -42,-6Z',
      long: 'M-46,-2 C-52,-60 -6,-76 22,-66 C46,-58 52,-36 48,-18 C40,-38 22,-46 2,-42 C-14,-38 -26,-26 -32,-10 C-36,2 -38,14 -38,24 C-44,20 -46,8 -46,-2Z' }[c.hairStyle];
    WHY.path(hg, hairD, { fill: c.hair });
    if (!lite) { WHY.path(hg, 'M-30,-44 C-14,-62 12,-64 30,-54', { fill: 'none', stroke: '#fff', 'stroke-opacity': .16, 'stroke-width': 6, 'stroke-linecap': 'round' }); WHY.path(hg, 'M-20,-30 C-6,-44 10,-46 24,-42', { fill: 'none', stroke: '#000', 'stroke-opacity': .18, 'stroke-width': 2 }); }
    if (c.cap) { WHY.path(hg, 'M-46,-12 C-46,-68 4,-72 30,-62 C46,-56 52,-38 50,-18Z', { fill: c.cap }); WHY.path(hg, 'M30,-20 C56,-22 72,-16 78,-8 L46,-6Z', { fill: C.shade(c.cap, .7) }); WHY.path(hg, 'M-10,-58 L6,-58', { stroke: '#d9b54a', 'stroke-width': 6 }); }
    /* ---- near arm + hand ---- */
    el.armF_u = part(inner, c.top, { k: 1.1 }); el.elbow = line(inner, C.shade(c.top, .58), 3, .8);
    el.armF_f = part(inner, c.top); el.cuff = E('path', { fill: c.topStyle === 'blazer' || c.topStyle === 'overshirt' ? c.inner : C.shade(c.top, .85) }, inner);
    if (c.watch) el.watch = E('path', { fill: '#2a2a2a' }, inner);
    el.palm = part(inner, c.skin, { shade: skinS, k: .6 }); el.fing = line(inner, skinS, 2, .9); el.thumb = E('path', { fill: c.skin }, inner);

    const self = { g, inner, el, c, S, x: 0, y: 0, s: 1, dir: dirNow, j: {} };
    self.place = (x, y, s = self.s, dir = self.dir) => {
      Object.assign(self, { x, y, s, dir });
      if (dir !== dirNow) { dirNow = dir; shifts.forEach(z => setShift(z.lu, z.bu, z.k)); }
      g.setAttribute('transform', `translate(${x.toFixed(1)},${y.toFixed(1)}) scale(${(s * dir).toFixed(4)},${s.toFixed(4)})`); return self;
    };
    self.hand = (k = 'F') => { const h = self.j['wr' + k]; return [self.x + h[0] * self.s * self.dir, self.y + h[1] * self.s]; };
    self.local = (wx, wy) => [(wx - self.x) / (self.s * self.dir), (wy - self.y) / self.s];

    function hand(wr, ang, mode) {
      const fv = down(1, ang), nv = [-fv[1], fv[0]], P = (a, b) => [wr[0] + fv[0] * a + nv[0] * b, wr[1] + fv[1] * a + nv[1] * b], w = 14;
      if (mode === 'grip') return [WHY.smooth([P(-2, -w), P(18, -w - 2), P(34, -w + 2), P(40, 0), P(36, w - 2), P(20, w + 2), P(-2, w - 2)]), `M${q(P(22, -w))}C${q(P(30, -4))} ${q(P(30, 4))} ${q(P(24, w - 1))}M${q(P(14, -w + 1))}C${q(P(22, -4))} ${q(P(22, 4))} ${q(P(16, w))}`, WHY.smooth([P(6, w - 3), P(18, w + 9), P(26, w + 6), P(18, w - 2)])];
      if (mode === 'point') return [WHY.smooth([P(-2, -w), P(24, -w), P(62, -w + 3), P(64, -w + 9), P(30, -w + 10), P(36, 2), P(28, w), P(-2, w - 2)]), `M${q(P(30, -w + 10))}L${q(P(40, -w + 9))}`, WHY.smooth([P(6, w - 3), P(20, w + 10), P(30, w + 7), P(18, w - 2)])];
      const ext = mode === 'relaxed' ? .8 : 1;
      const palm = WHY.smooth([P(-3, -w), P(22, -w - 2), P(44 * ext, -w + 1), P(58 * ext, -w + 6), P(60 * ext, -2), P(56 * ext, w - 4), P(40 * ext, w + 1), P(16, w + 1), P(-3, w - 2)]);
      const fl = [-6, 0, 6].map(b => `M${q(P(32 * ext, b))}L${q(P(56 * ext, b + (mode === 'relaxed' ? 3 : 1)))}`).join('');
      return [palm, fl, WHY.smooth([P(4, w - 3), P(18, w + 12), P(30, w + 12), P(30, w + 6), P(16, w - 2)])];
    }

    self.pose = function (p = {}) {
      let lean = p.lean || 0, bob = 0, sway = 0;
      let armF = p.armF || [6, 12], armB = p.armB || [-5, 12], legF = p.legF || [3, 2], legB = p.legB || [-3, 2];
      let footF = 0, footB = 0;
      if (p.walk !== undefined) {
        const ph = p.walk, sw = p.stride || 1, s1 = Math.sin(ph);
        const fl = qq => 5 + 46 * sw * Math.pow(Math.max(0, Math.cos(qq + .7)), 2);
        legF = [22 * sw * s1, fl(ph)]; legB = [-22 * sw * s1, fl(ph + Math.PI)];
        footF = s1 < -0.3 ? -22 * (-s1 - .3) : 0; footB = s1 > 0.3 ? -22 * (s1 - .3) : 0;
        if (!p.armF) armF = [-18 * sw * s1, 16 + 14 * Math.max(0, s1)];
        if (!p.armB) armB = [18 * sw * s1, 16 + 14 * Math.max(0, -s1)];
        bob = -7 * Math.cos(2 * ph) * sw; lean += 3 * sw; sway = Math.sin(ph) * 2 * sw;
      }
      const br = p.breathe === undefined ? 0 : Math.sin(p.breathe) * 2.2;
      const hip = [p.hipX || 0, -S.hip - bob + (p.crouch || 0)];
      const sho = add(hip, up(S.torso + br, lean));
      const shF = add(add(sho, [6, 0]), up(-16, lean)), shB = add(add(sho, [-10, 0]), up(-12, lean));
      const neckTop = add(sho, up(S.neck, lean + (p.neckA || 0)));
      const arm = (sh, a, tgt) => { let u = a[0], b = a[1]; if (tgt) [u, b] = R.ik(sh, tgt, S.ua, S.fa, 1); const elb = add(sh, down(S.ua, u)), wr = add(elb, down(S.fa, u + b)); return { u, b, elb, wr }; };
      const aF = arm(shF, armF, p.reachF), aB = arm(shB, armB, p.reachB);
      const hipF = add(hip, [8, 0]), hipB = add(hip, [-8, 0]);
      const leg = (hp, l, ft) => { const kn = add(hp, down(S.th, l[0])), an = add(kn, down(S.sh, l[0] - l[1])); return { kn, an, ft, l }; };
      const lF = leg(hipF, legF, footF), lB = leg(hipB, legB, footB);
      const low = Math.max(lF.an[1], lB.an[1]), dy = p.free ? 0 : (-16 - low);
      const sh = v => [v[0], v[1] + dy];
      [aF, aB].forEach(a => { a.elb = sh(a.elb); a.wr = sh(a.wr); }); [lF, lB].forEach(l => { l.kn = sh(l.kn); l.an = sh(l.an); });
      const H2 = sh(hip), SH = sh(sho), SF = sh(shF), SB = sh(shB), NT = sh(neckTop), HF = sh(hipF), HB = sh(hipB);
      self.j = { hip: H2, sho: SH, wrF: aF.wr, wrB: aB.wr, elbF: aF.elb, neck: NT };
      const set = (k, d) => el[k] && el[k].setAttribute('d', d);
      set('legB_t', R.limb2(HB, lB.kn, f ? 56 : 62, 44, 4, 2)); set('legB_s', R.limb2(lB.kn, lB.an, 44, f ? 28 : 32, 0, 5));
      set('legF_t', R.limb2(HF, lF.kn, f ? 58 : 64, 46, 5, 2)); set('legF_s', R.limb2(lF.kn, lF.an, 46, f ? 29 : 34, 0, 6));
      const kv = down(1, lF.l[0]), kn = [-kv[1], kv[0]];
      set('knee', `M${q(add(lF.kn, [kn[0] * -10 - kv[0] * 6, kn[1] * -10 - kv[1] * 6]))}Q${q(add(lF.kn, [kv[0] * 4, kv[1] * 4]))} ${q(add(lF.kn, [kn[0] * 12 - kv[0] * 4, kn[1] * 12 - kv[1] * 4]))}`);
      const shoe = (an, ft, fw) => { const a = M.rad(ft), cs = Math.cos(a), sn = Math.sin(a), T = (x, y) => [an[0] + x * cs - y * sn, an[1] + 14 + x * sn + y * cs];
        return [WHY.smooth([T(-22, -20), T(-4, -26), T(18, -20), T(40, -10), T(60 * fw, -4), T(64 * fw, 4), T(40, 6), T(-22, 6)]), `M${q(T(-23, 3))}L${q(T(65 * fw, 3))}L${q(T(64 * fw, 11))}L${q(T(-22, 11))}Z`, `M${q(T(8, -19))}L${q(T(16, -13))}M${q(T(16, -21))}L${q(T(24, -14))}M${q(T(24, -18))}L${q(T(32, -11))}`]; };
      const sF = shoe(lF.an, lF.ft, f ? .9 : 1), sB = shoe(lB.an, lB.ft, f ? .9 : 1);
      set('shoeF', sF[0]); set('soleF', sF[1]); set('lace', sF[2]); set('shoeB', sB[0]); set('soleB', sB[1]);
      const T = (x, y) => { const v = M.rot(x, y, M.rad(lean)); return [H2[0] + v[0] + sway * (1 - y / S.torso * .5), H2[1] + v[1]]; };
      const tw = f ? .9 : 1, Ht = S.torso + br, jacket = c.topStyle === 'blazer' || c.topStyle === 'overshirt', hem = jacket ? 26 : 10;
      const pts = f ? [T(-14, -Ht - 6), T(26, -Ht - 2), T(44, -Ht + 26), T(48, -Ht * .7), T(40, -Ht * .45), T(36, -Ht * .25), T(46, hem * .5), T(42, hem), T(-46, hem), T(-48, hem * .4), T(-38, -Ht * .32), T(-46, -Ht * .62), T(-40, -Ht + 14)]
        : [T(-14, -Ht - 8), T(28, -Ht - 4), T(48, -Ht + 26), T(52, -Ht * .68), T(44, -Ht * .4), T(42, -Ht * .15), T(46, hem * .6), T(42, hem), T(-48, hem), T(-50, hem * .3), T(-44, -Ht * .3), T(-54, -Ht * .62), T(-44, -Ht + 14)];
      set('torso', WHY.smooth(pts, true, .8));
      if (jacket) {
        set('inner', WHY.smooth([T(2, -Ht - 6), T(26, -Ht - 3), T(36 * tw, -Ht * .62), T(34 * tw, -Ht * .1), T(22, 4), T(16, -Ht * .4)], true, .7));
        set('innerSh', WHY.smooth([T(4, -Ht - 6), T(12, -Ht - 4), T(18, -Ht * .5), T(20, 4), T(16, -Ht * .4)], true, .7));
        set('seam', `M${q(T(26, -Ht - 3))}C${q(T(20, -Ht * .7))} ${q(T(18, -Ht * .5))} ${q(T(20, hem - 2))}M${q(T(-6, -Ht * .28))}L${q(T(18, -Ht * .3))}`);
      } else { set('inner', ''); set('innerSh', ''); set('seam', `M${q(T(-4, -Ht - 6))}C${q(T(10, -Ht + 10))} ${q(T(22, -Ht + 10))} ${q(T(28, -Ht - 2))}M${q(T(-46, hem - 8))}L${q(T(44, hem - 8))}`); }
      set('fold', `M${q(T(-30, -Ht * .74))}C${q(T(-20, -Ht * .6))} ${q(T(-8, -Ht * .52))} ${q(T(6, -Ht * .5))}M${q(T(-36, -Ht * .3))}C${q(T(-26, -Ht * .22))} ${q(T(-14, -Ht * .2))} ${q(T(-2, -Ht * .22))}`);
      if (c.vest) { set('vest', WHY.smooth([T(-50, -Ht + 24), T(-12, -Ht - 2), T(-4, -Ht * .35), T(10, -Ht - 2), T(48, -Ht + 26), T(46, 4), T(-50, 4)], true, .5)); set('vestBand', `M${q(T(-50, -Ht * .42))}L${q(T(46, -Ht * .42))}L${q(T(46, -Ht * .34))}L${q(T(-50, -Ht * .34))}Z`); }
      if (c.scarf) set('scarf', WHY.smooth([T(0, -Ht - 8), T(22, -Ht + 6), T(36, -Ht - 4), T(30, -Ht + 40), T(20, -Ht + 14), T(6, -Ht + 8)], true, .6));
      if (c.lanyard) { set('lanyard', `M${q(T(-4, -Ht - 6))}C${q(T(10, -Ht * .7))} ${q(T(22, -Ht * .58))} ${q(T(26, -Ht * .56))}C${q(T(34, -Ht * .72))} ${q(T(34, -Ht * .9))} ${q(T(30, -Ht - 2))}`); set('badge', `M${q(T(16, -Ht * .56))}L${q(T(38, -Ht * .56))}L${q(T(38, -Ht * .38))}L${q(T(16, -Ht * .38))}Z`); }
      set('neck', R.limb2(add(SH, up(6, lean)), add(NT, [2, -6]), 34, 30));
      const hd = add(NT, up(31, lean + (p.neckA || 0) + (p.headA || 0) * .4));
      el.head.setAttribute('transform', `translate(${hd[0].toFixed(1)},${hd[1].toFixed(1)}) rotate(${(lean * .45 + (p.headA || 0) - sway * .6).toFixed(2)})`);
      if (!lite) {
        const bl = p.blink ? M.clamp(p.blink) : 0, yy = (-10 + 9 * bl).toFixed(1);
        el.lidC.setAttribute('d', bl > .05 ? `M25,-4 C30,${yy} 38,${yy} 43,-5 C38,-10 30,-10 25,-4Z` : '');
        el.lid.setAttribute('d', `M25,-4 C30,${yy} 38,${yy} 43,-5`);
        el.iris.setAttribute('cx', 36 + (p.look || 0) * 3);
        el.mouth.setAttribute('d', p.talk ? `M44,36 C47,${38 + 5 * p.talk} 50,${38 + 5 * p.talk} 52,36` : (p.smile ? 'M43,35 C47,39 50,39 53,34' : 'M44,36 C47,37 50,37 52,35'));
      }
      set('armB_u', R.limb2(SB, aB.elb, f ? 42 : 48, 38, 3, 2)); set('armB_f', R.limb2(aB.elb, aB.wr, 38, 30, 2, 1));
      set('armF_u', R.limb2(SF, aF.elb, f ? 44 : 50, 40, 4, 3)); set('armF_f', R.limb2(aF.elb, aF.wr, 40, 31, 3, 1));
      const ev = down(1, aF.u), en = [-ev[1], ev[0]];
      set('elbow', `M${q(add(aF.elb, [en[0] * 10 - ev[0] * 8, en[1] * 10 - ev[1] * 8]))}Q${q(add(aF.elb, [-ev[0] * 2, -ev[1] * 2]))} ${q(add(aF.elb, [en[0] * 14 + ev[0] * 6, en[1] * 14 + ev[1] * 6]))}`);
      const fa = aF.u + aF.b, cv = down(1, fa);
      set('cuff', R.limb(add(aF.wr, [-cv[0] * 14, -cv[1] * 14]), add(aF.wr, [-cv[0] * 2, -cv[1] * 2]), 33, 32));
      if (c.watch) set('watch', R.limb(add(aF.wr, [-cv[0] * 6, -cv[1] * 6]), add(aF.wr, [cv[0] * 2, cv[1] * 2]), 31, 31));
      const h = hand(aF.wr, fa + (p.handAF || 0), p.handF || 'relaxed'); set('palm', h[0]); set('fing', h[1]); set('thumb', h[2]);
      set('handB', hand(aB.wr, aB.u + aB.b, p.handB || 'relaxed')[0]);
      return self;
    };
    self.place(o.x || 0, o.y || 0, o.s || 1, dirNow); self.pose({});
    return self;
  };
  R.blink = (t, seed = 1) => { const r = WHY.rand(seed); let tt = r() * 2; while (tt < t - .2) tt += 2.8 + r() * 2.4; const d = Math.abs(t - tt); return d < .09 ? 1 - d / .09 : 0; };
})(window);
