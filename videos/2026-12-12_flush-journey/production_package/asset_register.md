# Consolidated asset register v1 (Dec 3, 2026)

**Status key:** EXISTS (made and paid, in the repo) · SOURCE (licensed/free real media; I search and verify after approval) · CHATGPT (ChatGPT generates, free to us) · PAID-IMG (rendered at production size in ElevenLabs; see budget.md) · CLAUDE (I prepare it from other assets or in code).

**Global spec for all plates:** photoreal cinematic, **no text, logos, faces, or toilet contents**.
- 9:16 plates must be **≥ 1080×1920**, delivered as PNG.
- Camera: straight-on orthographic-looking cutaways (no strong perspective at the seam), so layers line up and I can animate them.
- Seams: horizontal, with a real material face (tile/concrete/soil/rock/water).
- Sprites: transparent PNG, side view, lit from the same direction as their plate (NYC: warm sodium from upper left; HYD: morning sun from upper right).

**Why some plates must be paid:** ChatGPT's two reference images arrived at 941×1672 and 1199×1312, below 1080×1920, and ChatGPT cannot make 1280×3840 tall plates. Upscaling would soften them.
**Proposed split:**
- ChatGPT makes all **sprites** (small on screen, so its size is fine) and an **approved look frame** for every plate.
- I render the **production plates** at size in ElevenLabs from the approved look (one take each).
- If ChatGPT can deliver ≥1152×2048 9:16 PNGs, those plates move to CHATGPT at 0 credits.

## Shared (both films)
| ID | Asset | Status | Spec | Used in |
|---|---|---|---|---|
| SH-A01 | Bowl vortex start frame | PAID-IMG (only if V-01 is needed) | Top-down into a white bowl, water spiralling, drain a dark centre; bright soft light; 1152×2048 | N/H-S01-2 fallback |
| SH-A02 | Floc world **start** frame | PAID-IMG | Darkfield micro world: irregular brown sponge-like floc of rods/cocci in glossy slime, 3 filaments, 2 stalked ciliates, bubbles above; muted browns; no glow/neon/faces; floc centre-lower third; 1152×2048 | V-04 |
| SH-A03 | Floc world **end** frame | PAID-IMG (edit of SH-A02) | Same camera 25 % closer; floc visibly larger/denser; small bubbles leaving | V-04 |
| SH-A04 | Grit chamber slice | PAID-IMG | Side section: flowing brown water in a concrete channel above, a hopper below with sand bed; air diffuser line; even light; 1152×2048 | N/H-S07-2 |
| SH-A05 | Chlorine contact channel | PAID-IMG | Top-down serpentine concrete baffle channel, clear-ish water, dosing pipe at the inlet; dawn light (I grade it for HYD day); 1152×2048 | N/H-S12-1 |
| SH-A06 | Bar screen start + end | PAID-IMG (only if V-02 is needed) | Water-level close-up of steel bars, a wipe and a wrapper pinned; end: rake lifting debris; 1152×2048 ×2 | N/H-S07-1 fallback |
| SH-A07 | Floc sprites (×12) | CLAUDE | Cut from EXIST Veo frames (hydC) with alpha | N-S09-1, N-S11-1 |
| SH-A08 | Bacteria sprites (×8) | CLAUDE | Cut from the V-04 output | N/H-S12-1 |
| SH-A09 | Murky ×100 layer | EXISTS → CLAUDE | hydC rows 820–1690, native 1080 wide | N/H-S08-1 |
| SH-A10 | Microscope eyepiece mask, lens seam, chips | CLAUDE | Code | several |

