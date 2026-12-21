# Varanasi IMAX Short: production brief (EN + TE)

Rules: main `e9922f4` and later. Scripts locked at v3 (`script_en_v3.txt`, `script_te_v3.txt`, with the Dec 21 corrections). Script docs: v3 https://claude.ai/artifact/AyAmSJMN3xSQatJCwmQ494. Scene sheet: `scene_sheet.md`.

## Decisions log
| Date | Decision | Scope |
|---|---|---|
| Dec 21, 02:27 | V3 approved for zero-credit visual development | this video |
| Dec 21, 09:48 | Rebuild B1/B2 first, then Test B; no credits for visuals; keep the C++ engine; no global changes | this video |
| Dec 21, 10:15 | User: generate the voices now that the script is final | this video |

## Voice (WF-01 step 5)
- Generated Dec 21, 2026: eleven_v4, one take per half per language (lines 1–16, 17–31). Sandeep English and Sandeep Telugu clones. **2,537 credits** (EN 578 + 705.5, TE 533 + 720.5). Exact text sent: `voice/tts_prompts.json`. Library: tag `varanasi_short`.
- Joined takes: `voice/vo_en.mp3` (153.0 s raw), `voice/vo_te.mp3` (163.8 s raw). Voice edit (ED-01) not done yet.
- Check: EN faster-whisper small.en (`voice/words_en.json`): every word present, no skipped or repeated lines; only spelling differences (Rajamouli, TheWrap, Bheem), plus "wide band" heard as "white band" at about 117 s: listen before the edit. TE te_med (`voice/chunks_te.json`): every line present, no skipped or repeated lines; differences are word splits and model spellings; listen to ద ర్యాప్‌కి (line 2) and మ్యూజిక్ (lines 27–28).

## Visual tests (zero credit)
- Key stills A1–D2 (Dec 21). B1/B2 rebuilt (pass 2): `stills/B1_v2.png`, `B2_v2.png`, old-vs-new sheets, `B_true_ratio_reference.png`.
- Visible sizes. Cinematic (enlarged illustration, 72% of the frame width): B1 1080×628 (1.72:1), B2 1080×1049 (1.03:1). True ratios at 1080 width: 2.39 → 1080×452, 1.90 → 1080×568, 1.43 → 1080×755.
- Concealment: in the 2.39 band, renders with and without the army differ by at most 0.039 (bounce light), both at the locked camera and at the start of the push-in.
- Test B (`tests/test_B_reveal.mp4`, 10 s): push-in stops at 2.0 s; sword 3.0–4.0 s; pause 5.5–6.0 s; frame opens 6.0–6.9 s with the camera locked; army raises weapons 6.7–8.5 s; hold. Temporary library sounds; still needed from the user: war cry of thousands, sword ring.
- Review package (Dec 21, 11:04 request): doc https://claude.ai/artifact/7fGK95GykDC2H5pja5d1Qc ; sheet `stills/review_sheet_first_vs_latest.png`; line times `voice/line_times.csv` (edit/line_times.py).
