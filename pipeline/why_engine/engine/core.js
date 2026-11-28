/* WHY? engine — core: stage, SVG helpers, maths, easing, seeded randomness, defs registry.
   Everything is a pure function of time t (seconds), so a frame renders identically in the
   live preview and in the frame-exact MP4 render. Load order: core → look → camera → rig →
   props → mech → env → info → timeline → player. All modules hang off window.WHY. */
(function (W) {
  const WHY = W.WHY = W.WHY || {};
  const NS = 'http://www.w3.org/2000/svg';

  /* ---------- brand ---------- */
  WHY.BRAND = {
    ink: '#0A0A0A', cream: '#F4F1EA', amber: '#FFB224', amberDeep: '#E08A00',
    fonts: { head: "'Archivo Black', sans-serif", mono: "'Space Mono', monospace", te: "'WHY Telugu', 'Noto Sans Telugu', sans-serif" }
  };

  /* ---------- stage presets (safe areas from playbook/brand.md LAY-02 and core.Stage) ---------- */
  WHY.STAGES = {
    '9x16': { W: 1080, H: 1920, safe: { top: 230, bottom: 1520, left: 60, right: 1020 }, capY: 1446 },
    '16x9': { W: 1920, H: 1080, safe: { top: 90, bottom: 900, left: 120, right: 1800 }, capY: 960 }
  };

  /* ---------- maths & easing ---------- */
  const M = WHY.M = {
    clamp: (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)),
    lerp: (a, b, k) => a + (b - a) * k,
    inv: (a, b, x) => (x - a) / (b - a),
    smooth: k => { k = M.clamp(k); return k * k * (3 - 2 * k); },
    ease: k => { k = M.clamp(k); return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; },
    out: k => 1 - Math.pow(1 - M.clamp(k), 3),
    in: k => Math.pow(M.clamp(k), 3),
    back: (k, s = 1.4) => { k = M.clamp(k) - 1; return 1 + (s + 1) * k * k * k + s * k * k; },
    /* eased progress of t between a and b */
    p: (t, a, b, fn = M.ease) => fn(M.clamp((t - a) / (b - a))),
    /* fade in over [a,b], out over [c,d] */
    win: (t, a, b, c, d) => Math.min(M.p(t, a, b, M.smooth), 1 - M.p(t, c, d, M.smooth)),
    /* critically damped settle for "physical" overshoot: k in 0..1 → value with small wobble */
    settle: (k, wob = .08, freq = 3) => { k = M.clamp(k); return 1 - Math.exp(-6 * k) * Math.cos(freq * Math.PI * k) * (1 - wob) - (k >= 1 ? 0 : 0); },
    /* keyframes: [[t,v],...] eased between keys */
    keys: (t, ks, fn = M.ease) => {
      if (t <= ks[0][0]) return ks[0][1];
      for (let i = 1; i < ks.length; i++) if (t <= ks[i][0]) { const [t0, v0] = ks[i - 1], [t1, v1] = ks[i]; return Array.isArray(v0) ? v0.map((v, j) => M.lerp(v, v1[j], fn((t - t0) / (t1 - t0)))) : M.lerp(v0, v1, fn((t - t0) / (t1 - t0))); }
      return ks[ks.length - 1][1];
    },
    rad: d => d * Math.PI / 180,
    rot: (x, y, a) => { const c = Math.cos(a), s = Math.sin(a); return [x * c - y * s, x * s + y * c]; }
  };

  /* seeded random: stable across frames */
  WHY.rand = function (seed) { let s = seed >>> 0 || 1; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; };
  WHY.noise1 = (x, seed = 1) => { const i = Math.floor(x), f = x - i, r = n => { const v = Math.sin((n + seed * 131) * 127.1) * 43758.5453; return v - Math.floor(v); }; return M.lerp(r(i), r(i + 1), f * f * (3 - 2 * f)); };

  /* ---------- colour ---------- */
  const C = WHY.C = {
    hex: h => { h = h.replace('#', ''); if (h.length === 3) h = h.split('').map(c => c + c).join(''); return [0, 2, 4].map(i => parseInt(h.substr(i, 2), 16)); },
    str: a => '#' + a.map(v => Math.round(M.clamp(v, 0, 255)).toString(16).padStart(2, '0')).join(''),
    mix: (a, b, k) => C.str(C.hex(a).map((v, i) => M.lerp(v, C.hex(b)[i], k))),
    shade: (a, k) => C.str(C.hex(a).map(v => v * k)),
    tint: (a, k) => C.mix(a, '#ffffff', k)
  };

  /* ---------- SVG element helpers ---------- */
  function E(tag, attrs, par) { const n = document.createElementNS(NS, tag); if (attrs) for (const k in attrs) if (attrs[k] !== undefined && attrs[k] !== null) n.setAttribute(k, attrs[k]); if (par) par.appendChild(n); return n; }
  WHY.E = E;
  WHY.G = (par, a) => E('g', a, par);
  WHY.path = (par, d, a = {}) => E('path', Object.assign({ d }, a), par);
  WHY.T = function (par, x, y, str, a = {}) { const t = E('text', Object.assign({ x, y, 'text-anchor': 'middle' }, a), par); t.textContent = str; return t; };
  /* transforms */
  WHY.tf = (n, x = 0, y = 0, s = 1, r = 0, sy) => n.setAttribute('transform', `translate(${x.toFixed ? x.toFixed(2) : x},${y.toFixed ? y.toFixed(2) : y})${r ? ` rotate(${r.toFixed(3)})` : ''}${s !== 1 || sy !== undefined ? ` scale(${s}${sy !== undefined ? ',' + sy : ''})` : ''}`);
  WHY.op = (n, v) => { v = M.clamp(v); n.setAttribute('opacity', v.toFixed(3)); n.style.display = v <= 0.001 ? 'none' : ''; };
  WHY.attr = (n, a) => { for (const k in a) n.setAttribute(k, a[k]); };
  /* polygon string from points */
  WHY.pts = arr => arr.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ');
  WHY.poly = (par, arr, a = {}) => E('polygon', Object.assign({ points: WHY.pts(arr) }, a), par);
  /* rounded-corner path through points (closed) */
  WHY.roundPoly = function (arr, r) {
    let d = '';
    for (let i = 0; i < arr.length; i++) {
      const p0 = arr[(i - 1 + arr.length) % arr.length], p1 = arr[i], p2 = arr[(i + 1) % arr.length];
      const v1 = [p0[0] - p1[0], p0[1] - p1[1]], v2 = [p2[0] - p1[0], p2[1] - p1[1]];
      const l1 = Math.hypot(...v1), l2 = Math.hypot(...v2), rr = Math.min(r, l1 / 2, l2 / 2);
      const a = [p1[0] + v1[0] / l1 * rr, p1[1] + v1[1] / l1 * rr], b = [p1[0] + v2[0] / l2 * rr, p1[1] + v2[1] / l2 * rr];
      d += (i ? 'L' : 'M') + a[0].toFixed(1) + ',' + a[1].toFixed(1) + 'Q' + p1[0].toFixed(1) + ',' + p1[1].toFixed(1) + ' ' + b[0].toFixed(1) + ',' + b[1].toFixed(1);
    }
    return d + 'Z';
  };

  /* smooth curve through points (Catmull-Rom → cubic Bézier). closed: wrap around */
  WHY.smooth = function (P, closed = true, k = .5) {
    const n = P.length, f = v => v.toFixed(1), at = i => P[closed ? (i + n) % n : Math.max(0, Math.min(n - 1, i))];
    let d = `M${f(P[0][0])},${f(P[0][1])}`;
    for (let i = 0; i < (closed ? n : n - 1); i++) {
      const p0 = at(i - 1), p1 = at(i), p2 = at(i + 1), p3 = at(i + 2);
      const c1 = [p1[0] + (p2[0] - p0[0]) * k / 3, p1[1] + (p2[1] - p0[1]) * k / 3], c2 = [p2[0] - (p3[0] - p1[0]) * k / 3, p2[1] - (p3[1] - p1[1]) * k / 3];
      d += `C${f(c1[0])},${f(c1[1])} ${f(c2[0])},${f(c2[1])} ${f(p2[0])},${f(p2[1])}`;
    }
    return d + (closed ? 'Z' : '');
  };
  /* ---------- defs registry: gradients / filters made once per scene build ---------- */
  WHY.Defs = class {
    constructor(svgDefs) { this.d = svgDefs; this.n = 0; this.cache = {}; }
    id(p) { return p + '_' + (++this.n) + '_' + Math.floor(Math.random() * 1e6).toString(36); }
    lin(stops, x1 = 0, y1 = 0, x2 = 0, y2 = 1, extra = {}) {
      const key = 'l' + JSON.stringify([stops, x1, y1, x2, y2, extra]); if (this.cache[key]) return this.cache[key];
      const id = this.id('lg'), g = E('linearGradient', Object.assign({ id, x1, y1, x2, y2 }, extra), this.d);
      stops.forEach(s => E('stop', { offset: s[0], 'stop-color': s[1], 'stop-opacity': s[2] === undefined ? 1 : s[2] }, g));
      return this.cache[key] = `url(#${id})`;
    }
    rad(stops, cx = .5, cy = .5, r = .5, extra = {}) {
      const key = 'r' + JSON.stringify([stops, cx, cy, r, extra]); if (this.cache[key]) return this.cache[key];
      const id = this.id('rg'), g = E('radialGradient', Object.assign({ id, cx, cy, r }, extra), this.d);
      stops.forEach(s => E('stop', { offset: s[0], 'stop-color': s[1], 'stop-opacity': s[2] === undefined ? 1 : s[2] }, g));
      return this.cache[key] = `url(#${id})`;
    }
    blur(sd) { const key = 'b' + sd; if (this.cache[key]) return this.cache[key]; const id = this.id('bl'); const f = E('filter', { id, x: '-30%', y: '-30%', width: '160%', height: '160%' }, this.d); E('feGaussianBlur', { stdDeviation: sd }, f); return this.cache[key] = `url(#${id})`; }
    glow(sd, col, k = 1) {
      const key = 'g' + sd + col + k; if (this.cache[key]) return this.cache[key];
      const id = this.id('gl'), f = E('filter', { id, x: '-50%', y: '-50%', width: '200%', height: '200%' }, this.d);
      E('feGaussianBlur', { in: 'SourceGraphic', stdDeviation: sd, result: 'b' }, f);
      E('feColorMatrix', { in: 'b', type: 'matrix', values: `0 0 0 0 ${C.hex(col)[0] / 255} 0 0 0 0 ${C.hex(col)[1] / 255} 0 0 0 0 ${C.hex(col)[2] / 255} 0 0 0 ${k} 0`, result: 'c' }, f);
      const m = E('feMerge', {}, f); E('feMergeNode', { in: 'c' }, m); E('feMergeNode', { in: 'SourceGraphic' }, m);
      return this.cache[key] = `url(#${id})`;
    }
    blurXY(sx, sy) { const key = 'bx' + sx + '_' + sy; if (this.cache[key]) return this.cache[key]; const id = this.id('bx'); const f = E('filter', { id, x: '-20%', y: '-20%', width: '140%', height: '140%' }, this.d); E('feGaussianBlur', { stdDeviation: sx + ' ' + sy }, f); return this.cache[key] = `url(#${id})`; }
    clip(build) { const id = this.id('cp'), c = E('clipPath', { id }, this.d); build(c); return `url(#${id})`; }
    mask(build) { const id = this.id('mk'), c = E('mask', { id, maskUnits: 'userSpaceOnUse' }, this.d); build(c); return `url(#${id})`; }
  };
})(window);
