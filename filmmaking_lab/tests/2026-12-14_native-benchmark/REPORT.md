# Native rendering benchmark: 8 catalog repositories (2026-12-14, Claude)

**Purpose.** Show what each pinned repository can really do on our machine, with its own engine or documented method, and judge whether it can improve future WHY? videos. This is experimental evidence, not a production rule.

**Earlier work this does not replace.** ChatGPT's eight style prototypes were independently coded and did not run the upstream engines. Only the instruction text came with the request, so those prototypes were not compared here.

## Machine (verified)

| Item | Value |
|---|---|
| CPU | 2 cores, Intel Xeon @ 2.10 GHz |
| GPU | None. WebGL runs on software (SwiftShader / llvmpipe). |
| Memory and disk | 7.8 GB RAM; about 44 GB free |
| Python | 3.13 (system); 3.11 in a separate venv for each tool |
| Node and npm | Node 22.23.5; npm 10.9.9 |
| Browser | Google Chrome at `/usr/bin/google-chrome` |
| FFmpeg | 6.1.1 |
| LaTeX | Installed. `dvisvgm` is missing, so Manim's `MathTex` would fail; `Text` was used. |
| apt packages added | `libpango1.0-dev`, `libcairo2-dev` and `pkg-config` (ManimPango has no Linux wheel) |

How each install was isolated and checked:
- Every tool was installed in its own folder under `/home/claude/bench/<nn>`, never inside `why-channel-studio`.
- npm installs ran with `--ignore-scripts`. The only install scripts were reviewed and then run: esbuild's binary check and `chmod` on the ffmpeg/ffprobe installers.
- Telemetry was turned off for HyperFrames (`HYPERFRAMES_NO_TELEMETRY=1`, `DO_NOT_TRACK=1`) and Remotion (`REMOTION_DISABLE_TELEMETRY=1`). HyperFrames' "usage note" beacon was not sent.
- No credentials were used, no ElevenLabs credits were spent and no paid APIs were called.

## Results

All renders are 9:16 at 30 fps. Render time is wall-clock on this 2-core, no-GPU machine.

| # | Repo @ pinned commit | Status | What was made | Native output | Render time |
|---|---|---|---|---|---|
| 1 | make-the-film @ 04f6df4 | **PASS** | "Why does popcorn pop?": a kernel heats, the hull cracks, steam bursts it, it turns inside out, leaps and lands | 540×960 (draft); 1080×1920 shown by a single still | 257 s at 540p (0.3 s/frame before the pop, about 1.9 s after); 1080 ≈ 5 s/frame |
| 2 | every-frame-is-code @ b69a65a | **PASS** | Pin-tumbler lock cutaway: a section plane sweeps through, the key lifts five pin stacks to the shear line, the plug turns | 720×1280 and 1080×1920 | 80 s (720); 162 s (1080, with `--loudnorm`) |
| 3 | motion-skills @ eaa7341 | **PASS** | "Why does ice float?": one-stage editorial explainer. The glass pushes into the cube, the hex lattice melts into a tighter packing, the camera pulls back. | 1080×1920 | 46 s |
| 4 | motion-pack @ 33f36b3 | **PARTIAL** | Paper-cut `style-scene` (night reading room): layered paper diorama, page-peel cut, pack-synthesised score and SFX | 1080×1920, 13.5 s | 946 s picture (software GL); sound libraries 52 s + 160 s, once |
| 5 | hyperframes 0.10.44 (= pinned e7dd4e6) | **PASS** | UPI payment journey: scan, amount, PIN, then the request travels phone → NPCI → your bank (debit) → shop's bank (credit) → back. 19 SFX clips on audio lanes. | 1080×1920 | 36 s |
| 6 | motion-canvas 3.17.2 (= pinned 7b91435) | **PASS** | Traction lift: motor, sheave, ropes, cabin and counterweight all driven by one signal. Push-in on the force balance. | 720×1280 and 1080×1920 | 9.6 s / 15.6 s (RENDER-button cycle) |
| 7 | manim @ 637c86f (v0.22.1) | **PASS** | Newton's cannonball. RK45-integrated orbits: below circular speed the ball falls back, at circular speed it orbits, faster gives an ellipse. | 720×1280 and 1080×1920 | 7.8 s / 12.2 s |
| 8 | givemotion 0.1.8 (= pinned 5d7080a) | **PASS** | Isometric water system: rain fills the reservoir, then water flows through treatment, the tower and the town, and windows light up as it passes | 720×1280 and 1080×1920 (`--scale 1.5`) | 12.8 s / 19.6 s |

