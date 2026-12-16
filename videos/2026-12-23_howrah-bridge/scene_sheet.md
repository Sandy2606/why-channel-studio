# Scene sheet v2 · Howrah Bridge (WF-01 step 7, awaiting approval)

Rules: main (Dec 16). Script v2 approved; voices edited and kept (step 6).
- **Measured durations:** EN voice 126.6 s + 5.0 s closing ≈ **2:14**. TE 153.3 s + 6.7 s closing ≈ **2:42**. The exact final runtime is checked on the exports (QC).
- **Howrah-specific decisions (owner, Dec 16)**, which apply to this video only and are not new rules:
  - No Colab, no Blender, no external or paid compute, no new engines.
  - Use the existing engines, each where it is strongest.
  - Make the construction sequence the visual highlight.
  - Choose clarity over complexity.
  - Render shared assets once and reuse them for EN and TE.
  - Record measured render speed.

## Engines (all existing, no new pipeline)
| Code | Engine | Used for |
|---|---|---|
| **W** | C++ world, `lens.hpp` family (the Hampi engine; the Miniature City kit for the town, people and carts; River Valley's mirror-camera water) | The one Howrah world: river, banks, station, ghats, pontoon bridge, construction, finished bridge, ships, tram |
| **X** | The same C++ world in x-ray mode: the parts being explained glow amber, the rest fades to 30% | Load paths, foundations, the caisson drop, hood corrosion. No separate diagram screens, so the viewer never leaves the world |
| **P** | Python compositor (the Hampi `film.py`): archival photos, matched dissolves, push-ins, chips through ASS (libass, Telugu-safe) | The 1905 postcard, today's photos, labels, the seismograph trace, the CTA overlays |
| **F** | Existing `finalize.py` + `cta_card.py` + `mix.py` | Captions, the closing CTA card and WHY? logo, mix at −14 LUFS, four exports |

Three.js and Remotion are not needed: everything above is clearer inside the 3D world (one camera language). If a shot fails clarity at preview, its fallback is **X**, not a new engine.

## World: one Howrah, three states
- **Geography:**
  - the Hooghly flows N→S, about 500 m wide at the crossing;
  - **Howrah bank (west):** the terminus with its red-brick buildings and towers (the station building dates from 1905; the 1900 shots show the platforms and sheds, with no clock-tower close-ups), plus ghats;
  - **Calcutta bank (east):** the Strand, ghats, and the river frontage with colonnaded buildings and a chimney, as seen across the river in the 1905 postcard (reference 1).
- **1900:** the pontoon bridge, modelled from the 1905 postcard:
  - a long timber deck on boat-shaped pontoons;
  - lattice side girders;
  - a raised arched steel section over the openable part;
  - lamp posts; people, carriages, handcarts.
- **1936–1943:** construction. The towers rise, the anchor arms and cantilever arms grow, the two halves of the suspended span meet, rivet rows fill in.
- **Today:** the finished bridge, from the 1945 postcard (ref 6), the side view (ref 3) and the 2025 photo (ref 4).
- **Fixed geometry (same values in every shot):**
  - towers 85 m;
  - anchor arms 99 m, cantilever arms 142 m;
  - suspended span 172 m (2 × 86 m);
  - 457 m between towers, 705 m total;
  - deck hung below the trusses, K-pattern lattice.
- **Steel detail (by distance):**
  - procedural truss members with bevelled box sections;
  - gusset plates at nodes;
  - instanced rivet heads only within about 40 m of the camera;
  - painted silver-grey steel, weathered.
- **River:**
  - mirror-camera reflections;
  - ripples flowing south with the current, faster mid-river;
  - foam lines at the banks;
  - V-wakes behind every moving ship (wake code from the upstream #612);
  - pontoons and ships that bob with the water;
  - the deck stays rigid.
- **Recurring objects:**
  - **THE STEAMER** (one model: black hull, single funnel, white upper deck), which stops us in 1900 and passes under us at the end;
  - **one tram** (Calcutta tram livery of the 1940s);
  - the ghat steps.
- **People:** crowds only at mid or long distance and from behind (POV and backs); no toy close-ups. "You" is a first-person camera at 1.6 m.
- **Stability:** all permanent geometry comes from fixed seeds and world bounds, with a fixed shadow region, as in the Hampi fix.

## Shots (sync words decide each change; each language is cut to its own words)
| # | Line | EN | TE | Engine | On screen | Sync word (EN / TE) |
|---|---|---|---|---|---|---|
| 1 | "This is Howrah Bridge…" | 0.0–4.9 | 0.0–4.6 | P → W | **Hook, first 3 s:** the real bridge today (ref 3, dusk, cropped 9:16 on the tower), then a matched dissolve into the same frame in 3D at about 2 s. Chip 26,500 T STEEL | "Howrah" / హౌరా: cut in; the steel number lands on the number |
| 2 | "Look underneath… not a single pillar" | 5.0–8.0 | 4.8–8.7 | W | The camera drops under the deck to water level and sweeps along open water, bank to bank. Chip **0 PILLARS IN THE RIVER** | "underneath" / కింద: the drop starts; "single" / స్తంభం: the chip |
| 3 | "How do you build this without them?" | 8.1–10.6 | 9.0–11.9 | W | Low angle up at the span between the two towers, ending on the empty river | — |
| 4 | "Back to 1900" | 10.9–13.6 | 12.4–15.3 | P → W | **The 1905 postcard** (ref 1, credit), then a matched dissolve into the 3D pontoon bridge from the postcard's viewpoint. Chip 1900 · RECONSTRUCTION | "nineteen" / పంతొమ్మిది |
| 5 | Off the train | 13.6–19.2 | 15.4–22.1 | W | POV on the Howrah platform: a steam train hisses in, porters, the crowd heading out to the ghat; the bridge ahead | "stepped" / ట్రైన్ |
| 6 | "This bridge is floating!" | 19.4–21.1 | 22.3–25.4 | W | POV looks down at the planks: the pontoons rise and fall with the tide | "floating" / తేలుతోంది |
| 7 | Ship comes; bridge opens; wait | 21.7–26.1 | 25.9–30.8 | W | Wide: **THE STEAMER** approaches, the opening section is drawn aside, the steamer passes, the crowd waits | "ship" / ఓడ; "opens" / తెరిచారు |
| 8 | "Why not pillars?" | 26.1–28.4 | 31.3–35.1 | W | Crane up from the waiting crowd; ghost pillars appear in the water | "pillars" |
| 9 | Ships need the river; mud builds up | 28.8–36.3 | 35.3–45.3 | X | Aerial down-river: ships in a line to the port. One ghost pier: the water slows behind it, amber silt builds, and a ship has to swerve | "mud" / మట్టి: the silt grows |
| 10 | "You're the engineer… 457 m. What would you do?" | 36.5–43.2 | 45.6–54.2 | W + P | Modern empty banks; a dimension line draws across, **457 m**; the ghost pillars are crossed out (amber stroke) | "fifty-seven" / యాభై |
| 11 | Two towers | 43.8–46.8 | 54.8–57.8 | W | **Construction begins.** The two towers rise on their bank foundations (85 m) | "towers" / టవర్లు |
| 12 | Push arms out; tie the back down | 47.1–53.5 | 57.9–65.9 | W + X | Each **cantilever arm grows member by member** over the water. At "heavy" the tip dips slightly, with an amber load arrow down the tower; at "balance" the **anchor arm** locks to the anchorage on land and the arm levels | "push" / arm; "heavy" / బరువు; "balance" / balance |
| 13 | Gap; hang a span | 53.5–57.2 | 66.1–69.6 | W | The two **86 m halves of the suspended span** are carried out from the arm tips and meet in the middle; the deck hangers drop in | "gap" / ఖాళీ; "span" |
| 14 | "There we go… balanced cantilever" | 57.4–62.3 | 69.9–75.4 | W | Hero wide: the finished bridge, the river untouched; a ship passes under. Chip BALANCED CANTILEVER | "There we go" / అదిగో; the chip on "cantilever" |
| 15 | **LIKE** | 63.1–66.1 | 75.9–79.3 | P | The story keeps moving (slow orbit). An amber hand taps a 👍 (YT) or ♥ (IG) sitting **just left of the platform's real like button** (right edge, about 55–62% height). It never covers the bridge or captions. 1.6 s, soft click | "like" |
| 16 | How do the towers hold the weight? | 66.4–71.4 | 79.8–86.8 | X | Down through the tower into the ground: the **caisson** (a hollow concrete block sunk by digging out the ground inside it) reaches about 30 m (scale: 26.5 m Howrah, 31.4 m Calcutta) | "thirty" / ముప్పై |
| 17 | The ground gave way; it dropped two feet | 71.6–77.1 | 87.0–93.7 | W | Night 1930s construction site, work lamps. Under the caisson the ground gives way; it drops **two feet** (0.6 m); dust; the cranes sway | "gave" / కుంగిపోయింది; "dropped" / జారింది: the drop |
| 18 | Seismograph: "earthquake" | 77.1–81.7 | 93.9–99.8 | P | A seismograph drum: the needle draws a quiet line, then a big spike. Chip **KIDDERPORE SEISMOGRAPH · RECORDED AS AN EARTHQUAKE** | "earthquake" / భూకంపంగా: the spike |
| 19 | **SHARE** "Know someone from Kolkata?" | 82.4–84.3 | 100.5–103.3 | P | The spike line curls into a ➦ share arrow placed just left of the platform's real share button (right edge, about 75–80% height), then fades. No card | "Kolkata" / కోల్‌కతాలో |
| 20 | WW2; Tata Steel | 84.7–90.8 | 103.9–111.2 | W + P | Wartime dusk: a cargo ship turns away. A train brings steel plates stamped **TISCROM** to the Howrah yard. Chip: MOST STEEL FROM TATA STEEL | "war" / యుద్ధం; "Tata" / టాటా |
| 21 | Rivets, not nuts and bolts | 90.9–93.3 | 111.5–115.5 | W | Close on a truss node: a red-hot rivet is driven and cools to grey; instanced rivet rows appear along the members | "rivets" |
| 22 | 3 Feb 1943; no ceremony; a tram | 93.7–100.3 | 115.7–123.3 | W | Wartime night with a blacked-out city; **one lit tram** crosses the empty bridge alone. Chip **3 FEB 1943** | "February" / ఫిబ్రవరి; "tram" / ట్రామ్ |
| 23 | Cross again; the ship passes under | 100.7–106.5 | 123.8–130.6 | W | **Matched to shot 6:** the same POV, now on the steel deck. **THE STEAMER** (callback) slides under us | "again" / మళ్లీ; "underneath" |
| 24 | Ordinary problem: spit | 107.3–111.8 | 131.3–136.1 | W | Today, dusk; the camera moves along the footpath to a hanger base | "paan" / ఉమ్ము |
| 25 | Covers under half; fibreglass | 112.1–120.2 | 136.3–145.9 | X | Section of the **steel protective hood at the hanger base**: a gauge shrinks from 6 mm to under 3 mm (in 2007–2011); a fibreglass cover slides over it. Only the hood is affected; the rest of the bridge stays normal | "half" / సగం; "fibreglass" |
| 26 | **COMMENT** question | 120.4–125.9 | 146.3–152.7 | W → P | A wide at dusk matched to **ref 4 (2025 photo)**, dissolving to the real photo; the question appears in the top third (EN/TE) | "job" / బాధ్యత |
| C | **Closing** YT Subscribe / IG Follow | 126.6–131.6 | 153.3–160.0 | P + F | The CTA card and WHY? logo over the photo's slow push; the steamer horn (callback) | — |

**Platform-safe zones:** all text sits between 12% and 72% height and inside 84% width. The like and share prompts are the only items near the right edge, beside (not over) the real buttons, and appear for 1.6 s or less.

## Sound (library first)
- **Already in the library:**
  - ship_creak and harbour_waves (pontoon, water);
  - amb/ship_bell;
  - city_bridge_air and amb/oldcity_traffic (today);
  - boom_distant and sub_knock (the caisson drop);
  - scribble (seismograph needle);
  - metal_transform (towers);
  - ui_click (like);
  - amb_crowd (crowds).
- **New, ElevenLabs (4 sounds, 2 takes each, about 65 credits, within the 100 you approved):**
  - steamship horn (shots 7 and 23, plus the closing callback);
  - steam train arriving with platform crowd (shot 5);
  - rivet hammering (shot 21);
  - tram bell with wheels on steel (shot 22).
- **Music:**
  - "where_the_river_bends" from shots 4–14, ducked;
  - silence for shots 16–18;
  - "before_the_world_wakes" for shots 20–22;
  - "where_the_river_bends" again from shot 23 to the end.

## Photos (licence checked against Commons, file SHA-1 checked by the owner)
| Ref | File | Licence · credit on screen | Use |
|---|---|---|---|
| 1 | Pontoon_Bridge_-_Calcutta.jpg (1905, F. Hartmann) | Public domain | Shot 4 + pontoon model reference |
| 3 | Howrah_Bridge_side_view.jpg | CC BY-SA 3.0 · Jim Cartar | Shot 1 |
| 4 | HowrahBridgeApril2025.jpg | CC BY 4.0 · Tunir66 | Shot 26 + closing |
| 6 | Howrah_Bridge_-_Calcutta.jpg (1945, Bombay Photo Stores) | CC BY 4.0 per Commons | Model reference only (not shown) |
| 2, 5 | by boat / Floating Howrah | CC BY-SA 4.0 | Close truss detail reference only |

## Previews after approval (WF-02)
1. EN opening, about 18 s (shots 1–5).
2. TE opening, about 18 s (shots 1–5).
3. The construction sequence (shots 11–14, EN), with edited narration, captions and sound.

These are production sequences, not demos. Render speed is measured and reported.
