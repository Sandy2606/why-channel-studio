## check_exports: WHY_Charminar

**Overall: PASS**

Coverage: expected: 4; found: 4

| Check | Rule | Status | Detail |
|---|---|---|---|
| WHY_Charminar_EN_YT.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 84.15 s, 30 fps |
| WHY_Charminar_EN_IG.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 84.15 s, 30 fps |
| WHY_Charminar_TE_YT.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 94.70 s, 30 fps |
| WHY_Charminar_TE_IG.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 94.70 s, 30 fps |
| EN: video body identical at 8 points (ending excluded) | FMT-09 | PASS | max difference 0.10 (limit 2.0); points [4.6, 13.9, 23.2, 32.4, 41.7, 51.0, 60.2, 69.5] |
| EN: audio in sync across platforms (3 windows, ending excluded) | FMT-09 | PASS | 12s lag +0 ms r=1.00; 35s lag +0 ms r=1.00; 57s lag +0 ms r=1.00 (limits: \|lag\| <= 40 ms, r >= 0.9) |
| EN: platform endings | FMT-06 | PASS | durations [84.15, 84.15] s; the last 10.0 s may differ by design (FMT-06) |
| TE: video body identical at 8 points (ending excluded) | FMT-09 | PASS | max difference 0.00 (limit 2.0); points [5.3, 15.9, 26.5, 37.1, 47.6, 58.2, 68.8, 79.4] |
| TE: audio in sync across platforms (3 windows, ending excluded) | FMT-09 | PASS | 14s lag +0 ms r=1.00; 40s lag +0 ms r=1.00; 65s lag +0 ms r=1.00 (limits: \|lag\| <= 40 ms, r >= 0.9) |
| TE: platform endings | FMT-06 | PASS | durations [94.7, 94.7] s; the last 10.0 s may differ by design (FMT-06) |