Combined reel: `WHY_filmmaking_lab_native_benchmark_reel.mp4` (85.8 s, 720×1280, −16.3 LUFS). It is kept outside Git and was sent to the owner.

## QC (`qc/qc.py`, results in `qc/qc_results.jsonl`)

- **All eight files:** decode cleanly in full with `ffmpeg -xerror`. Durations are 9.3–13.5 s, every file is 30 fps yuv420p, and there are no black frames.
- **Freezes:** each detected freeze is an intended hold (HyperFrames' success screen; Motion Canvas' 1.6 s opening hold).
- **Audio sync:** onsets were matched against each film's own event table.

| Film | Events within one frame (33 ms) | Error | Loudness | True peak |
|---|---|---|---|---|
| make-the-film | 4 of 4 | ≤ 4 ms | −21.4 LUFS | −2.6 dBTP |
| every-frame-is-code | 4 of 4 | ≤ 2 ms | −14.6 LUFS | −1.2 dBTP |
| HyperFrames | 8 of 8 | ≤ 6 ms | −16.9 LUFS | −2.8 dBTP |
| motion-pack | own `mp lint` on the delivered file: score 97.7/100, 0 FAIL, 1 WARN (first motion at 0.27 s) | n/a | −14.2 LUFS | −1.3 dBTP |

- **Silent by design:** motion-skills, Motion Canvas, Manim and givemotion.
- **Frames:** contact sheets for each film were inspected at every revision. Defects found and fixed are listed per repository below.

## Per repository

### 1 make-the-film (Apache-2.0): PASS
- **Installation:** none. It is a method (`skills/make-the-film/SKILL.md` and `TOOLING.md`), not an engine.
- **Method followed:**
  - What happens, in one line: "the hull bursts, so the kernel turns inside out and leaps".
  - Proofed the biggest doubt first: whether a CPU raymarcher can make the hull and foam read. See `proof_first_pass.jpg`.
  - Workprint, then look–name–change passes:
    - foam blown out → lower albedo;
    - foam too large → smaller lobes;
    - popcorn floated above the pan → rest height fixed;
    - drifted out of frame → follow fixed.
  - Delivery checks on the delivered file.
- **Renderer:** our own C code (`pop.c`):
  - SDF raymarching: a teardrop hull, two hull halves and seven noise-displaced foam lobes;
  - soft shadows, AO and reflections on wet iron;
  - heat shimmer, steam and hull-chip particles;
  - quarter-size bloom and an ACES grade.
- **Sound:** `sound.py` builds sizzle, accelerating creaks, the pop (transient + thump + tock), a whoosh and two landings from `events.json`, which the renderer writes. The sound is therefore locked to the physics.
- **Commands:**
  ```
  gcc -O3 -march=native -ffast-math -fopenmp pop.c -lm -o pop
  POP_RANGE=0:150 ./pop 540 960 30 10 > a.rgb; POP_RANGE=150:300 ./pop 540 960 30 10 > b.rgb
  python3 sound.py
  cat a.rgb b.rgb | ffmpeg -f rawvideo -pix_fmt rgb24 -s 540x960 -r 30 -i - -i sound.wav -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a aac out.mp4
  ```
  Then loudness normalisation; see the files.
- **Limits:**
  - CPU only, so 1080 takes about 5 s a frame (a 10 s clip ≈ 25 min).
  - Every new subject needs new SDF code.
  - Sound balance and feel were measured, not heard.
  - **Bug found and fixed:** signed integer overflow in the hash was undefined behaviour and hung the optimised build. Hash maths is now unsigned.
- **WHY? use:** hero macro shots of physical transformations (popcorn, a match igniting, ice cracking, a seed sprouting). Our current engine cannot make these realistic close-ups.
- **Meaningful improvement:** yes for 1–2 hero shots per film, provided render time is budgeted.

### 2 every-frame-is-code (MIT; vendored three.js r160, MIT): PASS
- **Installation:** `render/` `npm ci --ignore-scripts` (playwright-core only) with the system Chrome.
- **Method:** the documented page contract (`__meta`, `__draw(t)`, `__renderAudio`), `render.mjs`, `still.mjs` and the 11-threejs and 24-anatomy guidance. The anatomy runtime only handles parts turned around one axis, so the guide's "depth-buffered Three.js" route was used.
- **Technique:**
  - World-space clipping plane.
  - Back faces drawn as flat-colour section caps, with a polygon offset to stop coplanar slices fighting.
  - The key profile is a real function; each pin rides it.
  - Ticks are computed from where each pin drops off a peak, so picture and sound come from the same pose.
