/* WHY? engine — timeline + player + render hooks.
   A production file calls WHY.production({...}):
     { id, title, stage:'9x16'|'16x9', langs:['en','te'], window:{en:[t0,t1], te:[..]} (voice-timeline seconds),
       data: timing per language {lines:[{s,e,words:[[w,s,e]]}], ev:{name:t}},
       audio: {en:'file.mp3'}, captions: true,
       scenes(lang, ctx) → [{name, start, end, style:'A'|'B'|'C'|'D', clip?:{src, from}, build(ctx) → state, update(ctx, state, t, lt)}],
       cues(lang, ctx) → [{sfx, at, gain, dur, fadeIn, fadeOut, loop}] }      (times = voice-timeline seconds)
   The page shows: stage + controls + scene chips. ?render=1 hides the UI and exposes
   window.WHY_RENDER = {ready, duration, start, seek(t), cues()} for render/render.js. */
(function (W) {
  const WHY = W.WHY, { E, M } = WHY;
  const Q = new URLSearchParams(location.search);
  WHY.production = function (P) {
    const st = WHY.STAGES[P.stage || '9x16'];
    const RENDER = Q.get('render') === '1';
    let LANG = Q.get('lang') || P.langs[0];
    const svg = document.getElementById('svg'); svg.setAttribute('viewBox', `0 0 ${st.W} ${st.H}`);
    const stage = document.getElementById('stage'); stage.style.aspectRatio = `${st.W}/${st.H}`;
    const root = document.getElementById('root'), capEl = document.getElementById('cap');
    if (RENDER) document.body.classList.add('render');
    let scenes = [], cur = -1, state = null, ctx = null, T0 = 0, playing = false;
    /* style D: clip scenes play an external MP4 (AI video or 3D render) under the SVG overlay */
    const vid = document.createElement('video'); vid.muted = true; vid.playsInline = true; vid.preload = 'auto';
    Object.assign(vid.style, { position: 'absolute', inset: '0', width: '100%', height: '100%', objectFit: 'cover', display: 'none' });
    stage.insertBefore(vid, svg);
    /* film + Reveal Lens (engine/lens.js): a continuous footage track on the narration timeline.
       With a film track, a scene's own clip (e.g. a rendered 3D sequence) plays on a second video layer (vid2) above it,
       so the lens can open from the footage into the clip and back. */
    let vid2 = null;
    if (P.film) { vid2 = vid.cloneNode(); Object.assign(vid2.style, { position: 'absolute', inset: '0', width: '100%', height: '100%', objectFit: 'cover', display: 'none' }); stage.insertBefore(vid2, svg); }
    const lens = (P.lens && WHY.RevealLens) ? WHY.RevealLens({ stage, svg, root, vid, vid2, st }) : null;
    function seekV(v, src, want) {
      if (v.getAttribute('src') !== src) v.setAttribute('src', src);
      v.style.display = '';
      if (RENDER || !playing) { if (Math.abs(v.currentTime - want) > .001) { v.currentTime = want; return new Promise(r => v.addEventListener('seeked', r, { once: true })); } return null; }
      if (Math.abs(v.currentTime - want) > .25) v.currentTime = want; if (v.paused) v.play().catch(() => {}); return null;
    }
    const hideV = v => { if (!v) return; v.style.display = 'none'; if (!v.paused) v.pause(); };
    function syncClip(sc, lt, T) {
      if (P.film) {
        const waits = [];
        if (sc.film || (lens && lens.active(T))) waits.push(seekV(vid, (RENDER ? P.film.src : (P.film.lo || P.film.src))[LANG], T + (RENDER ? .004 : 0))); else hideV(vid);
        if (sc.clip) waits.push(seekV(vid2, typeof sc.clip.src === 'object' ? sc.clip.src[LANG] : sc.clip.src, (sc.clip.from || 0) + lt * (sc.clip.rate || 1) + (RENDER ? .004 : 0))); else hideV(vid2);
        const ps = waits.filter(Boolean); return ps.length ? Promise.all(ps) : null;
      }
      let clip = sc.clip;
      if (!clip) { vid.style.display = 'none'; if (!vid.paused) vid.pause(); return null; }
      if (vid.getAttribute('src') !== clip.src) vid.setAttribute('src', clip.src);
      vid.style.display = ''; const want = (clip.from || 0) + lt;
      if (RENDER || !playing) { if (Math.abs(vid.currentTime - want) > .001) { vid.currentTime = want; return new Promise(r => vid.addEventListener('seeked', r, { once: true })); } return null; }
      if (Math.abs(vid.currentTime - want) > .25) vid.currentTime = want; if (vid.paused) vid.play().catch(() => {}); return null;
    }
    const audio = new Audio(); audio.preload = 'auto';
    function makeCtx() {
      const d = P.data[LANG]; const words = []; d.lines.forEach((l, i) => l.words.forEach(w => words.push({ w: w[0], s: w[1], e: w[2], line: i })));
      const find = (pred, after = 0) => { const x = words.find(w => w.s >= after && pred(w.w)); return x ? x.s : null; };
      return { st, lang: LANG, data: d, ev: d.ev, words, find, line: i => d.lines[i], tx: P.text ? (k => (P.text[k] || {})[LANG] || k) : (k => k), win: P.window[LANG] };
    }
    function load() {
      ctx = makeCtx(); scenes = P.scenes(LANG, ctx); cur = -1; if (lens) lens.set(P.lens(LANG, ctx));
      audio.src = P.audio[LANG]; buildChips();
    }
    const dur = () => ctx.win[1] - ctx.win[0];
    function sceneAt(t) { for (let i = scenes.length - 1; i >= 0; i--) if (t >= scenes[i].start) return i; return 0; }
    function render() {
      const T = ctx.win[0] + T0, i = sceneAt(T);
      if (i !== cur) { cur = i; while (root.firstChild) root.removeChild(root.firstChild); const defs = E('defs', {}, root); const D = new WHY.Defs(defs); ctx.D = D; ctx.root = root; state = scenes[i].build(ctx, WHY.G(root)); markChip(i); }
      let wait = syncClip(scenes[i], T - scenes[i].start, T);
      try { scenes[i].update(ctx, state, T, T - scenes[i].start); } catch (e) { console.error(e); }
      if (lens) { lens.frame(T); if (wait && wait.then) wait = wait.then(() => lens.draw()); else lens.draw(); }
      if (!RENDER) renderCaption(T);
      const bar = document.getElementById('seek'); if (bar) { bar.max = dur(); bar.value = T0; }
      const tm = document.getElementById('time'); if (tm) tm.textContent = T0.toFixed(1) + ' / ' + dur().toFixed(1) + ' s';
      return wait;
    }
    /* preview captions only (the MP4 burns the production ASS captions) */
    function renderCaption(T) {
      if (!capEl) return; capEl.className = 'cap' + (LANG === 'te' ? ' te' : ''); if (!capOn) { capEl.innerHTML = ''; return; }
      let k = -1; for (let j = 0; j < ctx.words.length; j++) if (ctx.words[j].s <= T) k = j;
      if (k < 0 || T > ctx.words[k].e + .6) { capEl.innerHTML = ''; return; }
      const c0 = Math.floor(k / 3) * 3; const esc = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
      capEl.innerHTML = ctx.words.slice(c0, c0 + 3).map((w, j) => c0 + j === k ? `<b>${esc(w.w)}</b>` : esc(w.w)).join(' ');
    }
    let capOn = true;
    function buildChips() {
      const box = document.getElementById('scenes'); if (!box) return; box.innerHTML = '';
      scenes.forEach((s, i) => { const b = document.createElement('button'); b.textContent = s.name; const sm = document.createElement('small'); sm.textContent = `${(s.start - ctx.win[0]).toFixed(1)}–${(Math.min(s.end, ctx.win[1]) - ctx.win[0]).toFixed(1)} s`; b.appendChild(sm); b.onclick = () => seek(s.start - ctx.win[0] + .01); box.appendChild(b); });
    }
    function markChip(i) { const box = document.getElementById('scenes'); if (box) [...box.children].forEach((c, k) => c.classList.toggle('cur', k === i)); }
    function seek(t) { T0 = M.clamp(t, 0, dur()); try { audio.currentTime = T0; } catch (e) {} render(); }
    function play() { if (T0 >= dur() - .05) T0 = 0; playing = true; const b = document.getElementById('big'); if (b) b.hidden = true; try { audio.currentTime = T0; } catch (e) {} audio.play().catch(() => {}); sync(); }
    function pause() { playing = false; audio.pause(); sync(); }
    function sync() { const b = document.getElementById('play'); if (b) b.textContent = playing ? '❚❚ Pause' : '▶ Play'; }
    if (!RENDER) {
      const on = (id, f) => { const n = document.getElementById(id); if (n) n.onclick = f; };
      on('play', () => playing ? pause() : play()); on('big', play); on('restart', () => { seek(0); play(); });
      on('cc', e => { capOn = !capOn; e.currentTarget.setAttribute('aria-pressed', capOn); render(); });
      P.langs.forEach(l => on('lang-' + l, () => { LANG = l; P.langs.forEach(k => { const n = document.getElementById('lang-' + k); if (n) n.setAttribute('aria-pressed', k === l); }); pause(); T0 = 0; load(); render(); }));
      const bar = document.getElementById('seek'); if (bar) bar.oninput = () => seek(parseFloat(bar.value));
      let prev = performance.now();
      const loop = now => { const dt = Math.min(.1, (now - prev) / 1000); prev = now; if (playing) { T0 = (!audio.paused && audio.readyState > 2) ? audio.currentTime : T0 + dt; if (T0 >= dur()) { T0 = dur(); pause(); } render(); } requestAnimationFrame(loop); };
      requestAnimationFrame(loop);
    }
    W.WHY_RENDER = { ready: false, get duration() { return dur(); }, get start() { return ctx.win[0]; }, seek: t => { T0 = t; return render() || true; }, setLang: l => { LANG = l; load(); }, cues: () => P.cues ? P.cues(LANG, ctx) : [] };
    const go = () => { load(); render(); W.WHY_RENDER.ready = true; };
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(go); else go();
  };
})(window);
