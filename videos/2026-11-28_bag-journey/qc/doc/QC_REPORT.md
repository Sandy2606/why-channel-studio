# QC report: Bag journey, WHY? Documentary full video (Nov 28, 2026)

Rules: main `f04af79`. Files: `WHY_BagJourney_Doc_{EN,TE}_{YT,IG}.mp4`. Engine render: 30 fps, frame-exact, 1080×1920.

**Overall: PASS WITH REVIEW.** Every automated check that could run has passed. The checks listed below as NOT PERFORMED still need your sign-off or web access.

## Automated
| Check | Result |
|---|---|
| Exports: 4 files, 1080×1920, h264/aac, 30 fps | PASS (`check_exports.md`) |
| YT vs IG: same picture at 8 points, audio sync in 3 windows (lag 0 ms, r = 1.00) | PASS |
| Duration under 3:00 | PASS: EN 100.19 s, TE 118.47 s |
| Loudness, −14 ± 1 LUFS | PASS: EN YT −13.8, EN IG −13.7, TE YT −13.9, TE IG −13.9 |
| True peak ≤ −1 dBTP | PASS: −2.4 / −2.4 / −2.1 / −1.8 |
| Black frames, freezes over 1.5 s, dropouts, decode errors | PASS: none in any file |
| Frame-1 brightness | PASS: mean 164 |
| Sharpness per scene | PASS for EN. TE: REVIEW on the 0 s window (score 4.7), the known false positive on flat vector frames. Frame 0 was inspected and is sharp. |
| Post copy (`check_copy`) | All limits PASS. PUB-02 is FAIL because the official platform pages could not be re-checked this session (that needs a web-access approval). The limits used are from 2026-11-10. |

## Frame inspection (QC-01): every 0.5 s, EN YT (200 frames) and TE YT (237 frames)
Contact sheets: `/home/claude/final/qc/sheet_{EN,TE}_YT_*.jpg`.

**Fixed after the first full render.** The fixed sections were re-rendered and spliced in frame-exact (`render/splice.py`):
1. The YOUR SUITCASE label sat on the caption during "right beneath you". It now sits beside the bag.
2. The SITA source line showed for only about 0.15 s, and LOST barely appeared. The stat now holds 0.55 s longer, and the source appears from "per 1,000".
3. The comment line covered the passenger's feet at the end. It now sits below the CTA card, clear of the caption.

**Checked and passing:**
- Captions follow every word and never sit on a label.
- The amber suitcase is visible in every scene of its journey: route light-up, tunnel, tag, CT, sorting diversion with the earlier pullback, cart, belt loader, hold, unloading, carousel, reunion.
- The data cards are marked EXAMPLE.
- Every number on screen matches the script and sources: 10-digit, 6,000/hour Delhi T1, fewer than 5 per 1,000 in 2025.
- The logo, CTA card and Subscribe/Follow appear per platform.

**Left as-is (REVIEW, judgement calls):**
- CT scene opening (EN 20–22 s): a sparse frame with the small bag in a dark space before the scanner slides in.
- The officer's head is near the right edge (EN 31–34 s).
- A 0.3 s dark beat before the boarding pass slides in (EN 91 s).
- The Telugu comment line stays in English, as approved in the earlier versions.

## NOT PERFORMED
- `qc_layout`: the engine does not register text boxes yet. Overlaps were checked by eye on the 0.5 s sheets.
- `check_assets`: there is no asset register for the code version. Every picture is drawn in code, and the sounds come from `sfx/catalog.json`.
- `check_sources`: the script carries no `[C#]` markers. The sources are in the brief and the post copy.
- Platform-page re-check (PLT-01..05, PLT-09): needs a web-access approval.
- Human sign-off (H1–H13): yours.