- **Commands:**
  ```
  node render/render.mjs lock.html out.mp4 --workers 2 --profile
  node render/render.mjs "lock.html?hd" out_1080.mp4 --workers 2 --loudnorm
  ```
- **Limits:**
  - Software WebGL: about 0.5 s a frame at 720p.
  - `still.mjs` captures only the canvas, so labels were drawn in 3D as sprites.
  - The 50° plug turn is readable; a full 90° looked cluttered in the section.
- **WHY? use:** "how does X work inside" mechanisms (locks, engines, taps, pens, gearboxes).
- **Meaningful improvement:** yes. It adds a true cutaway to our Three.js engine.

### 3 motion-skills (MIT): PASS
- **Installation:** the `packages/iart-local/template` project (Remotion 4.0.523, React 19.2.1, GSAP 3.15.1), installed with `npm install --ignore-scripts` plus esbuild's postinstall.
- **Method:** the `explainer-video` skill and `context/craft.md`:
  - one core idea and one stage;
  - an event table;
  - Shots with GSAP on the scene clock and SplitText word reveals;
  - things come from things (the cube opens into its lattice);
  - stills before the full render.
- **Not used:** the `iart-motion` chat app itself, which needs an interactive Claude Code/Codex session. The template and craft guide were used directly with the Remotion CLI that `iart-render` wraps.
- **Commands:**
  ```
  npx remotion still src/index.ts Main s.png --frame=150 --browser-executable=/usr/bin/google-chrome
  npx remotion render src/index.ts Main ice_1080.mp4 --browser-executable=/usr/bin/google-chrome --concurrency=2
  ```
- **Limits:**
  - Remotion rejects fractional scales (2/3 gives a non-integer height), so the 720 copy is an FFmpeg downscale.
  - Fonts are this machine's Crimson Text and DM Sans (both OFL); they must be bundled for another machine.
  - **Bug found and fixed:** the first pass had the ice lattice filling only part of its box, so the liquid looked less dense — the wrong message.
- **WHY? use:** premium explainer beats of the "same stuff, new state" kind.
- **Meaningful improvement:** moderate. The craft method is the gain; we already have Remotion effects. **Licence check needed:** Remotion's own licence is free only for individuals and companies of up to 3 people. GSAP's standard licence allows commercial use.

### 4 motion-pack (MIT code; own media CC0; fonts OFL): PARTIAL
- **Installation:**
  - Python 3.11 venv with the pinned `requirements.txt`.
  - `hyperframes@0.8.142` and `puppeteer-core` in the bench folder.
  - Sound libraries built with `sfx/build_library.py` (356 WAVs) and `music/build_music.py` (69 WAVs).
- **Method:**
  ```
  mp plan character-spot --style paper-cut --template style-scene --length 12 --aspect 9:16
  mp new style-scene work/paper --project project.json
  mp set …
  mp render
  ```
- **Why PARTIAL:**
  - `mp doctor` and `mp render` **refuse software WebGL**: "WebGL is NOT on the hardware GPU … refusing to render".
  - The picture was rendered with `render3d_allow_software.sh`, an exact copy of `render3d.sh` plus the renderer's documented `--allow-software` flag. Its authors label that flag "for debugging only".
  - After the picture, the copied script stopped silently. Its documented remaining steps (`audio.py` mix, mux) were run by hand.
  - The story (a figure turns on a lamp, a book opens) is the template's own fixed story. Only the title and end line were ours. An original story needs new `objects/` code.
- **Result:**
  - The look is the most "finished" of the eight: layered paper, real shadows, page-peel transitions, folk-pluck score.
  - Its own lint scored 97.7/100 with 0 FAIL.
  - 2.3 s a frame on software GL at 1080 (946 s for 13.5 s).
- **WHY? use:**
  - The style scenes, if we ever have a GPU (local or cloud).
  - Its **CC0 synthesised SFX and music library** and its **delivery lint** are useful now and need no GPU.
- **Meaningful improvement:** yes for sound and QC today. The 3D styles are blocked without a GPU.

### 5 HyperFrames (Apache-2.0): PASS
- **Installation:** `npm install --ignore-scripts hyperframes@0.10.44`. This published CLI has the same version as the pinned source; the monorepo was not built from source.
- **Method:**
  - `hyperframes init`.
  - A root composition with one sub-composition (`compositions/pay.html`, `<template>`, paused GSAP timeline registered on `window.__timelines`) and `<audio>` clips on lanes.
  - `hyperframes check` until it showed 0 errors, then `snapshot`, then `render`.
