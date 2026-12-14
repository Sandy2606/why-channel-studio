# C++ 3D Styles: reusable cinematic capabilities (EXPERIMENTAL)

**Status:** approved by the owner as an **experimental** capability on 2026-12-14 (see `../../tests/2026-12-14_cpp-native-benchmark/OWNER_REVIEW.md`). Not a production rule. A technique moves into the playbook only with the owner's approval (WF-05).

- **Upstream:** `petergpt/cpp-3d-styles` @ `839fc738a85513fc7bd14fb36076029e3d6ac89f`, MIT. Fetch with `../../catalog/clone.sh`. Licence copy: `src/LICENSE`. Keep the notice in every adapted file.
- **Dependencies:** clang++ (C++20), FFmpeg with libx264, Python 3 (style lookup and the parallel runner). No npm or pip packages, no GPU, no assets, no network.
- **Evidence:** `../../tests/2026-12-14_cpp-native-benchmark/` (REPORT.md, clips, frames, comparison).
- **Related:** `reusable_worlds.md` (one world, many shots), `../../compute/` (where to render faster).

## Working source (tested)
| Folder | Owner score | Upstream engine | Entry | Notes |
|---|---|---|---|---|
| `src/miniature_city/` | **8/10** | #612 Tilt-shift time-lapse (`lens.hpp` family) | `city.cpp` | Best result. Indian bazaar town, crowds, elephant, cart, kites, travelling tilt-shift. |
| `src/river_valley/` | **7.5/10** | #615 Aerial wildlife tracking (`lens.hpp` family) + #503 idea | `river.cpp` | Sunrise valley, forest, fog, mirror-camera water. |
| `src/engine_hall/` | **5.5/10**, not a production reference | #229 Rolling copper (`stage.hpp` family) | `engine.cpp` | Correct kinematics and gears; modelling and lighting below standard. Reuse the *code*, not the *look*. |
| `src/tools/` | — | ours | `prender.py`, `bench.py`, `batch.py` | Parallel renderer and benchmarks |

Each folder has `build.sh` (renders 192 frames at 1080 × 1920), `PROVENANCE.txt` (which files are unmodified upstream copies) and, where an upstream file was edited, `lens.hpp.diff`. Renderers take `W H FIRST COUNT` and write RGB24 to stdout.

Look up other styles: `python3 styles.py find "<look>"`, `code <id>`, `extract <id> <dir>` from the upstream checkout.

## Capability map
**T = implemented and tested** in a delivered clip (measured). **P = proposed**, not built or measured yet.

