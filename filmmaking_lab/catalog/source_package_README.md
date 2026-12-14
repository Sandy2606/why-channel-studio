# WHY? Filmmaking Lab

Owner-directed independent experimental clip library, 2026-12-14. Not part of the production rules. No changes to existing playbook, setup.sh, or approved pipeline.

## ChatGPT → Claude workflow
1. Claude and the owner finish the English/Telugu script and approve it.
2. At scene-sheet time, ChatGPT reads this catalog and the relevant upstream documentation, identifies scenes where a specialist technique improves clarity, realism or continuity, and proposes scene IDs, treatment, duration and costs. Do not force tools into scenes.
3. Once scene treatment and resources are approved, ChatGPT renders independent clips when its environment permits. Use the approved narration timestamps and continuity references. Do not change the locked script or spend credits without approval.
4. Deliver individual clips, a preview, source code, timing metadata, licenses and QC notes. Claude uses the accepted clips in the normal video assembly and handles voice, captions, branding, CTA and final QC. Owner transfers accessible files.
5. Record successes and limitations here as experimental evidence, not production rules. Update pinned catalog only after review.

## Catalog
See `catalog/repos.tsv` for eight pinned upstream commits and license metadata. Actual clone/install not verified. `catalog/clone.sh` fetches pinned versions on a networked computer; it installs nothing. Run from an isolated workspace, inspect all source/dependencies before execution, keep secrets and paid API access out, and check individual asset licenses. Do not commit nested .git directories or large rendered files accidentally.

| Tool | Best fit |
|---|---|
| make-the-film | Custom cinematic rendering and synchronized procedural sound |
| every-frame-is-code | WebGL, Three.js, shader and physical sequences |
| motion-skills | Agent recipes for explainers and motion design |
| motion-pack | Deterministic effects and beat-synced motion |
| hyperframes | HTML-based motion and compositing |
| motion-canvas | Continuous diagrams and technical process animations |
| manim | Scientific and mathematical visualization |
| givemotion | HTML-to-video with preview and frame checks |

## Handoff
Use `templates/clip_handoff.md`. Target clean vertical MP4 at 1080x1920 and project-matched fps, separate WAV if needed, no burned captions or branding unless specifically requested. English and Telugu timing may differ; share clips only where timing is compatible. Include actual dimensions, duration, limitations, and verification. Prefer an accessible artifact store or local transfer for large clips, and store references/source in Git. Confirm the recipient can open the file.

`tests/pressure-cooker/` contains the existing experimental renderer and draft video. This is not a production-ready asset: 2.5D procedural sample with synthesized audio, no approved narration, no verified full upstream clone. No additional rendering or paid generation occurred for this folder.
