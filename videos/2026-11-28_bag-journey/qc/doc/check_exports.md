## check_exports: WHY_BagJourney_Doc

**Overall: PASS**

Coverage: expected: 4; found: 4

| Check | Rule | Status | Detail |
|---|---|---|---|
| WHY_BagJourney_Doc_EN_YT.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 100.19 s, 30 fps |
| WHY_BagJourney_Doc_EN_IG.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 100.19 s, 30 fps |
| WHY_BagJourney_Doc_TE_YT.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 118.47 s, 30 fps |
| WHY_BagJourney_Doc_TE_IG.mp4 | FMT-09 | PASS | 1080x1920, h264/aac, 118.47 s, 30 fps |
| EN: video body identical at 8 points (ending excluded) | FMT-09 | PASS | max difference 0.43 (limit 2.0); points [5.6, 16.9, 28.2, 39.5, 50.7, 62.0, 73.3, 84.6] |
| EN: audio in sync across platforms (3 windows, ending excluded) | FMT-09 | PASS | 16s lag +0 ms r=1.00; 43s lag +0 ms r=1.00; 70s lag +0 ms r=1.00 (limits: \|lag\| <= 40 ms, r >= 0.9) |
| EN: platform endings | FMT-06 | PASS | durations [100.19, 100.19] s; the last 10.0 s may differ by design (FMT-06) |
| TE: video body identical at 8 points (ending excluded) | FMT-09 | PASS | max difference 0.03 (limit 2.0); points [6.8, 20.3, 33.9, 47.5, 61.0, 74.6, 88.1, 101.7] |
| TE: audio in sync across platforms (3 windows, ending excluded) | FMT-09 | PASS | 19s lag +0 ms r=1.00; 52s lag +0 ms r=1.00; 84s lag +0 ms r=1.00 (limits: \|lag\| <= 40 ms, r >= 0.9) |
| TE: platform endings | FMT-06 | PASS | durations [118.47, 118.47] s; the last 10.0 s may differ by design (FMT-06) |
