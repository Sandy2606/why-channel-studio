# Experiments log

Record every experiment here, successful or not. Experiments are evidence, not production rules.

| Date | Test | By | Result | Folder |
|---|---|---|---|---|
| 2026-12-14 | Pressure-cooker mechanism cutaway (2.5D procedural, synthesised audio) | ChatGPT | Draft only. See below. | `2026-12-14_pressure-cooker/` |
| 2026-12-14 | Clone all 8 catalog repos at pinned commits | Claude | **Pass:** 8/8 VERIFIED. Nothing installed or run. | `../catalog/CATALOG.md` |
| 2026-12-14 | Native rendering benchmark, one original sample per repo | Claude | **7 PASS, 1 PARTIAL** (motion-pack: needs a hardware GPU; ran only on its debug software path). All files decode cleanly; sound sync within one frame. | `2026-12-14_native-benchmark/REPORT.md` |
| 2026-12-14 | C++ 3D Styles native CPU benchmark (ChatGPT package verified + 3-style timing + 3 original 1080×1920 proof clips) | ChatGPT, then Claude | **Pass with limits:** river 7/10, mechanism 5.5/10, miniature city 7.5/10; 1.0–2.2 s per Full-HD frame on 2 cores. 5-minute render of 2.5 min not reachable on CPU (≈1 h measured-basis). **Owner review:** A 7.5, B 5.5 (not a production reference), C 8; approved as EXPERIMENTAL; closed. | `2026-12-14_cpp-native-benchmark/` |

## 2026-12-14: pressure-cooker (ChatGPT)
Files:
- `render.py`: Pillow, numpy and scipy. Draws the frames and synthesises steam, whistle and clicks.
- `draft.mp4`: 12.0 s, 540×960, 24 fps, H.264 + AAC.
- `frames.jpg`: 5-frame contact sheet.

What works:
- The mechanism reads clearly: steam builds, pressure pushes the weight, steam escapes, pressure falls.
- The cutaway reveal, the pressure meter and the "illustrative / time compressed" label.

Limits:
- Not production-ready. Half resolution and 24 fps, against our 1080×1920 at 30 fps.
- No approved narration. Titles and branding are burned in.
- The audio is synthetic.
- `render.py` writes `picture.mp4` and `WHY_Pressure_Cooker_Test.mp4`, not `draft.mp4`. It also expects the Lato font at a system path.
- Claude reviewed the code but has **not** re-run it.
