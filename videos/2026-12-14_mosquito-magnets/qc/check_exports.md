## check_exports: WHY_Mosquito

**Overall: PASS**

Coverage: expected: 4; found: 4

| Check | Rule | Status | Detail |
|---|---|---|---|
| WHY_Mosquito_EN_YT.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 81.97 s, 30 fps |
| WHY_Mosquito_EN_IG.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 81.97 s, 30 fps |
| WHY_Mosquito_TE_YT.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 94.93 s, 30 fps |
| WHY_Mosquito_TE_IG.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 94.93 s, 30 fps |
| EN: video body identical at 8 points (ending excluded) | FMT-09 | PASS | max difference 0.00 (limit 2.0); points [4.5, 13.5, 22.5, 31.5, 40.5, 49.5, 58.5, 67.5] |
| EN: audio in sync across platforms (3 windows, ending excluded) | FMT-09 | PASS | 12s lag +0 ms r=1.00; 33s lag +0 ms r=1.00; 55s lag +0 ms r=1.00 (limits: \|lag\| <= 40 ms, r >= 0.9) |
| EN: platform endings | FMT-06 | PASS | durations [81.97, 81.97] s; the last 10.0 s may differ by design (FMT-06) |
| TE: video body identical at 8 points (ending excluded) | FMT-09 | PASS | max difference 0.00 (limit 2.0); points [5.3, 15.9, 26.5, 37.2, 47.8, 58.4, 69.0, 79.6] |
| TE: audio in sync across platforms (3 windows, ending excluded) | FMT-09 | PASS | 14s lag +0 ms r=1.00; 40s lag +0 ms r=1.00; 65s lag +0 ms r=1.00 (limits: \|lag\| <= 40 ms, r >= 0.9) |
| TE: platform endings | FMT-06 | PASS | durations [94.93, 94.93] s; the last 10.0 s may differ by design (FMT-06) |
