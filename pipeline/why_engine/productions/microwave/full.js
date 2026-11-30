/* Microwave · full Short (EN / TE). Hybrid: real footage (clips A and B, ElevenLabs) on the narration timeline, opened into
   the 3D science sequence (science.html, rendered to media/sci_<lang>_a|b.mp4) by the WHY? Reveal Lens:
     film  0 → L2           clip A: biryani in, start pressed, through the door mesh
     3D    L2 → W1e         follow the energy · into a rice grain · molecules · heat map · interference + turntable
     film  W1e → W2s        clip A: the door swinging shut ("And the door?")
     3D    W2s → L10        door screen vs wavelength
     film  L10 → end        clip B: door opens, steaming bowl out; closing line + CTA (finalize.py)
   Every time comes from media/beats.js (word timings of the locked narration). */
(function () {
  const D = window.MW_DATA, BT = window.MW_BEATS;
  const r30 = x => Math.round(x * 30) / 30;
  const PL = l => { const b = BT[l]; return { L2: r30(b.L2), w1e: r30(b.carrying + 1.1), w2s: r30(b.wave12 - .05), l10: r30(b.L10), end: r30(b.L10e + .3 + (l === 'en' ? 2.85 : 3.87) + 1.0) }; };
  const TX = {
    oven: { en: 'OVEN: HEAT GOES OUTSIDE → IN', te: 'ఓవెన్: వేడి బయటి నుంచి లోపలికి' },
    mw: { en: 'MICROWAVE: ENERGY GOES STRAIGHT IN', te: 'మైక్రోవేవ్: శక్తి నేరుగా లోపలికి' }
  };
  window.MW_FULL = {
    id: 'mw_full', title: 'What happens inside a microwave?', stage: '9x16', langs: ['en', 'te'], data: D,
    audio: { en: 'audio/full_en.mp3', te: 'audio/full_te.mp3' },
    window: { en: [0, PL('en').end], te: [0, PL('te').end] },
    film: { src: { en: 'media/film_full_en.mp4', te: 'media/film_full_te.mp4' }, lo: { en: 'media/film_full_en.mp4', te: 'media/film_full_te.mp4' } },
    scenes(lang) {
      const p = PL(lang), b = BT[lang];
      const none = { build: () => ({}), update() {} };
      return [
        Object.assign({ name: 'Film · biryani in, start pressed', style: 'D', film: true, start: 0, end: p.L2 }, none),
        Object.assign({ name: '3D · energy → grain → molecules → heat map → wave pattern', style: 'B', start: p.L2, end: p.w1e, clip: { src: { en: 'media/sci_en_a.mp4', te: 'media/sci_te_a.mp4' }, from: 0 } }, none),
        Object.assign({ name: 'Film · the door', style: 'D', film: true, start: p.w1e, end: p.w2s }, none),
        Object.assign({ name: '3D · door screen vs wavelength', style: 'B', start: p.w2s, end: p.l10, clip: { src: { en: 'media/sci_en_b.mp4', te: 'media/sci_te_b.mp4' }, from: 0 } }, none),
        { name: 'Film · steaming biryani', style: 'D', film: true, start: p.l10, end: p.end,
          build(ctx, R) { const I = WHY.info; const s = { a: I.chip(R, TX.oven[lang], { lang, size: lang === 'te' ? 46 : 42 }), b: I.chip(R, TX.mw[lang], { lang, size: lang === 'te' ? 46 : 42 }) }; WHY.op(s.a, 0); WHY.op(s.b, 0); return s; },
          update(ctx, s, T) {
            const I = WHY.info, k = (a, c) => WHY.M.clamp((T - a) / .3) * (1 - WHY.M.clamp((T - c) / .3));
            I.pop(s.a, 540, 330, T, b.oven); WHY.op(s.a, k(b.oven, b.L10e + .25));
            I.pop(s.b, 540, 460, T, b.straight); WHY.op(s.b, k(b.straight, b.L10e + .25));
          } }
      ];
    },
    lens(lang) { const p = PL(lang); return [{ at: p.L2, dir: 'in', x: 540, y: 1000, d: .5 }, { at: p.w1e, dir: 'out', x: 820, y: 880, d: .5 }, { at: p.w2s, dir: 'in', x: 560, y: 820, d: .5 }, { at: p.l10, dir: 'out', x: 550, y: 760, d: .5 }]; },
    cues(lang) {
      const b = BT[lang], p = PL(lang), C = [];
      const c = (sfx, at, gain, o = {}) => C.push(Object.assign({ sfx, at: +at.toFixed(3), gain }, o));
      c('tag_scan_beep', lang === 'en' ? 3.15 : 3.35, .28);
      c('machine_hum', lang === 'en' ? 3.2 : 3.4, .2, { dur: p.l10 + 2.2 - (lang === 'en' ? 3.2 : 3.4), fadeIn: .4, fadeOut: .8 });
      c('sparkle_soft', p.L2 + .05, .14); c('sparkle_soft', p.w2s + .05, .12);
      ['magnetron', 'microwaves', 'channel', 'food', 'positive', 'negative', 'field', 'outer', 'centre', 'stronger', 'weaker', 'plate', 'holes'].forEach(k => c('ui_click', b[k] + .05, .12));
      c('sub_knock', b.billion + .05, .32); c('sub_knock', b.cm + .05, .3);
      c('sparkle_soft', b.passing + .1, .12); c('ui_pop', b.temperature + .05, .14); c('ui_pop', b.burns + .05, .14); c('ui_pop', b.cold + .05, .12); c('ui_pop', b.light + .6, .12);
      c('ui_click', b.oven + .05, .12); c('ui_click', b.straight + .05, .12);
      return C;
    }
  };
})();
