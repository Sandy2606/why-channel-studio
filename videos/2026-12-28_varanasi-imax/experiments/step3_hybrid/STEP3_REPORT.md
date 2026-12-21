# Step 3 · Hybrid motion test · Varanasi IMAX Short (Dec 21 2026)

Experiment only. No production file was replaced, nothing was published, no credits were used (ElevenLabs 0, other APIs 0). Line 8 of the existing `voice/vo_te.mp3` is the only voice used.

## What was built
- **Background:** Gemini ASSET B (`plates/plateB_armies.png`, 2425×1696) is the one locked plate for all 72 frames. It provides the sky, mountains, gorge, terrain and distant enemy. ASSET A is kept in `plates/` but was not needed for repairs, and A and B are never crossfaded. The procedural sky, environment and enemy are switched off, so no second enemy army is rendered.
- **Real 3D (C++ Embree/OIDN path tracer, CPU):**
  - the king (king3: armour, hair, cape, animated sword);
  - the hidden friendly army (1,806 soldiers with spears or swords, bronze helmets and shields, 8 gold standards);
  - the friendly slope below the gorge lip.
- **King:** stands on the plate's own rock pillar. Only a contact-shadow catcher is added there; there is no new rock mass.
- **Compositing:**
  - a holdout card at the plate rock's edge hides soldiers behind the pillar;
  - shadow catcher at the boots;
  - the 3D layer is premultiplied over black and graded toward the plate (exposure, 28% desaturation, warm tint), with an extra brown/dark grade for army pixels;
  - two layers of restrained drifting dust.
- **Locked throughout:** no plate warp, no image zoom, no camera move.
- **Clean reusable animation:** `out/Step3_battlefield_clean_1.43_540x378_12fps.mp4` is the full 1.43 master with no matte, captions or audio. `out/Step3_canvas_no_captions_no_audio.mp4` is the phone canvas with the matte, without captions or audio. The renderer (`src/hyb.cpp`) and compositor (`comp3.py`) regenerate both at any size.

## Timeline as built (6.0 s, 12 fps, 72 frames, 540×960)
| Time (s) | Action |
|---|---|
| 0–0.95 | King alone: breathing bob, cape and hair, dust |
| 0.95–2.2 | Anticipation dip, then the sword rises through a side arc with shoulder lift, torso twist and lean |
| 2.2–2.6 | Small overshoot and settle in the raised pose; the blade is cut by the 2.39 band top |
| 2.6–3.70 | Hold; the voice ends at 3.29 |
| 3.70–4.40 | Frame opens (smootherstep), 226 → 378 rows; the blade enters the newly revealed sky |
| 4.35–5.4 | Army raises weapons in a staggered wave, nearest to the king first, then outward and back |
| 5.4–6.0 | Hold |

The 3.0–3.5 silence was moved later because the line ends at 3.29. The opening therefore starts 0.4 s after the last word. Line 9 is not included.

## Timing and cost
- **Wall clock:** request received 12:21, package delivered about 12:42 (session clock, CST).
- **Benchmark (540×378 master, spp 16, one process per frame):**

  | Frame | State | Time | Breakdown |
  |---|---|---|---|
  | 6 | sword down | 1.16–1.22 s | mesh 0.12, BVH 0.25, trace+denoise 0.78–0.81 |
  | 26 | raised | 1.21 s | |
  | 62 | army up | 1.33–1.35 s | |

- **Bottleneck:** trace + denoise is about 74%; the per-frame BVH rebuild (king, standards, army while it moves) is about 22%.
- **Full 72-frame render (one process):** 77.8 s wall in total.
  - Static scene build: 0.02 s.
  - Mesh: 3.3 s.
  - BVH: 17.3 s.
  - Trace+denoise: 57.2 s.
  - **Average: 1.08 s per frame.**
  - Compositing all 72 frames: about 7 s.
