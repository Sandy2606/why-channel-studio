# UPI Short · QC report (v3.1, Dec 1, 2026)

Exports: `WHY_UPI_EN_YT/IG.mp4` 122.93 s, `WHY_UPI_TE_YT/IG.mp4` 135.43 s (1080×1920, 30 fps, h264/aac). Covers `cover_UPI_EN/TE.jpg` (kept out of the repo: Ravi likeness).

## Automated
| Check | Result |
|---|---|
| qc_video EN YT | PASS: dimensions, duration < 3:00, no black frames, no freezes, −13.7 LUFS, −2.5 dBTP, no dropouts, no decode errors. REVIEW sharpness on soft-focus footage frames (known false positive) |
| qc_video TE YT | First pass flagged a 3 s camera hold at the twist (77.3–80.3 s) → fixed (camera keeps moving until "haven't paid"), re-exported. Re-run: PASS, no freezes, −13.9 LUFS, −3.8 dBTP (EN re-run also PASS) |
| check_exports | PASS: 4 files, bodies identical across platforms, audio in sync, endings differ by design |
| check_copy | PASS (REVIEW: provisional IG caption / YT title / tag limits; PUB-07 human review NOT PERFORMED) |
| Soundbox moment | Narration-free window measured: box ≈ −16 dB RMS vs narration −13.4; the gap before it is street ambience only (≈ −35 dB). Same take plays both times (SD-06) |

## Visual review (frame sheets, both languages)
- Opening: scan → PIN → soundbox alone → invitation → REWIND tag → timer 0.00 → Reveal Lens into the phone at the hand (no prolonged freeze: 0.3× slow motion with a slow push).
- Journey: one continuous ₹15 request; timer ILLUSTRATIVE · SLOWED DOWN runs 0 → 2.00 and hits 2.00 on the soundbox callback; green tick visible on the phone (phone chip moved above it after review).
- Callback: clip B with the same soundbox take, timer 2.00, account chips −₹15 / +₹15.
- Twist: RAVI → SELLER · DONE ✓ vs BANK → BANK · NOT YET; IOU ₹15.
- Netting example: ₹15 token at "fifteen", ₹10 at "ten", strike-through at "They don't send both", "₹15 − ₹10" at "difference", ₹5 only at "five" (checked EN and TE word by word: TE పదిహేను 88.5 s, పది 94.8, రెండూ 96.1, తేడా 97.3, ఐదు 97.6). Labelled SIMPLIFIED EXAMPLE · HYPOTHETICAL AMOUNTS.
- Hundreds of banks → NPCI nets → lit RBI building with settlement accounts (−₹5 / +₹5, SIMPLIFIED); no old timer in the twist.
- Scale: NPCI November 2026 card over the busy network; lens out to Ravi; green tick on "little green tick"; closing line + CTA.
- Safe areas: every chip auto-fits (overlay.js); ledger, account and stats cards sit above the caption band (y < 1400). Telugu glyphs checked (no ≈ in Telugu; "దాదాపు").

## Known limits
- The TE word timings are pause-anchored (Whisper can't read Telugu); visual cues were checked against the frames.
- Length came out longer than estimated (EN 2:03, TE 2:15), within FMT-01.
- NOT PERFORMED: a human listening pass on the final mix (QC-04) — please listen once on a phone before publishing.

## Credits
13,938 (image 433, voices v2 2,597, clips 10,908) + 1,763 (v3 voices 1,740, TE soundbox retake 23) = **15,701 of 16,000** (299 left). No new footage.
