# WHY? engine (`pipeline/why_engine/`)

Code-drawn "WHY? Documentary" animation: lit 2.5D sets, adult characters, working machinery and a depth camera, in SVG + JavaScript. One page gives both the **interactive preview** (phone/browser, real audio) and the **frame-exact MP4** (Playwright + Chrome + ffmpeg). No paid generation is needed for pictures.

Status: **trial** (Nov 28, 2026). It does not replace the existing methods until the user approves its quality (see `playbook/history.md`, TEST entries). Use ElevenLabs video/image or 3D only for scenes that genuinely need them.

## Folder
| Path | What |
|---|---|
| `engine/core.js` | Brand constants, stage presets (9:16, 16:9, safe areas), maths/easing, seeded random, SVG helpers, `Defs` (gradients, blur, motion blur, glow, clip) |
| `engine/styles.js` | The four styles (A story, B technical, C evidence, D cinematic clip) and their finish settings |
| `engine/look.js` | The finish: face shading, contact shadows, light pools, light shafts, haze, grain + vignette pass, `WHY.Iso` isometric projection |
| `engine/camera.js` | `WHY.Camera`: depth layers with parallax, zoom/pan/rotate, handheld drift, depth-of-field blur, `toScreen()` for pinned labels |
| `engine/rig.js` | `WHY.rig.person` v2: adult rig (7.5 heads), curved anatomy, cel-shaded clothing with folds, profile faces (eye, iris, lids, lips, ear, hair), fingered hands (relaxed/open/grip/point), breathing, sway, head lag, two-bone IK, walk; `lod:'lite'` for small crowd figures; costumes in `CAST` |
| `engine/props.js` | Hero suitcase (3/4, side, back views), bag tag (small + info size), generic luggage, boarding pass, barcode |
| `engine/mech.js` | Oblique belt conveyor, rubber strip curtain, iso box with face culling, scan arch with lasers, tilt-tray sorter (carriers, tilting trays, actuators, chutes, collection belt) |
| `engine/env.js` | `WHY.Persp` one-point perspective; `terminalHall` (glass wall, counters, boards, crowd, light shafts); `bagTunnel` (belt, ribs, lamps, cable trays, lamp light on objects) |
| `engine/props2.js` | `props.aircraft` (night/day, gear, opening hold door, livery), `props.tug`, `props.cart({bags})`, `props.beltLoader({len, ang})` (`surf(k)` gives a point on the belt), `props.scanGun` (handheld scanner with beam) |
| `engine/env2.js` | `env.apron` (dusk/night ramp, horizon, lights), `props.seat`, `env.cabinCutaway` (cabin over hold, layers back/hold/cabin/people/front for the floor-through reveal), `env.carousel` (oval belt, flaps, `bagAt(u)`, crowd layers), `env.screening` (bench and monitor), `props.xrayContents` (X-ray colours: organic orange, mixed green, metal blue) |
| `engine/mech2.js` | `props.isoSuitcase`, `mech.isoConveyor(pts)` (`at(u)`, `len`; a network of routes), `mech.ctScanner` (gantry ring, source, detector arc, fan beam; `update(t, cut, spin)` for the cutaway) |
| `engine/lens.js` | **WHY? Reveal Lens** (see below): the signature transition between footage and the engine |
| `engine/info.js` | Brand chips (measured to fit text), leader lines, pop-in, ink info panel, `I.card` (passenger/flight data card with icon and note) |
| `engine/timeline.js` | `WHY.production({...})`: scenes keyed to voice words, preview player UI, `?render=1` hooks, SFX cue export |
| `engine/page.css`, `engine/fonts/` | Preview page style; bundled Archivo Black, Space Mono, WHY Telugu so previews and renders match |
| `render/stills.js` | Frame check: screenshots at chosen times |
| `render/render.js` | Silent MP4 at 30 fps, frame by frame; writes `.part.mp4` then renames |
| `render/mix.py` | Voice + music bed + SFX cues (hit alignment, ducking under narration) → −14 LUFS |
| `render/finalize.py` | Platform version from a silent render: SFX cues + CTA card cues → mix, ASS captions, CTA card, comment line and logo burnt in (`--plat yt|ig`, `--lang en|te`) |
| `render/splice.py` | Replace a section of a finished silent render with a `RANGE=a:b` re-render, frame-exact (no full re-render for a local fix) |
| `render/sample.sh` | One command: picture → mix → burn the production ASS captions → finished MP4 + preview MP3 |
| `productions/<video>/` | One folder per video: `index.html`, `data.js` (voice timeline), one `.js` per sequence |

## The four styles (choose per scene)
All four share the WHY? identity: palette (amber = the thing we follow), fonts, chips with leader lines, burnt-in captions, warm upper-left key light, grain + vignette, motivated camera moves.

