# Animation library

Reusable techniques that have **worked in a real test**. The library is empty until the first one passes.

One folder per technique: `animation_library/<technique-slug>/`. Each holds:
- `README.md`:
  - what it does and which scenes it suits;
  - producer (Claude or ChatGPT) and tool versions (upstream repo and commit, or our own code);
  - dependencies and install steps;
  - how to integrate it with our editors (resolution, fps, handles, alpha or not, audio);
  - render time and cost measured on a real run;
  - licence of the code and of every asset used;
  - limitations and known failures.
- The source code or config (small), or the exact upstream path at the pinned commit.
- An example render under about 20 MB, or a link to it.

Related production tools, already in the main repository (separate, unchanged, listed here for reference only):
- the nine Python styles in `pipeline/styles/README.md`;
- the 30 Remotion effects in `pipeline/remotion_effects/README.md`;
- the Three.js city-builder engine in `pipeline/why_engine/`.

## Index
| Technique | Producer | Proven in | Notes |
|---|---|---|---|
| (none yet) | | | |
