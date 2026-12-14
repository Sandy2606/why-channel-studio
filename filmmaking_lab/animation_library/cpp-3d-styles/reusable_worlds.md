# Reusable worlds: one built world, many shots (guidance, not a rule)

**Optional.** Consider this while writing a scene sheet (WF-01, after script approval). It is not a compulsory production rule.

## Idea
Instead of generating every scene separately, build **one consistent world** in code and film several shots inside it. In C++ 3D Styles a world is a C++ struct (`City`, `Valley`, `Engine`) and a shot is only a camera path plus a time range, so extra shots cost render time, not new modelling.

## Why it helps
- Continuity: the same buildings, light and weather in every shot.
- Lower cost: modelling is paid once; shots are cheap to add or re-time (English and Telugu durations).
- Continuous journeys: aerial → street → close-up without cuts, as the owner liked in Clip C and the city-builder Charminar style.

## What one world can supply (example: the miniature city)
| Shot type | How | Status |
|---|---|---|
| Aerial establishing | High crane over the gate (Clip C) | Tested |
| Street-level journey | Camera at ≈1.6 m moving along the bazaar | Proposed |
| Close-up | Narrow lens on a jharokha or spice stall, tight focal plane | Proposed |
| Environmental change | Sun angle, festival lamps, monsoon fog as parameters of the same world | Proposed |
| Continuous move | One spline from aerial down to street level | Proposed |

## How to plan it in a scene sheet
1. List the shots that happen in the same place and era.
2. If three or more share a place, propose one world for them; name its engine family (`lens.hpp` recommended).
3. Name the camera path and time range per shot.
4. Keep the world's parameters (era, time of day, crowd density) in one header so both languages and later videos reuse it.
5. Use separate techniques for shots that don't fit the world; don't force them in.
