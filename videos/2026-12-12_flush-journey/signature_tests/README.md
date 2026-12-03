# Signature tests (Dec 3, 2026)

Two 8-second sequences for review. **Not final.** No narration and no rules changed.

| File | What |
|---|---|
| `NYC_ferry_above_wastewater_below.mp4` | 8.0 s. Veo 3.1 1080p plate (ferry moving, clean underwater) + hand-cut hull sprite tracked to the ferry (OpenCV template match) + code bubble wake. Sound: 4 layers, ferry panned L→R, conduit rumble rises as the eye goes down. |
| `HYD_the_moment_everything_goes_silent.mp4` | 8.46 s. Veo 3.1 aeration (1.8 s) → Veo 3.1 shutdown (blowers off at 1.79 s, bubbles stop, foam spreads) → code-built settling: a descending sludge/clear-water interface composited from Veo frames (time-compressed, labelled). Sound: roar → relay clunk + spin-down → near-silence → morning birds. |

Frames: `frames/` (start/end/mid stills; `nyc_start.png` = underwater band shifted by hand so the hull sits under the ferry).
Scripts: `scripts/compose_nyc.py`, `scripts/compose_hyd.py` (inputs were the downloaded Veo clips and SFX).
ElevenLabs flow: "Flush journey · signature sequences (NYC ferry / HYD silence)".

Credits used: 55,908 (account usage before/after). Videos 48,480 (Veo 3.1 1080p, 6 clips, 2 of them rejected); images 6,976 (1,732 of them wasted on a 16:9 default); SFX 452.
Measured rates: Veo 3.1 1080p ≈ 1,212 cr/s; Seedance 2.5 1080p ≈ 7,500 cr/s and 720p ≈ 3,360 cr/s (estimates only, not used); gpt-image 2.6 2K ≈ 275/image; gpt-image 2.5 edit 2K ≈ 518/image; SFX v3 ≈ 3.3 cr/s.
