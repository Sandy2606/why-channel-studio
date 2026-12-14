# WHY? Filmmaking Lab

A separate, optional library of experimental filmmaking techniques shared by Claude and ChatGPT.
It was set up on 2026-12-14 at the owner's request, from `WHY_Filmmaking_Lab.zip` (prepared by ChatGPT).

**This folder is not part of the production rules.**
- It changes nothing in `playbook/`, `setup.sh`, `pipeline/`, `CLAUDE.md`, the approval gates or any video project.
- Nothing here is compulsory. A technique moves into the playbook only with the owner's explicit approval (WF-05).

## Layout

| Folder | What it holds |
|---|---|
| `catalog/` | `repos.tsv` (pinned commits and licences), `clone.sh`, `CATALOG.md` (capabilities, licence checks, verification status), the original package README |
| `repositories/` | How the external repositories are fetched. They are cloned at pinned commits by script, not stored in Git. |
| `animation_library/` | Reusable techniques that have worked, each with its source, settings, licence and limits |
| `tests/` | Every experiment, successful or not, with the result and why |
| `templates/` | `scene_evaluation.md` (per-scene technique check) and `clip_handoff.md` (Claude ↔ ChatGPT) |
| `handoffs/` | One folder per project and scene exchanged between Claude and ChatGPT |
| `compute/` | Where renders can run (cloud workspace, laptop, Google Colab Pro), connection options, guardrails and the queued benchmarks |

## Get the external repositories (Claude or ChatGPT, any session)
```bash
git clone https://github.com/Sandy2606/why-channel-studio.git   # or pull
bash why-channel-studio/filmmaking_lab/catalog/clone.sh /home/claude/external/filmmaking
```
- The script fetches each repository at the exact commit in `catalog/repos.tsv`, checks the commit and **installs and runs nothing**. Git hooks are disabled during the fetch.
- Clone outside the studio repository (the path above). `filmmaking_lab/external/` is git-ignored in case someone clones inside.
- About 1.1 GB in total. Reading a repository is safe. Installing its dependencies or running its code needs a review first (see `repositories/README.md`).

## When this lab is used
After the owner approves a final script, while the scene sheet is being written (WF-01):
1. Read `catalog/CATALOG.md`, `animation_library/` and `tests/` (what worked, what failed, the limits).
2. For each scene, fill `templates/scene_evaluation.md`. Consider a lab technique only where it clearly improves the scene in one of these areas:
   - storytelling and retention
   - realism
   - scientific or mechanical accuracy
   - continuous camera
   - physics
   - continuity
   - lighting and materials
   - motion graphics and transitions
   - sound sync
   - render efficiency
   - ElevenLabs credit use

   **Don't use a technique just because it is available.**

   Optional: where three or more shots share a place, consider one reusable world for them (`animation_library/cpp-3d-styles/reusable_worlds.md`). Guidance, not a rule.
3. For each selected technique, record in the scene sheet: the technique, who produces it (Claude or ChatGPT), the expected gain, cost and time. The existing approval gates apply unchanged.
4. Producers:
   - **Claude** produces a scene directly when it can do it well here, after approval.
   - **ChatGPT** produces a scene when it would do better, or when the scene needs an experiment. In that case, Claude prepares `templates/clip_handoff.md` in `handoffs/<project>/<scene-id>/`. The owner passes it to ChatGPT and returns the clips.
5. Claude always keeps responsibility for the final narration sync, captions, editing, music, branding, CTA and QC.

## Recording results
- **Success.** Add an entry to `animation_library/`: source code (or a pinned upstream path), settings, dependencies, an example render or link, how to integrate it, the licence and its limits.
- **Failure.** Add an entry to `tests/` saying what was tried and why it failed.

## Safety, licences and cost
- Never commit API keys, credentials, `node_modules`, virtual environments, caches or large renders.
  - Keep clips under about 20 MB in Git.
  - Larger media goes in `handoffs/**/media/`, which is git-ignored and transferred by the owner.
- A repository's code licence does not cover every bundled asset. Check fonts, music, footage and images one by one before using them in a monetised video (see `catalog/CATALOG.md`).
- No ElevenLabs credits or paid APIs without the normal approval. Prefer free, local rendering when the quality is comparable.
