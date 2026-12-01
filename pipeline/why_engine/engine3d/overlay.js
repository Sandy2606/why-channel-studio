/* WHY? engine 3D · brand labels over a Three.js canvas (HTML + SVG, frame-exact, pure functions of time).
   Same look as WHY.info chips (LAY-02): solid dark card, amber bar, Archivo Black 52 px EN / WhyTelugu 56 px TE, cream text,
   amber leader line to the subject. Keep labels out of the caption band (y ≈ 1330–1620 on 9:16).
   const O = overlay(root, { lang })
   O.chip(id, text, { size, small, accent })            → chip element (hidden until shown)
   O.show(id, x, y, t, t0, t1, { anchor:[x,y], fade })   pops in at t0 (back-ease 0.4 s), fades out at t1, optional leader to anchor
   O.big(id, html, style)                                  free-form element (arrows, rulers)
   O.project(cam, v3) → [x, y] stage pixels               O.hideAll() at the start of every frame */
export function overlay(root, o = {}) {
  const lang = o.lang || 'en', W = o.W || 1080, H = o.H || 1920;
  const css = document.createElement('style');
  css.textContent = `
  .why3-chip{position:absolute;left:0;top:0;display:flex;align-items:center;gap:18px;padding:0 40px 0 26px;border-radius:999px;background:rgba(12,12,12,.92);color:#F4F1EA;white-space:nowrap;transform-origin:50% 50%;will-change:transform,opacity;opacity:0}
  .why3-chip i{display:block;width:10px;border-radius:3px;background:#FFB224;align-self:center}
  .why3-chip b{color:#FFB224;font-weight:inherit}
  .why3-en{font-family:'Archivo Black',sans-serif}
  .why3-te{font-family:'WhyTelugu',sans-serif;font-weight:900}
  .why3-svg{position:absolute;inset:0;width:${W}px;height:${H}px;overflow:visible;pointer-events:none}`;
  document.head.appendChild(css);
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); svg.setAttribute('class', 'why3-svg'); svg.setAttribute('viewBox', `0 0 ${W} ${H}`); root.appendChild(svg);
  const items = {}, leaders = {};
  const back = k => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * (k - 1) ** 3 + c1 * (k - 1) ** 2; };
  const cl = x => Math.max(0, Math.min(1, x));
  function chip(id, text, op = {}) {
    const size = op.size || (op.small ? (lang === 'te' ? 40 : 36) : (lang === 'te' ? 56 : 52));
    const el = document.createElement('div'); el.className = 'why3-chip why3-' + lang; el.style.fontSize = size + 'px'; el.style.height = (size * 2) + 'px';
    el.innerHTML = `<i style="height:${(size * 1.24).toFixed(0)}px;background:${op.accent || '#FFB224'}"></i><span>${text}</span>`; root.appendChild(el); items[id] = el;
    const ln = document.createElementNS('http://www.w3.org/2000/svg', 'line'); ln.setAttribute('stroke', op.accent || '#FFB224'); ln.setAttribute('stroke-width', 6); ln.setAttribute('stroke-linecap', 'round'); ln.setAttribute('opacity', 0); svg.appendChild(ln); leaders[id] = ln;
    const dot = document.createElementNS('http://www.w3.org/2000/svg', 'circle'); dot.setAttribute('r', 9); dot.setAttribute('fill', op.accent || '#FFB224'); dot.setAttribute('opacity', 0); svg.appendChild(dot); leaders[id + ':dot'] = dot;
    return el;
  }
  function big(id, html, style = '') { const el = document.createElement('div'); el.style.cssText = 'position:absolute;left:0;top:0;opacity:0;' + style; el.innerHTML = html; root.appendChild(el); items[id] = el; return el; }
  function hideAll() { for (const k in items) items[k].style.opacity = 0; for (const k in leaders) leaders[k].setAttribute('opacity', 0); }
  /* place a chip centred at (x, y); visible between t0 and t1 */
  function show(id, x, y, t, t0, t1 = 1e9, op = {}) {
    const el = items[id]; if (!el) return; const kin = cl((t - t0) / .4), kout = cl((t1 - t) / .3); const k = Math.min(kin, kout);
    if (k <= 0) { el.style.opacity = 0; if (leaders[id]) { leaders[id].setAttribute('opacity', 0); leaders[id + ':dot'].setAttribute('opacity', 0); } return; }
    /* mobile safe area (lesson Dec 1): a chip never exceeds the frame minus 48 px a side; wider chips are scaled to fit */
    const fit = Math.min(1, (W - 96) / Math.max(1, el.offsetWidth)); el.style.transformOrigin = '50% 50%';
    const s = (t < t0 + .4 ? Math.max(.001, back(kin)) : 1) * fit; const w = el.offsetWidth * fit, h = el.offsetHeight * fit;
    const nx = Math.max(w / 2 + 48, Math.min(W - w / 2 - 48, x)); y = Math.max(h / 2 + 100, Math.min(o.yMax || 1268, y));   /* keep clear of the caption band */
    el.style.transform = `translate(${(nx - el.offsetWidth / 2).toFixed(1)}px,${(y - el.offsetHeight / 2).toFixed(1)}px) scale(${s.toFixed(3)})`; el.style.opacity = (op.fade ?? 1) * Math.min(1, kout * 1.2) * (kin > 0 ? 1 : 0);
    if (op.anchor && leaders[id]) {
      const [ax, ay] = op.anchor, kl = cl((t - t0 - .25) / .35) * kout, sy = ay < y ? y - h / 2 : y + h / 2;
      const ex = nx + (ax - nx) * kl, ey = sy + (ay - sy) * kl; const ln = leaders[id];
      ln.setAttribute('x1', nx); ln.setAttribute('y1', sy); ln.setAttribute('x2', ex); ln.setAttribute('y2', ey); ln.setAttribute('opacity', kl > 0 ? 1 : 0);
      const d = leaders[id + ':dot']; d.setAttribute('cx', ax); d.setAttribute('cy', ay); d.setAttribute('opacity', kl > .95 ? 1 : 0);
    }
  }
  function place(id, x, y, opacity, transform = '') { const el = items[id]; if (!el) return; el.style.opacity = opacity; el.style.transform = `translate(${x}px,${y}px) ${transform}`; }
  function project(cam, v) { const q = v.clone().project(cam); return [(q.x + 1) / 2 * W, (1 - q.y) / 2 * H]; }
  return { chip, big, show, place, hideAll, project, items, svg };
}
