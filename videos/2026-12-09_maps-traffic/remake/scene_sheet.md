# Scene sheet: Maps traffic, fresh production (v2, Dec 9) — WF-01 step 7

Checked against director.md (DIR-01–16), art.md (ART-01–09), motion.md (MO-01–04), sound.md (SD-01–06), music.md (MU-01–03), brand.md (BR-05/06/10) and editor/layout rules for captions. v1 was written without loading these guides; the fixes are listed at the end.

Runtime (measured voice + 0.3 s gaps + story-sound moments + closing): **EN ≈ 1:52, TE ≈ 2:14** (under 3:00, FMT-01).
**Subject (DIR-16):** a phone's blue location dot with a pulse ring, the same size and colour in every shot; label changes: SANDEEP'S PHONE → A PHONE → (2 KM BACK) → YOUR PHONE. Every change of shot joins on a dot (Reveal Lens 0.3–0.6 s over moving picture, a continuous transform, or the dot growing). Every action sits on its word, timed separately for EN and TE (DIR-03 v2). Key action stays above y ≈ 1350 so captions (y ≈ 1446) never cover it (LAY-01/02).

## Techniques, and why each scene uses its own (DIR-14, DIR-15)
| Code | Technique | Chosen for |
|---|---|---|
| **REC** | Berlin bridge recreation in the WHY? map engine (3D street), labelled RECREATION · BERLIN 2020 | historical event we have no rights-cleared footage of → "illustrated recreation" (DIR-14 table) |
| **FOOT** | AI footage, labelled DRAMATIZED: Sandeep (face reference) and a second driver (hands only) | the two human moments: being stuck, and being warned (human connection → footage) |
| **MAP-3D** | WHY? map engine: real Hyderabad streets (OSM, credit on screen) as a dark navigation map that tilts into a 3D city of the same streets | the hidden process (phones → dots → speed → red) can't be filmed (mechanism → code animation); 3D only where the queue's spatial layout matters (L6–L9), flat map where the information is the road colour (L10–L17), per DIR-15 |
| **PHONE** | drawn phone screen in the same look (our own design: no Google interface, logo or map tiles; DIR-13 "no AI text for facts") | anything readable on a phone |
| **CHART** | information card in the map look, ILLUSTRATIVE | statistics/prediction (L13) |
| Considered, not used | 3D Data Chart / Maths Diagram (L13), Remotion `map-route`, `before-after` | each has its own palette and would break the one drawn look (DIR-16, BR-05) |

