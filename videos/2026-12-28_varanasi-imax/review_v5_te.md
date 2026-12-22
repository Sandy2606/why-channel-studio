# Varanasi IMAX Short v5: Telugu review (Dec 21 2026)

Baseline: v4 at `8a8a848`, which stays as it is (`edit_v4/`, `script_*_v4`, `voice/v4`). v5 lives in `edit_v5/`, `script_*_v5.txt` and `voice/v5/`.

Outputs, not published:
- `Varanasi_IMAX_TE_YT_v5.mp4`: 2:53.1, 1080×1920, 24 fps, −14.0 LUFS, true peak −1.7 dBTP.
- `Varanasi_IMAX_TE_IG_v5_clean.mp4`: the same picture. Voice, effects and ambience only, no music. −14.0 LUFS.

No credits spent. No new voices, images, AI video or paid assets.

## What changed

| Section | v4 | v5 |
|---|---|---|
| Script | 32 lines, tempo 1.042 | Lines 9, 11, 29, 30 and 32 removed: no like line, no "ఇదంతా మొదలైంది…" loop line, no extra ending. Line 18 trimmed. Natural speed, no tempo change. Breaths added after the reveal (1.55 s), after the LED line (1.35 s), and before and after the payoff. |
| Opening, 0:00–0:19 | Long static portrait | Rudhra poster → Mahesh glimpse → Hyderabad overhead crowd → Rajamouli speaking (event video) → TheWrap article → Rajamouli again. Only the essential quote is shown: "Let's make it **noticeable**." |
| First reveal, 0:19–0:45 | Empty placeholder frame | The trishul shot in our 2.39 crop, then one continuous charge shot. Hooves, wind and a low boom build up. Music drops 0.45 s before "IMAX". The frame opens on ఐమ్యాక్స్ with the trailer impact. 2.4 s with no text of any kind; captions stay off until line 10 (3.3 s). Then thin dashed 2.39 lines and corner marks on the two spire tops. |
| Director test | A and B used different moments | A and B play the same interval (trailer 2:52.2) at the same width. A is open from the start; B opens on దూసుకొచ్చే. Then a synced stacked A/B. |
| Ratio graphics | 1:02.8 label collision | A different real shot (the battle at 1:58). Each label appears above the frame only after its matte settles. |
| +67% | Below the frame | "+67%" with the note "same width, 2.39:1 vs 1.43:1". |
| Remaster | Rudhra frame repeated | River aerial, Africa wide, then the Rudhra frame with hatched bands, "రికార్డ్ చేయకపోతే?" and the label **ఊహాత్మక ఉదాహరణ**. |
| Sinners | An outline that looked like real footage | Labelled **"ఉదాహరణ గ్రాఫిక్ · IMAX ఫ్రేమ్ సైజు, సినిమా ఫుటేజ్ కాదు"**. |
| Dune | Small | The face shot in a 2.39 band, then the action shot at native 1080×872. |
| Hyderabad | Nested borders and mic speech | 1080p overhead crowd, the 1080p LED stage (square), the real LED band→full moment (480p, the only source), a 1080p crowd shot, and Rajamouli on stage. No crowd audio (see below). |
| Baahubali/RRR | RRR barely shown | Strain → lingam rising against the sky → wide complete lift → Bheem with the leopard (square) → cage tower with the animals leaping (square, 2.8 s including the breath) → animals pouring in → low angle on the lift ("కెమెరా పైకి లేచింది") → people standing at the event. The music rises on "మ్యూజిక్ పెరిగింది". |
| Payoff | Music peak about 10 s early | LED stage → crowd → Mahesh close-up in 2.39, labelled **ఊహాత్మక ఉదాహరణ**. Music drops 0.4 s before ఒక్కసారిగా. On the word, the frame opens with impact_big and the track's surge (file 2:23) lands on the same frame. 4.4 s with no captions or graphics. |
| Ending | Like button, emoji, extra endings, loop line | One comment question over Baahubali, the RRR cage tower and Magadheera, then the WHY? Telugu logo. Nothing spoken after it. |

