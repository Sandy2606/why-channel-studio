# Flush remake · QC report (Dec 8–9, 2026)

Exports: `WHY_Flush_EN_YT/IG.mp4` 2:29.7, `WHY_Flush_TE_YT/IG.mp4` 2:45.3 (all under 3:00, PLT-01). Loudness −14.2 LUFS integrated on all four.

| Check | Tool | Result |
|---|---|---|
| Four exports present, 1080×1920, h264/aac, 30 fps, same body | `check_exports.py` | PASS |
| Post copy limits, hashtags, sources/credits, disclosure recorded | `check_copy.py` | PASS on every automated row; INCOMPLETE only because claims/tone need human review (PUB-07); PLT-03–05 limits are provisional (secondary sources) |
| Frame 1 bright, no black frames, dimensions, length | `qc_video.py` | PASS |
| Freezes | `qc_video.py --holds` | 1 HOLD marked (line 15, "Everything goes still", intentional per scene sheet). 1 remaining REVIEW per language (EN 84.4–86.1 s, TE 99.4–100.9 s): checked by eye, frame by frame — bubbles blink and flakes drift inside the drop; the motion is small in area, so the detector misses it. Accepted. |
| Sharpness | `qc_video.py` | REVIEW at 0 s/10 s: the toilet-swirl footage is soft by nature (water motion); flat drawn scenes score low by design (known false positive) |
| Mute test (QC-08) | frame sheets of the full EN and TE films, in order, narration off | PERFORMED: the drop is born in the toilet, grows as each flat's water joins, moves through bigger pipes, across the city, is lifted by a pump, enters the plant, passes bars/screens/grit, is magnified (dissolved dirt), bacteria eat and clump, air on/off, flakes sink, the top layer leaves, chlorine, lab, river/tankers, and the whole route is recapped |
| Captions | finalize.py (WHY? ASS style, y 1446; closing line y 1560) | Spot-checked EN and TE; no overlap with key visuals (chips kept above y 1400 or at the top) |
| Glyphs | fontTools check | Telugu chips use no arrows/subscripts (font lacks → ↘ ↔ ₂ ≈); English avoids ✕ |
| Sound (SD-04) | — | Only `sfx/` recordings; one job per sound at its word; music drops out for the held breath (line 15) |
| Credits | — | 12,184 spent this round (approved ≈ 12,076); video total 26,438 of 35,000 |
