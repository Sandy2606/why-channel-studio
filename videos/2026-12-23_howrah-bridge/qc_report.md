# Howrah Bridge · full film QC report (Dec 16, 2026)

Repo: main `0738303` (world baseline d035176 + the remaining shots). Exports 1080×1920, 30 fps, H.264 + AAC 48 kHz.

## Exports (measured on the final files)
| File | Duration | Loudness | True peak |
|---|---|---|---|
| WHY_Howrah_EN_YouTube.mp4 | 2:13.1 | −13.9 LUFS | −2.1 dBTP |
| WHY_Howrah_EN_Instagram.mp4 | 2:13.1 | −13.9 LUFS | −2.1 dBTP |
| WHY_Howrah_TE_YouTube.mp4 | 2:41.6 | −14.0 LUFS | −2.7 dBTP |
| WHY_Howrah_TE_Instagram.mp4 | 2:41.6 | −13.9 LUFS | −2.6 dBTP |

Runtime vs the earlier reconciliation (EN ≈133.6, TE ≈162.0): EN 133.1, TE 161.6.

## Continuity: persistent people (renderer log, every frame, every shot with people)
"in frame max" = most people on screen in one frame. "jumps" = a person's screen position moving >60 px (at 540 wide) between frames; all occur in fl6 and gp8, the two shots with fast camera moves (tilt down onto the planks; crane up). People's world paths in the code are continuous linear functions of time, so these are camera motion, not teleports.

| Shot | Frames | People | In frame max | Vanished while in frame | Jumps | Closest to lens (m) |
|---|---|---|---|---|---|---|
| en_p1900 | 83 | 750 | 425 | 0 | 0 | 7.15 |
| en_plat | 186 | 734 | 505 | 0 | 0 | 3.11 |
| en_fl6 | 57 | 747 | 268 | 0 | 118 | 4.07 |
| en_sh7 | 136 | 690 | 197 | 0 | 0 | 3.74 |
| en_gp8 | 82 | 686 | 73 | 0 | 27 | 3.54 |
| en_dr17 | 166 | 431 | 11 | 0 | 0 | 42.26 |
| en_cb23 | 198 | 150 | 106 | 0 | 0 | 12.32 |
| en_dk24 | 147 | 147 | 57 | 0 | 0 | 14.89 |
| te_p1900 | 93 | 750 | 425 | 0 | 0 | 7.22 |
| te_plat | 218 | 734 | 508 | 0 | 0 | 2.92 |
| te_fl6 | 98 | 747 | 266 | 0 | 32 | 7.54 |
| te_sh7 | 165 | 687 | 193 | 0 | 0 | 6.55 |
| te_gp8 | 120 | 683 | 74 | 0 | 6 | 2.69 |
| te_dr17 | 208 | 431 | 11 | 0 | 0 | 42.07 |
| te_cb23 | 226 | 153 | 104 | 0 | 0 | 14.66 |
| te_dk24 | 153 | 155 | 60 | 0 | 0 | 14.2 |

Ships, trains, the tram and traffic are placed by continuous functions of time (no wrap) in every new shot. Known edge: today's footway walkers and vehicles begin and end at the approach ramps (±380/±440 m), far outside every frame used.

## Frame-difference scan (cuts)
All spikes fall on planned cuts, except one found and fixed: the hot rivet's light switched off in one frame (EN 92.4 s, TE 113.2 / 114.8 s). Removed the light, re-rendered the shot (EN 86 + TE 128 frames). Max frame difference inside the shot is now 1.4 (median 0.5).

## Captions, chips and Telugu glyphs
Every chip and caption character checked against its font (Archivo Black, Space Mono, WhyTelugu Black): 0 missing after replacing ≈ and → in two Telugu chips (the Telugu font lacks them).

## CTA safe zones (layout, not checked on devices)
- Captions at y≈1446 (closing line y 1560): inside LAY-03's 250–1550 band.
- Like prompt at (900, 1120); share prompt at (900, 1330): left of the right rail, above the caption line, 1.6 s each. YT: thumbs-up and curved share arrow; IG: heart and paper plane.
- Chips at x=60, y 150–470.
- The real app buttons' positions on phones are approximate. **Actual mobile playback: NOT PERFORMED.**

## Mute test
`sheet_*` contact sheets: one frame per shot with chips and captions burnt in, for all four exports. Reviewed by me as stills, not as full playback.

## Factual check
Every on-screen number and claim is checked against the source register (C1–C12) and the post copy. Recheck today: caissons 26.53 m (Howrah) / 31.41 m (Calcutta); fibreglass casings are grey and maroon, 86 hoods, steel hoods halved in four years (PTI via Deccan Herald). The model now uses those colours.

## Render times (CPU, 2 workers)
- EN: 2,716 new frames in 2,807 s (≈1.03 s per frame, wall).
- TE: 3,992 new frames in 4,810 s (≈1.20 s per frame, wall, partly alongside the EN shot re-render).
- Fixes: callback shot 198 frames / 475 s; rivet shot 214 frames / 340 s.
- Compose + finalize ≈10 min per language for both platforms.
- Approved preview chunks were reused by key (EN station and construction; TE station).

## Credits
- This video: voices 2,513 + SFX 66.7 ≈ 2,580. No new paid generation in the final pass.
- ElevenLabs balance (read Dec 16): 279,983 of 609,673 used → 329,690 left this month.

## NOT PERFORMED
- Real audio listening.
- Actual mobile playback.
- Device-verified safe zones.
- Full frame-by-frame human playback of the whole film.
- PUB-07 human review of copy tone and Telugu naturalness.
