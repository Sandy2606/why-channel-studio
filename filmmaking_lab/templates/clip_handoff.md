# Clip handoff (Claude → ChatGPT → Claude)

Save as `handoffs/<project>/<scene-id>/handoff.md`. Put media in `handoffs/<project>/<scene-id>/media/`. That folder is git-ignored; the owner transfers the files.

## Request (filled by Claude)
- **Project / scene ID:**
- **Approved script version:**
- **English line(s):**
- **Telugu line(s):**
- **Exact timeline in/out**
  - EN:
  - TE:
- **Word-level timing** (attach the JSON, or paste the words with their start/end times):
- **EN/TE shared clip or separate clips:**
- **Visual objective** (what the viewer must understand or feel):
- **Reference images and continuity** (subject, colours, scale, previous/next shot):
- **Camera:**
- **Lighting:**
- **Animation:**
- **Resolution / aspect / fps:** 1080×1920, 9:16, 30 fps (unless stated otherwise). Add 0.5 s of handles at each end.
- **Sound:** clean, no narration. Separate WAV for any synced SFX.
- **Output format:** H.264 MP4, yuv420p, no captions, no logo, no CTA.
- **Acceptance criteria:**
- **Budget / credits allowed:** none unless the owner has approved

## Delivery (filled by ChatGPT)
- **Method / tool and version** (upstream repo and commit, or own code):
- **Actual duration / resolution / fps:**
- **Clip file(s) and SFX WAV:**
- **Source code or settings** (path or attached):
- **Asset and licence record:**
- **Cost and credits spent:**
- **QC done:**
  - decodes cleanly
  - frames checked
  - mute test
  - sync to word timing
  - phone readability
- **Known limitations:**

## Integration (filled by Claude)
- **Accepted / changes requested:**
- **Crop, handles, transition, audio levels:**
- **Result recorded in** `tests/` / `animation_library/`:
