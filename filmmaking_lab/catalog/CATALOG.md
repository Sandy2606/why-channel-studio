# Repository catalog

Pinned list: `repos.tsv` (name, GitHub repo, commit, code licence). Fetch with `clone.sh`.

## Verification (2026-12-14, Claude)
- `clone.sh` was run in Claude's cloud workspace. All 8 repositories were fetched and **VERIFIED** at their pinned commits (exit 0).
- The licence files were read from each checkout.
- **Nothing was installed, built or run** in that first check.
- **Update, same day:** all eight were installed in isolated folders and rendered natively. See `../tests/2026-12-14_native-benchmark/REPORT.md`:
  - 7 PASS;
  - motion-pack PARTIAL: its 3D style scenes refuse software WebGL; the render shown used its debug-only `--allow-software` flag.
- **Extra dependencies used:**
  - apt: `libpango1.0-dev libcairo2-dev pkg-config` (for Manim).
  - Python 3.11 venvs (Manim, motion-pack).
  - npm: `hyperframes@0.10.44` and `@0.8.142`, `@motion-canvas/*@3.17.2`, Remotion 4.0.523, GSAP 3.15.1, `puppeteer-core`, `playwright-core`.
- **Licence notes found in testing:**
  - Remotion is free only for individuals and companies of up to 3 people.
  - GSAP uses its own no-charge standard licence: commercial use is allowed, but it isn't MIT.

| Name | Upstream | Pinned commit | Commit date | Code licence (checked) | Size / files | Best fit |
|---|---|---|---|---|---|---|
| make-the-film | JamesDimachkie/make-the-film | 04f6df4952349a4f6a3abfb4e542f7e1d3817f78 | 2026-12-06 | Apache-2.0 | 6 MB / 14 | Agent skill for code-made cinematic styles (ink, pixel, voxel, clay, fur, ray-marched) with procedural sound |
| every-frame-is-code | kiselas/every-frame-is-code | b69a65ada825e7e607ab480ac9777ebd5e61216e | 2026-12-13 | MIT (bundles three.js 0.160.1, MIT) | 29 MB / 162 | One-HTML-file films: WebGL, Three.js, shaders, 3D, kinetic type |
| motion-skills | iart-ai/motion-skills | eaa73411fc299ef205c89ada88f0d74f018378d1 | 2026-12-08 | MIT | 5 MB / 124 | Agent recipes: explainers, animated charts, Remotion, canvas animation |
| motion-pack | ANVEAI/motion-pack | 33f36b3f1a3c69a12352cf2a55e29b446cfeb991 | 2026-10-27 | MIT code; own media CC0; fonts OFL 1.1; Blender scripts MIT | 337 MB / 2,106 | Deterministic effects, beat-synced motion, LUTs, synthesised SFX and music |
| hyperframes | heygen-com/hyperframes | e7dd4e6c11a1b2fbc02d2946840625f55c036794 | 2026-12-14 | Apache-2.0 | 394 MB / 11,841 | HTML-based motion and compositing renderer |
| motion-canvas | motion-canvas/motion-canvas | 7b91435c301d530351dcf5ebb91dd139c002e405 | 2026-07-02 | MIT | 9 MB / 1,059 | Continuous diagrams and technical process animation (TypeScript) |
| manim | ManimCommunity/manim | 637c86fd63af247eee6adde55fb9280a8e2ac422 | 2026-11-30 | MIT (2 MIT files: 3Blue1Brown + Community) | 29 MB / 1,460 | Maths and science visualisation (Python) |
| cpp-3d-styles | petergpt/cpp-3d-styles | 839fc738a85513fc7bd14fb36076029e3d6ac89f | — | MIT (code, recipes, original films; third-party footage excluded) | 134 MB / 6,584 | 630 code-made cinematic styles (CPU software rasteriser, C++20). **Built and run** by Claude on 2026-12-14; owner approved as EXPERIMENTAL (scores A 7.5, B 5.5, C 8). Library: `animation_library/cpp-3d-styles/`. Tests: `tests/2026-12-14_cpp-native-benchmark/` |
| givemotion | givemotion/givemotion | 5d7080a6b2c2481bccdf261f182a59bff424e1b9 | 2026-12-12 | MIT | 269 MB / 619 | HTML-to-video with preview and frame checks |