| Style | Technique | Use for | Engine parts |
|---|---|---|---|
| **A · Story** | Illustrated people in lit 2.5D / perspective sets, depth layers, DOF, handheld drift | people, places, emotion, scale | `rig`, `env`, `props`, `Camera` |
| **B · Technical** | Isometric engineering animation, cutaways, hinge/rotation callouts, steady camera | how a machine or system works | `WHY.Iso`, `mech` |
| **C · Evidence** | WHY? information graphics on the ink panel | numbers, sources, comparisons | `info`, `props.bagTag` etc. |
| **D · Cinematic** | An AI video or 3D render placed as a clip scene, graded and overlaid like the rest | only where code can't reach the realism needed (budget rules apply) | scene `clip:{src, from}` |

A scene declares `style:'A'…'D'`; `WHY.look.finish(root, D, st, 'B')` applies that style's finish. A clip scene (`clip:{src:'shot.mp4', from:1.2}`) plays the MP4 under the SVG, synced in the preview and seeked frame-exactly in the render, so chips, labels, grain and captions sit on top.

## Make a sequence
```js
WHY.production({
  id: 'topic_scene', stage: '9x16' /* or '16x9' */, langs: ['en','te'],
  data: window.TOPIC_DATA,                      // {en:{lines:[{s,e,words:[[w,s,e]]}], ev:{...}}, te:{...}}
  audio: { en: 'audio/scene_en.mp3', te: 'audio/scene_te.mp3' },
  window: { en: [t0, t1], te: [t0, t1] },       // voice-timeline seconds
  scenes(lang, ctx) { return [{ name, start, end, build(ctx, root) { ... return state }, update(ctx, state, T, lt) { ... } }]; },
  cues(lang, ctx) { return [{ sfx: 'conveyor_belt_loop', at, dur, gain, fadeIn, fadeOut }, { sfx: 'tray_tilt', at, gain, align: 'hit' }]; }
});
```
- Key every beat to a word: `ctx.find(w => w === 'reads')`, `ctx.ev.tilt`. Never hard-code seconds that differ between English and Telugu.
- `build` draws static detail once; `update(T)` moves things. Everything is a function of time, so preview = render.
- Hero objects keep one locked design per video (colour, tag number, route), passed as options.
- Labels: `WHY.info.chip(par, text, {lang})` ≥52 px EN / ≥56 px TE, with `leader` lines to their subject (LAY-02).
- Finish every scene with `WHY.look.finish(...)` (grain + vignette).

## Render
```bash
cd pipeline/why_engine
node render/stills.js productions/<v>/index.html <prod> en /tmp/frames 0.5 2 4      # look first
render/sample.sh productions/<v>/index.html <prod> en out/ bed_en.wav voice_lead_en.wav captions_en.ass fonts/
```
`bed.wav` = voice + ducked music on the voice timeline; `voice_lead.wav` = narration only (for SFX ducking); captions = the video's production ASS (same style as every other WHY? video). Speed: about 2.5 frames/s on the cloud workspace (a 20 s clip ≈ 4 min).

## Character rig
`WHY.rig.person(par, D, WHY.rig.CAST.traveller, {x, y, s, dir})` then every frame `p.place(x, y, s, dir)` and `p.pose({...})`:
`walk` (phase, radians; `stride`), `lean`, `headA`, `armF/armB:[shoulder, elbow]`, `legF/legB:[thigh, knee]`, `reachF/reachB:[x,y]` (local coords; IK), `handF:'open'|'grip'|'point'`, `blink`, `talk`, `smile`. `p.local(wx, wy)` converts a world point for `reach`; `p.hand('F')` returns the hand's world position. Height at `s=1` ≈ 760 units; in perspective use `WHY.env.personAt(persp, X, Z)`.
Cast so far: traveller, agent, officer, handler, crowdA–D. Add people to `CAST` instead of drawing one-offs.

## Library added by each production
| Video | Added |
|---|---|
| Bag journey V3 hybrid (Nov 28, 2026) | WHY? Reveal Lens (`engine/lens.js`), film track + lens support in `timeline.js`, `productions/bag_journey/hybrid.js` (V1 footage + four V2 engine reveals), `window.BAG_SUIT` colour override, `render_full.py ovbody` stage |
| Bag journey full video (Nov 28, 2026) | aircraft, tug, cart, belt loader, scan gun; apron, cabin-over-hold cutaway, aircraft seat, carousel, screening bench, X-ray contents; iso conveyor network, CT scanner cutaway, iso suitcase; data cards; seated and lifting poses; `finalize.py`; full 20-scene production in `productions/bag_journey/full_*.js` |
| Bag journey previews (Nov 2026) | rig v2 (faces, shaded clothing, hands); styles A–D + clip scenes; sorter detail (hinge bearings, actuator, wheels, drive chain, braced legs, photo-eyes, collection belt, cantilever scanner); engine core; rig + 8 costumes; suitcase, bag tag, luggage, boarding pass; belt, strip curtain, scan arch, tilt-tray sorter; terminal hall, baggage tunnel; ink info panel; 13 airport/machine sounds in `sfx/` |

