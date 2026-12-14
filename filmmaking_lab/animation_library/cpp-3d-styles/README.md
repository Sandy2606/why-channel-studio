# C++ 3D Styles — reusable techniques (lab)

Upstream: `petergpt/cpp-3d-styles` @ `839fc738a85513fc7bd14fb36076029e3d6ac89f`, MIT. Fetch with `../../catalog/clone.sh`.
Proven in: `../../tests/2026-12-14_cpp-native-benchmark/` (sources under `claude/clips/`).
Producer: Claude (ChatGPT can render the same sources; output is deterministic).
Dependencies: clang++ with C++20, FFmpeg with libx264, Python 3 (style lookup). Nothing to install from npm or pip. No GPU.

## Find and extract a style
```bash
cd /home/claude/external/filmmaking/cpp-3d-styles
python3 styles.py find "river mist sunrise reflections"   # up to three matches
python3 styles.py code 615                                # entry points, what to keep or change
python3 styles.py extract 615 /home/claude/work/study-615 # editable copy, original untouched
```
Every renderer takes `W H FIRST COUNT` (extracted studies also take a variant letter first) and writes raw RGB24 frames to stdout.

## Techniques
| Technique | Where | Use it for | Cost |
|---|---|---|---|
| **Mirror-camera water.** A second camera mirrored below the water plane renders what the water reflects at half resolution; water pixels look it up with ripple distortion, Fresnel and sun glitter. Needs the clip-plane line in `lens.hpp` (see `clipA/lens.hpp.diff`). | `clipA/river.cpp` (from #503 idea on the #615 engine) | Rivers, lakes, floods, wet streets, ghats | ≈ +25 % per frame |
| **Travelling tilt-shift focal plane.** The tilted focal plane is a parameter (`Stage::focusP/focusN`) that follows the camera, so a continuous move keeps the miniature look. See `clipC/lens.hpp.diff`. | `clipC/city.cpp` (#612 engine) | Miniature historical reconstructions, city overviews | Free (same print pass) |
| **Shadow-map volumetric light.** 10 jittered samples along each view ray test the key light's shadow map, giving light shafts that are blocked by real geometry. | `clipB/engine.cpp` (#229 engine) | Halls, temples, forests, dusty interiors | ≈ +20 % |
| **Spur-gear generator with true ratios.** Trapezoid teeth, dished faces, hub; mesh phase from tooth counts so a 48:16 pair turns exactly 3:1 without clashing. | `clipB/engine.cpp` `Engine::gear` | Mechanisms, clocks, engines | Cheap |
| **Exact slider-crank.** Crosshead from crank angle and rod length. | `clipB/engine.cpp` | Engines, pumps, looms | — |
| **Parallel frame-range renderer.** One process per core renders a contiguous range (scene setup paid once per range), encodes a segment, then concatenates without re-encoding. | `../../tests/2026-12-14_cpp-native-benchmark/claude/bench/prender.py` | Any renderer that writes RGB24 to stdout | 1.6–2.0× on 2 cores, scales with cores |

## Integration
- Output: 1080 × 1920, H.264 CRF 16, yuv420p, no audio, no captions or branding. Our editors add narration, captions, music, SFX, branding and CTA.
- Frame rate: the clips use the upstream 24 fps. Time is a parameter, so 30 fps is a one-line change (`t=f/30`) and costs 25 % more render time.
- English and Telugu share the same picture; re-render only shots whose duration changes.

## Limits
Software rasteriser (no global illumination or refraction), toy-like people, about a third of the styles need reframing for 9:16, triangles with a vertex behind the lens are dropped (tessellate large planes). Full list and scores in the test's `REPORT.md`.