## Shots
| # | Line (EN) | On screen: action at the word | Technique | Sound (SD) | Music (MU-03) |
|---|---|---|---|---|---|
| 0 | — (0.0–0.8 s, no voice) | **Frame 1 bright and readable (DIR-08):** daylight, a bridge over the Spree, empty lanes; a man pulls a red handcart into frame — action in the first second | REC | **story sound, own moment (SD-06):** handcart wheels rattling on the bridge + light street air | none (natural sound only) |
| 1 | "In 2020, a man walked down an empty Berlin street… ninety-nine phones." | Camera tracks the cart; on "ninety-nine phones" the cart lights up with 99 blue dots | REC | wheels continue, under the voice | — |
| 2 | "On Google Maps, that empty street turned red. A traffic jam… with no traffic." | Split ON THE BRIDGE / ON THE MAP; on "turned red" the map's bridge turns red; on "no traffic" the street half stays empty. Credit chip: Simon Weckert, "Google Maps Hacks" (2020) | REC + MAP | wheels stop on "no traffic": **silence beat** | silence before the question |
| 3 | "So how does Maps decide…? The answer is in your pocket." | Push into one dot in the cart (match cut, DIR-06); on "your pocket" pull back: the same dot is on a phone screen | REC → PHONE | `sub_knock` (felt) on "pocket" | music enters, light and curious |
| 4 | "Meet Sandeep. Nine in the morning, stuck in Hyderabad traffic." | Lens opens from the phone's dot into the car: Sandeep at the wheel, brake lights, a bus crawling beside him; he exhales in the first second (DIR-13) | FOOT V1 | **story sound, own moment:** a horn chorus swells for ~0.6 s before "Meet Sandeep", then sits low (owned traffic-jam recording) | ducked |
| 5 | "His phone is on the dashboard, navigation on… a tiny, anonymous update." | Close-up of his phone (drawn): on "dashboard" the screen fills the frame; on "navigation on" the route draws, his dot SANDEEP'S PHONE on a red road; on "while he waits" the dot pulses in place; on "anonymous update" the dot lifts off the screen | PHONE | one soft `tick` on the lift (one sound for one job, SD-03) | |
| 6 | "Come, let's follow it." | Reveal Lens from the dot: we rise with it out of the car into the 3D city of the same jam | MAP-3D | `map_unfold` (paper/air, not a whoosh) | lifts with the rise |
| 7 | "It's just a dot: where… how fast… No name attached." | The dot up close: on "where" a pin tag; on "how fast" a speed tag (8 km/h · ILLUSTRATIVE); on "no name" a blank name tag fades out | MAP-3D | `tick` on the two tags only | steady |
| 8 | "But it isn't alone. Many cars around him have phones doing the same thing." | Pull back: on "many cars" dots rise from the cars around his, one by one then all | MAP-3D | low traffic bed only (no pings, SD-01) | |
| 9 | "Hundreds of dots on one road… forty… Eight." | On "hundreds" the whole queue lights; sped-up clock (ILLUSTRATIVE): on "forty" a dot on the open carriageway runs a long trail; on "eight" his dot crawls a short one | MAP-3D | `ticker_run` (low) while the clock runs | |
| 10 | "Maps puts them together, and the road turns red. Drivers reporting a crash add the reason." | On "together" the dots stream into one reading; on "red" the road turns red outward from his dot while the city flattens into the map; on "crash" a report icon drops at the head of the queue | MAP-3D → MAP | `sub_knock` on "red"; `tick` on the report | builds slightly |
| 11 | "Now follow that red… two kilometres back…" | The red flows back along the road; km counter to 2.0 on "two kilometres"; it reaches a second dot on a still-green road | MAP | `tick` on the counter landing | **drops out** at the end of the line |
| 12 | "This driver hasn't seen a single stopped car… plus fifteen minutes." | Reveal Lens down from that dot into a second car: hands on the wheel, a clear road through the windshield, phone in the mount (screen drawn over the footage, motion-tracked); **before the line, the nav alert plays on its own and +15 MIN appears**; the narration then explains it | FOOT V2 + PHONE | **story sound, own moment (SD-06):** the nav alert (owned recording), no voice over it | silent under the alert, back after |
| 13 | "Maps even guesses how the jam will look when he gets there… machine learning." | Chart card (ILLUSTRATIVE): on "usually behaves" the USUAL curve; on "happening now" the LIVE point from Sandeep's road; on "machine learning" the model mark; dashed PREDICTED line to WHEN HE ARRIVES | CHART | `tick` per element (3) | thoughtful |
| 14 | "So it sends him another way. Sandeep's slow dot just saved a stranger fifteen minutes." | On "another way" a green route draws around the jam and the stranger's dot turns off it; on "fifteen minutes" his +15 MIN counts down to 0 | MAP | `ticker_run` for the countdown | warm lift |
| 15 | "And that's how Berlin worked. Ninety-nine slow dots… stuck cars." | Callback (DIR-06): back on the bridge; on "ninety-nine slow dots" the cart's dots spread along the map into a queue shaped like 99 cars | REC + MAP | **callback:** the same handcart wheels (SD-06) | hushed |
| 16 | "So the next time a road turns red… One day, it'll be yours." | City-scale map, thousands of moving dots; on "warning you" rings run back down a red road; on "yours" one dot turns blue: YOUR PHONE | MAP | **callback:** the nav alert, very soft, on "warning you" | resolves |
| 17 | "So how does your Maps find the fastest way? That's a story for another day." | Several possible routes flicker across the map; one locks in green; on "another day" a "?" over it | MAP | `tick` as the route locks | holds under the closing |
| — | Closing line + CTA (FMT-04, BR-09) | over the moving map | — | CTA's own tap | ends |

