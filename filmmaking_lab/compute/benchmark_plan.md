# Future benchmarks (queued 2026-12-14, nothing started)

Priority: **genuinely cinematic capabilities that our pipeline cannot already deliver** (worlds, realistic physical motion, light, water, camera journeys). No more basic motion-graphics benchmarks.

| # | Benchmark | Needs | Question to answer | Status |
|---|---|---|---|---|
| 1 | C++ 3D Styles parallel render on Colab | Colab CPU runtime (`colab.md` §4) | Real s/frame with 6 and 12 workers; time for a 2.5-min film | Queued |
| 2 | motion-pack with hardware GPU | Colab T4/L4 | Do its 3D style scenes render on a real GPU, and are they cinematic enough for WHY? | Queued; blocked on CPU (refuses software WebGL) |
| 3 | CodeFilm Skill | Locate source, pin commit, licence check | Original cinematic film from code; world consistency; cost | Not yet located or pinned |
| 4 | Three.js Cinematic Skill | Locate source, pin commit, licence check; GPU WebGL helps | Does it beat our existing Three.js engine on light, camera and materials? | Not yet located or pinned |
| 5 | Lemo-Opuscar | Locate source, pin commit, licence check | What it produces; any paid API dependency | Not yet located or pinned |
| 6 | Higgsfield Video Engineer | Locate source; check whether it calls paid Higgsfield generation | Fits "minimal generation cost"? | Not yet located or pinned; possible paid-API dependency |

For each: pin the exact repository and commit in `../catalog/repos.tsv`, read the licence and dependencies before running anything, test one representative cinematic scene in 9:16, record timings and an honest quality score in `../tests/`, and add only proven techniques to `../animation_library/`.

Benchmarks 3–6 were named by the owner; their repositories have not been identified in this session, so none is assumed to exist under a particular name or licence until it is found and checked.