## NYC
| ID | Asset | Status | Spec | Used in |
|---|---|---|---|---|
| NY-A01 | Bathroom floor slice | PAID-IMG (+ CHATGPT look) | Top 47 %: pre-war bathroom, white subway tile, tank toilet with chrome lever (lever clearly separable from the tank), sconce, night. Seam: tile → concrete → joists. Bottom 53 %: dark joist cavity, a cast-iron soil pipe from the toilet bending right then down, **cut open along its length** (interior visible, empty). 1152×2048 | N-S01-1/3, N-S02-1 |
| NY-A02 | Building section (tall) | PAID-IMG | 1280×3840: 4 stacked pre-war bathrooms (night, two lit) + basement; one cast-iron stack cut open running top to bottom at x≈40 %; building drain exiting right under the sidewalk at the bottom | N-S02-2, N-S03-1 |
| NY-A03 | 14th St slice | PAID-IMG | 1152×2048 night. Top 25 %: brownstone fronts, sodium light, wet asphalt (the street lane **empty**: cab added as a sprite). Then cables, an **empty** subway tunnel (train is a sprite), soil and rock, a brick egg-shaped sewer cut open with 4 side laterals | N-S03-2, N-S04 |
| NY-A03b | 14th St slice, storm | PAID-IMG (edit of NY-A03) | Same geometry; heavy rain light, puddles, wet reflections; the sewer fuller; a regulator weir and outfall pipe at the right | N-S14-1 |
| NY-A09 | Yellow cab sprite | CHATGPT | Side view facing right, generic (no medallion number or logo), transparent, about 900 px wide | N-S03-2, N-S14-1 |
| NY-A10 | Subway train sprite | CHATGPT | Side view, 3 cars, lit windows, generic (no MTA marks), transparent, about 2400 px wide (may be 2 tiles) | N-S03-2, N-S04-2 |
| NY-A06 | NYC aeration tank (underwater) | PAID-IMG | Underwater looking slightly up in a long rectangular aeration tank: diffuser grid on the floor, the surface a silver ceiling, floodlight from above; **no bubbles drawn** (I add them); 1152×2048 | N-S09-1 |
| NY-A07 | Final settling tank over/under | PAID-IMG | Long rectangular tank at dawn, calm surface, effluent weir along the right wall; underwater clear-to-hazy water, a sludge blanket on the floor, a return-sludge intake; 1152×2048 | N-S11-1 |
| NY-A08 | East River outfall (underwater) | PAID-IMG | Riverbed, a large concrete outfall pipe mouth, green water, dawn light from above, the surface visible at top; 1152×2048 | N-S13-1 |
| NY-SIG | Signature sequence | EXISTS | `signature_tests/NYC_ferry_above_wastewater_below.mp4` + frames + hull sprite | N-S06-1 |
| R-01 | Newtown Creek digester eggs photo | SOURCE | CC/Wikimedia, ≥1080 short side, night/dusk preferred | N-S06-2 |
| R-03 | East River at dawn, Greenpoint → Midtown | SOURCE | Real footage, location verified, ≥1080p, can be cropped to 9:16 at native resolution | N-S13-2 |
| R-04 | NYC CSO outfall sign | SOURCE | CC photo | N-S14-2 |
| R-05 | Rain on dark water, eddy | SOURCE | Stock footage, ≥1080p | N-S15-1 (+ HYD fallback) |
| R-06 | Toilet flush, top-down | SOURCE | Stock footage, clean white bowl, no contents | N/H-S01-2 |
| R-07 | Bar screen at a treatment plant | SOURCE | Stock footage | N/H-S07-1 |
| R-02 | Activated-sludge micrograph **video** | SOURCE | CC (Wikimedia/university), floc + Vorticella | N/H-S09-2 |
| NY-SFX | New sounds: tank-lever flush, muffled neighbour flush, cab on wet street, L-train pass, rake clank, sand hiss, weir trickle, dosing pump, storm + thunder, overflow gush, gull | PAID-SFX | about 12 sounds, 2 takes each | NYC film |
| EXIST-SFX | River ambience, ferry, underwater propeller, conduit rumble | EXISTS | `sfx` from the signature tests | N-S06, N-S13 |