## Typography

See `edit_v5/typography_v4_vs_v5.jpg`.

| | v4 | v5 |
|---|---|---|
| Captions | Black weight, amber word-by-word | Noto Sans Telugu SemiBold 84 px, warm white #F4EEE2 with a thin outline and soft shadow. Phrases, at most 2 lines. Gold only on one key word per block. |
| Labels | Bold chips | Medium 36 px with a short gold rule, always above the picture's top-left. Ratio tags in Inter SemiBold, gold, top-right. |
| Emojis and buttons | Yes | None |

## Audio

The music sits about 23.5 LU below the voice under narration (median of 3 s short-term loudness). v4 was about 16 LU below, so v5 is roughly 7 dB lower. The v4 figure is estimated from its settings (−11 dB bed plus sidechain), because v4 has no stems to measure. Voice, music, effects and ambience are separate stems with their own automation:
- curiosity: low
- anticipation: hooves, wind and boom, music down
- first reveal: silence, then impact, then music up during the pause
- technical: low
- Hyderabad: drop, then boom and music up on the LED full screen
- nostalgia: rise on "మ్యూజిక్ పెరిగింది"
- climax: drop, then the peak on Mahesh

Linear loudness normalisation keeps the peak (v4's single-pass loudnorm flattened it).

## Rights status

- **Film, trailer and event footage is not cleared.**
  - Footage: the Varanasi IMAX trailer, the Rudhra poster, the Hyderabad Globetrotter event videos, Baahubali, RRR (Netflix clip), Sinners, Dune: Part Three, Magadheera.
  - What we do: we label every source and use the footage for commentary.
  - The risk: YouTube blocks a Short that is **longer than 1 minute and has any active Content ID claim**, worldwide (support.google.com/youtube/answer/15424877). This Short is 2:53 and uses studio footage, so a claim, and with it a global block, is a real risk.
  - Options: (1) publish as a regular horizontal or long YouTube video; (2) cut a Short under 60 s; (3) accept the risk.
- **Music (YouTube):** "Before the World Wakes", from the owner's own Gemini tracks (MU-01). No claim is expected.
- **Music (Instagram):** none in the clean master. Add a track only from Instagram's own library (cue sheet: `edit_v5/ig_music_cues_te.md`). Never embed uncleared film music.
- **Sound effects:** Mixkit Free Licence (impacts, boom, knock, tick, paper). Horse gallop: Pixabay. Wind: repo catalogue.
- **Crowd audio:** none used. The event recordings have speech throughout; every loud window measured as periodic, meaning speech, including the 3:10–3:14 window v4 used. No clean crowd reaction exists in the files we have.
- **Fonts:** Noto Sans Telugu and Inter (OFL).
- **TheWrap:** a capture of the article header for commentary. The article photo of Rajamouli is cropped out.

## Remaining defects

1. The LED band→full moment exists only in the 480p clip, so it is shown at native 854×480 (LAY-05).
2. No IMAX-camera BTS footage, no TheWrap video interview, and no real Sinners expansion clip (so the Sinners moment is an illustration).
3. The wide charge shot lasts only 9.8 s, so line 10 holds on a frame for 6.7 s while the spires are marked.
4. The 1080p sources cap the full-bleed vertical size: most shots are 1080×755 or 1080×1080. The 4K trailer would allow taller crops.
5. The crowd shot under "జనం అరిచారు" is from the same launch, but we can't confirm it is the reaction to the LED moment. The label says only "వారణాసి లాంచ్ · హైదరాబాద్".
6. The English version is not built yet. It waits for Telugu approval and will get its own timing.

## Exceptions for this video only (from the v5 brief, not changes to global rules)

- **LAY-02:** gold on key words instead of amber word-by-word, and SemiBold instead of Black. The 84 px size and y≈1446 placement are kept. Labels are 36 px, not ≥52 px cards.
- **LAY-01:** the demonstration keeps exact ratios on a dark surround.