- **Cached:**
  - the plate (resized once);
  - the static slope, scrub, stones, holdout card and catcher (built once);
  - the army mesh, rebuilt only when its raise pose changes (20 rebuilds in 72 frames, none before the reveal);
  - one Renderer and camera for the whole shot;
  - the two theatre-surround plates (rendered once and crossfaded).
- **Measured at 1080×755 master** (the size used for a 1080×1920 canvas):

  | Samples | Time per frame |
  |---|---|
  | spp 48 | 7.2–8.6 s |
  | spp 16 | 3.8 s |

- **Estimate for a final 1080×1920 at 24 fps:**

  | Length | Frames | spp 16 | spp 48 |
  |---|---|---|---|
  | 6 s | 144 | about 9–10 min | about 19–21 min |

  Add about 1–2 min for compositing and encoding. On CPU this costs $0, with no credits. The denoised spp 16 frames looked clean at 540; check 1080 at spp 24 before choosing.

## Checks
- **Frame dimensions** (matte centred on the full 1.43 master; width never changes):

  | Width | 2.39 | 1.90 | 1.43 |
  |---|---|---|---|
  | 540 | 540×226 | 540×284 | 540×378 |
  | 1080 | 1080×452 | 1080×568 | 1080×755 |

- **Camera and geometry drift:** none. The king's projected feet (404.41, 252.11) and head top (405.96, 91.51), at 540 scale, are identical on every frame. The plate is never moved.
- **King framing:** 74.9% across. Height 321 of 755 px = 42.5%. 30 px of headroom below the band top at 1080; his hair never touches it.
- **Army hidden:** every vertex of every soldier, weapon and standard is tested in the B1 pose and rolled back if any would project above the band.
  - Frames 0–45 (before the opening): 0 army pixels in the visible picture.
  - First army pixel: frame 47 (t = 3.92 s), during the opening.
  - No shadow or banner shows earlier.
- **Army coverage:** spans about 0–73% of the revealed lower strip width (target: at least 70%).

## Visible defects (honest)
1. The army reads mainly as a forest of raised spears. Helmets and shields are readable only in the front rows, and less clearly than in the Gemini reference. The bronze is darker than the reference.
2. The king's hair is a blocky dark mass and his armour is more orange than the reference. The plate is photographic; the king is clean CG.
3. A faint bright edge under the boots where the 3D ledge meets the plate rock.
4. The standards are small and few (8). The gold reads only at 1080.
5. Small rows of the far 3D slope blend into the plate gorge lip. There are no double cliffs, but the join depends on the dust layer.

## Sounds (all from the `sfx/` library; no new generation)
| Cue | Sound | Status |
|---|---|---|
| Voice | vo_te.mp3 27.80–30.92, words 0.25–3.29 | Real narration |
| Wind | wind_ambience, dipped 3.25–3.72 | Library |
| Low impact | impact_trailer at the opening | Library |
| War drums | amb/drums.mp3 at 4.30 | Library |
| Army roar | amb_crowd.mp3 | **Temporary** (a procession crowd, not a battle roar) |
| Sword movement | none | **Unfilled**: no suitable sound in the library. Please upload one. |

Mix: −14.0 LUFS, peak −5.9 dBFS, padded to exactly 6.0 s.

## Files (`out/`)
- `Step3_Hybrid_Reveal_TE.mp4`: 540×960, 12 fps, 72 frames, 6.0 s, with audio and captions.
- `Step3_still_start_sword_lowered_1080x1920.png`, `Step3_still_BEFORE_reveal_1080x1920.png`, `Step3_still_AFTER_reveal_1080x1920.png`.
- `Step3_frame_BEFORE_2.39_1080x452.png`, `Step3_frame_AFTER_1.43_1080x755.png`.
- `Step3_comparison_sheet.png`: Claude B2_v3, hybrid B2 and the Gemini master.
- `Step3_battlefield_clean_1.43_540x378_12fps.mp4`, `Step3_canvas_no_captions_no_audio.mp4`, `Step3_audio_temp_mix.wav`.
