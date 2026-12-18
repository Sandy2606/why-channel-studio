# Google Flow prompts: Vizag Harbour, three paper pop-up clips

Each clip has a START and an END picture made from one 3D paper model with the same camera and light. Flow only has to animate between them, so the hill, coast and town can't drift.

## Settings (same for all three)
| Setting | Value |
|---|---|
| Mode | Video → Frames (first frame + last frame), on the web version of Flow |
| Model | Omni Flash 1.2. If it won't take a last frame, use Veo 3.1 at 8 s |
| Shape | 9:16. Flow starts on 16:9, so change it before you generate |
| Length | Clip A 8 s, Clip B 10 s, Clip C 10 s |
| Outputs | x1 |
| Draft, then final | 360p first. If the motion is right, 720p |

About 3 Flow credits a second at 720p: 24 + 30 + 30 = 84 for one final of each, plus about 28 for drafts. Trust the price Flow shows.

If Flow adds sound, ignore it. I'll remove it.

---

## Clip A: manganese and the railway (8 s)
- **First frame:** `Vizag_ClipA_START_mine.png`
- **Last frame:** `Vizag_ClipA_END_train_at_beach.png`

**Prompt (copy all of it):**

```
A handcrafted vintage pop-up book, photographed as a macro miniature under warm studio light. The camera is completely locked and never moves.

The scene starts exactly on the first frame: a terraced paper mine hill on the left, a steam train waiting beside it, and small card buildings and trees lying flat on the page.

First, the flat card sheds, the timber loading stage, the houses and the trees hinge upright one after another, from the back of the page to the front, each turning on a fold line at its base and settling with a tiny bounce. Then the black paper steam locomotive with its tender and five red ore wagons rolls forward, following the curved track all the way from the mine to the beach. The wheels turn. Small cut-paper puffs of smoke rise and drift. The train slows and stops at the red buffer where the rails end at the beach. Out on the water, the small wooden boats rock gently and the layered paper waves slide left and right.

Every piece is stiff cardstock with visible thickness, cut edges and real miniature shadows. Pieces only rotate on folds, roll or slide. The hill, the track, the coastline, the sun and the sky stay exactly where they are. End exactly on the last frame.

Avoid: camera movement, zoom, morphing, melting, pieces fading in or out, a second train, extra wagons, extra ships, new tracks, modern machinery, tall steel towers, people, hands, text, letters, numbers, logos.
```
- **Script:** line 5.
- **In:** the small boat from line 4 rides a wave up the beach; the wave's white foam edge wipes into the paper sea.
- **Out:** the train stops at the buffer; hard cut on the stop to the C++ view from the sea for "Where would you put it?"

---

## Clip B: the swamp becomes a harbour (10 s)
- **First frame:** `Vizag_ClipB_START_swamp.png`
- **Last frame:** `Vizag_ClipB_END_harbour.png`

**Prompt (copy all of it):**

```
A handcrafted vintage pop-up book, photographed as a macro miniature under warm studio light. The camera is completely locked and never moves.

The scene starts exactly on the first frame: a paper coastline seen from the sea, with a big layered hill on the left, a small town with orange roofs on the right, and a wide green-brown paper swamp behind them, crossed by one narrow winding creek.

The swamp slowly transforms into a harbour. The paper reeds fold down flat. The thin sheets of mud and the pale pools slide away in layers, one under another, like pages being pulled through slots. Beneath them a deep dark-blue basin is revealed, first as a round pool behind the hill, then as a long arm curving to the right behind the town. Straight grey card walls fold up around its edge. Next the winding creek widens and straightens into one clean deep-blue channel running from the basin to the sea, and the pale sandbar at its mouth slides away. Last, three small sheds and four small cranes hinge upright beside the basin, and one small black cargo ship with a red funnel glides into place at the quay. The layered paper waves keep sliding left and right the whole time, and part to leave the channel open.

The big hill on the left, the small hill with the white house, the town, the stone jetty, the beach, the small boats, the distant hills, the sun and the sky stay exactly where they are and do not change at all. Every piece is stiff cardstock with visible thickness, cut edges and real miniature shadows. Pieces only fold, slide or rotate on hinges. End exactly on the last frame.

Avoid: camera movement, zoom, morphing, melting, the hill changing shape, the town moving or growing, new hills, new islands, a lighthouse, a bridge, a breakwater, extra ships, modern container cranes, skyscrapers, people, hands, text, letters, numbers, logos.
```
- **Script:** lines 8 and 9.
- **In:** line 7 ends in the C++ version of this same view, so the cut to the first frame is nearly invisible.
- **Out:** the last frame matches the C++ harbour view. The channel glows amber there, then the camera dives under the water for the sand.

