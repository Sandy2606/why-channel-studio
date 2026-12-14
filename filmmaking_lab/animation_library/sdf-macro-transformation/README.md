# CPU raymarched macro transformation with physics-locked sound (make-the-film method): EXPERIMENTAL

Status: proven once, 2026-12-14 benchmark (PASS at 540×960 draft; 1080 shown by a still).

- **Source:** `../../tests/2026-12-14_native-benchmark/01_make-the-film/pop.c` (renderer) and `sound.py` (sound from `events.json`).
- **Technique:**
  - SDF shapes (a teardrop hull, two halves hinged open, smooth-unioned noise lobes).
  - Soft shadows, AO and a reflective surface.
  - Screen-space heat shimmer, particles, quarter-size bloom and an ACES grade.
  - A slow-motion physical flight (projectile + bounce).
  - The renderer writes the event times, so the sound never drifts.
- **Suits:** 1–2 hero close-ups per film where realism matters (popcorn, ice cracking, a match igniting).
- **Reuse:** build with `gcc -O3 -march=native -ffast-math -fopenmp pop.c -lm -o pop`, then render in `POP_RANGE` chunks (see REPORT.md). Hash maths must stay unsigned; signed overflow hung the optimised build.
- **Cost:** 540p takes 0.3–1.9 s a frame; 1080 about 5 s a frame (≈ 25 min per 10 s on 2 cores). No credits.
- **Licences:** our own code. The method text is Apache-2.0.
