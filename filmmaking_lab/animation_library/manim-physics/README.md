# Accurate physics diagrams (Manim 0.22.1): EXPERIMENTAL

Status: proven once, 2026-12-14 benchmark (PASS).

- **Source:** `../../tests/2026-12-14_native-benchmark/07_manim/orbit.py`. It integrates the real ODE with scipy RK45, then animates the path with `Create`, a follower dot and live velocity and gravity arrows.
- **Suits:** orbits, projectiles, waves, pendulums, growth curves: any "why" with a real equation.
- **Reuse:** set `config.frame_width=9` and `frame_height=16` for 9:16. Run `manim -qh --resolution 1080,1920 --fps 30 file.py Scene`.
- **Cost:** 7.8 s (720) and 12.2 s (1080) per 12 s. No credits.
- **Setup:** Python 3.11 venv; apt `libpango1.0-dev libcairo2-dev pkg-config`; `pip install` the pinned clone.
- **Licences:** MIT.
- **Limits:** `MathTex` needs `dvisvgm` (not installed). Use `Text` until it is.
