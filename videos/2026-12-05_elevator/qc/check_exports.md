## check_exports: WHY_Elevator

**Overall: PASS**

Coverage: expected: 4; found: 4

| Check | Rule | Status | Detail |
|---|---|---|---|
| WHY_Elevator_EN_YT.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 79.07 s, 30 fps |
| WHY_Elevator_EN_IG.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 79.07 s, 30 fps |
| WHY_Elevator_TE_YT.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 93.70 s, 30 fps |
| WHY_Elevator_TE_IG.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 93.70 s, 30 fps |
| EN: video body identical at 8 points (ending excluded) | FMT-09 | PASS | max difference 0.12 (limit 2.0); points [4.3, 13.0, 21.6, 30.2, 38.9, 47.5, 56.1, 64.8] |
| EN: audio in sync across platforms (3 windows, ending excluded) | FMT-09 | PASS | 11s lag +0 ms r=1.00; 32s lag +0 ms r=1.00; 53s lag +0 ms r=1.00 (limits: \|lag\| <= 40 ms, r >= 0.9) |
| EN: platform endings | FMT-06 | PASS | durations [79.07, 79.07] s; the last 10.0 s may differ by design (FMT-06) |
| TE: video body identical at 8 points (ending excluded) | FMT-09 | PASS | max difference 0.00 (limit 2.0); points [5.2, 15.7, 26.2, 36.6, 47.1, 57.5, 68.0, 78.5] |
| TE: audio in sync across platforms (3 windows, ending excluded) | FMT-09 | PASS | 14s lag +0 ms r=1.00; 39s lag +0 ms r=1.00; 64s lag +0 ms r=1.00 (limits: \|lag\| <= 40 ms, r >= 0.9) |
| TE: platform endings | FMT-06 | PASS | durations [93.7, 93.7] s; the last 10.0 s may differ by design (FMT-06) |

