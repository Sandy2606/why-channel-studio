/* WHY? engine — adult character rig (3/4 side view, ~7.5 heads tall, natural proportions).
   Origin = ground point between the feet, facing +x. Height ≈ 760 units at scale 1.
     const p = WHY.rig.person(parent, D, WHY.rig.CAST.traveller, {x, y, s, dir});
     p.pose({ walk: phase, lean, headA, armF:[shoulder,elbow], armB:[..], legF:[thigh,knee], legB:[..],
              reachF:[x,y] (local coords, two-bone IK), handF:'grip'|'open'|'point', blink, talk });
     p.place(x, y, s, dir);  p.hand('F') → world [x,y] of the front hand (to attach props).
   Costume presets live in CAST; add new ones there (each production adds the people it needs). */
(function (W) {
  const WHY = W.WHY, { E, G, M, C } = WHY;
  const R = WHY.rig = {};

  R.CAST = {
    traveller: { body: 'm', skin: '#B9835A', hair: '#1B1612', hairStyle: 'side', beard: true, top: '#1F2C44', topStyle: 'overshirt', inner: '#EDEAE3', pants: '#6E6A62', shoe: '#E9E6DF', sole: '#9b968c', watch: true },
    agent: { body: 'f', skin: '#C79268', hair: '#20150F', hairStyle: 'bun', top: '#1E4E5C', topStyle: 'blazer', inner: '#F2EFE8', scarf: '#FFB224', pants: '#1E3B45', shoe: '#1a1a1a', sole: '#111', lanyard: true },
    officer: { body: 'm', skin: '#A8714B', hair: '#15110E', hairStyle: 'crop', top: '#26324A', topStyle: 'uniform', inner: '#26324A', pants: '#26324A', shoe: '#141414', sole: '#0c0c0c', cap: '#1B2438' },
    handler: { body: 'm', skin: '#9C6644', hair: '#18120E', hairStyle: 'crop', beard: true, top: '#2E3338', topStyle: 'hivis', inner: '#2E3338', pants: '#2E3338', shoe: '#1a1a1a', sole: '#111', vest: '#D7F23A' },
    crowdA: { body: 'f', skin: '#C08A60', hair: '#2A1A12', hairStyle: 'long', top: '#7C5A8C', topStyle: 'sweater', inner: '#7C5A8C', pants: '#3B3E48', shoe: '#2a2a2a', sole: '#111' },
    crowdB: { body: 'm', skin: '#D2A07A', hair: '#3A2A1E', hairStyle: 'side', top: '#5E6E52', topStyle: 'overshirt', inner: '#ddd', pants: '#2F3440', shoe: '#5a4636', sole: '#2b221a' },
    crowdC: { body: 'm', skin: '#8E5E3E', hair: '#111', hairStyle: 'crop', beard: true, top: '#A9542E', topStyle: 'sweater', inner: '#A9542E', pants: '#4A4F58', shoe: '#ddd', sole: '#999' },
    crowdD: { body: 'f', skin: '#B57E56', hair: '#140f0c', hairStyle: 'bun', top: '#C7B79A', topStyle: 'blazer', inner: '#fff', pants: '#6A5A48', shoe: '#2a2a2a', sole: '#111' }
  };

  /* tapered limb with round ends: p0→p1, widths w0,w1 */
  R.limb = function (p0, p1, w0, w1) {
    const dx = p1[0] - p0[0], dy = p1[1] - p0[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L, r0 = w0 / 2, r1 = w1 / 2;
    const a = [p0[0] + nx * r0, p0[1] + ny * r0], b = [p1[0] + nx * r1, p1[1] + ny * r1], c = [p1[0] - nx * r1, p1[1] - ny * r1], d = [p0[0] - nx * r0, p0[1] - ny * r0];
    const f = v => v.toFixed(1);
    return `M${f(a[0])},${f(a[1])}L${f(b[0])},${f(b[1])}A${f(r1)},${f(r1)} 0 0 0 ${f(c[0])},${f(c[1])}L${f(d[0])},${f(d[1])}A${f(r0)},${f(r0)} 0 0 0 ${f(a[0])},${f(a[1])}Z`;
  };
  const add = (a, b) => [a[0] + b[0], a[1] + b[1]];
  const down = (L, ang) => [Math.sin(M.rad(ang)) * L, Math.cos(M.rad(ang)) * L]; /* vector of length L, ang deg from straight down, + = forward */
  const up = (L, ang) => [Math.sin(M.rad(ang)) * L, -Math.cos(M.rad(ang)) * L]; /* vector straight up tilted forward by ang */

  /* two-bone IK: from root to target with lengths l1,l2; bend sign +1 elbow back (arms), -1 knee forward */
  R.ik = function (root, tgt, l1, l2, bend = 1) {
    let dx = tgt[0] - root[0], dy = tgt[1] - root[1], d = Math.hypot(dx, dy); d = M.clamp(d, Math.abs(l1 - l2) + 1, l1 + l2 - .5);
    const base = Math.atan2(dx, dy) * 180 / Math.PI; /* angle from down, + forward */
    const a = Math.acos(M.clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)) * 180 / Math.PI;
    const b = Math.acos(M.clamp((l1 * l1 + l2 * l2 - d * d) / (2 * l1 * l2), -1, 1)) * 180 / Math.PI;
    const up = base - bend * a;            /* upper segment angle */
    return [up, bend * (180 - b)];          /* [upper angle, joint bend] */
  };

  R.person = function (par, D, c, o = {}) {
    const f = c.body === 'f', g = G(par), inner = G(g);
    const S = { hip: f ? 372 : 382, torso: f ? 222 : 236, neck: 30, ua: f ? 138 : 148, fa: f ? 120 : 128, th: f ? 182 : 188, sh: f ? 176 : 182, shW: f ? 40 : 46 };
    const skinS = C.shade(c.skin, .8), skinL = C.mix(c.skin, '#ffffff', .12);
    const topS = C.shade(c.top, .72), topL = C.mix(c.top, '#ffffff', .1), pantS = C.shade(c.pants, .72);
    const el = {};
    const P = (k, a) => el[k] = WHY.path(inner, '', a);
    /* back side (darker) */
    P('armB_u', { fill: C.shade(c.top, .62) }); P('armB_f', { fill: C.shade(c.top, .6) }); P('handB', { fill: skinS });
    P('legB_t', { fill: C.shade(c.pants, .62) }); P('legB_s', { fill: C.shade(c.pants, .6) }); P('shoeB', { fill: C.shade(c.shoe, .7) }); P('soleB', { fill: c.sole });
    /* torso */
    P('legF_t', { fill: c.pants }); P('legF_s', { fill: c.pants }); P('legF_hl', { fill: '#fff', opacity: .07 });
    P('shoeF', { fill: c.shoe }); P('soleF', { fill: c.sole }); P('shoeHL', { fill: '#fff', opacity: .25 });
    P('neck', { fill: skinS });
    P('torso', { fill: D.lin([[0, topL], [.55, c.top], [1, topS]], 0, 0, 1, 0) });
    P('inner', { fill: c.inner });
    P('torsoShade', { fill: '#000', opacity: .16 });
    P('detail', { fill: 'none', stroke: C.shade(c.top, .55), 'stroke-width': 3, 'stroke-linecap': 'round' });
    if (c.vest) { P('vest', { fill: c.vest }); P('vestBand', { fill: '#E9ECEF' }); }
    if (c.scarf) P('scarf', { fill: c.scarf });
    if (c.lanyard) { P('lanyard', { fill: 'none', stroke: '#C9372C', 'stroke-width': 5 }); P('badge', { fill: '#F4F1EA', stroke: '#999', 'stroke-width': 1.5 }); }
    /* head */
    const head = G(inner); el.head = head;
    if (c.hairStyle === 'bun') E('circle', { cx: -40, cy: -22, r: 20, fill: c.hair }, head);
    if (c.hairStyle === 'long') WHY.path(head, 'M-50,-20 Q-62,40 -40,92 L-8,92 Q-20,40 -14,-6Z', { fill: c.hair });
    E('ellipse', { cx: -6, cy: -6, rx: 47, ry: 52, fill: c.hair }, head);
    WHY.path(head, 'M-40,-8 Q-44,-56 2,-58 Q40,-58 46,-16 L48,8 Q50,30 40,44 Q28,58 8,60 Q-16,60 -30,44 Q-42,28 -40,-8Z', { fill: D.lin([[0, skinS], [.45, c.skin], [1, skinL]], 0, 0, 1, 0) });
    WHY.path(head, 'M46,-2 L60,20 Q62,26 54,28 L46,28', { fill: c.skin }); /* nose */
    WHY.path(head, 'M50,26 Q55,27 54,28', { fill: 'none', stroke: skinS, 'stroke-width': 2 });
    E('ellipse', { cx: -18, cy: 6, rx: 9, ry: 14, fill: skinS }, head); E('ellipse', { cx: -17, cy: 6, rx: 5, ry: 9, fill: C.shade(c.skin, .7) }, head); /* ear */
    if (c.beard) WHY.path(head, 'M-24,24 Q-20,52 4,60 Q30,60 42,44 Q46,36 44,30 Q36,40 22,40 Q4,40 -6,30Z', { fill: c.hair, opacity: .55 });
    el.brow = WHY.path(head, 'M22,-8 L42,-10', { stroke: c.hair, 'stroke-width': 5, 'stroke-linecap': 'round' });
    el.eye = E('ellipse', { cx: 34, cy: 4, rx: 4.6, ry: 4, fill: '#1a120d' }, head);
    el.lid = WHY.path(head, 'M28,0 Q34,-3 40,0', { fill: 'none', stroke: C.shade(c.skin, .6), 'stroke-width': 2 });
    el.mouth = WHY.path(head, 'M32,40 Q40,42 46,38', { fill: 'none', stroke: C.shade(c.skin, .55), 'stroke-width': 3, 'stroke-linecap': 'round' });
    /* hair cap */
    const hairD = { side: 'M-46,-4 Q-50,-60 6,-62 Q44,-62 50,-24 Q30,-38 6,-36 Q-14,-34 -22,-22 Q-30,-12 -34,6Z', bun: 'M-46,0 Q-50,-60 6,-62 Q46,-60 50,-20 Q24,-40 -4,-34 Q-24,-28 -34,8Z', crop: 'M-44,-2 Q-46,-58 4,-60 Q40,-60 47,-26 Q26,-42 2,-42 Q-22,-38 -32,4Z', long: 'M-48,0 Q-52,-62 6,-62 Q48,-60 50,-18 Q22,-40 -6,-34 Q-28,-26 -36,12Z' }[c.hairStyle] || '';
    WHY.path(head, hairD, { fill: c.hair }); WHY.path(head, hairD, { fill: '#fff', opacity: .06, transform: 'translate(-3,-3)' });
    if (c.cap) { WHY.path(head, 'M-46,-10 Q-46,-66 4,-66 Q48,-64 50,-16Z', { fill: c.cap }); WHY.path(head, 'M30,-18 Q64,-18 74,-8 L44,-6Z', { fill: C.shade(c.cap, .7) }); }
    /* front arm on top */
    P('armF_u', { fill: D.lin([[0, topL], [1, c.top]], 0, 0, 1, 0) }); P('armF_f', { fill: c.top }); P('cuff', { fill: c.inner });
    if (c.watch) P('watch', { fill: '#222' });
    const handF = G(inner); el.handF = handF;
    el.palmF = WHY.path(handF, '', { fill: c.skin }); el.thumbF = WHY.path(handF, '', { fill: skinS }); el.knF = WHY.path(handF, '', { fill: 'none', stroke: skinS, 'stroke-width': 2 });

    const self = { g, inner, el, c, S, x: 0, y: 0, s: 1, dir: 1, j: {} };
    self.place = (x, y, s = self.s, dir = self.dir) => { Object.assign(self, { x, y, s, dir }); g.setAttribute('transform', `translate(${x.toFixed(1)},${y.toFixed(1)}) scale(${(s * dir).toFixed(4)},${s.toFixed(4)})`); return self; };
    self.hand = (k = 'F') => { const h = self.j['wr' + k]; return [self.x + h[0] * self.s * self.dir, self.y + h[1] * self.s]; };
    self.local = (wx, wy) => [(wx - self.x) / (self.s * self.dir), (wy - self.y) / self.s];

    function handShape(wr, ang, mode) {
      const fv = down(1, ang), nv = [-fv[1], fv[0]], pt = (a, b) => [wr[0] + fv[0] * a + nv[0] * b, wr[1] + fv[1] * a + nv[1] * b], q = p => p[0].toFixed(1) + ',' + p[1].toFixed(1);
      const len = mode === 'grip' ? 38 : 50, w = 13;
      const palm = `M${q(pt(-4, -w))}L${q(pt(len * .62, -w - 2))}Q${q(pt(len + 6, -w + 2))} ${q(pt(len, 2))}Q${q(pt(len - 2, w))} ${q(pt(len * .6, w))}L${q(pt(-4, w - 2))}Z`;
      const thumb = mode === 'point' ? '' : `M${q(pt(6, w - 4))}Q${q(pt(20, w + 12))} ${q(pt(32, w + 6))}Q${q(pt(34, w))} ${q(pt(22, w - 2))}Z`;
      const kn = mode === 'grip' ? `M${q(pt(len * .55, -w))}Q${q(pt(len + 2, -8))} ${q(pt(len * .7, w - 2))}` : '';
      return [palm, thumb, kn];
    }

    self.pose = function (p = {}) {
      let lean = p.lean || 0, bob = 0;
      let armF = p.armF || [6, 10], armB = p.armB || [-6, 10], legF = p.legF || [3, 2], legB = p.legB || [-3, 2];
      let footF = 0, footB = 0;
      if (p.walk !== undefined) {
        const ph = p.walk, sw = p.stride || 1, s1 = Math.sin(ph), c1 = Math.cos(ph);
        const fl = q => 5 + 50 * sw * Math.pow(Math.max(0, Math.cos(q + .7)), 2);
        legF = [22 * sw * s1, fl(ph)];
        legB = [-22 * sw * s1, fl(ph + Math.PI)];
        footF = s1 < -0.3 ? -22 * (-s1 - .3) : 0; footB = s1 > 0.3 ? -22 * (s1 - .3) : 0;
        if (!p.armF) armF = [-20 * sw * s1, 14 + 12 * Math.max(0, s1)];
        if (!p.armB) armB = [20 * sw * s1, 14 + 12 * Math.max(0, -s1)];
        bob = -7 * Math.cos(2 * ph) * sw; lean += 3 * sw;
      }
      const hip = [p.hipX || 0, -S.hip - bob + (p.crouch || 0)];
      const sho = add(hip, up(S.torso, lean)); /* down with negative length = up */
      const shF = add(sho, up(8, lean)), shB = add(add(sho, [-10, 0]), up(6, lean));
      const neckTop = add(sho, up(S.neck, lean + (p.neckA || 0)));
      /* arms (IK if reach target) */
      const arm = (sh, a, tgt) => { let up = a[0], bend = a[1]; if (tgt) [up, bend] = R.ik(sh, tgt, S.ua, S.fa, 1); const elb = add(sh, down(S.ua, up)), wr = add(elb, down(S.fa, up + bend)); return { up, bend, elb, wr }; };
      const aF = arm(shF, armF, p.reachF), aB = arm(shB, armB, p.reachB);
      /* legs */
      const hipF = add(hip, [8, 0]), hipB = add(hip, [-8, 0]);
      const leg = (hp, l, ft) => { const kn = add(hp, down(S.th, l[0])), an = add(kn, down(S.sh, l[0] - l[1])); return { kn, an, ft }; };
      const lF = leg(hipF, legF, footF), lB = leg(hipB, legB, footB);
      /* ground: lowest ankle sits at y=-14 (shoe height) when walking/standing */
      const low = Math.max(lF.an[1], lB.an[1]), dy = p.free ? 0 : (-16 - low);
      const sh = v => [v[0], v[1] + dy];
      [aF, aB].forEach(a => { a.elb = sh(a.elb); a.wr = sh(a.wr); }); [lF, lB].forEach(l => { l.kn = sh(l.kn); l.an = sh(l.an); });
      const H2 = sh(hip), SH = sh(sho), SF = sh(shF), SB = sh(shB), NT = sh(neckTop), HF = sh(hipF), HB = sh(hipB);
      self.j = { hip: H2, sho: SH, wrF: aF.wr, wrB: aB.wr, elbF: aF.elb, neck: NT };
      const set = (k, d) => el[k] && el[k].setAttribute('d', d);
      /* legs */
      set('legB_t', R.limb(HB, lB.kn, f ? 54 : 60, 44)); set('legB_s', R.limb(lB.kn, lB.an, 44, f ? 30 : 34));
      set('legF_t', R.limb(HF, lF.kn, f ? 56 : 62, 46)); set('legF_s', R.limb(lF.kn, lF.an, 46, f ? 31 : 36));
      set('legF_hl', R.limb(add(HF, [-14, 4]), add(lF.kn, [-12, 0]), 12, 8));
      const shoe = (an, ft, fw) => { const a = M.rad(ft), cs = Math.cos(a), sn = Math.sin(a), T = (x, y) => [an[0] + x * cs - y * sn, an[1] + 14 + x * sn + y * cs], q = v => v[0].toFixed(1) + ',' + v[1].toFixed(1);
        return [`M${q(T(-20, -22))}Q${q(T(10, -26))} ${q(T(30, -10))}Q${q(T(60 * fw, -6))} ${q(T(62 * fw, 4))}L${q(T(62 * fw, 8))}L${q(T(-22, 8))}Z`, `M${q(T(-22, 4))}L${q(T(63 * fw, 4))}L${q(T(63 * fw, 12))}L${q(T(-22, 12))}Z`, `M${q(T(-12, -18))}Q${q(T(14, -20))} ${q(T(26, -10))}L${q(T(4, -10))}Z`]; };
      const sF = shoe(lF.an, lF.ft, f ? .9 : 1), sB = shoe(lB.an, lB.ft, f ? .9 : 1);
      set('shoeF', sF[0]); set('soleF', sF[1]); set('shoeHL', sF[2]); set('shoeB', sB[0]); set('soleB', sB[1]);
      /* torso (in lean frame) */
      const T = (x, y) => { const v = M.rot(x, y, M.rad(lean)); return [H2[0] + v[0], H2[1] + v[1]]; };
      const tw = f ? .9 : 1, Ht = S.torso;
      const torsoPts = [T(-46 * tw, -Ht + 6), T(-20, -Ht - 6), T(30 * tw, -Ht - 2), T(48 * tw, -Ht + 30), T((f ? 50 : 46) * tw, -Ht * .62), T((f ? 34 : 40) * tw, -Ht * .34), T(46 * tw, 6), T(-48 * tw, 6), T(-42 * tw, -Ht * .3), T(-54 * tw, -Ht * .7)];
      set('torso', WHY.roundPoly(torsoPts, 22));
      set('torsoShade', WHY.roundPoly([T(18 * tw, -Ht + 10), T(48 * tw, -Ht + 30), T(46 * tw, -Ht * .62), T(40 * tw, -Ht * .34), T(46 * tw, 6), T(20 * tw, 6)], 14));
      const q = v => v[0].toFixed(1) + ',' + v[1].toFixed(1);
      if (c.topStyle === 'blazer' || c.topStyle === 'overshirt') {
        set('inner', `M${q(T(4, -Ht - 4))}L${q(T(30 * tw, -Ht - 1))}L${q(T(34 * tw, -Ht * .55))}L${q(T(16, -Ht * .5))}Z`);
        set('detail', `M${q(T(28 * tw, -Ht))}L${q(T(14, -Ht * .52))}L${q(T(20, 0))}M${q(T(-6, -Ht * .3))}L${q(T(26, -Ht * .3))}`);
      } else if (c.topStyle === 'hivis' || c.topStyle === 'uniform') {
        set('inner', ''); set('detail', `M${q(T(10, -Ht + 2))}L${q(T(14, 0))}M${q(T(-20, -Ht * .72))}L${q(T(8, -Ht * .72))}`);
      } else { set('inner', ''); set('detail', `M${q(T(0, -Ht - 4))}Q${q(T(18, -Ht + 18))} ${q(T(30 * tw, -Ht))}M${q(T(-40, -10))}L${q(T(42, -10))}`); }
      if (c.vest) { set('vest', WHY.roundPoly([T(-48, -Ht + 20), T(-10, -Ht - 2), T(-2, -Ht * .3), T(10, -Ht - 2), T(46, -Ht + 26), T(44, 2), T(-48, 2)], 10)); set('vestBand', `M${q(T(-48, -Ht * .42))}L${q(T(44, -Ht * .42))}L${q(T(44, -Ht * .34))}L${q(T(-48, -Ht * .34))}Z`); }
      if (c.scarf) set('scarf', `M${q(T(0, -Ht - 6))}Q${q(T(22, -Ht + 6))} ${q(T(34, -Ht - 2))}L${q(T(30, -Ht + 34))}Q${q(T(20, -Ht + 14))} ${q(T(6, -Ht + 8))}Z`);
      if (c.lanyard) { set('lanyard', `M${q(T(-6, -Ht - 4))}Q${q(T(10, -Ht * .7))} ${q(T(24, -Ht * .56))}Q${q(T(36, -Ht * .7))} ${q(T(32, -Ht - 2))}`); set('badge', `M${q(T(14, -Ht * .56))}L${q(T(36, -Ht * .56))}L${q(T(36, -Ht * .4))}L${q(T(14, -Ht * .4))}Z`); }
      /* neck + head */
      set('neck', R.limb(add(SH, down(4, lean)), NT, 32, 30));
      const hd = add(NT, up(40, lean + (p.neckA || 0) + (p.headA || 0) * .4));
      el.head.setAttribute('transform', `translate(${hd[0].toFixed(1)},${hd[1].toFixed(1)}) rotate(${(lean * .5 + (p.headA || 0)).toFixed(2)})`);
      const bl = p.blink ? M.clamp(p.blink) : 0; el.eye.setAttribute('ry', (4 * (1 - bl) + .4).toFixed(2));
      el.mouth.setAttribute('d', p.talk ? `M32,40 Q40,${42 + 6 * p.talk} 46,38` : (p.smile ? 'M31,38 Q40,45 47,36' : 'M32,40 Q40,42 46,38'));
      /* arms */
      set('armB_u', R.limb(SB, aB.elb, f ? 40 : 46, 38)); set('armB_f', R.limb(aB.elb, aB.wr, 38, 30));
      set('armF_u', R.limb(SF, aF.elb, f ? 42 : 48, 40)); set('armF_f', R.limb(aF.elb, aF.wr, 40, 31));
      const fa = aF.up + aF.bend, cv = down(10, fa);
      set('cuff', R.limb(add(aF.wr, [-cv[0] * 1.2, -cv[1] * 1.2]), aF.wr, 33, 33));
      if (c.watch) set('watch', R.limb(add(aF.wr, [-cv[0] * .4, -cv[1] * .4]), add(aF.wr, [cv[0] * .3, cv[1] * .3]), 30, 30));
      const hs = handShape(aF.wr, fa + (p.handAF || 0), p.handF || 'open');
      el.palmF.setAttribute('d', hs[0]); el.thumbF.setAttribute('d', hs[1]); el.knF.setAttribute('d', hs[2]);
      const hb = handShape(aB.wr, aB.up + aB.bend, p.handB || 'open'); set('handB', hb[0]);
      return self;
    };
    self.place(o.x || 0, o.y || 0, o.s || 1, o.dir || 1); self.pose({});
    return self;
  };
  /* blink schedule helper: natural blinks every ~3–5 s */
  R.blink = (t, seed = 1) => { const r = WHY.rand(seed); let tt = r() * 2; while (tt < t - .2) tt += 2.8 + r() * 2.4; const d = Math.abs(t - tt); return d < .09 ? 1 - d / .09 : 0; };
})(window);
