# Production brief: Kailasa, Ellora · "Where do you begin, when the temple is inside a mountain?"
Standalone Short, EN + TE. Slot: Wednesday Dec 30, 2026 (proposed; FMT-02). Status: **script v2, waiting for the owner's approval (WF-01 step 4).** No voices or paid visuals yet.

## Decisions
| Date | Decision (owner) | Scope |
|---|---|---|
| Dec 22 | Topic approved: Kailasa, the viewer is the sculptor | this video |
| Dec 22 | Take the best of ChatGPT's v1 review; add myths and quick facts; complete story | this video |
| Dec 22 | Visuals follow real footage from the start; easiest route; owner makes Gemini/Flow clips | this video |

## Proposed visual method (awaiting approval)
One real photo (Photo A) edited by Gemini into earlier stages; Flow animates between them with a locked camera. No C++ world for this film. First test: picture A2 only.
Photo A: "Top view of the Cave no 16 alias Kaliash Temple ... 01.jpg", Amitabha Gupta, Wikimedia Commons, CC BY 4.0, cropped to 9:16 (`Kailasa_Photo_A_real.jpg`, 1440x2560).

## Files
- `build_v2.py` (lines and timing), `script_te_v2.txt`, `script_en_v2.txt`; `v1/` = superseded.
- Full audiovisual script, checklist, requests, clip list, pictures, facts: https://claude.ai/artifact/RpSJzjFLLBpWGThkALQxmv (v1: https://claude.ai/artifact/6DBWwELosXwjsGKxFdNqXE)

## Facts
Dhavalikar 1983 read directly on Dec 22, 2026 (archive.org full text): trenches, planning as one whole, spire first, no scaffolding, 1.5-2 million cubic feet, 10-12 years (his "hypothetical" estimate), Parthenon comparison, Rang Mahal, Cave 30 unfinished, Baroda plate.
Left out: Aurangzeb's 1,000 men (no period record found), 2 or 4 lakh tonnes, 18 years, lasers.


## Status, Dec 22 2026 (v3 final script; supersedes the v2 status above)
- Owner: "take just which you think important and think will work, just give me the best output". Script v3 = `edit/lines.py`; film = `edit/film.py`; voice edit = `edit/prep.py`; covers and `Kailasa_Post_Copy.md` ready.
- BLOCKED: ElevenLabs refuses every generation on its side ("Query rejected by admin query settings", code 411). Usage still 852 credits, nothing charged. Flow `NBTMgTa8qPbde0Jzl4CT`, run ONE take each: TE `G13VTns1IDnMtq8BNmM5`, `Q6lmDDY641RTijFamXvO`; EN `PygfW0qwPkwdOa5orPUP`, `sJkZheuOImoPgmFyZdY4` (about 2,100 credits). Save as `voice/raw_te_1.mp3`, `raw_te_2.mp3`, `raw_en_1.mp3`, `raw_en_2.mp3`, then `prep.py`, then `film.py` for TE/EN x YT/IG.
- Owner's second photo set (12 pictures): not used. Several are agency stock or carry another owner's logo (iStock, Adobe Stock, Maharashtra Tourism), the rest have no source or look AI-made. Same views taken from Unsplash instead (Zoshua Colah): real bridge (line 13), victory pillar (14, 25), plaster on the wall (18).
- Commons `Cave 30` second photo is mislabelled (shows Cave 16); only the correct one is used.

## Status, Dec 22 2026, evening (final film; supersedes the BLOCKED note)
- ElevenLabs works again: four takes, 2,253 credits. Voices match the script (word times from the engine).
- Rebuilt on one locked camera: the owner's hill and trench pictures plus four Gemini clips, all pixel-aligned with the real photo. Clip parts not used: a wrong spire (n3 after 3.8 s), scaffolding (n2 after 5.8 s), a modern building on the far plain (covered with haze in the past scenes).
- Cave 30: the owner's new photo, which shows finished carving above raw chiselled rock. Its author and licence still have to be copied from its Commons page into the post copy.
- QC: -14.2 LUFS, peaks -2.4 / -2.6 dBFS, 0 dark frames, last frame matches the first, English words re-transcribed and correct. Not done: listening by ear.