## HYD
| ID | Asset | Status | Spec | Used in |
|---|---|---|---|---|
| HY-A01 | Bathroom floor slice | PAID-IMG (+ CHATGPT look) | Top 47 %: matte beige tiles, wall-hung commode, dual-flush plate (button separable), health faucet, steel bucket + blue mug, morning window light. Seam: RCC slab. Bottom 53 %: exterior service duct, grey PVC stack **cut open** (interior visible, empty), balcony rail with clothes on a line. 1152×2048 | H-S01-1/3 |
| HY-A02 | Apartment exterior (tall) | PAID-IMG | 1280×3840 morning: G+5 block exterior, 5 balconies (plants, clothes, AC units), the service duct with the cut-open stack and a branch from each floor, the stilt-parking level at the bottom with the drain diving under the lane at right | H-S02-1, H-S03-1 |
| HY-A03 | LB Nagar triple-decker | PAID-IMG | 1152×2048 morning: an elevated Metro viaduct (track **empty**), the road below (lane **empty**), a tea stall at the edge; seam = road; Deccan soil with granite, a blue water main, a large RCC trunk sewer cut open with 4 side lines | H-S04 |
| HY-A03b | Triple-decker, monsoon | PAID-IMG (edit of HY-A03) | Same geometry; heavy rain, flooded road, grey light; an open nala from the left running to a river outfall at the right underground | H-S14-1 |
| HY-A09 | Metro train sprite | CHATGPT | White train, blue stripe, **no logo**, side view, transparent, about 2400 px | H-S04 |
| HY-A10 | Auto-rickshaw sprites ×3 | CHATGPT | Yellow-green and yellow-black autos, side view, transparent, about 450 px | H-S04, H-S14 |
| HY-A11 | Water tanker sprite | CHATGPT | Blue 5,000 L tanker truck, side 3/4 view, **no logo/text**, transparent | H-S06-2 |
| HY-A05 | Nagole aerial (illustration) | PAID-IMG | High oblique aerial: 3 rectangular SBR modules, a riverbank (Musi), Deccan haze; layout from the satellite reference I provide; 1152×2048 | H-S06-1 |
| HY-A08 | Musi outfall (underwater) | PAID-IMG | As NY-A08 but warm daylight, greener water | H-S13-1 |
| HY-A07 | Musi illustrated plate | PAID-IMG **fallback only** | Golden hour, Nagole bridge, egrets in the shallows | H-S13-2 if R-08 fails |
| HY-SIG | Signature sequence + clips | EXISTS | `signature_tests/HYD_the_moment_everything_goes_silent.mp4`, hydA/hydC/hydD clips, frames | H-S09-1, H-S11-1 |
| R-08 | Musi near Nagole, golden hour | SOURCE (owner's contact) | 10–20 s phone video from a public spot, 4K or 1080p **vertical** | H-S13-2 |
| R-09 | Nala entering the Musi | SOURCE (owner's contact) | 5–10 s | H-S14-2 |
| R-10 | Musi surface (foam / dark water) | SOURCE (owner's contact) | 10 s | H-S15-1 |
| HY-SFX | New sounds: concealed-cistern push flush, pressure-cooker whistle, muffled neighbour flush, Metro pass + generic door chime, autos + horns, household floor sounds, rake/sand (shared with NYC), monsoon + thunder, splashing autos, egrets/river birds | PAID-SFX | about 10 sounds, 2 takes each | HYD film |
| EXIST-SFX | Aeration roar, blower shutdown, calm morning, underwater stillness | EXISTS | signature sfx | H-S09, H-S11, H-S13 |

## Voice
| ID | Asset | Status |
|---|---|---|
| VO-EN | 19 narration lines, Sandeep English (`grcC6bYJfJbBq5S549Id`), eleven_v4 | PAID-VO after approval (one take per line) |
| VO-TE | 19 narration lines, Sandeep Telugu (`YudnU7tnCElqOrj11puE`), eleven_v4 | PAID-VO after approval |
| VO-CLOSE | EN and TE closing lines (`closing_reusable`) | EXISTS |
