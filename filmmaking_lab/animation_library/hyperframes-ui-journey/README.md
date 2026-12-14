# UI / digital-system journey (HyperFrames 0.10.44): EXPERIMENTAL

Status: proven once, in the 2026-12-14 native benchmark (PASS). Not a production rule.

- **Source:** `../../tests/2026-12-14_native-benchmark/05_hyperframes/`. The root `index.html` holds `<audio>` SFX lanes; `compositions/pay.html` holds the scene and its GSAP event table; `make_sfx.py` makes the original sounds.
- **Suits:** UPI, OTP, app flows, delivery tracking. One phone stays on stage, shrinks to reveal the network, then returns.
- **Reuse:**
  1. Copy the folder and run `make_sfx.py`.
  2. Put `gsap.min.js` (from npm) in `assets/`.
  3. Edit the `E` event table and the matching `<audio data-start>` times.
  4. Run `HYPERFRAMES_NO_TELEMETRY=1 npx hyperframes check` until it shows 0 errors.
  5. Run `npx hyperframes render`.
- **Cost:** 36 s per 10 s at 1080×1920 on 2 CPU cores. No credits.
- **Integration:** clean 1080×1920 MP4 with SFX. Captions, branding and the CTA go in our editor. Keep the phone's text inside the 288–1248 px safe band.
- **Licences:** HyperFrames Apache-2.0. GSAP standard licence: free, commercial use allowed. Inter font OFL. Emoji from the system Noto font (OFL).
- **Limits:** animate transforms only (check fails on `left`/`top`). Native size only.
