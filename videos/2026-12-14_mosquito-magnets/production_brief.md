# Production brief · "Why do mosquitoes bite you and not your friend?" (standalone Short, EN + TE)

Rules: main `a6c60d0` (Mode A, Dec 12, 2026).
- **Status:** script v2. The owner delegated every remaining decision on Dec 12 ("Take every decision yourself and give me the final output. But follow all the rules."). That message stands in for every approval gate in WF-01 for this video: the final script, the scene sheet and styles, the stills, and the render. Each decision is logged below.
- **Topic agreed:** Dec 10, 2026 (owner chose #2 of six). Owner's direction: "Do better from the scripting itself. Keep it interesting, like a friend explaining to another friend. Keep it more natural."
- **Format:** Connected Curiosity (ST-12), following a person (ST-14). Sandeep and his friend sit on a Hyderabad terrace at sunset. Sandeep is the bitten one; the friend says the myth. Experiential (ST-15): you hear the whine and feel the slap before any word.
- **Length (FMT-01):** EN 1:22 and TE 1:35, both including the closing.

## What changed from v1 to v2 (critique of Dec 10, evaluated against our rules)
- **Myth:** the friend says the myth himself ("Sweet blood, bro"), and the narrator answers with the evidence: "no good evidence for it." This replaces v1's flat "Your blood has nothing to do with it."
- **×100:** stated exactly as the study reports it. It is an attractiveness score, from the first round of eight people, compared against last place.
- **Removed:**
  - "Soap doesn't wash it off." A 2023 iScience study found that some soaps raise attraction and some lower it (VanderGiessen et al.).
  - The 30 m figure and "only females bite": accurate, but filler for this story.
- **Kept against the critique:**
  - The cheese line (NIH Record).
  - "Three years later" (Vosshall, NPR; the paper). It is now scoped as "in that study".
  - The twist line "No people. No blood. Just the smell."
- **Telugu:** rewritten as natural speech, not a translation. Subject 33 is "ఆ వ్యక్తి" because the study doesn't publish the subject's gender.

## Script v2 (voiced exactly; EN · TE in `edit/lines.py`)
S = Sandeep, F = his friend (voice "Sumanth"), N = Sandeep narrating.

| # | EN | Picture (style) |
|---|---|---|
| 0 | [mosquito whine → SLAP] | M clip's last moment: she is about to bite → hard cut on the slap to T1 (FOOT) |
| S1 | There are five of us here... why do they only bite me? | T1: Sandeep slaps, checks his palm, scratches (FOOT · DRAMATIZED) |
| F1 | Sweet blood, bro. | T1: the friend laughing |
| N1.1 | Everyone's heard that one. There's no good evidence for it. | T1's last frame keeps pushing in on the laughing friend; "SWEET BLOOD"? then the stamp NO GOOD EVIDENCE; the scent marker appears on Sandeep's arm (drawn over footage) |
| N1.2 | A mosquito finds you with three things: your breath, your heat, your smell. | M clip (macro): 1 · BREATH (CO2), 2 · HEAT, 3 · SMELL, each on its word; marker YOUR SMELL on the skin (FOOT + drawn chips) |
| N1.3 | But your friend breathes too. He's warm too. So why you? | Thermal view of the terrace (code-drawn, ILLUSTRATIVE): both breaths drawn on "breathes", ≈ 37°C on both on "warm", the friend's own marker; a push to Sandeep on SO WHY YOU? |
| N2.1 | In 2022, scientists in New York had exactly the same question. | Lab plate (L frame), slow push: 2022 · NEW YORK, ROCKEFELLER UNIVERSITY · VOSSHALL LAB (RECREATION) |
| N2.2 | People wore nylon sleeves on their arms for hours, soaking up their skin's smell. | Drawn diagram (the film's drawn look): the sleeve slides onto an arm at "nylon"; a clock fills, 6 HOURS; the scent markers rise from skin into the nylon |
| N2.3 | Then they put two sleeves at the two ends of a box... and let the mosquitoes in. | Lab plate: SLEEVE A and SLEEVE B on their words → L clip starts at "mosquitoes" |
| N3.1 | No people. No blood. Just the smell. | L clip, darkened; three stamps on their words in silence (the twist; music out) |
| N3.2 | And the mosquitoes still had a favourite. | L clip: the swarm streams to the right sleeve, the camera follows; THE FAVOURITE |
| N3.3 | Subject 33. In the first round of eight people, that person's smell scored over a hundred times more attractive than last place. | **Ready style: 3D Data Chart** (`chart_3d`): SUBJECT 33 100× · NEXT BEST 25× · LAST 1×, header ATTRACTION SCORE · ROUND 1 · 8 PEOPLE, source line |
| N4.1 | So what was different? Their skin. | Terrace plate: the marker on Sandeep's arm grows into the closer view (continuous zoom) |
| N4.2 | Your skin makes its own oil. Tiny bacteria living on it eat that oil and turn it into acids, with a smell a bit like cheese. | S clip (microscopic, ILLUSTRATIVE · NOT TO SCALE): SKIN OIL (SEBUM), BACTERIA EAT IT, → ACIDS, SMELL ≈ CHEESE on their words |
| N4.3 | The favourites had far more of these acids, called carboxylic acids. | S clip's last frame keeps pushing; the marker grows: CARBOXYLIC ACIDS, FAVOURITES: FAR MORE |
| N4.4 | And in that study, three years later... the favourites were still the favourites. | L clip's last frame (the right chamber): IN THAT STUDY · 3 YEARS LATER, STILL THE FAVOURITE |
| F2 | So... not sweet blood? | T2 callback (FOOT): the friend leans in |
| S2 | Nope... cheese! | T2: both laugh, the camera pulls back; CHEESE. stamp |
| CL | Closing line from the voice library + CTA card + WHY? logo over T2 (FMT-04) | |

