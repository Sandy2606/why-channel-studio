# Copy Raju v2 (Dec 27, 2026): awaiting approval
Full review, scripts, sound and render plan: https://claude.ai/artifact/JJandngvEm8eF7HsMbZCn5 (v1) and the "Copy Raju v2" doc. Scripts: script_te_v2.txt, script_en_v2.txt.
- Recommended look: 3D paper world (Blender 5.3 `bpy`, Cycles CPU). `look/v2/kit.py` kit, `shop3d.py`, `more3d.py raju|tilt|light <width> <spp>`. `pip install bpy OpenEXR`.
- Engraved test: `shop3d.py 720 24 x` then `engrave.py`. Use only for the entry into the note (line 2).
- Measured on 2 cores: 1080x1920, 16-20 spp: 62-87 s a frame; 720x1280, 12 spp: 23 s.
- Render plan (estimate 6-8 h): 12 poses/s, static plates once, only moving regions re-rendered.
- Opening clue: faint hard-edged mark on the lift, then tilt in front light; the thread stays green.
- 0 credits spent. Limit proposed: 2,400.