Rule of thumb for each new video: build what the story needs as a **reusable component with options**, add it here, and keep topic-specific choices (colours, numbers, text) in the production file.

## WHY? Reveal Lens (hybrid footage + engine)

The house transition for moving from the real world into a hidden mechanism and back (→ DIR-14).
An amber ring opens from the story's object. Just ahead of the ring, the footage's own edges light up in amber. Behind it, the drawn mechanism is first traced as amber line art and then filled in. Leaving the mechanism plays the same lens closing back onto the object. The footage keeps moving the whole time, so nothing freezes.

```js
WHY.production({
  film: { src: { en: 'media/film_hi_en.mp4' }, lo: { en: 'media/film_en.mp4' } },  // footage on the narration timeline
  scenes: (lang, ctx) => [
    { name: 'Film · hall', film: true, start: 0, end: 4, build: () => ({}), update() {} },
    { name: 'Reveal · under the floor', start: 4, end: 8.5, build, update },          // any engine scene
    { name: 'Film · tunnel', film: true, start: 8.5, end: 25, build: () => ({}), update() {} } ],
  lens: lang => [ { at: 4, dir: 'in', x: 540, y: 1150, d: .5 },      // opens at the engine scene's start
                  { at: 8.5, dir: 'out', x: 540, y: 960, d: .5 } ],  // closes at its end, over the next shot
  ...
});
```

Rules of use:
- **d** is 0.3–0.6 s. Put **x, y** on the object; match its colour, size, orientation and lighting in both worlds (`window.BAG_SUIT` was sampled from the footage).
- **Under an `out` lens the film is already the next shot**, so end the engine scene `d` seconds after that shot starts.
- **Footage establishes, the engine reveals.** Start an engine scene at the moment the footage can't show more. Use a time warp (see `hybrid.js`) so a reused engine scene opens already revealed, rather than repeating an action the footage has just shown.
- **Rendering:** render only the engine windows with `RANGE=a:b node render/render.js …` and splice them into the film with `render/splice.py`. Film-only frames are never re-rendered. Use window bounds on whole frames.
- **Sound runs continuously:** the film's ambience dips under a reveal (never cuts), the engine cues play inside it, and a soft woosh marks each lens (`/home/claude/v3/make_v3_audio.py`, kept in `videos/2026-11-28_bag-journey/edit/`).
- **Preview vs render:** the web preview uses the low-resolution `lo` film. Renders use `src`, a high-quality file with short keyframe spacing (`-g 10`) so frame-exact seeks are fast enough.

