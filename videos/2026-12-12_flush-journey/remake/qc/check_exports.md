## check_exports: WHY_Flush

**Overall: PASS**

Coverage: expected: 4; found: 4

| Check | Rule | Status | Detail |
|---|---|---|---|
| WHY_Flush_EN_YT.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 149.67 s, 30 fps |
| WHY_Flush_EN_IG.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 149.67 s, 30 fps |
| WHY_Flush_TE_YT.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 165.30 s, 30 fps |
| WHY_Flush_TE_IG.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 165.30 s, 30 fps |
| EN: video body identical at 8 points (ending excluded) | FMT-09 | PASS | max difference 0.00 (limit 2.0); points [8.7, 26.2, 43.6, 61.1, 78.6, 96.0, 113.5, 130.9] |
| EN: audio in sync across platforms (3 windows, ending excluded) | FMT-09 | PASS | 25s lag +0 ms r=1.00; 67s lag +0 ms r=1.00; 109s lag +0 ms r=1.00 (limits: \|lag\| <= 40 ms, r >= 0.9) |
| EN: platform endings | FMT-06 | PASS | durations [149.67, 149.67] s; the last 10.0 s may differ by design (FMT-06) |
| TE: video body identical at 8 points (ending excluded) | FMT-09 | PASS | max difference 0.00 (limit 2.0); points [9.7, 29.1, 48.5, 67.9, 87.4, 106.8, 126.2, 145.6] |
| TE: audio in sync across platforms (3 windows, ending excluded) | FMT-09 | PASS | 29s lag +0 ms r=1.00; 75s lag +0 ms r=1.00; 122s lag +0 ms r=1.00 (limits: \|lag\| <= 40 ms, r >= 0.9) |
| TE: platform endings | FMT-06 | PASS | durations [165.3, 165.3] s; the last 10.0 s may differ by design (FMT-06) |
