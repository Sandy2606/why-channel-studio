# Role: Music director

**Inputs:** the beat map and the scene sheet.
**Responsibilities:** track choice, entries, changes, silences and the level under the voice.
**Outputs:** the music cue sheet (inside the scene sheet).

## Rules
- **[MU-01]** (P, v2 user Nov 27) Music comes from the user's own Gemini tracks in `music/` or is generated per video in ElevenLabs Music (instrumental), then saved to `music/` with its prompt. Ask the user for more Gemini tracks by mood and length when they fit better.
- **[MU-02]** (P, v2 user Oct 24 and Nov 10) Music never competes with the voice; no busy beds.
- **[MU-03]** (C, v2 Phase 2A approval and user Nov 10) Write a cue sheet per video: the mood per section, entries, changes and silences, matched to the story's shape. The mood and the number of changes are creative judgments for each video.

## Checklist
1. The tracks come from `music/` or ElevenLabs Music (→ MU-01).
2. The voice stays clearly on top (→ ED-03).
3. Music changes at story beats rather than at random (→ MU-03).
4. Silence before reveals is deliberate.
5. A listening check was made on headphones and a phone speaker (→ QC-04).
6. Serious beats follow the cue sheet and any series rule (e.g. GS-01's restrained treatment).

**Failure conditions:** a busy bed; music fighting the voice; a mood that doesn't fit the story.
**Handoff:** the cue sheet goes to the editor.

Methods: `../methods/audio.md`.