- **Commands:**
  ```
  HYPERFRAMES_NO_TELEMETRY=1 npx hyperframes check
  npx hyperframes snapshot --at …
  npx hyperframes render -o upi_1080.mp4
  ```
- **Limits:**
  - GSAP was vendored locally (no CDN).
  - The CLI renders native size only (no scale flag).
  - A non-blocking 404 was logged during render.
  - Its check rules flagged real defects: keys overlapping the button, and `left`/`top` motion instead of transforms.
- **WHY? use:** digital systems and app journeys (UPI, OTP, maps, delivery tracking) with tight SFX lanes.
- **Meaningful improvement:** yes. It is the fastest route to polished UI explainers, and its check is strong.

### 6 Motion Canvas (MIT): PASS
- **Installation:** `@motion-canvas/{core,2d,ui,vite-plugin,ffmpeg}@3.17.2` and vite 4.
- **Method:** native project (`makeProject`, a TSX scene with signals and generators) and the editor's RENDER button with the FFmpeg exporter. `render.mjs` drives that button headlessly, exactly as the project's own e2e test does.
- **Command:** `node render.mjs 720` or `node render.mjs 1080`. The script sets the project size; the scene scales its 720-wide layout.
- **Limits:**
  - The resolution-scale option silently falls back to 0.25 on unsupported values (1.5 gave 180×320). Use the project size instead.
  - The Vite plugins are CommonJS, so they need a default-export unwrap in an ESM project.
- **WHY? use:** precise technical diagrams where every part stays mathematically linked (lifts, pulleys, gears, circuits).
- **Meaningful improvement:** yes. It is more exact than our Python diagram styles and very fast.

### 7 Manim (MIT): PASS
- **Installation:** `pip install` of the pinned clone in a Python 3.11 venv (after the Pango headers). Manim 0.22.1, ManimPango 0.7.1.
- **Command:**
  ```
  manim -qm --resolution 720,1280 --fps 30 orbit.py Cannonball
  manim -qh --resolution 1080,1920 … -o newton_cannonball_1080.mp4
  ```
- **Physics:** inverse-square gravity integrated with scipy RK45 (rtol 1e-9). Speeds are fractions of v₁ = √(GM/r₀). The elliptical shot runs one full Kepler period.
- **Limits:** no `MathTex` until `dvisvgm` is installed. The first pass had a star-field seeding bug and labels that were too small; both were fixed.
- **WHY? use:** physics and maths "why" questions (orbits, waves, probability, growth).
- **Meaningful improvement:** yes. It goes well beyond our Maths Diagram style in accuracy and range.

### 8 givemotion (MIT): PASS
- **Installation:** none. It has zero npm dependencies: `node src/cli.js` with the bundled chrome-headless-shell (found by `doctor`).
- **Method:**
  - A direction block at the top of the HTML.
  - Style frames with `still`.
  - `gm.timeline`, `gm.camera` (fit, follow), `gm.path.travel` and `gm.path.stream`.
  - `check` (0 errors), then `render`.
- **Commands:**
  ```
  givemotion check water.html
  givemotion render water.html -o water_720.mp4 --muted
  givemotion render … --scale 1.5
  ```
- **Limits:**
  - The isometric boxes are hand-built SVG maths; there is no 3D depth sorting beyond draw order.
  - The audio track was left out (`--muted`).
- **Note:** our nine `pipeline/styles` share their names with givemotion's showcase styles, but are our own code.
- **WHY? use:** systems and infrastructure flows (water, power, food supply, traffic) with a real moving camera.
- **Meaningful improvement:** yes. It brings camera, path and stream tools our Python styles lack, and renders very fast.

## Ranking for further development (Claude's view; the owner decides)

1. **HyperFrames:** UI and digital journeys. Fastest, with a strong check.
2. **givemotion:** systems flows with a real camera.
3. **Manim:** physics and maths.
4. **Motion Canvas:** precise mechanisms.
5. **every-frame-is-code:** 3D cutaways.
6. **make-the-film method:** hero macro shots, with render time budgeted.
7. **motion-skills:** the craft method; Remotion licence to settle first.
8. **motion-pack:** use its CC0 sound library and lint now; the 3D styles need a GPU.

## Files

Each test folder holds:
- its source and configuration;
- `installed_versions.txt` where relevant;
- `contact_sheet.jpg`;
- `preview_540.mp4` (a small preview).

Full-resolution renders and the reel are kept outside Git and were sent to the owner.
