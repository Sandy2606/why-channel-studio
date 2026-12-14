# Future benchmarks (queued 2026-12-14, nothing started)

Priority: **genuinely cinematic capabilities that our pipeline cannot already deliver** (worlds, realistic physical motion, light, water, camera journeys). No more basic motion-graphics benchmarks.

| # | Benchmark | Needs | Question to answer | Status |
|---|---|---|---|---|
| 1 | C++ 3D Styles parallel render on Colab | Colab CPU runtime (`colab.md` §4) | Real s/frame with 6 and 12 workers; time for a 2.5-min film | Queued |
| 2 | motion-pack with hardware GPU | Colab T4/L4 | Do its 3D style scenes render on a real GPU, and are they cinematic enough for WHY? | Queued; blocked on CPU (refuses software WebGL) |
| 3 | CodeFilm Skill (`codefilm-skill`) | Pinned; Blender for its Cycles/EEVEE engines (GPU helps) | Original cinematic film from code; world consistency; cost | Registered 2026-12-14, not benchmarked |
| 4 | Three.js Cinematic Skill (`threejs-cinematic-skill`) | Pinned; GPU WebGL (Colab GPU check first) | Does it beat our existing Three.js engine on light, camera and materials? | Registered, not benchmarked |
| 5 | Lemo-Opuscar (`lemo-opuscar`) | Pinned; mixed licence (docs not redistributable — reference only) | Which styles are cinematic rather than motion graphics; Kokoro instead of online TTS | Registered, not benchmarked |
| 6 | Higgsfield Video Engineer (`higgsfield-video-engineer`) | Pinned; WebGPU path tracer needs a real GPU in Chrome | Path-traced felt/paper/clay look; real WebGPU speed on T4/L4 | Registered, not benchmarked. **No paid service in the code**; optional Runpod rental not used |

For each: pin the exact repository and commit in `../catalog/repos.tsv`, read the licence and dependencies before running anything, test one representative cinematic scene in 9:16, record timings and an honest quality score in `../tests/`, and add only proven techniques to `../animation_library/`.

Benchmarks 3–6: repositories located by ChatGPT, pinned and licence-checked by Claude on 2026-12-14 (`../catalog/CATALOG.md`, "Registered for testing").