## Commercial-use status
- **Code: all 8 are MIT or Apache-2.0.** Both allow commercial use; keep the licence and copyright notice. Apache-2.0 also requires noting any changes.
- **Bundled assets are NOT cleared yet.** Check each one before it goes into a monetised video:
  - **motion-pack.** Its own SFX, music, LUTs and renders are CC0 (`LICENSE-MEDIA`). Fonts are OFL 1.1. Assets fetched by `scripts/fetch-external.sh` keep their own licences (`THIRD_PARTY.md`). Trademarks are not licensed.
  - **hyperframes.** 44 audio, 122 video and 165 font files, mostly test fixtures and skill assets. There are NOTICE files in `packages/producer/tests/`. Licences not checked file by file.
  - **givemotion.** 37 videos and 22 web fonts (Bebas Neue, Caveat, Inter and others, usually OFL). Not checked file by file.
  - **manim.** 1 audio file. Not checked.
- Our usual rule still applies: a technique's code is fine to use; a bundled asset needs its own licence check.

## Missing dependencies and limits (not installed, by design)
- **Node/TypeScript tools** (hyperframes, motion-canvas, givemotion, motion-skills/Remotion recipes, every-frame-is-code): need `npm install` after a source review. Headless Chromium is already in our pipeline.
- **manim:** needs `pip install manim` plus Cairo, Pango, ffmpeg and LaTeX for maths text.
- **motion-pack Blender recipes:** need Blender, which is not in the workspace.
- **Compute:** the workspace has 2 CPU cores and no GPU. Heavy ray-marching or fur from make-the-film will render slowly and must be timed before we commit to them.
- **ChatGPT's environment** may differ (network, runtime). ChatGPT should record what it actually ran in each handoff.


## Registered for testing (2026-12-14) — NOT benchmarked
Located by ChatGPT; fetched by Claude at the pinned commits (hooks disabled, nothing installed or run); licence files and dependency lists read. Upstream documentation is referenced, not copied.

| Name | Upstream @ commit | Size / files | Licence (checked) | What it is | Rendering needs | Cost / paid services |
|---|---|---|---|---|---|---|
| codefilm-skill | [sannatkrdev-art/codefilm-skill](https://github.com/sannatkrdev-art/codefilm-skill) @ `cc485599d46706a2e29bb1bb6abdb8040ad825e5` | 9 MB / 101 | MIT | Agent skill: prompt → code-only film (three.js shaders or Blender Python) with a code-made score and self-review | ffmpeg, Node 18+, Chrome/Chromium, Python 3; Blender 4.2+ optional (EEVEE/Cycles). Tested by its author on Apple Silicon only | None found; all local |
| threejs-cinematic-skill | [michaelheina/threejs-cinematic-skill-for-agents](https://github.com/michaelheina/threejs-cinematic-skill-for-agents) @ `97cabb3a2703d4793ac7ae94aba950fd8318267a` | 11 MB / 102 | MIT (code) | Agent skill: reference image → real-time three.js "cine lens" scene (post chain, volumetric clouds, god rays, weathered materials), offline 4K frame-by-frame render | Headless Chrome with a real GPU for practical speed; three.js r187 examples | Code is local. Its example soundtrack was made with ElevenLabs: check those audio files' terms before reuse; we would make our own sound |
| lemo-opuscar | [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) @ `439b98af08b04400f8fd8a8dd19cd773c0c96532` | 148 MB / 3,950 | **Mixed.** Code MIT. Docs (every `.md`, image prompts) CC BY-NC 4.0 **plus** a permission to follow/adapt them to make our own films, commercial included, but **not** to redistribute them — so they are **not** copied into our public repo. Demo films/stills CC BY 4.0. Third-party material, six TTS narration tracks, the "Clawd" character and trademarks excluded. Films we make are ours. | Film styles for agents: canvas/WebGL pages rendered frame by frame, code-made scores, TTS narration | Node 20+, `playwright-core`, `three` 0.170; Python packages for music/voice (librosa, kokoro-onnx, faster-whisper…). WebGL benefits from a GPU | `edge-tts` (online Microsoft service) is an optional voice path — use Kokoro (local) or our own voices; no paid API found in code |
| higgsfield-video-engineer | [higgsfield-ai/higgsfield-video-engineer](https://github.com/higgsfield-ai/higgsfield-video-engineer) @ `082bfd7b7b0b863799fa9afcdfeb3e84ba72e015` | 13 MB / 95 | MIT | **Code-based films rendered by its own WebGPU path tracer** on a local GPU (felt, paper, clay, glass, smoke). Not the paid Higgsfield generation service | Node 22.12+, Google Chrome (WebGPU), FFmpeg; Python 3.11+ optional. Author reports ~40 s/frame on an M4 Max, ~20 s/frame on an RTX 4090 | **No accounts or cloud needed** (README). Optional Runpod GPU rental is documented — we will not use it. Concept images in its workflow are a guide only; we would not generate paid images |

Next step for each: the test in `../compute/benchmark_plan.md`, after owner approval.
