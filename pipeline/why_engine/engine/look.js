/* WHY? engine — look: the "WHY? Documentary" finish. Light, shadow, texture, haze, iso shading.
   Rule of thumb: every object gets (1) a base colour, (2) a light side and a shadow side,
   (3) a contact shadow, (4) haze if it is far away. The grain + vignette pass goes on last. */
(function (W) {
  const WHY = W.WHY, { E, G, M, C } = WHY;
  const L = WHY.look = {};

  /* light comes from the upper left by default; k>1 lightens, k<1 darkens */
  L.faces = (col) => ({ top: C.mix(col, '#ffffff', .16), left: col, right: C.shade(col, .72), edge: C.mix(col, '#ffffff', .38), dark: C.shade(col, .5) });

  /* film grain: generated once into a PNG, then just jittered each frame (cheap) */
  let GRAIN = null;
  L.grainURL = function () {
    if (GRAIN) return GRAIN;
    const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d'), im = x.createImageData(512, 512), r = WHY.rand(7);
    for (let i = 0; i < im.data.length; i += 4) { const v = r() * 255; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; }
    x.putImageData(im, 0, 0); return GRAIN = c.toDataURL('image/png');
  };
  /* finishing pass: grain + vignette + optional colour grade wash. Returns {update(t)} */
  L.finish = function (par, D, st, o = {}) {
    if (typeof o === 'string') o = WHY.style(o);
    const g = G(par, { 'pointer-events': 'none' });
    const grade = o.grade ? E('rect', { x: 0, y: 0, width: st.W, height: st.H, fill: o.grade, opacity: o.gradeK || .08, style: 'mix-blend-mode:soft-light' }, g) : null;
    E('rect', { x: 0, y: 0, width: st.W, height: st.H, fill: D.rad([[0, '#000', 0], [.62, '#000', 0], [1, '#000', o.vignette === undefined ? .55 : o.vignette]], .5, .48, .78) }, g);
    const gr = E('image', { href: L.grainURL(), x: -64, y: -64, width: st.W + 128, height: st.H + 128, preserveAspectRatio: 'none', opacity: o.grain === undefined ? .07 : o.grain, style: 'mix-blend-mode:overlay' }, g);
    return { g, update(t) { const f = Math.floor(t * 24); const r = WHY.rand(f * 7 + 3); WHY.tf(gr, -r() * 64, -r() * 64); } };
  };

  /* contact shadow under an object */
  L.shadow = (par, D, cx, cy, rx, ry, k = .45, col = '#000') => E('ellipse', { cx, cy, rx, ry, fill: D.rad([[0, col, k], [.55, col, k * .55], [1, col, 0]]) }, par);
  /* light pool on a floor or wall */
  L.pool = (par, D, cx, cy, rx, ry, col = '#fff6e0', k = .5) => E('ellipse', { cx, cy, rx, ry, fill: D.rad([[0, col, k], [.5, col, k * .35], [1, col, 0]]), style: 'mix-blend-mode:screen' }, par);
  /* volumetric shaft from a window or lamp: a soft trapezoid */
  L.shaft = function (par, D, x, y, wTop, wBot, len, ang, col = '#fff3d6', k = .22) {
    const g = G(par, { style: 'mix-blend-mode:screen' }); WHY.tf(g, x, y, 1, ang);
    WHY.poly(g, [[-wTop / 2, 0], [wTop / 2, 0], [wBot / 2, len], [-wBot / 2, len]], { fill: D.lin([[0, col, k], [.7, col, k * .35], [1, col, 0]]), filter: D.blur(14) });
    return g;
  };
  /* haze: mixes a colour toward the air colour by depth 0..1 */
  L.haze = (col, k, air = '#9fb3c6') => C.mix(col, air, M.clamp(k));
  /* glossy rim highlight along a path */
  L.rim = (par, d, col = '#ffffff', k = .35, w = 3) => WHY.path(par, d, { fill: 'none', stroke: col, 'stroke-opacity': k, 'stroke-width': w, 'stroke-linecap': 'round' });

  /* ---------- isometric / 2.5D ---------- */
  /* iso projection. unit u px per world unit; origin ox,oy. x → down-right, y → down-left, z → up */
  WHY.Iso = class {
    constructor(ox, oy, u = 1, ang = 30) { this.ox = ox; this.oy = oy; this.u = u; this.c = Math.cos(M.rad(ang)); this.s = Math.sin(M.rad(ang)); }
    P(x, y, z = 0) { return [this.ox + (x - y) * this.c * this.u, this.oy + (x + y) * this.s * this.u - z * this.u]; }
    /* box from (x,y,z) with size w (x), d (y), h (z). Draws the 3 visible faces. */
    box(par, x, y, z, w, d, h, col, o = {}) {
      const f = L.faces(col), P = (a, b, c) => this.P(a, b, c), g = G(par);
      const top = [P(x, y, z + h), P(x + w, y, z + h), P(x + w, y + d, z + h), P(x, y + d, z + h)];
      const left = [P(x, y + d, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x, y + d, z + h)];
      const right = [P(x + w, y, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x + w, y, z + h)];
      WHY.poly(g, left, { fill: o.leftFill || f.left });
      WHY.poly(g, right, { fill: o.rightFill || f.right });
      WHY.poly(g, top, { fill: o.topFill || f.top });
      if (o.edge !== false) WHY.path(g, `M${WHY.pts([top[3], top[0], top[1]])}`.replace(/ /g, ' L'), { fill: 'none', stroke: f.edge, 'stroke-width': o.edgeW || 2, 'stroke-opacity': .7, 'stroke-linejoin': 'round' });
      return g;
    }
    /* flat quad on a plane given 4 world points */
    quad(par, ps, a) { return WHY.poly(par, ps.map(p => this.P(...p)), a); }
  };
})(window);
