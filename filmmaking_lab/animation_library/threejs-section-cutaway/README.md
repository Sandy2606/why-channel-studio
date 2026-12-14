# 3D section cutaway with synced mechanism sound (every-frame-is-code + three r160): EXPERIMENTAL

Status: proven once, 2026-12-14 benchmark (PASS).

- **Source:** `../../tests/2026-12-14_native-benchmark/02_every-frame-is-code/lock.html`.
- **Technique:**
  - A world-space clipping plane sweeps through the object.
  - Each solid is drawn twice: front faces lit, back faces as a flat section colour (`MeshBasicMaterial`, `BackSide`, polygon offset) so the cut looks filled.
  - The geometry follows real functions (key profile → pin heights).
  - `window.__events` is computed from the same pose and drives `__renderAudio`.
  - Labels are 3D sprites, so every capture path sees them.
- **Suits:** locks, engines, taps, ballpoint pens, gearboxes, pressure cookers.
- **Reuse:**
  1. Copy `three.min.js` from `runtime/vendor/three-0.160.1/` in the every-frame-is-code clone.
  2. Run `node render/render.mjs page.html out.mp4 --workers 2 [--loudnorm]`.
  3. Add `?hd` to the page URL for 1080.
- **Cost:** 80 s (720) and 162 s (1080) per 10 s on software WebGL. No credits.
- **Licences:** MIT (kit and three.js).
- **Limits:** too much rotation inside a section reads as clutter. Keep the composition simple.
