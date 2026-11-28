/* WHY? engine — information graphics in the WHY? brand (LAY-02: labels ≥52 px on solid cards,
   connected to their subject with leader lines; captions are handled outside the scene).
     WHY.info.chip(par, text, {lang, accent, size, fg, bg})  → g (measured to fit its text)
     WHY.info.leader(par, col) → line;  WHY.info.setLeader(line, x1,y1,x2,y2,k)
     WHY.info.inkPanel(par, D, st) → {update(t)}   ink background, drifting grid, amber glow */
(function (W) {
  const WHY = W.WHY, { E, G, M, T } = WHY, BR = WHY.BRAND;
  const I = WHY.info = {};
  I.font = lang => lang === 'te' ? BR.fonts.te : BR.fonts.head;
  I.chip = function (par, text, o = {}) {
    const g = G(par), size = o.size || (o.lang === 'te' ? 56 : 52), pad = o.pad || 42, accent = o.accent || BR.amber;
    const r = E('rect', { x: -100, y: -size * 1.0, height: size * 2, width: 200, rx: size * .52, fill: o.bg || 'rgba(12,12,12,.92)' }, g);
    const bar = o.bar === false ? null : E('rect', { x: -100, y: -size * .62, width: 10, height: size * 1.24, rx: 3, fill: accent }, g);
    const t = T(g, 0, size * .36, text, { 'font-family': I.font(o.lang), 'font-weight': o.lang === 'te' ? 900 : 400, 'font-size': size, fill: o.fg || BR.cream });
    let tw = t.getComputedTextLength(); const maxW = o.maxW || 960;
    if (tw > maxW - 2 * pad) { t.setAttribute('textLength', maxW - 2 * pad); t.setAttribute('lengthAdjust', 'spacingAndGlyphs'); tw = maxW - 2 * pad; }
    const w = tw + 2 * pad + (bar ? 12 : 0); r.setAttribute('x', -w / 2); r.setAttribute('width', w); if (bar) bar.setAttribute('x', -w / 2 + 16); if (bar) t.setAttribute('x', 8);
    g._w = w; g._h = size * 2; return g;
  };
  I.leader = (par, col = BR.amber, w = 6) => E('line', { stroke: col, 'stroke-width': w, 'stroke-linecap': 'round', opacity: 0 }, par);
  I.setLeader = (l, x1, y1, x2, y2, k) => { k = M.out(k); WHY.attr(l, { x1, y1, x2: M.lerp(x1, x2, k), y2: M.lerp(y1, y2, k) }); WHY.op(l, k > 0 ? 1 : 0); };
  I.dot = (par, col = BR.amber) => E('circle', { r: 10, fill: col, opacity: 0 }, par);
  I.pop = (g, x, y, t, t0, s = 1) => { const k = M.clamp((t - t0) / .4); WHY.tf(g, x, y, s * (k <= 0 ? .001 : M.back(k))); WHY.op(g, k > 0 ? 1 : 0); };
  /* evidence card: label (small, mono) + value (big) + optional icon; w px wide, 190 tall, origin top-left */
  I.card = function (par, label, value, o = {}) {
    const g = G(par), w = o.w || 520, h = 190, lang = o.lang;
    E('rect', { x: 6, y: 10, width: w, height: h, rx: 28, fill: '#000', opacity: .35 }, g);
    E('rect', { x: 0, y: 0, width: w, height: h, rx: 28, fill: '#171717', stroke: '#3a3a3a', 'stroke-width': 2 }, g);
    E('rect', { x: 0, y: 26, width: 10, height: h - 52, rx: 3, fill: o.accent || BR.amber }, g);
    T(g, 40, 62, label, { 'text-anchor': 'start', 'font-family': lang === 'te' ? BR.fonts.te : BR.fonts.mono, 'font-weight': 700, 'font-size': lang === 'te' ? 36 : 32, fill: '#BDB8AD' });
    const v = T(g, 40, 136, value, { 'text-anchor': 'start', 'font-family': BR.fonts.head, 'font-size': 60, fill: BR.cream });
    if (o.note) T(g, 40, 174, o.note, { 'text-anchor': 'start', 'font-family': lang === 'te' ? BR.fonts.te : BR.fonts.mono, 'font-weight': 700, 'font-size': 24, fill: BR.amber });
    const ic = G(g); WHY.tf(ic, w - 80, 96);
    if (o.icon === 'person') { E('circle', { cx: 0, cy: -22, r: 22, fill: BR.amber }, ic); WHY.path(ic, 'M-40,40 C-40,6 -20,-2 0,-2 C20,-2 40,6 40,40Z', { fill: BR.amber }); }
    if (o.icon === 'plane') WHY.path(ic, 'M-56,4 L52,-4 L62,0 L52,6 Z M-6,0 L18,-46 L30,-46 L16,0Z M-6,2 L18,46 L30,46 L16,2Z M-50,0 L-42,-20 L-34,-20 L-38,0Z', { fill: BR.amber });
    g._w = w; g._h = h; return g;
  };
  I.inkPanel = function (par, D, st) {
    const g = G(par); E('rect', { x: 0, y: 0, width: st.W, height: st.H, fill: BR.ink }, g);
    const grid = G(g, { opacity: .55 }); for (let x = -90; x <= st.W + 90; x += 90) E('line', { x1: x, y1: -90, x2: x, y2: st.H + 90, stroke: '#1E1E1E', 'stroke-width': 2 }, grid); for (let y = -90; y <= st.H + 90; y += 90) E('line', { x1: -90, y1: y, x2: st.W + 90, y2: y, stroke: '#1E1E1E', 'stroke-width': 2 }, grid);
    const glow = E('circle', { cx: st.W / 2, cy: st.H * .4, r: st.W * .55, fill: D.rad([[0, '#4A3208', .9], [1, '#4A3208', 0]]) }, g);
    return { g, update(t) { WHY.tf(grid, -(t * 16) % 90, -(t * 16) % 90); glow.setAttribute('cx', st.W / 2 + Math.sin(t * .4) * 40); } };
  };
})(window);
