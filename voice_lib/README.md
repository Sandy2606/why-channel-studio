# Voice line library (ElevenLabs clones only)
- `index.json`: one entry per generated line — lang, exact text, file, voice, model, source video, tag (`cta` = reusable ending lines).
- Before any ElevenLabs generation: normalise each script line (trim, collapse spaces) and look it up by exact text + lang. Reuse matches; generate only the rest.
- Reuse at **whole sentence / phrase level only** — never splice single words (intonation sounds stitched).
- Generate per line (same credit cost) so every line is saved as its own clip; add new lines to the index after each video.
- Only clone voices (Sandeep English / Sandeep Telugu) go here, never the user's own recordings (tone differs).

## Diwali Long (Nov 1 2026), tag `diwali_long`
162 clips (81 EN + 81 TE), one per script line, two speakers: ANNA (Sandeep clones) and CHELLI (Sowmya clones, subtle tags).
Extra fields: `speaker`, `line` (script line number), `delivery` (tag used), `dur` (seconds).
Reuse in the Diwali Shorts: filter `index.json` by `tag == "diwali_long"` and `line`. Line→file map: `videos/2026-11-01_long_diwali_explained/voice_takes.json`.

## Delhi Rain film (Nov 12 2026), tag `delhirain_film`
148 clips (74 EN + 74 TE), one take per script line, narrator only (Sandeep clones), eleven_v4.
Extra fields: `speaker`, `line` (film script line number in `videos/2026-11-15_long_delhi_make_it_rain/production_brief.md`), `delivery` (light tag used, if any), `dur`, `tts_prompt` (exact text sent, with numbers spelled out).
Reuse in the six Delhi Rain Shorts: filter by `tag == "delhirain_film"` and `line`, per the film-to-Short reuse matrix in the brief.
- **EN 6.0 retake (Nov 12, user-approved):** take 1 said "Dehi". Take 2 (`active: true`, `take: 2`) is the one to use; take 1 stays in the library with `active: false` and a SUPERSEDED note. When two entries share the same text, use the one with `active: true`.

## Microwave Short (Dec 2 2026), tag `microwave_short`
20 clips (10 EN + 10 TE), narrator only, one take per line, eleven_v4. `line` = script v2.1 line in `videos/2026-12-02_microwave/production_brief.md`; `tts_prompt` has numbers spelled out.

## Elevator Short (Dec 5 2026), tag `elevator_short`
20 clips (10 EN + 10 TE), narrator only, one take per line, eleven_v4. `line` = script v2.1 line in `videos/2026-12-05_elevator/production_brief.md`.

## Flush Journey (Dec 2026), tag `flush_journey`
38 clips (19 EN + 19 TE), narrator only, one take per line, eleven_v4. `line` = locked script line in `videos/2026-12-12_flush-journey/` (EN line 16 is the revised "And finally, the treated water flows into the East River."). `tts_prompt` has numbers spelled out. 2,085 credits.

## Flush Journey treatment revision (Dec 3 2026), tag `flush_journey_v2`
29 clips (13 TE + 16 EN), one take each, eleven_v4, 2,347 credits. `line` keys: te_pump, te_n01–te_n12, en_pump, en_e01–en_e15 (texts in the entries). en_e14 replaces `flush_journey` EN line 17 (that take said "the system"; marked `active: false`).

## Hampi Short (Dec 14 2026), tag `hampi_short`
3 clips, narrator only, eleven_v4, one take per language for the whole script (exact text in `videos/2026-12-21_hampi/edit/lines.py`).
EN `line: ALL` (888 credits). TE `line: ALL` (915 credits) stops mid-beat 15 at 123.7 s, so use it up to 118.995 s and then the TE beat-15 pickup (`line: 15`, 65 credits). Splice and voice-edit timings: `videos/2026-12-21_hampi/edit/te_splice.json`, `beats.json`.

## Varanasi IMAX Short (Dec 21 2026), tag `varanasi_short`
4 clips, narrator only, eleven_v4, one take per half per language (`line: 1-16` and `17-31` of the locked v3 scripts in `videos/2026-12-28_varanasi-imax/`). `tts_prompt` is the exact text sent (numbers spelled out; in Telugu IMAX/VFX/LED/RRR written as spoken: ఐమ్యాక్స్, వీఎఫ్ఎక్స్, ఎల్ఈడీ, ఆర్ఆర్ఆర్; mild ST-08 tags on lines 1, 5, 10, 27, 31). 2,537 credits. Raw lengths: EN 67.4 + 85.6 s, TE 68.1 + 95.7 s.

## Film leak Short (Dec 24 2026), tag `film_leak_short`
4 clips, narrator only, eleven_v4, two takes per language. TE take 1 (`line: 1-21`) stops partway through line 21; take 2 (`21-25`) completes it. TE 1,379 credits, EN 1,211. Phrase timings: `videos/2027-01-02_film-leak/edit/chunks*.json`.
