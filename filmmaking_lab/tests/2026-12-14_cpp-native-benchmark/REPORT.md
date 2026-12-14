# C++ 3D Styles for WHY? — benchmark, proof clips and production assessment

Claude, 2026-12-14. Lab experiment, not a production rule. No paid APIs, no ElevenLabs credits, no GPU. Every number marked **measured** was timed in this session; everything marked **projection** is arithmetic from those numbers.

Test machine: Claude cloud workspace, **2 CPU cores**, 7 GB RAM, no GPU, clang++ 18 / C++20, FFmpeg libx264.

---

## 1. What the repository really is

- 630 numbered styles. Each has a recipe (form, surface, optics, timing, a "check" for the hardest beat), a reviewed still and the C++ that made its six-second film. `styles.py find / show / code / extract` work offline from the repo.
- The C++ is a **hand-written software rasteriser** (not a ray tracer): triangle meshes from procedural generators, a shadow map, screen-space occlusion, supersampling (usually 2×2), then a "print" stage with depth of field, bloom/halation, tone curve and grain. Different style families use slightly different engines (`lens.hpp` family for #612/#615, `stage.hpp` family for #229, and others).
- Everything is procedural: no textures, models or downloads. That is why it is free, deterministic and fast on a CPU.
- Only **2 of the 630 sample films** are in the Git repo; the rest are in the 1.1 GB release download. All 630 **stills and sources** are in the repo, and any original film can be re-rendered locally from its source.
- Licence: MIT for code, recipes and original films. Keep the copyright notice (done in `claude/clips/LICENSE` and every adapted file's header).

## 2. Recommended styles for WHY? (top 10)

Chosen from the stills, recipes and code, then **rendered natively in 9:16** to see how each survives portrait framing (frame-time column = **measured**, one cold 540 × 960 frame, original build).

| # | Style | Why it fits WHY? | Portrait | 540×960 s/frame |
|---|---|---|---|---|
| 503 | Wet streets at night | Best water/reflection technique in the library (paired lens above and below the water, ripples, neon). Cities at night, rain, history-in-the-present. | Works as is | 2.1 |
| 615 | Aerial wildlife tracking | Rainforest gorge, waterfalls, spray, range haze, flying camera. Basis of Clip A. | Works as is | 1.4 |
| 163 | Golden Meander (sunlight through moving lace) | Canyon river with sun shafts integrated through dust: geography and climate explainers. | Needs reframing (bottom edge) | 1.3 |
| 569 | Searchlight in sea fog | True volumetric light through fog with a shadow map; ships, coasts, lighthouses. | Needs reframing | 0.7 |
| 492 | A migrating river | Real geomorphology simulation (meanders, oxbows) — scientific visualisation with cinematic light. | Needs a taller canvas | 0.9 |
| 7 | Furnace halation (steam hammer) | The most convincing industrial scene: glowing billet, sparks, oxide scale, hall depth. | Works as is | 1.1 |
| 229 | Rolling copper | Rolling-mill rollers, strain-folded strip light, metal reflections. Basis of Clip B. | Works as is | 0.6 |
| 613 | Luxury watch photography | Toothed pinions, guilloché dial, escapement: precision mechanisms and materials. | Works as is | 0.6 |
| 612 | Tilt-shift time-lapse | Miniature-world look (tilted focal plane), walking crowds, vehicles. Basis of Clip C. | Works as is | 1.0 |
| 196 | Catchment casting (Two Hill Towns) | Terraced diorama where water physically fills a basin: dams, irrigation, history of towns. | Needs reframing | 0.3 |

Strong reserves: #12 Glacial backlight (mountains, slow: 6.1 s), #587 Cloud tank (science, 3.5 s), #472 Shivering colonnades (palace dome), #408 Baleen waterfalls, #555 Circuit board macro (chips topics).
Not prioritised, as asked: typography, charts and graphic styles.

## 3. Measured performance

### 3a. Three original implementations, three portrait sizes (`claude/bench/`)
Light / medium / heavy styles. Mean of frames 24, 72, 120. "Cold" = one process per frame (includes scene setup). "Batched, 2 workers" = the realistic way to render a shot (`prender.py`: one process per worker renders a range of frames; 48-frame motion test, encode included).

| Style | Size | Cold, original build | Cold, `-march=native -ffast-math` | **Batched, 2 workers (s/frame)** |
|---|---|---|---|---|
| #229 Rolling copper (light) | 540×960 | 0.60 | 0.54 | **0.24** |
| | 720×1280 | 0.98 | 0.82 | **0.45** |
| | 1080×1920 | 2.04 | 2.00 | **0.99** |
| #503 Wet streets (medium-heavy) | 540×960 | 2.06 | 1.59 | **0.35** |
| | 720×1280 | 3.71 | 2.64 | **0.67** |
| | 1080×1920 | 8.82 | 6.14 | **1.50** |
| #12 Glacial backlight (heavy setup) | 540×960 | 6.37 | 4.06 | **0.48** |
| | 720×1280 | 6.86 | 5.36 | **0.77** |
| | 1080×1920 | 9.23 | 5.33 | **1.12** |

### 3b. The three WHY? proof clips (final renders, 1080 × 1920, 192 frames, 2 workers, encode included)
| Clip | Wall time for 8 s | s/frame |
|---|---|---|
| A · River valley at sunrise | 424 s | **2.21** |
| B · Engine hall | 262 s | **1.36** |
| C · Miniature Indian city | 275 s | **1.43** |

### 3c. Optimisation findings (measured unless marked)
1. **Amortise scene setup (biggest win, free).** Rendering frames in one process instead of one process per frame cut #503 at 1080 × 1920 from 6.1 s to 2.4 s per frame and #12 from 5.3 s to 2.6 s on one core. The upstream runner already does this for whole films; ChatGPT's 2.3 s/frame figure was cold single frames.
2. **Multithreading = parallel frame ranges.** The renderers are single-threaded (measured ~100 % of one core). Splitting frames across processes scaled **1.6–2.0× on 2 cores** (#229 39.6 s → 21.8 s; #12 73.2 s → 37.0 s). It scales with cores because frames are independent and deterministic.
3. **Compiler flags.** `-march=native -ffast-math` saved 0–42 % on cold frames. Image difference vs the original build: PSNR 58–66 dB (invisible). Safe.
4. **Half-resolution secondary passes.** Clip A renders its mirror (reflection) camera at half resolution: the ripples hide the difference, and the reflection pass costs about a quarter of the main pass.
5. **Not done, and why.** *Lower supersampling* (2×2 → 1×1) would be ~3–4× faster but brings back stair-stepping on thin rods and roof edges — a quality loss, rejected. *Upscaling 720p → 1080p* would be ~2× faster; visibly softer on fine detail, so only for drafts. *Adaptive sampling* does not apply to a rasteriser the way it does to a ray tracer.
6. **Further safe gains (projection, not measured).** Caching static geometry (Clip A rebuilds 7,000 trees every frame; Clip C rebuilds the whole town) should save roughly 20–40 % on heavy scenes. Pre-rendering static backgrounds and compositing moving parts is possible only for locked-off shots; every proof clip has a moving camera, so it would not help them.

### 3d. Can 2.5 minutes render in about 5 minutes?
- 2.5 min at 24 fps = 3,600 frames. Five minutes means **≤ 0.083 s per frame**.
- **Measured here:** 1.0–2.2 s per frame at 1080 × 1920 on 2 cores → **60–130 minutes** for 2.5 minutes of film. The 5-minute target needs **12–26× more speed**.
- **Projection:** a 4-core/8-thread laptop (Dell Latitude 7420 class) is likely ~2–2.5× this workspace → **25–60 minutes**. Add geometry caching (≈1.3×) → **20–45 minutes**. Reaching 5 minutes needs ~30–60 CPU cores working in parallel (several machines), or a GPU port of the shaders — not available within our constraints.
- **Conclusion:** five minutes is not realistic on CPU at this quality. **An unattended 30–90-minute overnight render of a full 2.5-minute film is realistic.** Rendering time is not the bottleneck; writing and art-directing 20–40 original shots is.

## 4. The three proof clips

All three are original subjects on the upstream engines (provenance in each folder). Silent; sound would be designed separately.

**Clip A · River valley at sunrise** (`clips/clipA/river.cpp`, engine of #615 + reflection idea of #503)
New meandering river height field, layered receding ranges, ~7,000 shadow-mapped conifers and broadleaf trees, sunrise sky with sun disc and cloud bands, drifting valley fog, warm haze and light shafts. Water: a second "mirror" camera below the water plane (with a clip plane I added to `lens.hpp`), ripple-distorted lookup, Fresnel, sun glitter. Camera: 8-second drone glide downstream into the sun, rising to reveal the valley.

**Clip B · Engine hall** (`clips/clipB/engine.cpp`, engine of #229)
A mill steam engine: spoked flywheel, exact slider-crank kinematics (crank 46, rod 210: crosshead position x = crank_x − √(L² − (crank_y)²)), crosshead between polished guide bars, piston rod into a lagged cylinder, and a 48:16 spur gear pair that turns at exactly 3:1 with correct tooth phasing. Machined, chrome, brass, painted-iron and concrete materials; hanging lamps; volumetric light computed from the shadow map; tracking camera with depth of field.

**Clip C · Miniature historical Indian city** (`clips/clipC/city.cpp`, engine of #612)
An illustrative 17th-century-style bazaar town (not a specific real city): sandstone havelis with jharokhas, chhatris, crenellated parapets, striped shop awnings, spice stalls, rooftop pots, laundry and charpais, a temple shikhara and pillared mandapa, a twin-towered city gate, a hill fort in haze, 70 walking townspeople (turbans, saris, head pots), an elephant with caparison and howdah, a bullock cart, kites. Continuous crane move over the gate and down the bazaar; the tilt-shift focal plane travels with the camera (I parameterised the fixed plane in `lens.hpp`).

## 5. Quality against the original gallery (honest)

| | Score /10 | Compared with the gallery |
|---|---|---|
| Clip A | **7.0** | Atmosphere, light and reflections reach the gallery's level (#615/#503). Close-up trees are lumpy low-poly blobs, and the empty upper sky is large. Reads as a premium stylised game cinematic, not photoreal. |
| Clip B | **5.5** | Correct, believable motion and reflective metal, but the build is still primitive (plain boxes, no bevels or castings), the frame is dim and busy, and it is clearly below #229/#7. Needs another art-direction pass: fewer, richer parts; bevelled castings; a clearer hero composition. |
| Clip C | **7.5** | The strongest new subject. The miniature look is convincing and the city reads as Indian and historical at a glance. People and the elephant are toy-simple (by design of the style), and the temple is small in frame. |

The gallery films are the result of many review passes per style; these are first adaptations made in one session. The gap is in art direction and modelling detail, not in rendering capability.

## 6. Practical integration for WHY?

- **Adapting styles to new stories:** good. `styles.py code` points to the exact functions to change. Clips A and C took one session each and reuse the engines unchanged except two small `lens.hpp` edits. Mechanical subjects need more modelling code than natural ones.
- **Sharing geometry, materials and lighting across scenes:** yes, within one engine family. A scene is a C++ struct; the same `City` or `Valley` can be shot from any camera at any time, so one built world can supply a whole film's establishing shots, as with the approved low-poly city-builder world.
- **Long continuous sequences:** yes. Time is a parameter; any frame range renders independently and identically. Longer camera paths cost only render time.
- **English and Telugu:** the renders contain no text, so **the same picture serves both languages**. Where the two narrations differ in length, re-render only the shots that change with a new duration (deterministic, frame-addressable), then put the language-specific captions on in our editor.
- **Reusable toolkit:** realistic. The worthwhile pieces are small and portable: mirror-camera water, travelling tilt-shift focal plane, shadow-map volumetric light, the gear generator, the parallel renderer. They are listed in `animation_library/cpp-3d-styles.md`.
- **Claude and ChatGPT producing compatible clips:** yes. Same source → identical frames (ChatGPT's files hash-match the repo). Hand over source + frame range + camera timing; either side can render. Agree on 1080 × 1920, 24 fps, CRF 16, yuv420p, bt709.
- **Engine families do not share code.** A Clip A world cannot be dropped into Clip B's engine without porting. Pick one engine family per film.

## 7. Technical limitations

- **Software rasteriser:** no true global illumination, refraction or ray-traced reflections. Reflections are planar mirrors or environment functions; volumetrics are approximations.
- **Modelling is code:** characters and faces are toy-like unless a lot of code is written. Not suited to realistic humans or our host; fine for places, machines, nature and miniature crowds.
- **No sound** in these styles' films (the Night Shift films have code-made scores; not tested here).
- **Rasteriser quirk found:** any triangle with a vertex behind the camera is dropped, so large planes must be tessellated (fixed in Clips B and C).
- **Portrait:** most styles were composed for 16:9; about a third need reframing or a taller scene before they work in 9:16.
- **Frame rate:** clips use the upstream 24 fps; the lab notes our edits run at 30 fps. Time is a parameter, so 30 fps is a one-line change and costs 25 % more render time.
- **Render time:** fine overnight, too slow for interactive iteration at full HD. Iterate at 360 × 640 (≈0.3–1 s per frame), then render once.

## 8. Assessment: full-length cinematic films

- **Worth adopting as a WHY? capability for establishing shots, environments, machines and miniature reconstructions.** It is free, deterministic, CPU-only and produces original footage we fully own under MIT terms. Clips A and C already look better than our flat explainer animation and are comparable to the approved city-builder style.
- **Not yet a full-film replacement.** A 2.5-minute film would need ~20–40 distinct shots; at the pace of this session that is several days of shot-building per film unless worlds are reused heavily. Rendering itself (≈1 hour unattended) is not the problem.
- **Recommended next test (for owner approval):** take one real upcoming WHY? script, build **one reusable world** in the strongest engine family (the #612/#615 `lens.hpp` family) and shoot 4–6 shots from it with the approved narration, then judge watchability and audience response. Do not attempt a full film before that.

Sources: upstream repository README, AGENTS.md, `skills/code-to-video-cpp`, recipes and sources at the pinned commit; ChatGPT's package and report. The gallery site was opened (a viewer with filters, recipes, MP4s and a source download); its clips do not stream through this workspace, so the comparison uses the repository's own reviewed stills, recipes and source rendered locally.
