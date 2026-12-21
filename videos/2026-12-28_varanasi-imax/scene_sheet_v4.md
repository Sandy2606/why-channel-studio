# Varanasi IMAX Short · scene sheet v4 (real footage) · Dec 21 2026

The owner rejected the generated 3D/hybrid visuals on Dec 21. This version uses real trailers, real event footage, real captures and repo effects.

**Unchanged:** script V3 (TE/EN) and the voices (`voice/vo_te.mp3`, `voice/vo_en.mp3`).

**Kept for reference only:** the 3D work in `experiments/`. None of it is used here.

## Picture rules for this video
- **Varanasi 1.43 trailer:** shown at true 1.43 (1080×755 on the phone) whenever the frame shape is the subject. Full-bleed 9:16 only if the 3090×2160 AV1 copy arrives (LAY-05: crops from the 1080p copy would be upscaled).
- **16:9 clips** (RRR, Baahubali, Sinners, Dune, event) run full width on a dark theatre surround. This video is about the shape of the frame, so the surround is a deliberate choice (LAY-01). Film-title kicker above the frame; captions at y=1446.
- **Audio:** every trailer and scene clip is muted. Sound is our narration, `music/` and `sfx/` only. The event crowd roar is the one exception, if it arrives.
- **Label** on any frame we crop for the demo: "డెమో · ఫ్రేమ్ మేమే క్రాప్ చేశాం" / "DEMO · FRAME CROPPED BY US".

## Shot list (TE line times from `voice/line_times.csv`)

**Hook (lines 1–4)**

| Line | TE time (s) | Picture | Source and in-point | Effect |
|---|---|---|---|---|
| 1 | 0.16–5.52 | Mahesh with trishul, then Rajamouli | 01 trailer 2:33–2:36; 07e photo | punch cut, "?" kicker |
| 2 | 5.60–8.96 | TheWrap article header, real capture | `/home/claude/v4/caps/thewrap_header_1000x462.png` (outside git) (shown at native 1000 px) | `paper_slide` |
| 3 | 9.04–13.84 | Quote card: "You can seamlessly blend between the shots" | TheWrap, Feb 6 2026 | quote card, source line |
| 4 | 13.92–18.72 | Quote card: "Why should we make it unnoticeable? Let's make it noticeable" | same article | highlight on "noticeable", `type-slam` feel |

**Demo (lines 5–13)**

| Line | TE time (s) | Picture | Source and in-point | Effect |
|---|---|---|---|---|
| 5 | 18.80–21.68 | Phone frame: the 2.39 band draws in | — | band lines, ratio tag |
| 6–10 | 21.76–39.08 | **DEMO SHOT (pending)**: lone king with sword raised; army outside the 2.39 band; opens on "ఇప్పుడు?" | owner to supply | matte 2.39 → 1.43, `impact_trailer` once |
| 11–13 | 39.12–50.67 | The same shot, two versions (open from the start vs hidden until the sword) | demo shot | `before-after`, question card |

**Explain (lines 14–20)**

| Line | TE time (s) | Picture | Source and in-point | Effect |
|---|---|---|---|---|
| 14 | 50.69–54.76 | Width/height arrows on a real 1.43 frame | 01 trailer 1:06 (Africa) | drawn arrows |
| 15 | 54.80–62.56 | Same frame: 2.39 → 1.90 → 1.43 | 01 trailer 1:06 | `split-flap` numbers, `tick` |
| 16 | 62.64–68.16 | King the same size; "+67%" | demo shot | counter, `sub_knock` |
| 17 | 68.25–72.75 | IMAX channel trailer | 01 trailer 0:21 + channel label (or the owner's phone screenshot of the YouTube page) | label |
| 18 | 73.45–81.39 | Remaster: picture and sound improved | 01 trailer 2:15 | simple overlay |
| 19 | 81.99–89.34 | Not filmed → can't come back | demo shot with top/bottom hatched as "షూట్ చేయలేదు" | `blueprint-draw` |
| 20 | 89.92–94.36 | "FILMED FOR IMAX" card, real | 01 trailer 3:30 | — |

**Proof (lines 21–26)**

| Line | TE time (s) | Picture | Source and in-point | Effect |
|---|---|---|---|---|
| 21 | 94.94–104.94 | Sinners juke joint: fire dance, Sammie with guitar | 05 trailer 0:22–0:31 | frame-opening outline graphic |
| 22 | 105.45–112.20 | Dune: face in a narrow band, then action at full height | 06 trailer 0:00 (Paul), 2:00 (battle) | matte |
| 23 | 112.79–116.07 | Aerial of the event crowd | 02a 0:11 | — |
| 24 | 116.65–124.97 | LED screen: band (2:09), then the whole screen (2:11) | 02a 2:00–2:16 (re-download pending) | — |
| 25 | 125.50–126.26 | Crowd roars | 02a 3:12–3:30 | real crowd audio |
| 26 | 126.78–130.14 | Rajamouli on stage | 02a 0:48–1:00 | — |

**Peak and end (lines 27–31)**

| Line | TE time (s) | Picture | Source and in-point | Effect |
|---|---|---|---|---|
| 27 | 130.67–142.00 | Shivudu lifts the Shivalinga, then RRR animals burst from the truck, then people rise | 03 scene 3:05–3:20; 04 scene 0:32–0:38; 02a crowd 3:30 | music rises |
| 28 | 142.54–149.90 | Mahesh with trishul: 2.39 band opens to 1.43 at the music peak | 01 trailer 2:36–2:48 | matte, `impact_big` |
| 29 | 150.47–152.93 | VARANASI title | 01 trailer 3:03 | — |
| 30 | 153.48–159.45 | Comment ask: Baahubali, RRR, Magadheera frames | 03 / 04 stills | comment card |
| 31 | 160.07–163.73 | Loop to the opening shot | line 1 frame | — |

## Assets (received Dec 21, `varanasi-imax-assets.zip`)
All are studio promotional material used for commentary in short, muted excerpts. Kept outside git, in `/home/claude/assets_in/raw/`.

| # | Clip | Notes |
|---|---|---|
| 01 | IMAX "Official 1.43 Trailer" (youtube.com/watch?v=odDvRxuP2wQ), 1544×1080 | |
| 02a / 02b | T-Series GlobeTrotter event (pCmyiHlHlMc) | 480p and silent. Re-download of 74:30–77:00 at 1080p with audio requested |
| 03 | Baahubali Shivalinga scene (4eC9i4_KFjA), 720p | Hindi audio, muted |
| 04 | Netflix India RRR palace entry (nXQVoJdDdBg) | Avoid shots with the watermark or burned-in subtitles |
| 05 | Sinners IMAX trailer 2 (TXCymXQ0n3s) | |
| 06 | Dune: Part Three final trailer (uJqaGLmZpGo) | |
| 07 | Posters: Rudhra, Kumbha, asteroid, Mandakini | Mandakini is small, so only a small card |
| 07e | Rajamouli photo, Wikimedia CC0 | |
| 07f | Rajamouli photo, CC BY 3.0 (Bollywood Hungama) | Credit if used |
| cap | TheWrap article header | Captured Dec 21 2026 in the cloud browser. Cropped above the photo |
