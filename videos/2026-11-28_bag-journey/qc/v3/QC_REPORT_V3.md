# QC report: Bag journey V3 hybrid (final version), Nov 28, 2026

Files: `WHY_BagJourney_V3_{EN,TE}_{YT,IG}.mp4`. Picture: V1 cinematic cut with its approved overlays, plus four WHY? engine reveals joined by the Reveal Lens.

**Overall: PASS WITH REVIEW.** Every automated check that could run has passed, and the transitions were inspected frame by frame. The items listed as NOT PERFORMED still need your sign-off or web access.

## Automated
| Check | Result |
|---|---|
| Exports: 4 files, 1080×1920, h264/aac, 30 fps | PASS (`check_exports.md`) |
| YT vs IG: same picture at 8 points, audio sync in 3 windows (lag 0 ms, r = 1.00) | PASS |
| Duration unchanged from the approved narration timeline | PASS: EN 100.19 s, TE 118.48 s |
| Loudness, −14 ± 1 LUFS | PASS: EN YT −13.8, EN IG −13.7, TE YT −13.9, TE IG −13.9 |
| True peak ≤ −1 dBTP | PASS: −2.0 / −2.0 / −2.1 / −2.9 |
| Black frames, freezes over 1.5 s, dropouts, decode errors | PASS: none |
| Sharpness per scene | REVIEW: lower scores in the AI footage (768p clips upscaled, motion blur), the same footage as the approved V1. Not a new defect. |
| Post copy (`check_copy`) | All limits PASS. PUB-02 is FAIL only because the official pages could not be re-checked this session. |

## Transition continuity (every lens, 0.1 s steps; `qc/lens_*.jpg` in the work folder)
| Lens | EN | TE | Result |
|---|---|---|---|
| Check-in hall → network under the floor | 4.0 s | 4.5 s | Opens from the belt area; the real hall's edges light up amber ahead of the ring. Drawn crowd hidden. |
| Network → tunnel | 8.5 s | 9.75 s | The camera dive centres our bag and the lens closes onto the real suitcase in the tunnel. |
| CT entrance → inside the scanner | 25.35 s | 29.5 s | Opens on the real suitcase inside the ring; the drawn bag and gantry are traced, then filled. |
| Scanner → officer | 32.34 s | 37.38 s | Closes onto the officer's monitor. |
| Tag reader → tilting tray | 51.85 s | 60.0 s | Opens on the real suitcase under the reader; the tray tilts only in the drawn world (the filmed tilt is not used). |
| Tray → handler | 58.14 s | 66.84 s | Closes onto the suitcase being scanned. |
| Seated passenger → hold beneath | 63.6 s | 73.2 s | Opens from the floor under the seat. |
| Hold → night unloading | 67.17 s | 77.26 s | Closes onto the bag on the belt loader. |

- Every lens lasts 0.5 s over moving footage: no frozen frame, no black frame, no jump.
- **Fixed during QC:** the first frame of the first lens rendered black because the film was still loading. The renderer now warms up before capturing; both languages were re-rendered and re-spliced, and the frames were checked again.
- **Suitcase:** the drawn suitcase uses a colour sampled from the filmed one (`#D9872F`), with the same tag (0345812976, DEL → DXB).
- **No action shown twice:** the cinematic X-ray monitor, the filmed tray tilt and the generated hold cutaway were replaced by the engine reveals.
- **Sound:** the film ambience dips to 18% under each reveal with 0.4 s ramps (it never cuts); the V2 engine sounds play inside the reveals, a soft air woosh marks each lens, and voice and music are unchanged and continuous.

## Information clarity (0.5 s sheets, both languages)
- Captions follow every word.
- The labels are the approved ones: TAG READ, 3D X-RAY CHECK, OFFICER TAKES A LOOK, 6,000 BAGS / HOUR · DELHI T1, YOUR FLIGHT / ANOTHER FLIGHT, SCANNED · LOADING / ARRIVED, YOU / YOUR SUITCASE, the stat with the SITA source, and the boarding-pass ending.
- In the scanner and seat transitions, a filmed label and its drawn twin overlap for about 0.2 s (same text). Accepted as continuity.

## Left as-is (REVIEW)
- EN 30.0–31.6 s (TE 36.4–37.2 s): the drawn scanner holds about 1.5 s after the bag leaves, with the 3D X-RAY CHECK panel still on screen, before the lens returns to the officer.
- There is no filmed landing shot; arrival is shown by the night unloading footage.
- Kept from the approved V1 as they were: the ending's "YOUR SUITCASE'S BOARDING PASS" chip sits close above the caption, and there is a short dark beat before the boarding pass.

## NOT PERFORMED
- Platform-page re-check (PLT-01..05, PLT-09): needs a web-access approval.
- `qc_layout`: the hybrid doesn't register text boxes; overlaps were checked by eye.
- Listening check: levels were measured, but I can't audition the audio here.
- Human sign-off (H1–H13): yours.
