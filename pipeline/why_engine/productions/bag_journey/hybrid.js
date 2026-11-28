/* Bag journey V3 · hybrid. The cinematic cut (V1, with its approved overlays) is the film track;
   four engine scenes from V2 reveal what the footage cannot show, entered and left through the
   WHY? Reveal Lens. Narration timeline and duration are unchanged (film time = narration time).
   Engine scenes keep their V2 animation; `warp` remaps time at a window's start so the scene opens
   already in its revealed state (no repeat of an action the footage has just shown). */
(function () {
  const SC = window.BAGSC, FULL = window.BAG_FULL_PRODUCTION;
  /* engine windows [start, end] on the narration timeline, per language; warp = [[t, t'], [t, t']] */
  const WIN = {
    en: { hall: [4.0, 8.5, [[4.0, 4.97], [5.96, 5.96]]], ct: [25.35, 32.34, [[25.35, 25.75], [26.31, 26.31]]], sort: [51.85, 58.14], cabin: [63.6, 67.17, [[63.6, 64.0], [64.3, 64.3]]] },
    te: { hall: [4.5, 9.75, [[4.5, 6.09], [6.6, 6.6]]], ct: [29.5, 37.38], sort: [60.0, 66.84], cabin: [73.2, 77.26] }
  };
  /* where each lens opens (in) and closes (out): the suitcase / the object in the footage */
  const FOCUS = { hall: { in: [540, 1150], out: [540, 960] }, ct: { in: [540, 1060], out: [610, 800] }, sort: { in: [440, 1000], out: [500, 1250] }, cabin: { in: [540, 1480], out: [600, 1050] } };
  const NAMES = { hall: ['2 · The hall', 'Reveal · the network under the floor'], ct: ['5 · CT scanner', 'Reveal · inside the CT scanner'], sort: ['1 · Read, tilt, route', 'Reveal · the tilting tray'], cabin: ['11 · Cabin and hold', 'Reveal · the hold beneath you'] };
  const FILM = ['Film · check-in and hall', 'Film · tunnel, tag, CT entrance', 'Film · officer, sorting hall, 6,000 an hour', 'Film · loading the plane', 'Film · arrival, stats, reunion, boarding passes'];
  /* keep drawn people out of the way where the footage has already shown the real ones */
  const HIDE = { hall: s => { WHY.op(s.near, .1); WHY.op(s.hall.L.crowd, .12); } };
  const warpFn = w => !w ? (T => T) : (T => { if (T <= w[0][0]) return w[0][1]; if (T >= w[1][0]) return T; const k = (T - w[0][0]) / (w[1][0] - w[0][0]); return w[0][1] + k * (w[1][1] - w[0][1]); });
  window.BAG_SUIT = '#D9872F';   /* matched to the filmed suitcase (sampled, lit) */
  window.BAG_HYBRID_PRODUCTION = {
    id: 'bag_journey_hybrid', title: 'V3 · hybrid', stage: '9x16', langs: ['en', 'te'],
    data: window.BAG_DATA, text: FULL.text,
    audio: { en: 'audio/hybrid_en.mp3', te: 'audio/hybrid_te.mp3' },
    window: FULL.window,
    film: { src: { en: 'media/film_hi_en.mp4', te: 'media/film_hi_te.mp4' }, lo: { en: 'media/film_en.mp4', te: 'media/film_te.mp4' } },
    scenes(lang, ctx) {
      const v2 = FULL.scenes(lang, ctx), by = n => v2.find(s => s.name === n), W = WIN[lang], out = [];
      const film = (name, a, b) => ({ name, style: 'D', film: true, start: a, end: b, build: () => ({}), update() {} });
      let t = 0, f = 0;
      ['hall', 'ct', 'sort', 'cabin'].forEach(k => {
        const [a, b, w] = W[k], o = by(NAMES[k][0]), wf = warpFn(w);
        out.push(film(FILM[f++], t, a));
        out.push({ name: NAMES[k][1], style: o.style, start: a, end: b, build: o.build, update: (c, s, T) => { const T2 = wf(T); o.update(c, s, T2, T2 - o.start); if (HIDE[k]) HIDE[k](s); } });
        t = b;
      });
      out.push(film(FILM[f], t, ctx.win[1] + 5));
      return out;
    },
    lens(lang) {
      const W = WIN[lang], L = [];
      for (const k in W) { L.push({ at: W[k][0], dir: 'in', x: FOCUS[k].in[0], y: FOCUS[k].in[1], d: .5 }); L.push({ at: W[k][1], dir: 'out', x: FOCUS[k].out[0], y: FOCUS[k].out[1], d: .5 }); }
      return L;
    },
    windows: WIN,
    cues() { return []; }
  };
})();
