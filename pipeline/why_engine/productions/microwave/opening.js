/* Microwave · opening preview (lines 1–2). Real kitchen footage (clip A) → WHY? Reveal Lens through the door →
   the Three.js cutaway (engine3d/microwave.js, rendered to media/cutaway.mp4): follow the energy from the plug
   into the transformer and magnetron, then out as microwaves. Labels follow the 3D parts (media/proj.js). */
(function () {
  const D = window.MW_DATA, PJ = window.MW_PROJ || {};
  const LENS = { en: 9.27, te: 9.46 }, RATE = { en: 1, te: .86 }, END = { en: 16.6, te: 17.9 };
  const TX = {
    cut: { en: 'CUTAWAY · SIMPLIFIED', te: 'లోపలి చిత్రం · సరళంగా' },
    elec: { en: 'ELECTRICITY', te: 'కరెంట్' },
    mag: { en: 'MAGNETRON', te: 'మ్యాగ్నెట్రాన్' },
    mw: { en: 'MICROWAVES', te: 'మైక్రోవేవ్స్' }
  };
  const track = (name, tau) => { const a = PJ[name]; if (!a) return [540, 960]; const i = Math.max(0, Math.min(a.length - 1, Math.round(tau * 30))); return a[i]; };
  window.MW_OPENING = {
    id: 'mw_opening', title: 'Microwave · opening', stage: '9x16', langs: ['en', 'te'], data: D,
    audio: { en: 'audio/opening_en.mp3', te: 'audio/opening_te.mp3' },
    window: { en: [0, END.en], te: [0, END.te] },
    film: { src: { en: 'media/film_hi_en.mp4', te: 'media/film_hi_te.mp4' }, lo: { en: 'media/film_en.mp4', te: 'media/film_te.mp4' } },
    scenes(lang) {
      const a = LENS[lang], r = RATE[lang];
      return [
        { name: 'Film · biryani in, start pressed', style: 'D', film: true, start: 0, end: a, build: () => ({}), update() {} },
        { name: 'Reveal · follow the energy (3D cutaway)', style: 'B', start: a, end: END[lang] + 1, clip: { src: 'media/cutaway.mp4', from: 0, rate: r },
          build(ctx, R) {
            const s = { chips: {} }, I = WHY.info;
            for (const k of ['cut', 'elec', 'mag', 'mw']) { s.chips[k] = I.chip(R, TX[k][lang], { lang, size: k === 'cut' ? 38 : 52 }); WHY.op(s.chips[k], 0); }
            s.lead = I.leader(R); s.lead2 = I.leader(R); return s;
          },
          update(ctx, s, T, lt) {
            const tau = lt * r, I = WHY.info, ch = s.chips;
            I.pop(ch.cut, 300, 170, tau, 1.0, 1);
            /* labels sit beside their part and follow it as the camera moves */
            const tf = track('transformer', tau), mg = track('magnetron', tau), wg = track('waveguide', tau);
            if (tau > 3.2) { I.pop(ch.elec, tf[0] - 40, tf[1] + 230, tau, 3.3); I.setLeader(s.lead2, tf[0] - 40, tf[1] + 175, tf[0], tf[1] + 40, WHY.M.clamp((tau - 3.5) / .4)); }
            WHY.op(ch.elec, tau > 3.3 ? 1 - WHY.M.clamp((tau - 6.2) / .4) : 0); WHY.op(s.lead2, tau > 3.5 ? 1 - WHY.M.clamp((tau - 6.2) / .4) : 0);
            if (tau > 4.6) { I.pop(ch.mag, mg[0] - 60, mg[1] - 260, tau, 4.7); I.setLeader(s.lead, mg[0] - 60, mg[1] - 205, mg[0], mg[1] - 40, WHY.M.clamp((tau - 4.9) / .4)); }
            if (tau > 5.7) { WHY.op(ch.mag, 1 - WHY.M.clamp((tau - 5.7) / .3)); WHY.op(s.lead, 1 - WHY.M.clamp((tau - 5.7) / .3)); }
            if (tau > 6.1) I.pop(ch.mw, wg[0] - 40, wg[1] - 230, tau, 6.15);
            if (tau <= 6.1) WHY.op(ch.mw, 0);
          } }
      ];
    },
    lens(lang) { return [{ at: LENS[lang], dir: 'in', x: 540, y: 1060, d: .5 }]; },
    cues() { return []; }
  };
})();
