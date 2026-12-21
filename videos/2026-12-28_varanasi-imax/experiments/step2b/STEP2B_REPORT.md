# Varanasi Short · Step 2B · hybrid visual feasibility test (Dec 21, 2026)

**Short answer.** The C++ CPU renderer now matches the Gemini target in composition, camera, true frame ratios, the king's size and pose, sunset direction and palette, and it keeps genuine 3D animation and a verified hidden army. It does **not** match Gemini's photographic detail in the sky, mountains, rock, gorge or people. The most practical route to close most of that gap is **hybrid**: a clean Gemini background plate for the sky, mountains and far plain (static under the locked camera), with everything near and moving kept in 3D. A test frame shows the gain.

All work is in `experiments/step2b/`. The production version (`world/`, `stills/`, `tests/`) is untouched.

## Deliverables

| File (in `experiments/step2b/out/`) | What it is |
| --- | --- |
| `B1_v3.png` | 1080×1920 phone still. Sword lowered, king alone, enemy visible, friendly army hidden. True 2.39:1 picture (1080×452) |
| `B2_v3.png` | 1080×1920 phone still. Same camera, sword raised, army revealed. True 1.43:1 picture (1080×755) |
| `B1_v3_frame_1080x452.png`, `B2_v3_frame_1080x755.png` | The pictures alone |
| `Step2B_comparison_sheet.png` | Previous B2_v2, new B2_v3 and the Gemini reference, with the phone layouts |
| `hidden_army_check.png`, `verification.json` | Concealment and geometry checks |
| `TEST_hybrid_plate_B2.png` | Hybrid integration test. The sky and far distance come from the Gemini concept with its king painted out; the rest is our render. Not for production |

## What changed from v2

- **King (`src/king3.hpp`).** Rebuilt from smooth lofted body parts instead of tubes: tapered limbs with real knees and elbows, a shaped torso, and feet planted on the rock with contact shadows.
  - Armour: a lamellar cuirass (procedural overlapping plates), domed pauldrons with lamellar bands, bronze vambraces, gold armbands and leather and bronze armour flaps.
  - Clothing and hair: draped trousers into boots, and long hair instead of a helmet, as in the concept.
  - Weapons: a curved sword in a scabbard at the left hip; the straight sword has a gold guard, grip and pommel.
  - Cape: heavy, pinned at both shoulders and blowing right, with procedural gold embroidery (border, vine line and sun medallions).
  - The design is original and does not resemble any actor.
- **Environment (`src/gorge.hpp`).**
  - A gorge runs diagonally from the left foreground behind the king.
  - The enemy plateau sits beyond it, with layered ranges, a mesa on the right and far hills.
  - The rock ledge is built from fractured blocks with strata.
  - Atmosphere: height haze plus a low dust layer in the gorge, procedural self-shadowed clouds, the sun low on screen-left and screen-space light shafts.
- **Armies (`src/army3.hpp`).**
  - Friendly: 1,312 soldiers in three detail levels, with domed spiked helmets, conical helmets or turbans, lamellar or cloth bodies and round bronze shields with bosses. Weapons are spears or swords. 8 gold standards carry the same sun emblem as the cape.
  - Enemy: 32,291 soldiers in blackened iron and crimson, 67 riders, 313 crimson banners and 24 irregular formations at 95–800 m.
- **Ratios.** The enlarged 72%-width view is gone.

## B. Geometry verification

- **One master camera** for both stills: position (0, 0.84, 0) m, direction (0, −0.0354, 0.9994) (2.03° down), horizontal FOV 57°, no roll. The frame is 1080×755 (1.4305:1).
- **Crops are rows of that one frame** (no horizontal crop anywhere):

  | Frame | Rows | Size | Ratio |
  | --- | --- | --- | --- |
  | 2.39 | 152–603 | 1080×452 | 2.3894 |
  | 1.90 | 94–661 | 1080×568 | 1.9014 |
  | 1.43 | 0–754 | 1080×755 | 1.4305 |

- **The king is identical in both stills.** Feet project to (808.9, 499.2) and head top to (812.1, 160.7) in both B1 and B2. That is 338 px, or 44.8% of frame height, centred at 75% of the width (Gemini: 42.7% and 75%). The sun is at (9.9, 211.1): 0.9% across and 28% down (Gemini: 1.2%, 30%).
- **Same picture outside the moving parts.** Inside the 2.39 band, leaving out the king and army masks, B1 and B2 differ by a mean of 0.00007 (linear); the 99th percentile is 0.001. Same geometry and lighting.
- **Phone placement.** The theatre screen was rendered square-on so the 26 m screen spans exactly x −0.5 to 1080.5. The picture sits at rows 430–1184 of the 1080×1920 canvas. B1 shows only its 452 band rows; the unused screen above and below stays dark.

## C. Hidden-army verification (B1 pose, 48 samples per pixel, rendered with and without the army)

- **Geometry, vertex by vertex.** Every vertex of every soldier, spear, sword, shield and standard was projected through the real camera before it was kept. All had to fall below the band edge plus a 2% margin (row 618.5).
  - Results: 1,312 soldiers and 8 standards passed; 33 soldiers were switched automatically from spear to sword; 0 were rejected.
  - This covers flags and spear tips. The first army pixel in the render is at row 625.