---

## Clip C: the city grows around the harbour (10 s)
- **First frame:** `Vizag_ClipC_START_harbour_1933.png`
- **Last frame:** `Vizag_ClipC_END_industry.png`

**Prompt (copy all of it):**

```
A handcrafted vintage pop-up book, photographed as a macro miniature under warm studio light. The camera is completely locked and never moves.

The scene starts exactly on the first frame: a paper harbour seen from the sea, with a big layered hill on the left, a deep-blue channel in the middle, a small town with orange roofs on the right, and a small island of rocks in the sea at the lower left.

The harbour grows in three clear steps, with a short pause after each. Step one: on the flat green ground to the left of the basin, behind the big hill, a shipyard folds up from the page. A wooden frame rises, the red hull of a ship unfolds inside it, two workshop sheds hinge upright, and one yellow crane swings up. Step two: further back, a small refinery unfolds. A row of round white tanks rises from the page layer by layer, then two slim red-and-white chimneys and three thin grey columns hinge upright. Step three: on the right, behind the orange-roofed town, small cream, yellow and teal city buildings pop up one after another. The layered paper waves slide gently left and right the whole time.

The big hill, the small hill with the white house, the old town, the channel, the basin, the quay, the ship at the quay, the rock island, the stone jetty, the small boats, the distant hills, the sun and the sky stay exactly where they are and do not change. Every piece is stiff cardstock with visible thickness, cut edges and real miniature shadows. Pieces only fold, slide or rotate on hinges. End exactly on the last frame.

Avoid: camera movement, zoom, morphing, melting, the hill changing shape, the channel moving or closing, the rock island moving or joining the land, new islands, a lighthouse, a bridge, extra ships, glass skyscrapers, container cranes, thick smoke, fire, people, hands, text, letters, numbers, logos.
```
- **Script:** line 18.
- **In:** line 17 ends with the ship reaching still water in C++, then a cut to this first frame.
- **Out:** hold the last frame for half a second, then dissolve to a licensed present-day view of Vizag.

---

## Check before you send each clip
- The big hill is on the left and never changes shape.
- The town, jetty and boats stay put.
- One train in A. One ship at the quay in B and C, plus the hull in the shipyard in C.
- Nothing melts or fades in. No text appears.
- The last moment matches the END picture.

If a clip fails twice, stop and send me the better one. I can render the same move in our own paper engine for no credits. It takes about 75–95 minutes a clip.

## How the clips join the C++ world
1. **One model.** These pictures come from our C++ paper code (`flow/src/vizag_paper.cpp`), so the film's C++ shots can use the same hill, coast, channel, colours, sun and lens.
2. **Same camera at each join.** C++ holds the same camera just before Clip B and just after Clips B and C.
3. **Who does what.** Flow: mine and train, swamp to harbour, the city growing. C++: the ship sinking, boat ride, choosing the site, sand under water, trap, breakwater and the 1933 arrival, because those must be exact.
4. **In the edit.** I match colour and grain, conform to 30 fps, trim to the narration, and add labels, dates and sound. Nothing in Flow carries text.
5. **Labels.** A and B: ILLUSTRATION. C: ILLUSTRATIVE TIMELINE. Real photos and footage are labelled separately.

## What is simplified in these pictures
- Scale is not exact. Hills, buildings and ships are enlarged, and the basin has one arm instead of three.
- Clip A squeezes a journey of several hundred kilometres onto one page. The ore line did not end on an open beach; that shows the problem, not a real place.
- The order of digging and building is illustrative.
- The modern outer harbour (1970s) and the present lighthouse are left out on purpose.
