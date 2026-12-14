# One-stage editorial explainer (motion-skills method, Remotion 4.0.523 + GSAP 3.15.1): EXPERIMENTAL

Status: proven once, 2026-12-14 benchmark (PASS). **Licence check needed before monetised use:** Remotion is free only for individuals and companies of up to 3 people.

- **Source:** `../../tests/2026-12-14_native-benchmark/03_motion-skills/`. The motion runtime is `src/motion.tsx` from the iart template (MIT); the scene is `src/scenes/01-ice-floats.tsx`.
- **Technique:**
  - An event table at the top of the scene.
  - One stage (a glass), a scale-through into the subject, and the same molecules moved from lattice to liquid positions.
  - SplitText word reveals with `type: "words", mask: "words"`. Line masks mis-measured here.
- **Reuse:**
  1. `npm install` from `package.json`.
  2. Run `npx remotion render src/index.ts Main out.mp4 --browser-executable=/usr/bin/google-chrome`.
- **Cost:** 46 s per 10.5 s at 1080. No credits.
- **Limits:** whole-number scales only. Fonts must be bundled for other machines.
