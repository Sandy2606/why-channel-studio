# Mechanism driven by one signal (Motion Canvas 3.17.2): EXPERIMENTAL

Status: proven once, 2026-12-14 benchmark (PASS).

- **Source:** `../../tests/2026-12-14_native-benchmark/06_motion-canvas/` (`src/scenes/elevator.tsx`, `render.mjs`, `vite.config.ts`).
- **Technique:** one `createSignal` (`lift`) drives the cabin, the counterweight, sheave rotation (arc length = rope travel), rope dash motion and the floor counter, so the parts can never drift apart. Camera push-ins are tweens of a world `Node`.
- **Suits:** lifts, pulleys, gears, bicycles, clocks, circuits.
- **Reuse:**
  1. `npm i @motion-canvas/{core,2d,ui,vite-plugin,ffmpeg}@3.17.2 vite@4 playwright-core`.
  2. Run `node render.mjs 1080`. It drives the editor's RENDER button headlessly.
- **Cost:** about 10–16 s per 9 s. No credits.
- **Licences:** MIT.
- **Limits:** set the output size through `shared.size`; unsupported `resolutionScale` values fall back to 0.25. The CommonJS Vite plugins need the default-export unwrap shown in `vite.config.ts`.
