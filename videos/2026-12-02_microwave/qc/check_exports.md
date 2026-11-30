## check_exports: WHY_Microwave

**Overall: PASS**

Coverage: expected: 4; found: 4

| Check | Rule | Status | Detail |
|---|---|---|---|
| WHY_Microwave_EN_YT.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 87.13 s, 30 fps |
| WHY_Microwave_EN_IG.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 87.13 s, 30 fps |
| WHY_Microwave_TE_YT.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 104.37 s, 30 fps |
| WHY_Microwave_TE_IG.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 104.37 s, 30 fps |
| EN: video body identical at 8 points (ending excluded) | FMT-09 | PASS | max difference 0.00 (limit 2.0); points [4.8, 14.5, 24.1, 33.7, 43.4, 53.0, 62.7, 72.3] |
| EN: audio in sync across platforms (3 windows, ending excluded) | FMT-09 | PASS | 13s lag +0 ms r=1.00; 36s lag +0 ms r=1.00; 59s lag +0 ms r=1.00 (limits: \|lag\| <= 40 ms, r >= 0.9) |
| EN: platform endings | FMT-06 | PASS | durations [87.13, 87.13] s; the last 10.0 s may differ by design (FMT-06) |
| TE: video body identical at 8 points (ending excluded) | FMT-09 | PASS | max difference 0.38 (limit 2.0); points [5.9, 17.7, 29.5, 41.3, 53.1, 64.9, 76.7, 88.5] |
| TE: audio in sync across platforms (3 windows, ending excluded) | FMT-09 | PASS | 16s lag +0 ms r=1.00; 45s lag +0 ms r=1.00; 73s lag +0 ms r=1.00 (limits: \|lag\| <= 40 ms, r >= 0.9) |
| TE: platform endings | FMT-06 | PASS | durations [104.37, 104.37] s; the last 10.0 s may differ by design (FMT-06) |
