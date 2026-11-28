# WHY? engine (`pipeline/why_engine/`)

Code-drawn "WHY? Documentary" animation: lit 2.5D sets, adult characters, working machinery and a depth camera, in SVG + JavaScript. One page gives both the **interactive preview** (phone/browser, real audio) and the **frame-exact MP4** (Playwright + Chrome + ffmpeg). No paid generation is needed for pictures.

Status: **trial** (Nov 28, 2026). It does not replace the existing methods until the user approves its quality (see `playbook/history.md`, TEST entries). Use ElevenLabs video/image or 3D only for scenes that genuinely need them.

## Folder
| Path | What |
|---|---|
| `engine/core.js` | Brand constants, stage presets (9:16, 16:9, safe areas), maths/easing, seeded random, SVG helpers, `Defs` (gradients, blur, motion blur, glow, clip) |
| `engine/look.js` | The finish: face shading, contact shadows, light pools, light shafts, haze, grain + vignette pass, `WHY.Iso` isometric projection |
| `engine/camera.js` | `WHY.Camera`: depth layers with parallax, zoom/pan/rotate, handheld drift, depth-of-field blur, `toScreen()` for pinned labels |
| `engine/rig.js` | `WHY.rig.person`: adult character rig (7.5 heads, two-bone IK arms, walk cycle, blink, talk), costume presets in `CAST` |
| `engine/props.js` | Hero suitcase (3/4, side, back views), bag tag (small + info size), generic luggage, boarding pass, barcode |
| `engine/mech.js` | Oblique belt conveyor, rubber strip curtain, iso box with face culling, scan arch with lasers, tilt-tray sorter (carriers, tilting trays, actuators, chutes, collection belt) |
| `engine/env.js` | `WHY.Persp` one-point perspective; `terminalHall` (glass wall, counters, boards, crowd, light shafts); `bagTunnel` (belt, ribs, lamps, cable trays, lamp light on objects) |
| `engine/info.js` | Brand chips (measured to fit text), leader lines, pop-in, ink info panel |
| `engine/timeline.js` | `WHY.production({...})`: scenes keyed to voice words, preview player UI, `?render=1` hooks, SFX cue export |
| `engine/page.css`, `engine/fonts/` | Preview page style; bundled Archivo Black, Space Mono, WHY Telugu so previews and renders match |
| `render/stills.js` | Frame check: screenshots at chosen times |
| `render/render.js` | Silent MP4 at 30 fps, frame by frame; writes `.part.mp4` then renames |
| `render/mix.py` | Voice + music bed + SFX cues (hit alignment, ducking under narration) → −14 LUFS |
| `render/sample.sh` | One command: picture → mix → burn the production ASS captions → finished MP4 + preview MP3 |
| `productions/<video>/` | One folder per video: `index.html`, `data.js` (voice timeline), one `.js` per sequence |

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
| Bag journey (Nov 2026) | engine core; rig + 8 costumes; suitcase, bag tag, luggage, boarding pass; belt, strip curtain, scan arch, tilt-tray sorter; terminal hall, baggage tunnel; ink info panel; 13 airport/machine sounds in `sfx/` |

Rule of thumb for each new video: build what the story needs as a **reusable component with options**, add it here, and keep topic-specific choices (colours, numbers, text) in the production file.
