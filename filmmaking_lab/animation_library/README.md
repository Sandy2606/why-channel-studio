# Animation library

Techniques that have **worked in a real test**. Every entry is **EXPERIMENTAL**: proven once in a lab test, not a production rule. A technique moves into the playbook only with the owner's approval (WF-05).

Each entry's `README.md` lists:
- what it suits;
- the source (in `../tests/…`);
- how to reuse it;
- measured cost;
- licences;
- limits.

Related production tools already in the main repository are separate and unchanged:
- `pipeline/styles/` (nine Python styles);
- `pipeline/remotion_effects/` (30 effects);
- `pipeline/why_engine/` (Three.js city builder).

## Index
| Technique | Engine | Producer | Proven in | Cost per 10 s at 1080 (2 CPU, no GPU) |
|---|---|---|---|---|
| [hyperframes-ui-journey](hyperframes-ui-journey/) | HyperFrames 0.10.44 | Claude | 2026-12-14 native benchmark | ~36 s |
| [givemotion-isometric-flow](givemotion-isometric-flow/) | givemotion 0.1.8 | Claude | same | ~20 s |
| [manim-physics](manim-physics/) | Manim 0.22.1 | Claude | same | ~12 s |
| [motion-canvas-linked-mechanism](motion-canvas-linked-mechanism/) | Motion Canvas 3.17.2 | Claude | same | ~16 s |
| [threejs-section-cutaway](threejs-section-cutaway/) | every-frame-is-code + three r160 | Claude | same | ~160 s |
| [remotion-gsap-explainer](remotion-gsap-explainer/) | motion-skills method, Remotion 4.0.523 | Claude (licence check first) | same | ~45 s |
| [sdf-macro-transformation](sdf-macro-transformation/) | make-the-film method, own C renderer | Claude | same | ~25 min |
| [cpp-3d-styles](cpp-3d-styles/) (owner-approved experimental; miniature city 8, river 7.5, engine 5.5) | C++ 3D Styles @839fc73 (own CPU rasteriser) | Claude | 2026-12-14 cpp-native benchmark | ~5.5–9 min (1.4–2.2 s per frame, 24 fps, 2 workers) |

Not added: the motion-pack paper-cut style scene. It was PARTIAL: it needs a hardware GPU in its documented path and uses a fixed template story. See `../tests/2026-12-14_native-benchmark/REPORT.md`.