No HOLD stills: every shot moves; the silence beat in L2 plays over the moving cart.
**Telugu (BR-06, BR-10):** the same shots and cues, timed to the Telugu words; every chip in Telugu; the chip text is checked against WhyTelugu Black before render (no arrows, subscripts or ≈; units written out).
**Preview (WF-02):** lines 0–6 (Berlin → Sandeep → the dot rises) before the full render.
**Whole-film review:** footage only for the two people (L4, L12); explanation in one drawn look; a new reveal every 1–2 s through L5–L14; three story-sound moments (wheels, horns, nav alert) with two callbacks (wheels L15, alert L16); music has two deliberate silences (before the question, under the alert).

## Footage plan (DIR-13, ART-02, MO-01)
- **Reference sheet (locked in every prompt):** Sandeep from the face reference node in the private Maps flow, light-blue formal shirt, silver hatchback interior, black phone in a dashboard mount at the left of the wheel; V2: a different white car, a different driver's hands (no face), same style of mount. Phone screens are **dark** in the generated clips; all screen content is drawn by code and tracked (no AI text).
- **Length sized to Telugu:** V1 6 s (TE L4 is 5.6 s); V2 8 s (TE L12 is 6.7 s + the alert moment + lens).
- **Resolution (MO-01: footage must not be upscaled):** at 768p the clips (768 × 1344) are enlarged 1.4× to 1080 × 1920 — that breaks MO-01 (the Flush clips were also 768p). The rule-correct option is 2K. **This is your choice:**

| Option | V1 6 s | V2 8 s | Frames | Total footage |
|---|---|---|---|---|
| **2K (meets MO-01)** | ≈ 4,727 | 6,302 | 380 | **≈ 11,410** |
| 768p (upscaled 1.4×, as in Flush) | ≈ 2,182 | 2,909 | 380 | **≈ 5,470** |

## Resource list (ART-08: owned first)
| ID | Item | Source / licence | Cost |
|---|---|---|---|
| V1, V2 | the two clips above (+ their start frames) | ElevenLabs (MiniMax H3, GPT Image), our generations; face reference private, never in the repo | see table |
| MAP | Hyderabad streets and buildings | OpenStreetMap, ODbL — on-screen credit "© OpenStreetMap contributors" | 0 |
| S1 | traffic-jam ambience, nav alert | owned (made for the first Maps video) | 0 |
| S2 | handcart wheels on a bridge; light city street air | **missing from `sfx/` — you upload them, or I make them in ElevenLabs SFX (≈ 60)** (SD-04) | 0 or ≈ 60 |
| S3 | `sub_knock`, `tick`, `ticker_run`, `map_unfold` | `sfx/` | 0 |
| M1 | `before_the_world_wakes.mp3` (WHY? library), with the cue sheet above | `music/` (MU-01) | 0 |
Asset register: `asset_register.md`.

**Credits so far:** narration 3,236. **With footage:** 2K ≈ 14,650 · 768p ≈ 8,710 (approved ≈ 7,860 assumed 6 s + 6 s at 768p; V2 now needs 8 s for Telugu).

## What v1 got wrong (fixed here)
1. Frame 1 was a dusk street → now daylight (DIR-08), and the place is the real bridge over the Spree, as reported (ART-01).
2. Sounds used `riser` and `ui_pop` pings (SD-01 forbids risers and kids' pops) → replaced; and the real-world sounds had no own moment or callback (SD-06) → wheels, horns and the nav alert now do.
3. No music cue sheet (MU-03) → added, with two deliberate silences.
4. No DRAMATIZED label on AI footage, no OSM credit (ART-02, ODbL) → added.
5. No footage continuity sheet, no "dark screens, code overlay", no sizing to Telugu (DIR-13) → added; V2 must be 8 s.
6. The 768p upscale against MO-01 wasn't mentioned → now a priced choice.
7. L5 held one idea for 7.5 s (DIR-13 every ~2 s) → four reveals on its words.
8. No per-scene reason for each technique (DIR-14) and no asset register (ART-08) → added.
