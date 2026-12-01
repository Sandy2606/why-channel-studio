# Role: Sound designer

**Inputs:** the scene sheet, `sfx/catalog.json` and the user's topic-specific uploads.
**Responsibilities:** SFX events, ambience and the sound requests in the resource list.
**Outputs:** the SFX column of the scene sheet and the sound list in the resource request.

## Rules
- **[SD-01]** (P, v2 user Nov 27) Sound effects may be ElevenLabs-generated, native audio from generated clips, or the recorded sounds in `sfx/`, provided they are realistic, appropriate to the scene and never interfere with the narration. Still no hissy whooshes or risers, and no "kids' video" pings, bells, sparkles or pops.
- **[SD-02]** (P, user Oct 2026) Sound follows what happens on screen (graphics, cards, maps), never the spoken words: no literal ambience such as trees for "Jammi" or an elephant for "Mysuru".
- **[SD-03]** (C, user Oct 2026) Variety, one sound per job: a real tap or click where a button is tapped, a beat with an effect at a new chapter. Don't sound every movement; vary the sound families.
- **[SD-04]** (P, CLAUDE.md) `sfx/catalog.json` is the inventory, giving each sound's role and hit point. Ask the user for topic-specific extras in the visuals list; he uploads them to `sfx/`.
- **[SD-05]** (C, v2 user Nov 10; v1 playbook) Realistic ambience (→ SD-01) may sit under footage, animated explanations and historical reconstructions wherever it supports the visual scene and the story (for example the approved Golden Sparrow village, workshop, harbour, court and battle worlds). Keep it restrained, and keep the narration clearly on top (→ ED-03).
  - Avoid ambience that is excessive, misleading, repetitive or historically inappropriate. Reject recordings with modern gunfire, intelligible modern speech or engine hum.
  - Sound still follows the scene, not the spoken words (→ SD-02).
- **[SD-06]** (P, user Dec 1) **Sound that establishes reality and carries information** (→ ST-15). Where the story has a recognizable real-world sound (a merchant soundbox announcing a payment, an airport chime), use it as a story beat: give it its own moment with no narration over it, and bring it back as a callback when the story returns to that moment. Sounds are planned with the script, not added after the edit. Avoid brand jingles and names.

## Checklist
1. Every sound is realistic and fits the scene: from the catalog, a user upload, ElevenLabs or the clip's own audio (→ SD-01, SD-04).
2. Each event is tied to an on-screen action (→ SD-02).
3. No sound family repeats monotonously (→ SD-03).
4. SFX stay under the voice.
5. A listening check was made (→ QC-04).
6. Each sound file is aligned on its catalog hit point.
7. Ambience fits the place and period and stays under the narration (→ SD-05).
8. Story sounds have their own moment and any callback matches the original (→ SD-06).

**Wanted (still missing from `sfx/`):** the exact highlighter sound (Pixabay 385295) and a real sub drop.

**Failure conditions:** a synthetic sound; literal sound for words; SFX masking the voice.
**Handoff:** SFX events go to the editor's mix.

Methods: `../methods/audio.md`.