- **Direct visibility.** 0 army pixels inside the band.
- **Shadows.** Sun shadows fall toward the camera and downward, so they cannot climb into the band. Outside the king and rock, with and without the army differ by at most 0.013, and no pixel by more than 10%.
- **Indirect light, the only measurable effect.** Light bounced and reflected from the hidden army changes the king's back, cape embroidery and armour highlights.
  - 310 pixels change by more than 10% relative.
  - After grading, 6,489 band pixels (1.3% of the band) differ by more than 8 levels out of 255.
  - No soldier, weapon, flag or shadow shape appears. `hidden_army_check.png` maps this.
  - This is physically correct, because the army is really there. If we want the B1 band pixel-identical to an empty valley, we can exclude the army from bounce and reflection rays while B1 is on screen ("light linking"). The king's back would then brighten very slightly at the reveal.

## D. Honest assessment: what matches Gemini and what does not

| Element | Match | Notes |
| --- | --- | --- |
| Composition, camera, king screen size and position | Yes | Measured above |
| True ratio reveal, locked camera, concealment | Yes | Better than the concept: the concept is a still, ours is a real 3D scene |
| Sunset direction, palette, rim light | Mostly | Low sun on screen-left, warm and violet split |
| King | Partly | Now a believable armoured figure at phone size. Still stylised up close: no face, no muscle or cloth simulation, hair reads as locks |
| Rock ledge | Partly | Fractured blocks with strata read as rock. Not photographic: no real cracks, lichen or texture photos |
| Gorge | Weak | It reads as a dark wall band, not Gemini's deep lit canyon. Two causes: the army must stay below the 2.39 edge, which forces a high viewpoint over a steep slope; and Gemini's image is not physically consistent (its soldiers would stand under the king's rock) |
| Sky and mountains | Partly | Procedural clouds now have drama. Mountains are smooth and hazy. **The hybrid plate fixes this:** see `TEST_hybrid_plate_B2.png` |
| Enemy army | Partly | Readable formations, banners and riders. Gemini's dense, individually detailed crowds are out of reach on our CPU |
| Friendly army | Partly | Helmets, turbans and shields read at the bottom. Poses repeat and anatomy is simple. The gold standards are fewer and smaller than in the concept, because they must fit under the band edge |
| Light shafts, dust | Approximate | Screen-space shafts and a height-dust layer; no true volumetrics |

**Recommended route: hybrid.**
- From a Gemini clean plate: the sky, mountains and far plain beyond about 1.5–2 km. They are static under the locked camera.
- Kept in 3D: the king, cape, rock, gorge, near plateau and both armies, which carry the real animation and the provable reveal.
- The test shows two things:
  - Integration works when the horizon and camera match. The plate was cut from the concept with its king painted out.
  - What must change for production: our own hills nearer than 2 km must be removed where the plate's mountains take over (one shows as a bright hazy wedge on the left of the test), and the plate's far plain must meet our plateau at the same horizon line.

## E. Render time on our machine (2 CPU cores, no GPU)

| Item | Time |
| --- | --- |
| Scene build (12.4 M triangles) | about 5 s |
| Still, 48 samples per pixel, 1080×755 | 22–24 s |
| Motion frame, 12 samples, 1.43 frame | about 10 s (measured) |
| Motion frame, 2.39 band only | about 8 s (estimated) |
| **10-second sequence, 240 frames at 24 fps** | **about 35 min** (144 band frames and 96 full frames), plus about 2 min to composite |

If the static scene is built once per run instead of once per frame, this drops to about 20 min. A hybrid plate saves a little more, because the sky is no longer traced.

## F. Asset requests (Gemini / Dot)

1. **Clean background plate, the one that matters.**
   - Size: 4320×3020 px (1.43:1) or larger.
   - Exclude: no people, king, soldiers, horses, banners, birds, text or watermark.
   - Camera:
     - Matches our master: 57° horizontal FOV, no roll, no lens distortion, no vignette.
     - The eye-level horizon sits at 45.3% of the height from the top.
     - The sun disc is about 1% from the left edge and 28% from the top (about 6.5° above the horizon, 28° left of centre).
   - Content: sky with layered sunset clouds, mountains on the left, a distant valley floor reaching the horizon at centre, and a red rocky mesa on the right third (top at about 33–40% of the height).
   - Ground: below about 50% of the height, keep the ground plain and low-detail, because we replace it.
   - Look: neutral grade (no heavy orange), no baked light shafts.
   - Please also send a sky-only version of the same frame.
2. **Royal emblem:** flat, front-facing, PNG with alpha, 2048×2048. We will match the gold sun on the standards and cape, or adopt a new original design.
3. **King costume turnaround:** back, three-quarter back and left side views of the approved costume (cape pattern, armour layers, hair). Modelling reference only.
4. **Optional rock textures:** two seamless 2048×2048 rock photos (stratified sandstone or granite) for the ledge and gorge. Using them needs a small renderer addition: image textures on non-screen surfaces.
5. **Sounds:** still needed for the edit, as requested earlier: a war cry of thousands and a sword ring.

## Constraints kept

- No Blender, Colab, paid APIs or ElevenLabs.
- No voice or script changes.
- No motion rendering and no full render.
- The production version is untouched.
- The Gemini image was used only for the labelled hybrid test.
