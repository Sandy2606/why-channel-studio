# QC report: Elevator Short ("How does an elevator know where to stop?"), Dec 1, 2026

Files (kept outside the repo, they show Ravi):
- `WHY_Elevator_{EN,TE}_{YT,IG}.mp4`: EN 79.07 s, TE 93.70 s.
- Covers: `cover_Elevator_{EN,TE}.jpg`.

Picture: clip A and clip B (AI footage of Ravi), the WHY? 3D engine (`productions/elevator/science.html`: speed hook, shaft cutaway, re-level gauge, montage, recap) and the WHY? Reveal Lens.

**Overall: PASS WITH REVIEW.** Every automated check passed. Frames were inspected on 2 s sheets (EN and TE) and the lenses at 0.15 s steps. The items under NOT PERFORMED need your sign-off.

## Automated
| Check | Result |
|---|---|
| Exports: 4 files, 1080×1920, h264/aac, 30 fps | PASS (`check_exports.md`) |
| YT vs IG: same picture at 8 points; audio sync in 3 windows (lag 0 ms, r = 1.00) | PASS |
| Duration within target and under 3:00 | PASS: EN 79.07 s (75–90), TE 93.70 s (90–105) |
| Loudness, −14 ± 1 LUFS (whole mix, one normalisation) | PASS: EN YT −14.1, EN IG −14.1, TE YT −14.2, TE IG −14.2 |
| True peak ≤ −1 dBTP | PASS: −4.0 on all four |
| Black frames, freezes over 1.5 s, dropouts, decode errors | PASS: none |
| Sharpness per scene | REVIEW: one low score near 20 s (dark machine-room shot), by design |
| Post copy (`check_copy`) | PASS on every count; INCOMPLETE only for the human tone/claims review. Caption, title and tag limits stay SECONDARY |

## Your review notes → what changed
| Note | Done |
|---|---|
| Speed not felt; elevator hard to see | Wide night tower with the lit cabin already climbing → tracking shot alongside the cabin, floor slabs rushing past at its real 21 m/s → pull-back with the cabin streaking up. Labelled REAL SPEED (it is). |
| 75.6 km/h dominant; speedometer vs countdown mismatch | One 250 px "75.6 KM/H · UP · RATED TOP SPEED"; the distance countdown is removed from the hook. "≈ A car on a highway", then "DOWN 36 KM/H · 440 M IN ≈ 42 S" and the Hitachi source (36 km/h now checked: Hitachi lists 600 m/min descending). |
| 3D quality | T-section rails on brackets, cabin interior (stone floor, mirror, handrail, LED strips), amber car sill, landing sills and fascia, darker landing finish, shadows following the shot. |
| 3D Ravi too basic | Figure v2 (sculpted torso, tapered limbs, knees and elbows, hands, shaped head with quiet features); a translucent silhouette during machinery shots (machine room, ropes, sensor, montage). |
| Deceleration progression | Wide approach (panel) → motor slowing (REAL SPEED from the start of braking) → magnified side view along the door gap, car sill rising to the landing sill, with the gauge → brake closing on the drum ("BRAKE HOLDS") → doors open on Ravi → lens out to clip B (doors open, he steps out). |
| Out-of-range gauge; 0.000 m vs +2 mm | Gauge shows "▼ OUT OF RANGE" beyond ±50 mm. Car, speedometer, distance and gauge come from one position model: the stop reads 0.000 m and 0.0 mm together. Gauges labelled ILLUSTRATIVE · SCALE EXAGGERATED. |
| Floor-4 passenger | Corridor wide → her hand on ▼ (the button lights) → CALLS card (▲ 7 Ravi serving now; ▼ 4 waits for the way back) → Ravi's car passes floor 4 going up → she waits. |
| Re-levelling | Inset gauge over clip B: as the first colleague steps in, −6 mm (illustrative) → lifts back → "✓ LEVEL AGAIN". |
| Progression every ~2 s | 3D camera keys or label changes about every 1.5–2.5 s throughout; line 10 now has a labelled REPLAY montage (counting · checking · correcting), the button-press callback from clip A on "just a button", and the recap. |

## Continuity
- Ravi's clothes (light-blue shirt, navy backpack, lanyard) match across clip A, the 3D figure and clip B; the lens in opens on Ravi in the cabin, the lens out lands on the doors open at floor 7 (checked frame by frame).
- **Fixed during QC:** the lens-out first showed the next 3D shot (a camera key sat on the cut); the TE "floor 7 · doors open" chip was too long and clipped. Both re-rendered and spliced.
- **REVIEW:** the colleagues in the 3D re-level/recap shots are generic figures, not the two people in clip B (the inset hides the 3D, so only the recap shows them, as translucent figures).

## Sound
- Library sounds only: button clicks, a low riser into 75.6, sub-knocks on numbers, the brake and the magnet checkpoint, encoder ticks, soft pops on ✓, a soft bell as the doors open, the motor hum under the shaft. No air whooshes.
- Closing line from the voice library; music: WHY? library track, ducked.

## NOT PERFORMED
- Listening check: levels are measured, but I can't audition audio here.
- `qc_layout`: the 3D labels aren't registered as text boxes; overlaps were checked by eye on the sheets (labels above y 1268, captions at 1446).
- TE word timing is pause-anchored (whisper can't transcribe Telugu); check a few labels by ear.
- Human sign-off.
