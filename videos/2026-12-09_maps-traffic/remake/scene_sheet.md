# Scene sheet: Maps traffic, fresh production (v1, Dec 9) — WF-01 step 7

Runtime (measured from the generated voice, 0.3 s between lines, + sound moments + closing): **EN ≈ 1:50, TE ≈ 2:12** (under 3:00, FMT-01).
Styles are agreed before render (→ DIR-01). Subject (→ DIR-16): **a phone's blue location dot**, the same dot with a pulse ring in every shot. Every change of shot joins on a dot (Reveal Lens, continuous transform, or the dot growing). Every action is placed at its word in each language (→ DIR-03 v2).

## Styles in this film
| Code | Style | Where |
|---|---|---|
| **MAP-3D** | WHY? map engine, drawn in code: the dark navigation map of real Hyderabad streets (OSM, ODbL) that tilts up into a 3D city of the same streets (extruded buildings, cars as blocks). One look for city, map and Berlin | L1–L3, L6–L11, L13–L17 |
| **FOOT** | AI footage of Sandeep (face reference from the private Maps flow) and of a second driver (hands only) | L4, L12 |
| **PHONE** | A drawn phone screen in the same map look (our own nav design, no Google interface, logo or tiles) | L3, L5, L12 overlay |
| Considered, not used | 3D Data Chart and Maths Diagram (chart beat L13) and Remotion `map-route` / `before-after`: each brings its own palette and would break the one drawn look (→ DIR-16); the chart is drawn in MAP-3D instead | — |

## Shots
| # | Line (EN) | On screen: action at the word | Style | HOLD? | Assets | SFX | Music |
|---|---|---|---|---|---|---|---|
| 1 | "In 2020, a man walked down an empty Berlin street… ninety-nine phones." | Frame 1: a bright, empty 3D street at dusk, BERLIN · 2020 · RECREATION; a man's silhouette pulls a handcart; on "ninety-nine phones" the cart lights up with 99 blue dots | MAP-3D (street) | — | drawn | cart wheels (NEW), quiet street (NEW) | — |
| 2 | "On Google Maps, that empty street turned red…" | Split ON THE STREET / ON THE MAP; on "turned red" the map street turns red; on "no traffic" the street half stays empty, one beat of silence. Credit: Simon Weckert, "Google Maps Hacks" (2020) | MAP-3D | — | drawn | red sweep (`riser`, low), then silence | — |
| 3 | "So how does Maps decide…? The answer is in your pocket." | Camera pushes into one dot in the cart; on "your pocket" it pulls back and the dot is on a phone screen | MAP-3D → PHONE | — | drawn | `sub_knock` on "pocket" | music in (`before_the_world_wakes`) |
| 4 | "Meet Sandeep. Nine in the morning, stuck in Hyderabad traffic." | Sandeep at the wheel in a jam, brake lights, a bus beside him, a sigh | FOOT (NEW V1) | — | V1 | traffic jam (owned story sound) | ducked |
| 5 | "His phone is on the dashboard… a tiny, anonymous update." | Close-up of his phone (drawn screen): his blue dot on the map, SANDEEP'S PHONE; on "tiny, anonymous update" the dot lifts off the screen | PHONE | — | drawn | `ui_pop` on the lift | |
| 6 | "Come, let's follow it." | Reveal Lens opens from the dot: we rise with it out of the car into the 3D city of the jam | MAP-3D | — | drawn | lens swell (`map_unfold`) | rises |
| 7 | "It's just a dot: where… how fast… No name attached." | The dot up close: on "where" a pin tag, on "how fast" a speed tag, on "no name" a name tag fades out | MAP-3D | — | drawn | `tick` per tag | |
| 8 | "But it isn't alone. Many cars around him have phones…" | Pull back: on "many cars" dots rise from cars around his | MAP-3D | — | drawn | soft pings (`ui_pop`, low, staggered) | |
| 9 | "Hundreds of dots… forty… Eight." | On "hundreds" the whole queue lights; sped-up clock (ILLUSTRATIVE): on "forty" a dot on the open carriageway runs a long trail, on "eight" his dot crawls a short one | MAP-3D | — | drawn | `ticker_run` (low) | |
| 10 | "Maps puts them together, and the road turns red. Drivers reporting a crash add the reason." | On "together" the dots stream into one reading; on "red" the road turns red outward from his dot while the 3D city flattens into the map; on "crash" a report icon drops at the head of the queue | MAP-3D | — | drawn | `riser` (low) to the red; `ui_pop` on the report | |
| 11 | "Now follow that red… two kilometres back…" | The red flows back along the road; km counter to 2.0 on "two kilometres"; a second dot waiting on a green road | MAP-3D | — | drawn | `tick` counter | |
| 12 | "This driver hasn't seen a single stopped car… plus fifteen minutes." | Reveal Lens down from that dot into a second car: hands on the wheel, a clear road through the windshield, phone in the mount; on "plus fifteen minutes" the screen shows +15 MIN | FOOT (NEW V2) + PHONE overlay | — | V2 | nav alert (owned story sound) on "fifteen" | |
| 13 | "Maps even guesses… machine learning." | Chart card in the map look (ILLUSTRATIVE): on "usually behaves" the USUAL curve, on "happening now" the LIVE point from Sandeep's road, on "machine learning" the model mark, then a dashed PREDICTED line to WHEN HE ARRIVES | MAP-3D chart | — | drawn | `tick` per element | |
| 14 | "So it sends him another way… saved a stranger fifteen minutes." | On "another way" a green route draws around the jam; the stranger's dot turns off; on "fifteen minutes" +15 MIN counts down to 0 | MAP-3D | — | drawn | `ticker_run` | |
| 15 | "And that's how Berlin worked…" | Back to the Berlin street: on "ninety-nine slow dots" the cart's dots spread out along the map into a queue shaped like 99 cars | MAP-3D (street) | — | drawn | cart wheels | |
| 16 | "So the next time a road turns red… One day, it'll be yours." | City-scale map, thousands of moving dots; on "warning you" rings run down a road; on "yours" one dot turns blue: YOUR PHONE | MAP-3D | — | drawn | soft rings | resolves |
| 17 | "So how does your Maps find the fastest way? That's a story for another day." | Several possible routes flicker across the map; one locks in; on "another day" a "?" over it | MAP-3D | — | drawn | `tick` per route | holds |
| — | Closing line + CTA (FMT-04, BR-09) | over the moving map | — | — | voice_lib closing | `ui_pop` | ends |