## 3D (Three.js) layer, `engine3d/` (Nov 30, 2026)
Three.js r170 is vendored in `engine3d/vendor/` (MIT, see THREE_LICENSE.txt; RoomEnvironment in `vendor/addons/`). 3D sequences are separate pages that expose the same `window.WHY_RENDER` interface, so `render/render.js` renders them frame-exact.
| Module | What it gives |
|---|---|
| `engine3d/studio.js` | `makeRenderer` (ACES, sRGB, frame capture), `kitchenStudio` (speckled-stone counter, the real location blurred on a curved backdrop, warm key + cool rim lights, RoomEnvironment reflections), `granite`, `contactShadow`. Use it to make a 3D object sit in the same room and light as the footage it is cut against |
| `engine3d/microwave.js` (v2) | `microwaveRig`: black countertop oven matched to the footage (rounded satin shell, glossy door with a perforated-metal mesh window you can see through, touch panel), cooking chamber with lamp, mica port and glass turntable carrying a food prop; the component bay: rectangular aluminium waveguide up the chamber wall into the port, magnetron (flange, ring magnets, cooling fins, filter box, antenna dome), cooling fan, laminated HV transformer with copper windings, HV capacitor and diode, control board, wiring harness. States: side / top / door / panel / waveguide see-through, current pulses, magnetron glow, wave trains in the waveguide, wave trains bouncing in the chamber, part highlights, turntable, fan, lamp |
| `engine3d/food.js` | `biryaniBowl` (white glazed ceramic bowl, instanced basmati grains, fried onion, chicken, mint; `cut: true` slices it in half and puts `heatMat` on the cut face), `heatMat` (qualitative heat map: outer layers first, thick centre last, patchy), `riceMacro` (macro bed of grains, hero grain turns translucent with water glints: the way into the molecular view) |
| `engine3d/molecules.js` (v2) | `waterField`: instanced, hundreds of molecules in a jittered liquid lattice; CPK colours that never change (O red, H white); heat shown as amber halos drawn behind the atoms, an energy front spreading from the hero molecule, reveal outward from the hero; lagged, partial, irregular response to the field. `fieldLines`: field lines with chevrons that flip and swing with the field. Science rules in the header |
| `engine3d/fields.js` | `standingWaves`: a slice through a cavity's standing-wave pattern (hot spots about 6 cm apart), fixed to the cavity so a turntable carries food through it; `spots()` for labels |
| `engine3d/meshwave.js` | `doorScreen`: a door screen with ≈ 1 mm holes and a 12.2 cm microwave on the same scale; a wave packet reflected by the screen (no leakage drawn); light waves passing out through the holes (drawn larger, labelled not to scale) |
| `engine3d/elevator.js` (v1, Dec 1) | `elevatorRig`: traction elevator in a documentary cutaway (metres; floor n at (n−1)·3 m). Concrete shaft (right side cut away), steel T-section guide rails on brackets, the car (sling, roller guides, brushed-steel cabin with a see-through side, stone floor, mirror, handrail, LED ceiling, door operator, amber car sill), counterweight on its own rails, 5 ropes 1:1 over a grooved traction sheave with rope marks that travel with the rope, gearless motor, drum brake with two arms, encoder disc + read head, controller cabinet, travelling cable, magnet tape with a magnet per floor and the car's sensor head, landings (slab in section, frame, doors, hall-call ▲▼, sill). State per frame: car height (rope length kept constant: car up = counterweight down), sheave angle, brake, doors, calls, sensor/magnet glow, encoder pulse, request pulse to the controller, part highlights, cutaway. Shadows on |
| `engine3d/motion.js` | `sCurve({dist, vmax, amax, jerk})`: jerk-limited S-curve trip → `at(τ) = {s, v, a}`, `tauAtS(s)`, decel start; `warp(keys)`: monotone time warp. Drive every gauge and the 3D from the same `s(t)` so speed × time = distance; play the braking phase in real time and label slowed-down parts |
| `engine3d/panels.js` | `motionPanel`: speedometer, distance left (to 3 decimals under 1 m), speed-plan curve with a moving dot. `levelGauge`: car sill vs floor sill in mm (±1 cm band, out-of-range state, ✓ LEVEL), for stopping and re-levelling |
| `engine3d/people.js` (v2) | `person`: stylised figure (sculpted lathe torso, tapered limbs with knees and elbows, mitten hands, shaped head with quiet features, hair/bun, backpack, lanyard, kurta, handbag); look, breathe, arm-to-button, walk; `ghost(k)` turns the figure into a pale translucent silhouette while machinery is the subject. For close hero shots of people, a licensed rigged human model is the next step (see history) |
| `engine3d/overlay.js` | Brand labels over a 3D canvas: chips (LAY-02 look, EN/TE fonts), leader lines to projected 3D points, free elements (arrows, rulers, thermometer); keeps labels out of the caption band |
| `render/stills3d.js` | Stills at chosen times from any WHY_RENDER page (`CLEAN=1` hides labels, for covers) |
| `render/project3d_track.js` | Exports per-frame screen positions of named 3D parts, so SVG labels can follow them in the hybrid page |
Pages: `productions/microwave/science.html` + `science.js` + `acts/*.js` (the full 3D science sequence of the microwave Short: one page, several Three.js scenes blended by a compositor, all beats from the voice's word timings in `media/beats.js`); `cutaway.html` and `molecule_sample.html` (the Nov 30 previews). `productions/elevator/science.html` + `acts/tower.js` (speed hook: a record-class cabin at its real 21 m/s with floors rushing past) + `acts/shaft.js` (the whole trip from one position model; windows: trip, re-level gauge, montage replay, recap).

**Pattern for a 3D science sequence:** page time = video time; every move and label is keyed to a word (`beats.js`, from faster-whisper word stamps for EN and pause-anchored timing for TE); acts are separate scenes cross-faded (with a push for zoom-ins); the hybrid production (`full.js`) lays footage around the rendered windows with the Reveal Lens. Match the first and last 3D frames to the footage at each lens (same object, angle and light).

**Reveal Lens into a clip (Nov 30):** with a `film` track, a scene's own `clip` (e.g. a rendered 3D sequence) now plays on a second video layer above the footage. The lens opens from the footage into it (CSS mask, plus amber line art of the clip) exactly as it does into drawn scenes. `clip.rate` slows or speeds the clip per language (e.g. TE 0.86 to fit longer narration).
