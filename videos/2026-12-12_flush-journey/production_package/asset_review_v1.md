# Asset review of ChatGPT's handoff (Dec 3, 2026) · 0 credits spent

Inspected: every PNG in `03_art/`, the contact sheet, the mask diagnostic, the manifest, the amendments, the missing list and the cost gate.
The EN script uses the revised line 16. The TE script is unchanged.

## 1. Verdict per supplied asset
| File(s) | Verdict | Why |
|---|---|---|
| `NYC/NY-A01_native.png` (992×1586), `NY-A01_master_1080x1920.png`, `NY-A01_flow_mask.png` | **USABLE: the only finished-quality asset** | Photoreal, good light, honest cut-open pipe, an NYC water tower in the window. Checked at 100 %: the 1.21× resample is soft but acceptable on a phone. The mask sits inside the pipe interior, flows down then right, and exits the frame right. |
| `shared/flow_streaks_tile.png` | Usable as a component | A texture only; it gets masked into pipes. |
| `NYC/NY-X01_*` (environment, pipe, flow matte, preview) | **Geometry OK, visuals REJECTED** | The full-bore longitudinal pipe and the integrated ferry are correct. But the skyline is flat vector rectangles (no Midtown), and the water band (y 550–1200) is empty for a third of the frame. Animating it gives exactly the low-poly slideshow we must avoid. Keep only the y-lines and `NY-X01_flow_matte.png`. |
| `shared/NY_ferry.png` | Rejected | Clip-art. |
| `HYD/HY-X01_*` (environment, viaduct/road, sewer/laterals, trunk matte, preview) | **Geometry OK, visuals REJECTED** | The partial-fill gravity sewer, three laterals and viaduct are correct. The buildings are flat blocks. Keep the y-lines and `HY-X01_trunk_flow_matte.png`. |
| `HYD/HY-A09_metro.png` | Rejected | Cartoon carriages with bus wheels. |
| `HYD/HY-A10_auto.png` | Rejected | It reads as a minivan, not a Hyderabad auto (no open sides or roof canopy). |
| `HYD/HY-A11_tanker.png` | Rejected for this film | Flat cartoon; it would only fit a cartoon style. |
| `HYD/HY-X02_*` (environment, basin walls, diffusers, decanter, aeration/settle previews) | **Geometry and states OK, visuals REJECTED** | The rectangular basin, fixed diffusers (y 1720–1741), decanter parked (x 532–1009, y 538–636) and correct states are exactly the layout the shot needs. The art is a flat technical diagram. |
| `shared/SH-A07_floc_01…06.png` | Rejected | Circle clusters with a pink cast. They read as particle blobs, not sludge flocs. |

**Net: 1 usable plate (NY-A01) + 3 good geometry/matte guides. Every other visual needs replacing.**

## 2. Free sourcing (no credits)
I could **not** complete licence verification: Wikimedia's API rate-limits this environment, its file pages don't load through my fetch tool, and Pexels returns 403. So nothing below is cleared for use yet.

| ID | Need | Found | Status |
|---|---|---|---|
| R-01 | Newtown Creek digester eggs | Three Commons files exist: `Newtown_Creek_Wastewater_Treatment_Plant_-_digester_eggs_-_Greenpoint,_Brooklyn,_New_York.jpg`, `NewtownCreekWastewaterTreatmentPlant.jpg`, `Kingsland_Avenue_3_digester_tanks_jeh.jpg` | Location right; **licence, creator and size unverified**. The owner or ChatGPT can open the Commons pages |
| R-02 | Real activated-sludge microscopy | `Mikrofoto.de-Belebtschlamm 7`: Frank Fox, **CC BY-SA 3.0**, ciliates from a sewage plant's activated sludge. A still; only a 580×360 copy was seen | Real and right subject, but a still and possibly small. CC BY-SA needs credit, and a share-alike question arises if we overlay on it. `Glockentierchen10x` (Vorticella) is public domain but from a **garden pond**: not usable as sewage evidence |
| R-07 | Bar screen | A "Wastewater Screen Operation" video credited **LongAssocCreative / CC BY-SA 4.0** (cited by GlobalSpec) | Original file not located yet |
| R-06 | Flush macro, top-down | Only paid stock (Adobe, Storyblocks) and an Uppbeat clip by Tomáš Herudek with an unverified licence | **Missing (free)** |
| R-03 | East River at Greenpoint | Only paid stock (Getty, Adobe) | **Missing (free)** |
| R-04 | NYC CSO sign | DEP confirms signs at outfalls; no licensed photo found | **Missing** |
| R-05 | Rain on dark water | Not checked (Pexels blocked) | Pending |
| R-08/09/10 | Musi at Nagole, nala, Musi surface | Commons has Musi photos from the **Old City** (Nayapul, Puranapul) only; **nothing at Nagole** | **Missing.** An Old-City Musi photo may only be captioned with its true location, never as Nagole |

