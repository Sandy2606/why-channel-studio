# Asset review v2: remaining production blockers (Dec 3, 2026) · 0 credits spent

**Inputs**
- The v2 ZIP: four Hyderabad candidates, the approved NY-A01 kit, the manifest, the remaining-assets list and SOURCES.md.
- `shot_amendments.md` is unchanged from v1 and still governs. The scripts are locked.

**Checks performed** (free and local; evidence in `review_v2/`)
1. **Upscaling.** All four Hyderabad candidates are only 543×724 (3:4). I ran Real-ESRGAN x4plus (BSD-3, open source, on CPU) and cropped to 9:16.
   - The comparison is in `upscale_100pct_lanczos_vs_esrgan.jpg` (left: plain resize; right: ESRGAN).
   - Architecture, pipes and the viaduct come out clean and usable on a phone.
   - Fine water particles get orange speckle artefacts, so the flocs are handled separately (check 2).
2. **Floc separation on HY-X02.** A colour-difference mask finds about 61 baked-in floc pieces. OpenCV inpainting leaves an almost clean basin (`HY-X02_floc_separation_test.jpg`).
   - So the plate's own flocs become the floc particles. No new art is needed for aeration or settling.
3. **9:16 crops** (`HYD_916_crops_upscaled.jpg`), as native x-ranges of 407 px:

   | Plate | Crop | Notes |
   |---|---|---|
   | HY-A01 | 30–437 | Removes the fabricated Charminar-style skyline from the window. |
   | HY-A02 | 40–447 | — |
   | HY-X01 | 68–475 | — |
   | HY-X02 | 68–475 (final: about 90–497, keeps the blue actuator) | — |

   - **Limit:** the plates fill the frame at about 1.0×. A push-in can go to about 1.1× at most. No long crane moves.
4. **Real media download.** upload.wikimedia.org returns 429 (rate-limited) from here. I did not retry.

## A. Plates in hand: how each becomes a stable set (masks fitted to the art)
| Shot | Plate | Fixed | Moves (code only) | Transition out |
|---|---|---|---|---|
| N-S01/S02-1 | NY-A01 + mask (approved) | Room, pipe, lid | Flow tile in the mask (down, then right); sconce cue; window lights | Rightward pipe exit → next NYC plate (missing) |
| H-S01 | HY-A01 | Room, lid closed | Flush plate pressed (a 2–3 px region offset plus shading); bright sunlight patch on the wall drifts slightly; leaves sway very slightly. Water appears only through a **code-drawn cut-away window** on the under-slab horizontal pipe (crop x≈160–360, y≈1680–1800), with interior shading and the flow tile | Match on the **rightward** under-slab pipe → HY-A02 branch pipe, which also runs left→right into the stack. A cut, not a claim of identical geometry |
| H-S02/S03 | HY-A02 | Building, laundry | The crane is **replaced** by a fixed frame with a slow push-out of about 1.08×. Flow lights each floor's branch, then the stack, top to bottom, through cut-away slots fitted to each branch elbow and the stack (x≈205–222 native). Clothes flutter slightly (masked warp) | Ground-level pipe exits **right** → HY-X01 left lateral, which enters from the left |
| H-S04 | HY-X01 | Metro, viaduct, road (all static) | Flow enters from **two** laterals (the plate has two, not three) at their trunk junctions, one after the other. The partly filled trunk has surface ripple, and particles travel **along the axis toward the camera** (scale growth), which is the honest way to show flow in an end-on view. Heat haze on the road | Cut → map (H-S05) |
| H-S09/S11 | HY-X02 (clean plate + its own flocs) | Basin, diffuser grid, back structure | Aeration: bubbles rise from each disc diffuser, flocs circulate, surface ripple. Silence: emission stops, released bubbles rise and fade, the real flocs sink slowly (time-compressed) and pile up near the floor. No opacity wipes | — |

