# Copy Raju v2 (Dec 27, 2026): awaiting approval
Full review, scripts, sound and render plan: https://claude.ai/artifact/JJandngvEm8eF7HsMbZCn5 (v1) and the "Copy Raju v2" doc. Scripts: script_te_v2.txt, script_en_v2.txt.
- Recommended look: 3D paper world (Blender 5.3 `bpy`, Cycles CPU). `look/v2/kit.py` kit, `shop3d.py`, `more3d.py raju|tilt|light <width> <spp>`. `pip install bpy OpenEXR`.
- Engraved test: `shop3d.py 720 24 x` then `engrave.py`. Use only for the entry into the note (line 2).
- Measured on 2 cores: 1080x1920, 16-20 spp: 62-87 s a frame; 720x1280, 12 spp: 23 s.
- Render plan (estimate 6-8 h): 12 poses/s, static plates once, only moving regions re-rendered.
- Opening clue: faint hard-edged mark on the lift, then tilt in front light; the thread stays green.
- 0 credits spent. Limit proposed: 2,400.

## Opening delivered for review (Dec 27, 2026): Telugu, lines 1-3, 25.6 s
- Approved by the user: script v2, 3D paper look, up to 2,400 credits ("free hand").
- Run from the video folder: film/voice.py te, film/shots.py te <shop1|shop2|bank|desk|opp|raju>, film/sound.py te yt <end>, film/comp.py te yt video <end>, film/mux.sh. Needs bpy, OpenEXR, soundfile and FluidR3 samples in /tmp/sf.
- Measured: 124 poses, 23-29 s each (moving poses at 75% size, held poses full size); 53 min. Rest of the film: about 560 poses, about 4 h (estimate).
- Credits: Telugu voice 1,057, two sounds 16; 1,073 of 2,400.
- Second half of the voice has no word times from ElevenLabs yet: fetch again or align before the scenes for lines 10-18.
