/* WHY? Reveal Lens: the signature transition between real footage and the engine.
   Reality → mechanism ('in'): an amber ring opens from the object; just ahead of it the real frame's
   own edges light up in amber, behind it the drawn mechanism is traced as amber line art, then filled.
   Mechanism → reality ('out'): the same lens closing back onto the object. The film keeps playing
   underneath the whole time (no freeze); a lens lasts d seconds (0.3–0.6 s recommended).

   Use in a production:
     film: { src: {en, te}, lo: {en, te} }          continuous footage on the narration timeline
                                                     (src for renders, lo for the web preview)
     scenes: film scenes are { film: true, build: () => ({}), update() {} }
     lens(lang, ctx) → [{ at, dir: 'in'|'out', x, y, d }]
        'in'  runs at → at + d at the START of an engine scene (engine scene starts at `at`)
        'out' runs at − d → at at the END of an engine scene (engine scene ends at `at`);
              the footage under an 'out' lens is already the next shot, so cut the film there.
        x, y: the object the lens opens from / closes onto (stage pixels, 1080×1920 for 9:16).
   timeline.js calls lens.frame(T) every frame and lens.draw() after the film frame is ready. */
(function (W) {
  const WHY = W.WHY, { E, M } = WHY, NS = 'http://www.w3.org/2000/svg';
  const AMBER = '#FFB224';
  WHY.RevealLens = function (o) {
    const { stage, svg, root, vid, vid2, st } = o; const SW = st.W, SH = st.H;
    /* persistent defs and the wrapper that carries the reveal mask */
    const defs = E('defs', {}, svg); svg.insertBefore(defs, svg.firstChild);
    const wrap = document.createElementNS(NS, 'g'); wrap.id = 'lensWrap'; root.parentNode.insertBefore(wrap, root); wrap.appendChild(root);
    const blur = (id, sd) => { const f = E('filter', { id, x: -SW, y: -SH, width: SW * 3, height: SH * 3, filterUnits: 'userSpaceOnUse' }, defs); E('feGaussianBlur', { stdDeviation: sd }, f); return `url(#${id})`; };
    const soft = blur('whyLensSoft', 22), softer = blur('whyLensSofter', 40);
    const mFill = E('mask', { id: 'whyLensFill', maskUnits: 'userSpaceOnUse', x: 0, y: 0, width: SW, height: SH }, defs);
    E('rect', { x: 0, y: 0, width: SW, height: SH, fill: '#000' }, mFill); const cFill = E('circle', { fill: '#fff', filter: soft }, mFill);
    const mBand = E('mask', { id: 'whyLensBand', maskUnits: 'userSpaceOnUse', x: 0, y: 0, width: SW, height: SH }, defs);
    E('rect', { x: 0, y: 0, width: SW, height: SH, fill: '#000' }, mBand); const cBandO = E('circle', { fill: '#fff', filter: softer }, mBand); const cBandI = E('circle', { fill: '#000', filter: soft }, mBand);
    /* amber line art: edges of whatever is drawn, as glowing amber strokes */
    const edge = (id, attrs) => {
      const f = E('filter', Object.assign({ id, 'color-interpolation-filters': 'sRGB' }, attrs), defs);
      E('feGaussianBlur', { in: 'SourceGraphic', stdDeviation: 1.1, result: 'b' }, f);
      E('feColorMatrix', { in: 'b', type: 'saturate', values: 0, result: 'g' }, f);
      E('feConvolveMatrix', { in: 'g', order: 3, kernelMatrix: '-1 -1 -1 -1 8 -1 -1 -1 -1', preserveAlpha: 'true', result: 'e' }, f);
      E('feColorMatrix', { in: 'e', type: 'matrix', values: '0 0 0 0 1  0 0 0 0 .70  0 0 0 0 .14  4 4 4 0 -.25', result: 'a' }, f);
      E('feGaussianBlur', { in: 'a', stdDeviation: 3, result: 'gl' }, f);
      const mg = E('feMerge', {}, f); E('feMergeNode', { in: 'gl' }, mg); E('feMergeNode', { in: 'a' }, mg); E('feMergeNode', { in: 'a' }, mg);
      return id;
    };
    edge('whyLensEdge', { x: 0, y: 0, width: SW, height: SH, filterUnits: 'userSpaceOnUse' });
    edge('whyLensEdgeHTML', {});
    const fx = E('g', { id: 'lensFx', 'pointer-events': 'none' }, svg);
    const ghost = document.createElementNS(NS, 'use'); ghost.setAttribute('href', '#root'); ghost.setAttribute('filter', 'url(#whyLensEdge)'); ghost.setAttribute('mask', 'url(#whyLensBand)'); fx.appendChild(ghost);
    const glowF = blur('whyLensGlow', 9);
    const ringG = E('circle', { fill: 'none', stroke: AMBER, 'stroke-width': 18, filter: glowF }, fx);
    const ring = E('circle', { fill: 'none', stroke: '#FFE2A8', 'stroke-width': 4 }, fx);
    const ring2 = E('circle', { fill: 'none', stroke: AMBER, 'stroke-width': 2, 'stroke-dasharray': '6 14' }, fx);
    /* real-footage edges: the film frame drawn into a canvas with the amber edge filter */
    const cv = document.createElement('canvas'); cv.width = 540; cv.height = Math.round(540 * SH / SW);
    Object.assign(cv.style, { position: 'absolute', inset: '0', width: '100%', height: '100%', display: 'none', filter: 'url(#whyLensEdgeHTML)', pointerEvents: 'none' });
    stage.insertBefore(cv, svg); const c2 = cv.getContext('2d');
    /* line art of a clip scene (vid2), traced in the band behind the ring like the drawn engine scenes */
    const cvB = cv.cloneNode(); Object.assign(cvB.style, { position: 'absolute', inset: '0', width: '100%', height: '100%', display: 'none', filter: 'url(#whyLensEdgeHTML)', pointerEvents: 'none' }); stage.insertBefore(cvB, svg); const c3 = cvB.getContext('2d');
    let list = [], cur = null;
    const state = (T) => {
      for (const L of list) {
        const d = L.d || .5;
        if (L.dir === 'in' && T >= L.at && T < L.at + d) return { L, q: (T - L.at) / d };
        if (L.dir === 'out' && T >= L.at - d && T < L.at) return { L, q: 1 - (T - (L.at - d)) / d };
      }
      return null;
    };
    const R = (L) => Math.hypot(Math.max(L.x, SW - L.x), Math.max(L.y, SH - L.y)) + 120;
    function off() {
      wrap.removeAttribute('mask'); fx.style.display = 'none'; cv.style.display = 'none'; cvB.style.display = 'none'; if (vid2) { vid2.style.webkitMaskImage = vid2.style.maskImage = ''; } cur = null;
    }
    off();
    return {
      set(l) { list = (l || []).slice().sort((a, b) => a.at - b.at); off(); },
      active(T) { return !!state(T); },
      frame(T) {
        const s = state(T); if (!s) { off(); return; }
        const { L, q } = s, Rm = R(L);
        const rl = Rm * M.out(M.clamp(q * 1.15)), rf = Rm * M.smooth(M.clamp((q - .16) / .84));
        const pk = Math.sin(Math.PI * M.clamp(q * 1.05));
        WHY.attr(cFill, { cx: L.x, cy: L.y, r: Math.max(.1, rf) }); wrap.setAttribute('mask', 'url(#whyLensFill)');
        WHY.attr(cBandO, { cx: L.x, cy: L.y, r: Math.max(.1, rl + 30) }); WHY.attr(cBandI, { cx: L.x, cy: L.y, r: Math.max(.1, rf - 10, rl - 320) });
        ghost.setAttribute('opacity', (.8 * pk).toFixed(3));
        [ringG, ring].forEach(c => WHY.attr(c, { cx: L.x, cy: L.y, r: Math.max(.1, rl) }));
        WHY.attr(ring2, { cx: L.x, cy: L.y, r: Math.max(.1, rl * .86 + 20) });
        ringG.setAttribute('opacity', (.55 * pk).toFixed(3)); ring.setAttribute('opacity', (.95 * pk).toFixed(3)); ring2.setAttribute('opacity', (.6 * pk).toFixed(3));
        fx.style.display = '';
        /* reality edges just outside the ring, as if the real object is being traced */
        const sc = 100 / SW, px = (L.x * sc).toFixed(2) + '%', py = (L.y / SH * 100).toFixed(2) + '%';
        const a = Math.max(0, rl - 10), b = rl + 70, c = rl + 340;
        const k = stage.getBoundingClientRect().width / SW;
        const g = `radial-gradient(circle at ${px} ${py}, transparent ${(a * k).toFixed(1)}px, #000 ${(b * k).toFixed(1)}px, transparent ${(c * k).toFixed(1)}px)`;
        cv.style.webkitMaskImage = g; cv.style.maskImage = g; cv.style.opacity = (.95 * pk).toFixed(3); cv.style.display = '';
        if (vid2 && vid2.style.display !== 'none') {
          const fm = `radial-gradient(circle at ${px} ${py}, #000 ${(Math.max(0, rf - 30) * k).toFixed(1)}px, transparent ${((rf + 30) * k).toFixed(1)}px)`;
          vid2.style.webkitMaskImage = fm; vid2.style.maskImage = fm;
          const bm = `radial-gradient(circle at ${px} ${py}, transparent ${(Math.max(0, rf - 10, rl - 320) * k).toFixed(1)}px, #000 ${(Math.max(0, rl - 120) * k).toFixed(1)}px, #000 ${(rl * k).toFixed(1)}px, transparent ${((rl + 40) * k).toFixed(1)}px)`;
          cvB.style.webkitMaskImage = bm; cvB.style.maskImage = bm; cvB.style.opacity = (.85 * pk).toFixed(3); cvB.style.display = '';
        } else cvB.style.display = 'none';
        cur = s;
      },
      draw() { if (!cur) return; try { if (vid.readyState >= 2) c2.drawImage(vid, 0, 0, cv.width, cv.height); if (vid2 && vid2.readyState >= 2 && cvB.style.display !== 'none') c3.drawImage(vid2, 0, 0, cvB.width, cvB.height); } catch (e) { } }
    };
  };
})(window);
