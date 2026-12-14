# Scene sheet: "Why is Hampi in ruins?" (v1, for owner approval)

WF-01 step 7 (rules DIR-01, DIR-02, DIR-16, ST-15, ART-02, ART-08, LAY-05, RS-07, SD-02, SD-04, MU-03, WF-02). Nothing is rendered until the owner agrees the styles (DIR-01) and the opening preview is approved (WF-02).

**Runtime (measured after the voice edit):** EN narration 97.2 s → about **1:42** with the closing line. TE narration 122.6 s → about **2:09** with the closing line. Both under 3:00 (FMT-01).
Timings below are the edited voice (`edit/beats.json`), EN / TE in seconds.

## One world, one look
- **The Hampi world** (C++ 3D Styles, `lens.hpp` family, the #612 tilt-shift engine of the 8/10 miniature-city proof). Built once from real Hampi references (R1–R4 and the photos in the register): the ~1 km chariot street running east from the 9-tier Virupaksha gopuram, two-storey pillared pavilions on both sides, Hemakuta Hill to the south-west, Matanga Hill and the Nandi at the east end, the Tungabhadra to the north, granite boulder country around.
- **Eras are parameters of the same world, not new worlds:** `1520_market`, `1520_festival`, `1565_departure` (night), `1565_sack` (time-lapse), `1567_empty`. Same street, same camera positions, so every era reads as "this same street".
- **Two signature cameras** reused across eras: **CAM-A "street"**: eye-level-ish tilt-shift view looking west along the street to the gopuram (the shot the real photo matches). **CAM-B "aerial"**: high crane over the street inside its hills.
- **Present day:** real photographs (Unsplash licence) with a slow push and light parallax. No free licensed video of Hampi Bazaar or the car festival was found (see Resources).
- **Supporting:** WHY? evidence chips (source tags), one map card, RECONSTRUCTION label on every world shot (ART-02).
- Untested pieces of the world are flagged **[NEW]** below. They are built inside the tested engine for this video only; no standalone experiments.

## Shots
| # | Line (EN) | EN / TE (s) | On screen: action, relationship, cause → effect | Style | HOLD? | Assets | SFX (→ SD-02) | Music (→ MU-03) |
|---|---|---|---|---|---|---|---|---|
| 1 | Five hundred years ago, diamonds were sold on these streets. | 0.2–3.2 / 0.2–2.3 | **CAM-A, 1520_market.** Already moving on frame 1: tilt-shift glide down the crowded street, a gem stall glinting in the foreground, gopuram ahead. Label RECONSTRUCTION · 1520. | World | — | W1 | `amb_bazaar` full from frame 1 + coin/gem clink (new S1) | none (bazaar only) |
| 2 | This is the same street today. | 3.6–5.3 / 2.8–4.5 | **Hard cut on "streets" (EN 2.9 s, TE 2.3 s)** to the real gopuram over the ruined pavilions (monkeys on the stones). Chip HAMPI · TODAY. The match: the gopuram sits where it sat in shot 1. | Real photo, slow push | — | P1 | bazaar cuts dead → `wind_ambience` | none |
| 3 | So what happened to Vijayanagara? | 5.7–7.4 / 5.1–6.8 | Push continues into the gopuram; small question card WHAT HAPPENED TO VIJAYANAGARA? | Real photo + WHY? card | HOLD 0.5 s: let the question land | P1 | wind, one distant bell | soft entry of the score on the question |
| 4 | Let's go back. 1520. … capital … Krishnadevaraya … "best provided city in the world" … rubies, diamonds, pearls … wait for them to pass. | 8.0–24.1 / 7.5–29.7 | Rewind flash back into the world. **CAM-B** crane down from the hills into the street (the capital at full size), then **CAM-A** at stall level: gem trays, then a line of laden oxen blocking the street while people wait. Chips: 1520 · VIJAYANAGARA EMPIRE; KRISHNADEVARAYA (TE: + ఆముక్తమాల్యద); quote chip "the best provided city in the world" · DOMINGO PAES, c.1520. | World (`1520_market`) + chips | — | W1, W2 | rewind whoosh; `amb_bazaar`; ox bells + cart wheels on stone (new S2) | score A (wonder), low |
| 5 | On festival days, giant temple chariots were pulled through these streets. | 24.3–27.9 / 29.9–33.3 | **CAM-A, 1520_festival:** a tall wooden chariot rolls toward camera, crowds on the ropes, flags. This framing is the callback for shot 15. | World `[NEW]` festival crowd + chariot model | — | W1, W3 | `amb_drums` + `amb_crowd`, rope creak and big wooden wheels (new S3) | score lifts under drums |
| 6 | Now here's the thing. This city had been attacked before... and never captured. | 28.3–31.8 / 33.8–40.0 | Pull up and out (CAM-B): the street inside its ring of boulder hills; fortification lines traced in amber along the ridges (no claim about their condition). | World + amber line overlay | — | W1 | drums thin to one low pulse | score B (tension) enters |
| 7 | But its real ruler, Rama Raya … Deccan sultans against each other. So they … joined forces. | 31.9–39.2 / 40.2–51.0 | **Map card** (real geography): Vijayanagara and, to the north, Bijapur, Ahmadnagar, Golconda as political rivals; arrows bounce between them, then the three arrows turn and point one way: south. No religious symbols (sensitivity note). | WHY? map card | — | M1 | `sub_knock` on each arrow; low swell on "joined forces" | B continues |
| 8 | In January 1565 … near the Krishna river: the Battle of Talikota. Rama Raya was captured and killed... and the Vijayanagara army broke. | 39.4–48.3 / 51.1–61.1 | Map: the alliance and the Vijayanagara army meet on the Krishna (chip JANUARY 1565 · BATTLE OF TALIKOTA). On "broke", the Vijayanagara arrow shatters. Distance only; no figures, no gore. | WHY? map card | short hold on "broke" | M1 | `amb_battle` (distant, low-passed) → `boom_distant` on "broke" | B peaks, then drops out |
| 9 | One Portuguese account says the royal family left … within hours, with the treasury... on 550 elephants. | 49.0–55.6 / 61.8–70.4 | **Back to OUR STREET (CAM-B low), 1565_departure, night `[NEW]` torch light:** a long line of elephants with loaded howdahs files out past the gopuram. Small source tag: ONE PORTUGUESE ACCOUNT (Couto). | World (night) | — | W1, W4 | elephant footfalls (new S4), one `sfx_elephant` far off, crowd murmur | silence-leaning drone |
| 10 | The same account says most carts and oxen had gone with the army... so most people couldn't leave. | 56.2–61.1 / 70.9–78.2 | **CAM-A, dawn:** the same bazaar, no carts, no oxen; people standing in the street looking toward the east gate (callback to the oxen jam of shot 4). | World (`1565_departure`, dawn) | HOLD on the empty cart lane: the absence is the point | W1 | murmur falls to near silence | drone only |
| 11 | The victors reached the city days later. For about six months, it was looted... and torn down. | 61.5–66.4 / 78.6–85.3 | **One locked CAM-A, one street, changing over time (experiential, no counter, no text):** stalls overturned, smoke drifting, roof slabs and pillars going one by one, light cycling day → night several times, the crowd thinning to nobody. Ends on a silent, broken street. | World time-lapse `[NEW]` (time-of-day cycle + staged collapse) | ends on a 0.7 s silence (voice edit hold) | W1, W5 | `amb_fire` low, stone falls (new S5), dust; everything stops on "torn down" | **music out**: silence |
| 12 | Two years later … houses still stood... but empty. Nothing lived there, he was told, but tigers and wild beasts. | 67.2–74.5 / 86.3–95.7 | **CAM-A, 1567_empty:** roofless pavilions, grass in the street, wind moving it. Tiger: **only the grass parting and a low breath** (recommended; it is hearsay, "he was told"). Small source tag: CAESAR FREDERICK, 1567. | World `1567_empty` | — | W1 | `wind_ambience`, dry grass + low big-cat breath (new S6), crickets | none |
| 13 | So Hampi wasn't taken by breaking through its defences. It fell because its army was lost far away... no one to defend it. | 75.3–82.8 / 96.4–104.4 | **Payoff image, CAM-B high aerial:** the empty city inside its hills; the amber ridge lines from shot 6 come back intact, then a dotted line runs north to the battle site far away: the defences were there, the defenders weren't. | World + amber overlay | HOLD 0.4 s after "defend it" | W1 | wind; one deep `impact_big` tail, soft | score C (resolution) enters |
| 14 | The empire carried on, from Penukonda, and later Chandragiri, near Tirupati. But this city was never the capital again. | 83.3–89.7 / 104.9–113.0 | Map card: arrows Hampi → PENUKONDA → CHANDRAGIRI · NEAR TIRUPATI (TE labels in Telugu). On "never", the Hampi capital marker greys out. | WHY? map card | — | M1 | soft ticks per arrow | C continues |
| 15 | But Hampi's story didn't end there. The Virupaksha temple is still in worship... and every year, its chariot is pulled down this same street. | 90.2–97.2 / 113.5–122.6 | Cut from the greyed map to the real gopuram (P2) → **real chariot festival photo** (P3: the decorated car beside the gopuram), then the crowd photo (P4). The framing echoes shot 5 (callback). Chip VIRUPAKSHA CAR FESTIVAL · EVERY MARCH/APRIL. | Real photos, push + parallax | — | P2, P3, P4 | festival drums return (`amb_drums`) + crowd + rope creak (S3 reused) | warm full lift |
| CL | Closing line, voice library (EN/TE × YT/IG) | after 15 | CTA card and WHY? logo over the festival photo (FMT-04). | Brand card | — | — | click, `ui_bell` | out |

**Telugu:** same shots, Telugu chips and map labels (BR-06), shots stretched to the Telugu timings (shot 4 is 22 s in Telugu vs 16 s in English: CAM-B and CAM-A segments get longer, plus one extra beat: a close shot of a palm-leaf manuscript for ఆముక్తమాల్యద). World shots are rendered once at the Telugu length; English uses the same frames trimmed.

**Whole-film review (director):**
- Repetition: the same street is the point (DIR-16), but each era changes light, crowd and sound, so no two street shots look alike. Map cards are kept to three short stretches.
- Slideshow risk: only shots 2–3 and 15 are photos; each moves, and shot 15 has three cuts on the voice.
- Dead middle: shots 9–12 are the emotional core (departure, stranded people, ruin, emptiness) and carry the sound arc; no talking-head explanation sits there.
- Reminder placement: Shorts rules unchanged (closing line only).

## Lab consultation (filmmaking_lab README, CATALOG, animation_library, tests; pipeline/styles, remotion_effects, why_engine)
| Scene | Plan | Lab technique considered | Improves | Producer | Cost / time | Decision (proposed) |
|---|---|---|---|---|---|---|
| 1, 4–6, 9–13 | One Hampi world | **cpp-3d-styles** miniature city (#612, owner 8/10): tilt-shift, crane moves, crowds, elephant, cart (all **tested**); reusable-world guidance | continuity, camera, realism, credits (0) | Claude | 0 credits; ≈ 2,900 frames at ~1.5 s ≈ **75 min CPU** here | **use** (one world, many shots) |
| 5, 15 | festival chariot | same engine: new chariot model + rope crowd `[NEW]` | storytelling (callback) | Claude | inside the world build | use, owner approval needed (new model) |
| 9, 11 | night, time-lapse, collapse | capability map item 7 "time-of-day within one world" is **P (proposed)**; staged collapse not built | experiential destruction (owner v2.1) | Claude | +20–30 % render on those shots | use, owner approval needed (untested) |
| 2, 3, 15 | real present day | why_engine Reveal Lens (footage ↔ engine transition) | transitions | Claude | — | **not used**: a hard cut is stronger for the 3-second contrast |
| 7, 8, 14 | map | Remotion `globe-arcs` / `map-route` | — | — | — | **not used**: no real-geography mode at this scale; WHY? map card on the official India outline (`india_official.json`, Golden Sparrow) instead |
| all | — | nine Python styles (Paper-Cut fits history) | — | — | — | **not used**: would break the one-world look (owner: don't force styles) |
| — | — | three.js, Manim, Motion Canvas, HyperFrames, givemotion, SDF | — | — | — | none needed |

## Resources
### Asset register (ART-08, RS-07, LAY-05)
| ID | Asset | Source | Licence / credit | Native px | Largest on screen | Scale ≤ 1.0 | Label | Shots |
|---|---|---|---|---|---|---|---|---|
| W1 | Hampi world (street, gopuram, pavilions, hills, river) | our C++ build on cpp-3d-styles @839fc73 (MIT) | MIT notice kept | rendered 1080×1920 | 1080×1920 | yes | RECONSTRUCTION | 1, 4–6, 9–13 |
| W2 | stalls, gem trays, laden oxen | same | same | — | — | yes | RECONSTRUCTION | 4 |
| W3 | festival chariot + rope crowd `[NEW]` | same | same | — | — | yes | RECONSTRUCTION | 5 |
| W4 | elephant train with howdahs (night) | same (elephant tested) | same | — | — | yes | RECONSTRUCTION | 9 |
| W5 | collapse/smoke/time-lapse `[NEW]` | same | same | — | — | yes | RECONSTRUCTION | 11 |
| P1 | Virupaksha gopuram over ruined pavilions, monkeys | Unsplash `tJzOzX9qkQY`, Noor Sharma | Unsplash Licence (commercial OK, credit as courtesy) | 3239×2159 | 1215×2159 crop → 1080×1920 | 0.89 ✓ | HAMPI · TODAY | 2, 3 |
| P2 | Virupaksha gopuram, temple court | Unsplash `8HYfwI4LNXU`, Sandip Kalal | Unsplash Licence | 3883×5825 | 1080×1920 | 0.28 ✓ | — | 15 |
| P3 | Virupaksha temple car beside the gopuram | Unsplash `CTI-_aVmLsM`, Venu Jampana | Unsplash Licence | 3024×4032 | 1080×1920 | 0.48 ✓ | CAR FESTIVAL | 15 |
| P4 | car festival crowd photographing the chariot | Unsplash `Btjhskyfj7M`, Venu Jampana | Unsplash Licence | 3024×4032 | 1080×1920 | 0.48 ✓ | — | 15 |
| P5 | gopuram among boulders at dusk (spare / world reference) | Unsplash `2J6ufjGF6EA`, Noor Sharma | Unsplash Licence | 4949×3712 | reference | — | — | reference |
| M1 | India outline | `videos/2026-11-08_long_golden_sparrow_s1/visuals/pipeline/india_official.json` (owned, used before) | owned | vector | — | — | MAP | 7, 8, 14 |

P3/P4: the photographer's captions don't name the event; the car and gopuram are clearly Virupaksha. Downloads recorded through the Unsplash API. Photos are in the workspace only (not pushed).

**Real video:** none found with a free commercial licence (searched Wikimedia Commons, Pexels, Pixabay; Commons is not reachable from this workspace). If you have your own Hampi clips, or want a paid stock clip, the opening and the festival can swap to video with no other change. Best exact-angle still for shot 2, if you can download it yourself: Commons *"Virupaksha Temple and Bazar, Hampi, Karnataka.JPG"* (Balajiworld, the street axis looking west to the gopuram; licence to confirm on the page).

### Sounds (SD-04: owned first)
Owned and used: `amb_bazaar`, `amb_crowd`, `amb_drums`, `sfx_war_drums`, `amb_battle`, `boom_distant`, `sfx_elephant`, `wind_ambience`, `amb_fire`, `sub_knock`, `impact_big`, `ui_bell`.
New, ElevenLabs Sound Effects (≈ 50–150 credits each with the current discount; exact quote before generating):
- S1 gem/coin clink at a stall · S2 ox bells and bullock carts on stone · S3 temple-chariot wheels and rope creak with crowd pulling · S4 slow elephant footfalls on stone, night · S5 stone slabs and pillars falling at a distance, dust · S6 dry grass in wind + one low big-cat breath.

### Music (MU-01)
Your Gemini tracks: `where_the_river_bends` (used in Charminar; wonder → resolution) for A and C, and `beneath_the_heavy_swell` (Golden Sparrow) for B (tension, battle). Silence from shot 11 to 12 is deliberate.

### Credits (CR-02)
Voice used **1,868** (EN 888 + TE 915 + TE beat-15 pickup 65; the TE take stopped mid-sentence at 123.7 s). Remaining 332,363. New SFX ≈ 300–900. Visuals 0.

## Opening preview (WF-02), next after approval
Shots 1–4 start (EN 0–16 s, TE 0–16 s) with sound: world 1520 street → hard cut to today on "streets" → question → "Let's go back. 1520." crane. This tests the 3-second contrast and the world's look before the full ~75 min render.
