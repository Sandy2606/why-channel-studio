# Asset register: Why is Charminar in the middle of the road?

Owned assets first (ART-08). No photographs, stock footage or generated images are used: every picture is drawn in code at the output size (1080×1920), so the scale is 1.0 throughout (LAY-05).

| ID | Asset | Source / URL | Licence and credit line | Native size (px) | Largest on-screen size (px) | Scale ≤ 1.0? (→ LAY-05) | Label (→ ART-02) | Used in scenes |
|---|---|---|---|---|---|---|---|---|
| A1 | 3D world: city, Charminar, Char Kaman, Mecca Masjid, Golconda, people, traffic | `pipeline/why_engine/productions/charminar/film.js` (Three.js, MIT) | Owned (WHY?, built in code). Credit: "3D city built in code for WHY?" | 1080×1920 (rendered) | 1080×1920 | 1.0 | RECONSTRUCTION · ILLUSTRATIVE on historical scenes | all |
| A2 | Sketch map: Golconda → new city → Machilipatnam | `film.js` drawMap (code-drawn, approximate geography) | Owned (WHY?) | 1080×1920 | 1080×1920 | 1.0 | SKETCH MAP · APPROXIMATE | trade road |
| A3 | Cover background (payoff frame) | `film.js` cover camera | Owned (WHY?) | 1080×1920 | 1080×1920 | 1.0 | n/a (cover) | covers |
| A4 | Voice EN/TE | ElevenLabs v4, Sandeep clones (flow DhCmTZFq9dYeYtCsb6Lr) | Creator's own voice clone | n/a | n/a | n/a | n/a | narration |
| A5 | Closing lines | `voice_lib` closing_reusable | Creator's own voice clone | n/a | n/a | n/a | n/a | closing |

Sounds (SD-04): amb_oldcity_traffic, amb_stone_masons, amb_fountain (new, ElevenLabs SFX v2, Dec 12 2026, in `sfx/amb/`); amb_bazaar, amb_birds_cattle, wind_ambience, amb_crowd, handcart_wheels_bridge, ticker_run, map_unfold, stamp, scribble, sub_knock (library). CTA: ui_click, ui_bell, tick (library).
Music (MU-01): `music/where_the_river_bends.mp3` (the user's Gemini track).