- **Subject marker (DIR-16):** an amber dot with three rising scent wisps, labelled YOUR SMELL, THEIR SKIN and so on. Every join is a Reveal Lens opening from it, except the opening slap, which is a deliberate hard cut matched on the arm.
- **Styles (DIR-01, CLAUDE.md 6–8):**
  - One of the nine Python styles, 3D Data Chart (N3.3), because a ranking is exactly what it's for.
  - The other scenes are generated footage or code-drawn treatments over plates.
  - No Remotion effect, because none fitted better than footage.
- **Holds (DIR-02):** none. Every plate moves, and each one adds a chip or marker change within about 2 s.

## Assets
| Asset | Source | Use | Notes |
|---|---|---|---|
| T_frame, M_frame, L_frame, S_frame | gpt-image-2.5 (2K), private (`/home/claude/private_refs/mosq/`) | start frames, plates | Sandeep's likeness: never in the repo |
| T1 8 s, T2 10 s, M 6.6 s, L 8 s, S 8 s | MiniMax H3 2K from the frames | footage | DRAMATIZED / RECREATION / ILLUSTRATIVE labels |
| Voices | ElevenLabs v4: Sandeep EN/TE clones, friend "Sumanth" | all lines | one take each |
| mosquito_whine, skin_slap, amb_rooftop_evening, amb_lab | ElevenLabs SFX v2 (Dec 12), added to `sfx/` + catalog | story sound | SD-01: realistic, no hiss or kids' pops |
| tick, sub_knock, stamp, ticker_run | `sfx/` library | chips, stamps, chart | |
| the_quiet_meridian | `music/` (owner's track) | bed | MU-01 |

## Sound cue sheet (SD-06, MU-03)
- **0–0.6 s:**
  - The whine rises to its closest point.
  - The slap cuts it on T1's first frame.
- **Terrace (T1, plate, thermal):**
  - Rooftop evening ambience, low.
  - A knock on NO GOOD EVIDENCE.
  - Ticks on breath, heat and smell.
  - A knock on SO WHY YOU?
- **Music:**
  - In at N1, under the explanation.
  - Out for "No people. No blood. Just the smell."; the three stamps are heard in silence.
  - Back in on "favourite".
  - Hushed for the callback dialogue.
  - Resolves under the closing.
- **Lab:**
  - Room tone.
  - Ticks on 2022, hours, and each sleeve.
  - The chart's ticker while the bars grow, and a knock on the hero bar.
- **Skin:**
  - Ticks on oil, bacteria and acids.
  - Knocks on cheese, carboxylic and "still".
- **Callback:**
  - Rooftop ambience.
  - A faint far whine.
  - A knock on "cheese!".

## Sources (RS-01, RS-02; checked Dec 10 and Dec 12, 2026)
| ID | Claim | Source |
|---|---|---|
| M1 | Volunteers wore nylon sleeves on the arms for 6 hours; Cell, 2022; carboxylic acids; stable over years | NIH Research Matters, Nov 1, 2022: https://nih.gov/news-events/nih-research-matters/skin-compounds-associated-attractiveness-mosquitoes |
| M2 | Subject 33: 4× the next, over 100× the least attractive; 8 people in the first round; Rockefeller University, New York | Rockefeller University news: https://www.rockefeller.edu/news/33019-why-mosquitoes-bite-some-people-more/ |
| M3 | Sebum, eaten by skin bacteria → carboxylic acids; smell like stinky cheese | NIH Record, Dec 9, 2022: https://nihrecord.nih.gov/2022/12/09/vosshall-s-research-reveals-some-people-really-are-mosquito-magnets |
| M4 | Magnets were still magnets three years later | NPR interview with Leslie Vosshall: https://www.npr.org/transcripts/1130725600 |
| M5 | Attractiveness stable over time | Scientific American: https://www.scientificamerican.com/article/some-people-really-are-mosquito-magnets-and-theyre-stuck-that-way |
| M7 | Mosquitoes use CO₂ (breath), body heat and skin odour | Rockefeller University news (M2); NIH (M1) |
| M8 | No good evidence that "sweet blood" decides who gets bitten | The Conversation / SBS: https://www.sbs.com.au/news/article/mondays-medical-myth-mosquitos-prefer-sweet-blood/coo41z18x |
| M9 | De Obaldia et al., "Differential mosquito attraction to humans is associated with skin-derived carboxylic acid levels", Cell 185(22), 2022 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10069481 |
| M10 | Soap changes attraction both ways (why the soap line was cut) | VanderGiessen et al., iScience, May 2023: https://pmc.ncbi.nlm.nih.gov/articles/PMC10214466 |

Wording checks (RS-04):
- "over a hundred times more attractive than last place, in the first round of eight people" (M2, M9).
- The chart's NEXT BEST 25× is derived from "4× the next" (100 ÷ 4). The chart labels it "vs last place".
- "Far more of these acids" follows the paper's association. The script never says the acids cause bites.
- "In that study, three years later" (M4, M9).
- ≈ 37°C is shown as an illustrative thermal value, with no claim attached.

## Credits (actual, CR-01)
| Item | Credits |
|---|---|
| Voices EN + TE (16 lines, one take each) | 1,082 |
| 4 start frames, 2K (50% MCP discount) | ≈ 336 |
| 5 clips, 2K, 40.6 s | list 15,756; ≈ 7,880 with the 50% MCP launch discount (5 of 10 discounted video slots used) |
| 4 SFX | 47 |
| **Total** | **≈ 9,350 with the discount, ≈ 17,200 at list** (target 35,000). Account after the run: 270,330 of 609,673 used this month |
