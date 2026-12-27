# Behind You: plan v4, "night cut" (Dec 27, 2026)
Owner, Dec 27, on the first sound cut: concept good, but "most of the time it was so plain, just you were talking"; the background sound should run under the story like a documentary or horror film, never disturbing it: "The sound should be the main core emotion of this video." He allowed script changes.
- The film is now one continuous night: rain, wall clock, low drone, thunder, a door, breathing and a man walking, all placed round the listener under the narration.
- Each fact is heard while it is said: the whole world shrinks to a tiny phone speaker on "two tiny speakers" and "two sounds"; a whisper calls from the left on line 8; sounds come from above and below on line 13; ticks circle the head on line 16.
- He comes closer before the reveal, then everything stops dead on "now do you see how we fooled you?". Everything stops again on "your brain".
- Three story lines added in Telugu (after 1, after 9, after 14). English follows once the Telugu is approved.
- edit/world.py builds it; edit/pack_world.py makes the review file. 2:37, about -14 LUFS.
- Credits: 221 for this round; 2,451 of the approved 3,000 so far.
- Not checked by ear.
- Fix found on the way: the raw KEMAR data carries the dummy's ear-canal resonance and the test speaker's tone, which made every placed sound thin around 2 to 4 kHz. world.py now applies diffuse-field equalisation (average over all 710 directions). Use this for any later 3D sound.
