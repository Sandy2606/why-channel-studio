# Asset readiness v3 (Dec 3, 2026) · 0 credits spent

**What I checked** (all free and local; evidence in `review_v3/`)
- Every v3 PNG, viewed in full and at 100 %.
- The HY-A01 flow guide laid over its plate.
- Real-ESRGAN 4× on all seven drafts.
- A second download attempt for the Commons originals was blocked here, so I did not retry.

## 1. Full-size candidates (941×1672 native; 1.15× to 1080×1920)
All are clean at 100 %. The pipe leaves every frame to the right and enters the next from the left, so flow direction matches across the chain.

| Asset | Verdict | Fixed set / what moves | Notes |
|---|---|---|---|
| NY-A02 | **Usable** | Brick tenement and lit cut-away bathrooms stay fixed. A local cut-away slot follows each branch elbow, then the stack (x≈420–470 native), floor by floor. The basement pipe exits right | Same dusk/night light as NY-A01. Match on the rightward pipe |
| HY-A01 | **Usable** | Room, lid closed. The flush plate is pressed. Water moves **only** inside the inspection window | The guide fits the glass (bbox 440–810 × 1572–1693). It needs about a 2 px shrink and feathering at the frame edge before use. The Metro in the window links forward to H-S04 |
| HY-A02 | **Usable** | Building and laundry stay fixed; clothes flutter slightly. Floors 1–4 light up branch → stack in sequence. The base pipe exits right | The bottom-floor toilet has no visible branch, so I won't animate one for it |
| HY-X01_populated | **Usable as a 1–1.5 s context cut** | Very slight push only. Its motion blur is baked in, so a longer hold would look frozen | Different camera from the clean version. Not extracted |
| HY-X01_clean | **Usable: main sewer shot** | Road and viaduct stay fixed. Water drops from both laterals one after the other. The trunk runs partly full, with particles moving along its axis toward the camera | Cut from populated on a downward move |
| SH-A04 / SH-A04_ALT | **Usable, one per film** (keeps the films independent) | Two crops each: the screen (water through the bars, debris held) and the grit channel (settling particles). Water is masked | Crops are about 2.1–2.5× native, so they need ESRGAN first; this ran fine on the v2 plates. Labelled as illustration |
| HY-A08 | **Usable** | Outfall release (foam and current), then a slow push (≤1.6×) toward the side channel, graded murky inside a mask for the dry-weather nala. The full wide frame is the H-S15 payoff | Labelled illustrative. Not Nagole |
| HY-X02 (543×724) | **Usable with the v2 local tests** | Clean plate plus the 61 extracted flocs: bubbles stop at the source, released bubbles rise and fade, flocs settle slowly. No wipe, no decanter action | — |

## 2. Low-resolution drafts: not usable as full-frame plates
At 4× they turn painterly: garbled ferry lettering, waxy water, smeared rocks (see `NYC_drafts_4x_upscale_100pct.jpg`). NY-A06 and NY-A08 are also too short to fill 9:16. NY-A03 has a baked-in subway sign. They're layout references only.

## 3. Genuine remaining gaps and free alternatives
| # | Shots | Gap | Free alternative |
|---|---|---|---|
| 1 | N-S03-2 → N-S06-1 | No full-size street or river-crossing plate | **OSM map sequence** (real data, credited): the pipe from NY-A02 becomes a line on the map that joins the network ("6,000 miles") and crosses under the East River to Newtown Creek. No fake pressure-pipe picture is needed |
| 2 | N-S09 | No NYC aeration plate | (a) ChatGPT: NY-A06 at full size; or (b) reuse HY-X02's aeration state as a generic illustration, which breaks film independence (owner decision) |
| 3 | N-S11 | No separate NYC clarifier plate | ChatGPT: NY-A07 at full size. There's no honest free substitute (the HY-X02 SBR basin is not allowed here) |
| 4 | N-S13, N-S14, N-S15 | No NYC outfall, overflow or river-payoff plate | ChatGPT: NY-A08 at full size (outfall + river), plus a street/overflow plate without the sign text. Otherwise end NYC on the map plus the R-01 photo |
| 5 | N/H-S12 | No disinfection plate in either film | A calm-channel crop (SH-A04_ALT right-hand channel above the gravel, x≈560–940, y≈560–860) plus neutral pathogen symbols fading, labelled "Illustration". Weak but honest |
| 6 | N/H-S10 | Real micrograph R-02 not downloaded | The owner downloads it from Commons (link in SOURCES.md) and uploads it; then it's shown unaltered as an inset with credit. Otherwise SH-A02 as a small inset labelled "Illustration", never called real |
| 7 | N-S06-2 | R-01 Newtown Creek photo not downloaded | Same: the owner uploads it, or the map pin alone |

**Summary**
- **Hyderabad film:** every shot has a usable plate or an honest free alternative. Only #5 is weak, and #6 is optional.
- **NYC film:** blocked on four full-size plates (NY-A06, NY-A07, NY-A08 and a street/overflow plate), or the owner accepts the map-led alternatives above.

## 4. Execution plan after approval (free tools only)
1. Prepare plates: ESRGAN on the crops and HY-X02, mattes fitted to each plate (guide shrink/feather, pipe and window slots, water regions).
2. **HYD first:** run one motion test on H-S01 → H-S04 for owner review, then the remaining shots.
3. Edit to the locked TE timing using a placeholder guide track (no ElevenLabs).
4. Run the repo QC scripts.
5. NYC follows once its plates or alternatives are approved.

Credits: 0 now. Narration (≈2,041, max 2,653) needs separate approval.
