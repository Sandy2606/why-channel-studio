# QC report: Microwave Short ("What happens inside a microwave?"), Nov 30, 2026

Files:
- `WHY_Microwave_{EN,TE}_{YT,IG}.mp4`: EN 87.13 s, TE 104.37 s.
- Covers: `cover_Microwave_{EN,TE}.jpg`.

Picture: clip A and clip B (AI footage), the 3D science sequence (`science.html`) and the WHY? Reveal Lens.

**Overall: PASS WITH REVIEW.** Every automated check passed. The transitions and labels were inspected on 2 s sheets and at each lens. The items under NOT PERFORMED need your sign-off.

## Automated
| Check | Result |
|---|---|
| Exports: 4 files, 1080×1920, h264/aac, 30 fps | PASS (`check_exports.md`) |
| YT vs IG: same picture at 8 points; audio sync in 3 windows (lag 0 ms, r = 1.00) | PASS |
| Duration under 3:00 | PASS: EN 87.13 s, TE 104.37 s |
| Loudness, −14 ± 1 LUFS | PASS: EN YT −13.6, EN IG −13.6, TE YT −13.9, TE IG −13.8 |
| True peak ≤ −1 dBTP | PASS: −2.5 / −2.5 / −3.6 / −3.6 |
| Black frames, freezes over 1.5 s, dropouts, decode errors | PASS: none |
| Sharpness per scene | REVIEW: low scores at 5 s (the shot through the door mesh) and in the dark 3D shots (heat map / wave screen), all by design. |
| Post copy (`check_copy`) | PASS. Platform limits were re-checked on Nov 30. Caption, title and tag limits stay SECONDARY (no official page). |

## Your review notes → what changed
| Note | Done |
|---|---|
| Cutaway looks basic; quality drops after the lens | New oven model matched to the footage. It has the same black body and dotted-mesh door, and it sits on the same counter, in front of the same kitchen (blurred), under warm light. It now shows real component detail and keeps the white biryani bowl on the turntable. |
| Lens transition abrupt | Each lens opens and closes on matching frames (checked at 0.1–0.2 s steps). In: the real bowl through the mesh → the 3D bowl through the mesh (EN 9.27 s / TE 9.46 s). Out: the 3D oven → the real oven, door open (EN 62.27 / TE 71.87). In: the real door closing → the 3D door screen (EN 64.13 / TE 74.37). Out: light through the holes → clip B, door glowing (EN 72.33 / TE 85.80). |
| Oxygen turning orange | Atoms keep CPK colours (O red, H white). Heat = amber halos behind the atoms, rising sparks, thermometer. |
| Field arrows / δ labels hard to read | Field arrows: two flipping E arrows on solid cards, plus field lines with moving chevrons. δ labels: 84 px on backed discs, kept inside the frame. |
| Molecules too spread out | A denser liquid (~300 molecules) with visible gaps. The neighbours appear around the single molecule on "2.45 billion". |
| Progression every ~2 s | Molecule sequence (EN): one molecule (23.9 s), δ+ (25.4), δ− (27.6), field (29.7), 2.45 billion (32.1), three molecules out of step (35.5), energy to neighbours (36.8), random motion (39.0), temperature (41.0), waves → heat (43.0). Every other segment changes on its own words in the same way. |
| TE MICROWAVES label late | Labels are now keyed to word timings: TE MICROWAVES appears at 15.70 s, as the word is spoken (it was 0.9 s late). |
| Uneven heating / turntable / mesh accuracy | Heat map: qualitative, outer layers faster, slower thick centre, patchy, "this bite hot / next bite still cold", no temperatures. Wave pattern: fixed to the cavity, with hot spots about 6 cm apart, and the turntable carries the food through them. Door: the 12 cm wave and the ≈ 1 mm holes are drawn at the same scale; the wave is reflected back, with no leakage drawn; the light (≈ 0.0005 mm) is drawn larger and labelled not to scale. |

## Continuity
- Kitchen, counter, microwave and light match across clip A, clip B and the 3D.
- **REVIEW:** the bowl in clip B is white ceramic like clip A's, but it has a fluted outside, while clip A's is smooth; the chicken pieces also differ. A regeneration would cost about 5,450 credits and break the 15,000 ceiling, so I kept it.
- "And the door?" uses the unused part of clip A where the door swings shut, so the mesh close-up from the opening isn't repeated.

## Sound
- Library sounds only: the start beep, the oven hum (runs until the door opens), soft clicks and pops on key labels, sub-knocks on "2.45 billion" and "12 cm", and soft sparkles on the lens-ins. No air whooshes.
- Clip B's own room and door sound plays under the ending. The closing line comes from the voice library, and the music is the WHY? library track (ducked).

## NOT PERFORMED
- Listening check: levels are measured, but I can't audition audio here.
- `qc_layout`: the 3D labels aren't registered as text boxes. Overlaps were checked by eye on the 2 s sheets: labels stay above y 1268, and the captions sit at 1446.
- TE word timing is pause-anchored (whisper can't transcribe Telugu). Captions and labels track the pauses; check a few words by ear.
- Human sign-off.