## 3. Shot decisions (zero credits; free production only)
| Shot | Asset file(s) | What moves | Usable now? | Missing replacement (exact) | Technique | Max credits | Owner decision |
|---|---|---|---|---|---|---|---|
| N-S01-1/3, N-S02-1 | NY-A01 master + flow mask + flow tile | Flow down the pipe then right (masked tile + highlights); sconce off on "it's over"; window lights steady; lever 2 px nudge only | **Yes** | Flush action: R-06 clip or a 2nd NY-A01-matched close-up still (lever + bowl, same light) | Plate + code | 0 | Accept NY-A01's look? |
| N-S01-2 | none | Vortex | **No** | R-06 (free source not found) | Real | 0 | Cut the macro, or find a licence |
| N-S02-2, N-S03-1 | none | Crane down the stack | **No** | NY-A02: 2 plates matched to NY-A01 (same pipe x≈455–560 at the top edge, same light), or 1 tall plate | Plate + code | 0 | — |
| N-S03-2 to N-S05 | none | Cab and train sprites, sewer flow, OSM map | **No** | NY-A03 street slice + photoreal cab/train sprites; map = OSM (free, I make it) | Plate + code / CODE | 0 | — |
| N-S06-1 | NY-X01 geometry + flow matte | Ferry L→R with hull, surface ripple, full-bore flow → right | **No** (art rejected) | **Photoreal plate on the NY-X01 grid:** surface y≈550, riverbed y≈1200, pipe band y 1459–1703, real Midtown skyline; photoreal ferry sprite with hull | Plate + code | 0 | — |
| N-S06-2 | none | Push on a photo | Pending | R-01 licence check | Real | 0 | — |
| N/H-S07, S08 | none | Debris stopped, grit drops | **No** | R-07 + SH-A04 grit plate | Real + plate | 0 | — |
| N/H-S09-2, S10 | none (SH-A07 rejected) | Real micrograph + limited overlay | Partial | R-02 still found (CC BY-SA); need a video or a larger still; photoreal floc cut-outs | Real + code | 0 (V-04 not authorized) | Accept a still micrograph? |
| N-S11 | none | Separate clarifier, sludge snow, weir sheet, RAS | **No** | NY-A07 photoreal clarifier plate | Plate + code | 0 | — |
| N/H-S12 | none | Channel flow, pathogen symbols fade | **No** | SH-A05 plate; neutral pathogen symbols (I draw) | Plate + code | 0 | — |
| N-S13 | none | Outfall release; river | **No** | NY-A08 + R-03 | Plate + real | 0 | — |
| N-S14 | none | Overflow at a regulator | **No** | NY-A03b + R-04 | Plate + code | 0 | — |
| H-S01 to S03 | none | Button, stack flow, crane | **No** | HY-A01, HY-A02 (were never delivered) | Plate + code | 0 | — |
| H-S04 | HY-X01 geometry + trunk matte | Metro + shadow sweep, autos, laterals in order, partial-fill flow | **No** (art rejected) | **Photoreal plate on the HY-X01 grid** + photoreal Metro/auto sprites | Plate + code | 0 | — |
| H-S05/S06 | HY-A11 rejected | Map; tanker field | Map yes (OSM) | HY-A05 Nagole 320 MLD reference (not the 172 MLD plant); photoreal tanker sprite | CODE + plate | 0 | — |
| H-S09/S11 | HY-X02 geometry | Bubbles stop at the source, released bubbles rise and fade, flocs settle slowly, decant after | **No** (art rejected) | **Photoreal basin plate on the HY-X02 grid** (same walls, waterline, diffusers, decanter; aeration and still versions) + photoreal flocs | Plate + code | 0 | — |
| H-S13/S14/S15 | none | Release, dry-weather nala, payoff | **No** | HY-A08; R-08/09/10 (no free Nagole source exists); an illustrative labelled alternative must be decided | Plate / real | 0 | How to show the Musi without footage |

## 4. Credits
- **Authorized: 0. Expected additional now: 0.** Cumulative stays at 55,908 (sunk).
- **Later, needs separate approval:** narration 2,041 (EN 1,012 verified + TE ≈ 1,029); max 2,653 with 30 % line retakes. Existing closing voice and SFX are reused first.
- **V-04 (not authorized), corrected caps:**
  - Fast 8 s = 4,848.
  - Fast + one Fast retry = 9,696.
  - Fast, then Full Veo if Fast fails = 4,848 + 9,696 = **14,544**.

## 5. What ChatGPT must deliver next (plates are the blocker, not motion)
Photoreal, no text/logos/faces/toilet contents, 9:16, at ChatGPT's largest size. Each on the **exact grid of the existing guide**, so the mattes line up:
1. **NY-X01 photoreal**: real Midtown night skyline; surface y≈550; riverbed y≈1200; enclosed pipe y 1459–1703; empty river surface (ferry separate).
2. **Ferry sprite**: photoreal, side view, waterline marked, hull below the waterline included, transparent.
3. **HY-X01 photoreal**: LB Nagar look; viaduct deck y≈360–430; road y≈700–810; laterals at x≈140/490/830; trunk y≈1380–1700 with headspace; vehicles **not** in the plate.
4. **Metro sprite and 3 auto-rickshaw sprites**: photoreal, transparent.
5. **HY-X02 photoreal ×2**: identical camera; aeration and still versions; walls, waterline, diffuser row y 1720–1741 and decanter box identical; no bubbles drawn.
6. **Floc cut-outs ×8**: photoreal brown flocs, transparent.
7. **HY-A01, HY-A02, NY-A02, NY-A03(+b), NY-A07, NY-A08, HY-A08, SH-A04, SH-A05**: as specified in `asset_register.md`.

I'll check each plate against its grid at 100 % before any motion work.