**Telugu:** the same shots and word cues, timed to the Telugu words; all on-screen text in Telugu (→ BR-06), checked against the font (→ BR-10).
**Previews (→ WF-02):** the opening, lines 1–6 (Berlin → Sandeep → the dot rises), before the full render.
**Whole-film review:** footage only at L4 and L12 (the two people), all explanation in one drawn look; the middle (L7–L11) moves every 1–2 s with a new reveal on the word; Berlin bookends the film.

## Resource list
| Item | What | Source | Cost |
|---|---|---|---|
| V1 | Sandeep at the wheel in a 9 am Hyderabad jam (frame from his face reference, then a 6 s clip) | ElevenLabs, private Maps flow (face reference stays private, never in the repo) | ≈ 190 + 2,182 |
| V2 | A second driver, hands only, on a clear road, phone in the mount (frame + 6 s clip, locked-off camera so the screen overlay holds) | ElevenLabs | ≈ 190 + 2,182 |
| Map data | Hyderabad streets and buildings | OpenStreetMap (ODbL), already in the repo with attribution | 0 |
| Story sounds | traffic jam, nav alert | owned (made for the first Maps video) | 0 |
| NEW sounds | handcart wheels on a street; a quiet city street at dusk | **you upload them to `sfx/`, or I make them with ElevenLabs SFX (≈ 60 credits)** (→ SD-04) | 0 or ≈ 60 |
| Library sounds | `riser`, `sub_knock`, `tick`, `ticker_run`, `ui_pop`, `map_unfold` | `sfx/` | 0 |
| Music | `before_the_world_wakes.mp3` (WHY? library) | `music/` | 0 |
| **Total new credits** | | | **≈ 4,744** (≈ 4,804 with the two sounds) |

Credits so far for this production: narration 3,236. With the footage: ≈ 7,980 (approved ≈ 7,860; +120 from the voice tags).