### 1. Cinematic camera movement
- **T** Drone glide that rises to reveal a valley, following the river's curve (`river.cpp` `camera()`).
- **T** Crane move over a city gate, then down a bazaar axis, eased start and stop (`city.cpp` `main`).
- **T** Tracking/orbit from a detail to the whole machine with a focus pull (`engine.cpp` `main`).
- **T** Upstream motion blur by reprojection (#615 `Pass::drift`) — available, not used in our clips.
- **P** Spline camera paths with keyframes shared between shots of one world; street-level walk-through (camera height ≈ 1.6 m) in the city.

### 2. Procedural terrain and vegetation
- **T** Meandering river height field with channel, flood meadows, two-scale hills (`river.cpp` `terrain()`).
- **T** Layered receding ranges for depth (#615 technique, `Valley::ranges`).
- **T** ~7,000 shadow-casting conifers and broadleaf trees, culled to the view (`Valley::tree/forest`).
- **T** Hill with a fort along its ridge (`City::ground`); neem-type trees and palms (`City::tree/palm`).
- **P** Realistic vegetation (owner request): leaf-card or fibre (`Stage::hair`) foliage, size and colour variation by species, wind sway. Close-up trees are currently lumpy.

### 3. Water, reflections and atmosphere
- **T** Mirror-camera water: a second camera below the water plane renders reflections at half resolution with a clip plane; ripple-distorted lookup, Fresnel, sun glitter (`river.cpp` main + `lens.hpp.diff`). ≈ +25 % per frame.
- **T** Range haze, drifting valley fog, warm sun-side haze, soft light beams (`Look::air`).
- **T** Shadow-map volumetric light shafts, 10 jittered samples per pixel (`engine.cpp` end of shader). ≈ +20 %.
- **T** Upstream: wet-street reflections (#503), waterfalls and spray (#615 `Gorge::cataract`), searchlight fog (#569).
- **P** Natural water movement (owner request): flow-aligned ripple advection, foam lines at banks, rings from drops, wakes (#612 boat wake code exists upstream).

### 4. Miniature cities and historical environments
- **T** Parametric sandstone haveli: storey bands, jharokhas, arched windows, crenellated parapets, shop awnings, goods, rooftop pots, laundry, charpais, chhatris (`City::haveli`).
- **T** Temple with shikhara and pillared mandapa; twin-towered city gate; hill fort (`City::temple/gate/ground`).
- **T** 70 walking townspeople (turbans, saris, head pots), shopkeepers, an elephant with caparison and howdah, a bullock cart with turning wheels, kites (`City::walker/elephantWalk/cart`, upstream `Kit::figure`).
- **P** Other eras and regions as parameter sets (Mughal, Vijayanagara, colonial Bombay); ghats and stepwells; time-of-day and festival lighting in the same world.

### 5. Tilt-shift depth of field
- **T** Travelling tilted focal plane (`Stage::focusP/focusN`, `miniature_city/lens.hpp.diff`) that follows a continuous camera. Free: same print pass.
- **T** Upstream conventional DOF with foreground rejection (`Stage::print`, `Studio::finish`).

### 6. Industrial materials and mechanical movement
- **T** Exact slider-crank (crosshead from crank angle and rod length) and a 48:16 spur pair turning exactly 3:1 with correct tooth phasing (`Engine::crank/gear/shaftAndGears`).
- **T** Chrome, machined steel, brass, painted iron materials against a hall environment (`Hall::env`).
- **P** Production-quality look (owner: not approved yet): bevelled castings, fewer richer parts, brighter key light and a clear hero frame; or adapt #7 Furnace halation / #613 watch, whose looks are already gallery-grade.

### 7. Lighting, shadows and environmental depth
- **T** Shadow maps (2048–2600 px), screen-space occlusion, sunrise and afternoon key/fill, rim and foliage translucency, bloom/halation, grain, vignette (upstream print stages).
- **P** Time-of-day animation within one world (sunrise → noon → dusk) and practical night lights.

### 8. Rendering performance
- **T** Parallel frame ranges (`tools/prender.py`): 1.6–2.0× on 2 cores, scales with cores; frames are deterministic.
- **T** `-march=native -ffast-math`: up to ~40 % faster per cold frame, PSNR 58–66 dB versus the original build.
- **T** Batching frames per process to pay scene setup once: 2–3× versus one process per frame.
- **Measured (2 cores, 1080 × 1920, 2 workers):** city 1.43 s/frame, engine 1.36 s/frame, river 2.21 s/frame.
- **P** Geometry caching: build static meshes once per range instead of per frame (estimated 20–40 % on the forest and town; not measured).
- **P** Many-core CPU render (Colab, see `../../compute/`). The renderers are CPU code; a GPU does not speed them up.

## Known limitations
- Software rasteriser: no global illumination, refraction or ray-traced reflections.
- People and animals are toy-like by design; not for realistic humans or the WHY? host.
- Triangles with a vertex behind the lens are dropped: tessellate large planes.
- About a third of the 630 styles were composed for 16:9 and need reframing for 9:16.
- Different engine families (`lens.hpp`, `stage.hpp`, …) don't share code; choose one family per world.
- Clips are 24 fps; our edits run at 30 fps (one-line change, +25 % render time).
- No sound in these styles; sound is designed in our pipeline.
