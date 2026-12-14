# Isometric system with flowing water (givemotion 0.1.8): EXPERIMENTAL

Status: proven once, 2026-12-14 benchmark (PASS).

- **Source:** `../../tests/2026-12-14_native-benchmark/08_givemotion/water.html`. It has its own isometric box helper, a single pipe route, `gm.path.travel` (head with stops), `gm.path.stream` (droplets limited to the head), `gm.camera` (fit, then follow, then fit), and water levels set per frame.
- **Suits:** water, power, food and goods supply chains; anything that flows through a system.
- **Reuse:** edit `route`, `stops` and the boxes. Run `node <givemotion>/src/cli.js check`, then `render -o out.mp4 [--scale 1.5]`.
- **Cost:** 12.8 s (720) and 19.6 s (1080) per 10 s. No credits.
- **Licences:** MIT. Space Grotesk font OFL.
- **Limits:** depth comes from draw order only, so keep objects on a sensible far-to-near order. Labels need fading so they aren't clipped during follows.
