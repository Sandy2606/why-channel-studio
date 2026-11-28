/* WHY? engine — 2.5D camera with depth layers.
   depth d: 1 = focal plane (moves 1:1 with the camera), >1 = farther (moves less, smaller zoom),
   <1 = nearer (moves more). Optional depth-of-field blur by distance from the focus depth.
   Usage:
     const cam = new WHY.Camera(root, st, D);
     const far = cam.layer(3), mid = cam.layer(1), near = cam.layer(.6, {blur:true});
     cam.set({x, y, zoom, rot, focus}); // per frame
     cam.handheld(t, amount)             // subtle documentary drift (adds to set values)  */
(function (W) {
  const WHY = W.WHY, { G, M } = WHY;
  WHY.Camera = class {
    constructor(par, st, D) { this.st = st; this.D = D; this.root = G(par); this.layers = []; this.v = { x: st.W / 2, y: st.H / 2, zoom: 1, rot: 0, focus: 1 }; }
    layer(d = 1, o = {}) { const g = G(this.root); this.layers.push({ g, d, o, blur: null }); return g; }
    set(v) { Object.assign(this.v, v); this.apply(); return this; }
    handheld(t, amt = 1, seed = 3) { this._hh = { x: (WHY.noise1(t * .35, seed) - .5) * 18 * amt, y: (WHY.noise1(t * .3, seed + 9) - .5) * 14 * amt, r: (WHY.noise1(t * .25, seed + 17) - .5) * .5 * amt }; this.apply(); return this; }
    apply() {
      const { W: Wd, H } = this.st, v = this.v, hh = this._hh || { x: 0, y: 0, r: 0 };
      for (const L of this.layers) {
        const pf = 1 / L.d, zl = 1 + (v.zoom - 1) * pf;
        const cx = Wd / 2 + (v.x + hh.x - Wd / 2) * pf, cy = H / 2 + (v.y + hh.y - H / 2) * pf;
        L.g.setAttribute('transform', `translate(${Wd / 2},${H / 2}) rotate(${((v.rot + hh.r) * pf).toFixed(3)}) scale(${zl.toFixed(4)}) translate(${(-cx).toFixed(2)},${(-cy).toFixed(2)})`);
        if (L.o.blur) {
          const sd = Math.min(L.o.max || 10, Math.abs(Math.log(L.d / v.focus)) * (L.o.k || 9));
          const q = Math.round(sd * 2) / 2;
          if (q !== L.blur) { L.blur = q; if (q < .5) L.g.removeAttribute('filter'); else L.g.setAttribute('filter', this.D.blur(q)); }
        }
      }
    }
    /* screen position of a world point on layer depth d (for labels pinned to moving objects) */
    toScreen(x, y, d = 1) {
      const { W: Wd, H } = this.st, v = this.v, hh = this._hh || { x: 0, y: 0, r: 0 }, pf = 1 / d, zl = 1 + (v.zoom - 1) * pf;
      const cx = Wd / 2 + (v.x + hh.x - Wd / 2) * pf, cy = H / 2 + (v.y + hh.y - H / 2) * pf;
      const [rx, ry] = M.rot((x - cx) * zl, (y - cy) * zl, M.rad((v.rot + hh.r) * pf));
      return [Wd / 2 + rx, H / 2 + ry];
    }
  };
})(window);