## B. Unresolved blockers only
| # | Shot IDs | Blocker | No-credit alternative | Needs |
|---|---|---|---|---|
| 1 | H-S01…S04, H-S09/S11 | Native 543×724; good on a phone only with no zoom and the 9:16 crop | ESRGAN upscale + crop (tested). **Better, also free:** ChatGPT re-exports each composition alone at its largest size | Owner: accept the upscale, or ask ChatGPT for full-size versions |
| 2 | N-S01-2, H-S01 | No toilet-bowl/vortex footage (R-06 missing) | Drop the vortex. The flush is the button/lever plus the existing flush SFX and the lid-closed plate | Owner: accept no vortex |
| 3 | H-S04 | Metro baked in (cannot pass); road empty; no auto/Metro sprites | Static Metro, no shadow sweep, no vehicles; motion is the sewer flow plus haze. **Or (free):** ChatGPT supplies the same plate without the train, plus the train as a separate transparent layer; then it can slide along the deck | Owner: pick one. This amends H-S04-1 |
| 4 | H-S09/S11 | The back structure reads as a fixed weir/gate with an actuator, not clearly an SBR decanter; the diffusers are plausible | Don't show decanting (the narration doesn't mention it). No label on the structure | Owner: accept the omission |
| 5 | H-S05/S06 | No Nagole 320 MLD plant visual (HY-A05); tanker sprite rejected | OSM map (free, credited) + the figure 32 crore litres; tanker equivalence shown as a counted, code-drawn visual or dropped | Owner: drop or keep the tanker line visual |
| 6 | N/H-S07/S08 | No screen/grit plate (SH-A04) and no free bar-screen footage (R-07) | None of acceptable quality | ChatGPT plate SH-A04 (bar screen and grit channel, same light family) |
| 7 | N/H-S09/S10 | R-02 `Mikrofoto.de-Belebtschlamm_6.jpg` (Frank Fox, CC BY-SA 3.0 DE, 1000×667) verified, but I can't download it | Use it **unaltered** as a framed micrograph inset (not full-bleed: 667 px tall is too small). Credit Frank Fox / mikro-foto.de. Put any schematic **beside** it, not on top, so we don't make an adaptation that triggers share-alike. I'm not a lawyer; this is the cautious reading | Owner: download the original from Commons and upload it (free) |
| 8 | N-S06-2 | R-01 digester eggs (Netherzone, CC BY-SA 4.0, 3060×2448) verified, but I can't download it | Same handling: slow push on the unaltered photo, credited | Owner uploads the file |
| 9 | N/H-S12 | No disinfection plate (SH-A05) | None | ChatGPT plate SH-A05 |
| 10 | H-S13 | No source of the Nagole outfall. Nayapul (R-08) is blurry and is a different place | Use R-08 only with a true caption ("Musi River, Nayapul, Hyderabad"), not as the release point. Or a labelled illustrative release plate | ChatGPT HY-A08, captioned "Illustration", or owner accepts R-08 with the true caption |
| 11 | H-S14, H-S15 | Dry-weather nala (HY-A03b/R-09) and the river payoff (R-10) missing | None of acceptable quality | ChatGPT plates HY-A03b and HY-A10 river payoff (illustrative) |
| 12 | N-S02-2 → N-S15 | **The NYC film has one plate (NY-A01) out of about nine.** Missing: NY-A02 stack, NY-A03 street (+b storm/CSO), NY-X01 river crossing, NY-A06 aeration, NY-A07 settling, NY-A08 outfall, plus R-03 East River and R-04 CSO sign | The map (OSM) is the only free substitute. Nothing else is acceptable | ChatGPT plates. **This is the biggest blocker** |

**ChatGPT plate spec (all remaining):**
- Single composition per file at full native size. No contact-sheet crops.
- Same golden-hour photoreal family as the delivered plates. No text or logos.
- Every pipe that continues into the next shot should exit **right** (entering the next shot from the left), so continuity holds by direction.
- Moving objects (vehicles, trains, ferries) go on separate transparent layers, or are left out.

## C. Credits
- Spent here: 0. Cumulative: 55,908 (sunk).
- Paid items needed by this plan: **none.**
- Narration (about 2,041; max 2,653) still waits for separate approval.
- V-04 is not needed: the real micrograph plus a separate labelled schematic is enough.
