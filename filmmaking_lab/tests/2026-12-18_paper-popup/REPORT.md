# Paper pop-up benchmark: Howrah Bridge (Dec 18, 2026) · EXPERIMENTAL, awaiting owner review

Lab test only. No playbook, pipeline or production file changed. No credits spent.

## What was built
`src/howrah_paper.cpp` (scene) + `src/paper.hpp` (paper kit and renderer), on the maths and noise of the existing C++ engine (`scene.hpp`).
- **New render core:** light-traced soft shadows and bounce light, lens blur, motion blur. Libraries: Intel Embree 4.3.3 and Open Image Denoise 2.3.0 (both Apache-2.0, CPU only, downloaded from their GitHub releases).
- **Paper:** every piece is an extruded card with thickness, a lighter cut edge and fibre relief.
- **Hinges:** sky page (back edge); towers (fold at the base + fold at mid-height); trusses (concertina, one vertical crease per bay); roadway and top bracing (flaps on the chords); houses (facade, side wall, roof); waves and trees (base fold); amber joint tab.
- **Captions:** `captions.json` + `captions.py`, laid over the clean master. A new language never needs a 3D re-render.

Run: `LIBS=<folder with embree/ and oidn/> ./build.sh`, then `howrah_paper 1080 1920 7 FIRST COUNT > rgb24`.

## Measured
| | Paper test | Previous Howrah film engine |
|---|---|---|
| Render per 1080x1920 frame (2 CPU cores) | 18.6 s (270 frames, 5,011 s) | 1.03 s EN, 1.20 s TE (its QC report) |
| Render per finished second | 9.3 min | about 0.5 min |
| Cash or credits | 0 | 0 |
| Triangles per frame | about 170,000 | not measured |

Checks on the delivered files: 1080 x 1920, 30 fps, 300 frames, 10.000 s. Frame-difference scan found no jumps. Reviewed as stills and contact sheets, not as real-time playback. No sound.

## Accuracy
- Kept: one tower per bank, anchor arms, cantilever arms, suspended span, K-truss arms, N-truss centre, no support in the water.
- Stylised: height exaggerated about 1.9x against length; fewer truss bays than the real bridge; the unfolding is not the real building sequence; the sun, skyline and houses are invented.

## Known weak points
- While folded flat, the bridge looks like a pile of grey strips for the first 1.5 s.
- The table takes the bottom fifth of the frame.
- Fold lines are modelled, but there are no worn crease marks or glue tabs.

## AI route (Flow): not generated
See `FLOW_HANDOFF.md`. Price checks only, 10 s, 9:16: Flow Omni Flash 1.2 = 30 Flow credits at 720p. Through ElevenLabs at 1080p: Omni Flash 1.2 = 6,391 credits, Seedance 2.5 = 75,186 credits (list prices, before the 50% connector discount on the remaining discounted video slots).

## Recommendation (needs the owner's decision)
Use for 1 to 3 hero shots of 4 to 8 s in a Short, not whole films: a 2:15 film is about 4,050 frames, or roughly 21 hours of rendering here.
