# The Journey After You Flush · production proposal (v1, Dec 3, 2026)

**Status:** PROPOSAL for the owner + ChatGPT review. Narration is owner-approved and locked. No paid generation, voice or render has started (approval gate).
**Question:** Where does the water go after you flush? · **Format:** standalone vertical Short/Reel, EN (New York City · Newtown Creek · East River) and TE (Hyderabad · Nagole · Musi), YT + IG (→ FMT-09).
**Release:** proposed Sat Dec 12, 2026, the next free slot after Maps traffic (Wed Dec 9). Owner to confirm (→ WF-04).
**Rules:** why-channel-studio `main` @ `202afb7`. Workspace set up (`setup.sh`).
**Rule conflict to report:** `CLAUDE.md` item 4 says "use only the real recordings in `sfx/`", but SD-01 v2 (user Nov 27) allows ElevenLabs-generated and clip-native SFX. SD-01 is newer and user-approved, so this plan follows SD-01. `CLAUDE.md` should be updated to match (WF-05).

---

## 1. Factual verification (checked Dec 3, 2026)

### Verdict
**No correction is required.** Every narration line is supported. One wording change is **optional** (E16), and two Nagole details rest on secondary sources only. They should be confirmed with HMWSSB/Ramky if possible, but the narration doesn't need to change.

| # | Claim (line) | Verdict | Source (checked 2026-12-03) |
|---|---|---|---|
| 1 | Nagole STP, 320 MLD = "రోజుకి 32 కోట్ల లీటర్లు" (T08) | ✅ CONFIRMED as design capacity. Note: the line says "can treat" (శుద్ధి చేయగల), which is correct. | Indian Infrastructure, Jul 19 2024 (trial run of the 320 mld Nagole STP on Jul 15 2024); Water Digest, Jul 17–18 2024 (3 modules, 320 MLD, SBR); HyderabadMail 2024 roundup (Nagole 320 MLD commissioned) |
| 2 | Nagole uses SBR | ✅ CONFIRMED | Construction World, Jan 1 2025 (largest STP in India using SBR; aeration → settling → decanting in the same basin); Water Digest Jul 2024 |
| 3 | **Two plants at Nagole** (visual risk, not a narration error) | ⚠ The older **172 MLD UASB plant** (2008–09) sits on the same site, next to the new 320 MLD SBR plant. Every Nagole visual must show the **320 MLD SBR** plant, never the old one. | Hans India, Sep 26 2025 (legacy Nagole 172 MLD); CSE/NRCD evaluation (172 MLD UASB, discharge to Musi) |
| 4 | Nagole: screening / grit removal (T09) | ◐ SECONDARY. Water Digest lists a "primary treatment unit" before the SBR basins; screens + grit chambers are the standard primary unit for SBR STPs. No plant-specific page names them. | Water Digest Jul 2024; typical SBR flow sheet |
| 5 | Nagole: disinfection (T15) | ◐ SECONDARY. Water Digest lists a **chlorine contact tank**. Supports "హానికరమైన సూక్ష్మజీవులను తగ్గించేందుకు" (reduce, not eliminate), which is correctly cautious. | Water Digest Jul 2024 |
| 6 | Nagole treated water returns to the Musi (T16) | ◐ SUPPORTED, not plant-specific. The plant sits on the Musi bank. NGT/CPCB record that treated sewage from Hyderabad STPs reaches the Musi directly or via nalas. Water Digest adds that treated water is also meant for agricultural reuse. | NGT order OA 426/2018 (CPCB); HMWSSB/CSE presentation ("let into river Musi"); Water Digest Jul 2024 |
| 7 | Nagole serves "some areas" (T07) | ✅ Saidabad, Malakpet, LB Nagar, Yakutpura and others. "కొన్ని ప్రాంతాల" is accurate. | Water Digest Jul 2024 |
| 8 | NYC: more than 6,000 miles of sewer pipes (E07) | ✅ CONFIRMED (DEP's own figure) | NYC DEP, Wastewater Treatment Plants page |
| 9 | Wastewater travels beneath the East River to Newtown Creek (E08) | ✅ CONFIRMED. The Manhattan Pump Station (E 13th St & Ave D) pumps through a deep tunnel beneath the East River (since 1968). Only part of the flow does this, and "Some of that wastewater" is correct. | NYC DEP plant fact page (wpcpPlantnc); ENR; NYC ESCR EIS ch. 5.8 |
| 10 | Newtown Creek receiving water = East River | ✅ CONFIRMED | NYC DEP plant page; DEP plant fact page |
| 11 | Newtown Creek: screens + grit removal (E09) | ✅ CONFIRMED. Screens, then grit chambers/detritors. **Newtown Creek has no conventional primary settling tanks**: it uses detritors in their place. The English script's omission of primary settling is therefore accurate, and the NYC visuals must not show primary clarifiers. | ENR (Newtown Creek: screens → grit chambers → aeration → settling → chlorination → East River; detritors in lieu of primary tanks); DEP BNR feasibility site plan (grit removal tanks, aeration, sedimentation) |
| 12 | Newtown Creek: activated sludge (air pumped in, organisms break down waste) (E13) | ✅ CONFIRMED. High-rate (modified) activated sludge, upgraded with step-feed nitrogen removal. Some settled sludge is returned to the aeration tanks. | DEP plant fact page; DEP treatment-process page |
| 13 | Solids settle, clearer water (E14) | ✅ Final settling tanks (a separate tank, unlike the SBR) | DEP treatment-process page |
| 14 | Disinfected (E15) | ✅ Sodium hypochlorite | DEP treatment-process page; ENR |
| 15 | "Millions of tiny living workers" (E11) | ✅ True, and a large understatement: an aeration tank holds vastly more than millions. Not misleading, so no change. | — |
| 16 | "Not every drop makes it through this system" (E17 / T17) | ✅ NYC: about 60% of the city is on combined sewers; **398 CSO outfalls discharge about 18 billion gallons a year** in rain. Hyderabad: about 1,950 MLD generated against 1,878 MLD of total STP capacity after the 2022–25 build-out; nalas not yet intercepted still carry sewage into the Musi. | NYSDEC NYC CSO page; DEP Citywide LTCP; Hans India Sep 26 2025; NGT OA 426/2018; The South First, 2026 (opinion: 51 nalas on the 30 km city stretch) |
| 17 | Does anything imply all households / all wastewater follow this route? | ⚠ The narration doesn't ("Some of that wastewater", "కొన్ని ప్రాంతాల"). **The visuals could.** Rules for the visuals: the map shows only each plant's real service area; one on-screen chip per city: EN `1 OF 14 PLANTS · NYC DEP`; TE `నగరంలో ఉన్న ఎన్నో STPల్లో ఇది ఒకటి · HMWSSB`; the EN building sits inside the Newtown Creek catchment (Manhattan east side, e.g. the East Village). | DEP plant page (south and east midtown Manhattan, NE Brooklyn, W Queens); 14 WRRFs |

### Optional wording change (owner decides; not required)
| Original (E16) | Suggested | Reason | Source |
|---|---|---|---|
| "And finally, the treated water returns to the river." | "And finally, the treated water flows out into the East River." | NYC's drinking water comes from upstate reservoirs, not the East River, so "returns" implies a loop that doesn't exist. Also the East River is a tidal strait. The change is precision only; the original is not false enough to require it. TE "తిరిగి మూసీ నదిలోకి" can stay: Osman Sagar and Himayat Sagar sit on the Musi system. | NYC DEP water supply; DEP plant page |

### To confirm, if the owner can (no narration change either way)
- Nagole's treated-water outfall location (for an accurate final shot) and the screen/grit units. A message to HMWSSB or Ramky (Hyderabad STPs Ltd) asking for 2–3 official photos with permission would settle both and solve the biggest visual risk (§6).

---

## 2. Narration durations (estimate)
From measured rates in the Maps brief (EN ≈ 16 chars/s, TE ≈ 14.8 chars/s, plus about 0.35 s per sentence break), plus five story-sound moments (flush, upstairs flush, air switching off / weir, river, rain ≈ 5 s) and the closing line (≈ 5 s).

| | Narration chars | Speech | + sound moments + closing | **Estimated runtime** |
|---|---|---|---|---|
| EN | 994 | ≈ 69 s | ≈ +10 s | **≈ 1:19** |
| TE | 1,029 | ≈ 76 s | ≈ +10 s | **≈ 1:27** |

Both are well under 3:00 (→ FMT-01). The UPI estimate ran long once (+37 s), so treat these as ±10% until the voices are generated. Footage is sized to the longer TE track and trimmed for EN (→ DIR-13).

---

## 3. Creative direction: FOLLOW THE WATER

**The protagonist is one parcel of water, and the viewer never loses it.** A thin **amber tracer**, a code-drawn soft amber edge around "our" water, rides with it through every technique: the bowl, the pipes, the map line, the screen, the microscope, the tank, the river. Labels: EN `YOUR FLUSH`, TE `మన నీళ్లు`. It is honest graphic language, like the blue dot in the Maps Short, not fake dye, and it gives the 8 technique changes one continuous subject (→ DIR-12, DIR-14, ST-15).

**Shape of the film:** a descent and a shrink, then a release.
`bathroom → stack → street → city → plant → (shrink) microscopic → (grow) tank → river → rain`
The camera keeps one direction of travel: **down and inward** until the micro world, then **out and up** into daylight at the river. The rain twist calls back to the street from scene 4, so the ending reuses a place the viewer already knows.

**One master, two cities.** The science and the camera language are shared. The city, facility, tank configuration, river, sounds and text are localized.

| Shared master (built once) | City-specific |
|---|---|
| Bowl vortex dive · bar-screen clip · aeration surface · the whole microscopic sequence · grit-chamber cutaway · disinfection cutaway · amber tracer · music · cutaway art style | Flush mechanism + bathroom · building and street (the same rig, re-dressed) · network map (real OSM geography) · EN East River tunnel / TE capacity card · facility imagery · **separation: SBR (TE) vs activated sludge + final settling (EN)** · river footage · rain/overflow scene · text and sounds |

**Visual language per technique (chosen per beat, → DIR-14, DIR-15)**
- **Cinematic generated footage** only for tactile, universal moments the viewer must *feel* (flush, debris on the screen, churning air, the floc world). Never for a named real place.
- **Real licensed imagery** for every named place: the facilities, the rivers and the overflows. Labelled and credited.
- **Code-built "architectural section" cutaways** (cream walls, ink linework, amber water, soft shadow; a deliberate technical-illustration look rather than attempted photorealism, so our renderer's limits don't show) for hidden mechanisms: plumbing, sewers, tanks.
- **A real microscope image** to anchor the micro world, so the spectacle is grounded in reality before anything is reconstructed.

---

## 4. Scene sheet (v1)

Times are EN / TE in seconds (estimates). "Gen" = generated footage (ElevenLabs, image-to-video from ChatGPT frames). "Code" = our tools (`why_engine` for the 3D section rig and the map; Python/Remotion for 2D cutaways, overlays and captions). Captions and every number, label and chip are code-drawn (→ DIR-13, LAY-02).

### S01 · The flush (EN 0.0–3.4 · TE 0.0–3.6)
- **Narration:** [0–1.0 flush sound alone, → SD-06] E01 "You flush. The water disappears." / T01 "ఫ్లష్ కొట్టగానే మన పని అయిపోయింది."
- **Sees:** frame 1 is already mid-action: a finger presses the flush (**NYC:** a chrome lever on a white tank in a pre-war bathroom with subway tile; **HYD:** a dual-flush button on a concealed-cistern plate in a modern apartment bathroom, health faucet visible). Hard cut at 0.6 s to top-down macro of the bowl: water erupts into a vortex.
- **Moves:** the lever/button travels, water rushes and spirals, and the waterline drops.
- **Camera:** locked macro on the button, then a top-down vortex shot with a slow push toward the drain.
- **Transition:** the vortex continues into S02 with no cut.
- **Art:** bright, clean morning light; frame 1 bright and readable (→ DIR-08); no toilet contents ever shown, only clear water.
- **Method:** Gen, city-specific clip (G1-NY / G1-HY) from a city start frame plus the **shared** vortex end frame.
- **Sound:** the city's real flush is the story sound: NYC tank-lever clunk + roar; HYD push-button + concealed-cistern rush. No music yet.
- **Why:** the user asked for immediate action and a recognizable sound. Two different mechanisms are a cheap, true localization; a shared end frame makes S02 identical for both languages.

### S02 · Over for you, not for the water (EN 3.4–8.5 · TE 3.6–6.6)
- **Narration:** E02–E03 "For you, it's over. But for that water, the journey has only just begun." / T02
- **Sees:** we dive with the vortex into the dark trapway. On "that water", the amber tracer ignites around the swirling parcel (`YOUR FLUSH` / `మన నీళ్లు`).
- **Moves:** the water drains, then the camera falls through the trap's S-bend into darkness.
- **Camera:** continuous forward dive (the end of the G1 clip).
- **Transition:** darkness → the bathroom wall "peels" into section (a hard light edge sweeps across) → S03.
- **Method:** Gen (end of G1) + code tracer overlay, motion-tracked.
- **Sound:** gurgle into pipe echo; a low, curious music entry.
- **Why:** this is the protagonist's introduction; the tracer marks it once, here, and never leaves it.

### S03 · Where does it go? (EN 8.5–13.2 · TE 6.6–13.2)
- **Narration:** E04–E05 "Where does it actually go? Let's follow it beneath New York City." / T03–T04 "హైదరాబాద్‌లో … ఎక్కడికి వెళ్తాయి? రండి… ఆ నీళ్లతో పాటే వెళ్దాం."
- **Sees:** the reveal of the hidden world: the camera pulls back through the wall, and the bathroom becomes a **section of the whole building** (NYC 5-storey East Village walk-up; HYD G+5 apartment block). Every flat's bathroom, the vertical soil stack, the basement and the street are all visible at once. Our amber water drops into the stack.
- **Moves:** the walls go from solid to section in a short wipe; the amber water runs down the pipe.
- **Camera:** pull-back + tilt down, ending framed on the stack.
- **Transition:** continuous into S04 (same 3D scene).
- **Art:** architectural-section style (§3). Warm interiors, ink outlines, the pipes the only saturated element (amber = ours, cream = everyone else's).
- **Method:** Code, `why_engine` section rig (one rig, two dressings). **Why 3D here, not 2D:** the camera has to move continuously through stacked spaces and come back to the same street in the rain at S14; a real 3D set gives both, with consistent geometry, and the later callback is free.
- **Sound:** room tone falls away; pipe resonance.

### S04 · The neighbours join (EN 13.2–20.5 · TE 13.2–24.2)
- **Narration:** E06 "It travels through your building's pipes and joins wastewater from thousands of other homes beneath the streets." / T05–T06 "ముందు మన ఇంటి పైపుల్లోంచి… దారిలో పక్కింటి నుంచి, ఆ పక్కింటి నుంచి…"
- **Sees:** the camera follows our water down the stack. A flat upstairs flushes (its bathroom lights briefly) and a cream stream joins; then another below. The building drain leaves under the pavement into the **street sewer**, where laterals from the next buildings join.
- **Moves:** streams merge and the pipe diameter visibly grows at each step: house pipe → stack → building drain → street sewer (an NYC brick or concrete main / a HYD RCC sewer line).
- **Camera:** descending track down the stack, then a 90° turn to travel along the street sewer (driver's-eye logic from the Maps lessons: a real lane, a clear path).
- **Transition:** the sewer ahead opens into a junction → the camera rises through the street → S05 map.
- **Method:** Code (same rig).
- **Sound:** **story moment, about 0.8 s:** a neighbour's flush heard *through the wall above*, muffled. Then flow builds in the pipe; the sewer echo widens.
- **Why:** "other homes" becomes something you hear and see, not a statement. Growth of pipe size = growth of scale.

### S05 · The city's hidden river system (EN 20.5–24.0 · TE 24.2–30.0)
- **Narration:** EN E07 "New York has more than 6,000 miles of sewer pipes." / TE T07 "ఇలా కొన్ని ప్రాంతాల నుంచి వచ్చే నీళ్లు నాగోల్‌లో ఉన్న శుద్ధి కేంద్రానికి చేరతాయి."
- **Sees:** the street flattens into a clean real map (OSM). Our amber line runs along streets toward the interceptor. **EN:** the camera pulls out to the whole city, and an illustrative network of branches lights up like an upside-down river tree; card `6,000+ MILES · NYC DEP`. **TE:** branches from the real catchment (Saidabad, Malakpet, LB Nagar…) converge on Nagole on the Musi; chip `నగరంలో ఉన్న ఎన్నో STPల్లో ఇది ఒకటి · HMWSSB`.
- **Moves:** line width grows with flow; the branches merge into a trunk.
- **Camera:** rise and pull-out, then a slow drift toward the plant.
- **Method:** Code, the map pipeline from the Maps Short (`osm_prep.py`, ODbL credit). Network lines are labelled `ILLUSTRATIVE NETWORK` (no public sewer GIS is used).
- **Sound:** the sewer rush thins to a low city bed.
- **Why:** this is the only way to show "thousands of homes" and "some areas" truthfully at once: the catchment is shown, not the whole city.

### S06-EN · Beneath the East River (EN 24.0–31.4)
- **Narration:** E08 "Some of that wastewater even travels beneath the East River to a massive treatment facility called Newtown Creek."
- **Sees:** the map tilts into a **side section**: the river surface with a ferry wake, the riverbed, and the tunnel far below with our amber flow crossing from the Manhattan Pump Station (E 13th St) to Greenpoint. On "Newtown Creek": a hard cut to a **real photo** of the silver digester "eggs" with a slow push (credit on screen), then the plant's aerial footprint.
- **Camera:** a tilt from top-down to side-on; the tunnel crossing travels left → right.
- **Method:** Code section + real licensed photo (R01/R02).
- **Sound:** pump-station hum → tunnel rumble under muted river ambience → open air plus a distant BQE hum at the reveal.
- **Why:** "beneath the river" is the surprising beat; a side section makes the depth instantly legible.

### S06-TE · 32 crore litres a day (TE 30.0–34.1)
- **Narration:** T08 "రోజుకి 32 కోట్ల లీటర్ల నీటిని శుద్ధి చేయగల కేంద్రం ఇది!"
- **Sees:** **real Nagole 320 MLD SBR plant** imagery (R03), never the old 172 MLD plant. Card: `320 MLD = రోజుకి 32 కోట్ల లీటర్లు · డిజైన్ సామర్థ్యం`. A scale comparison is drawn in code: the daily volume as a wall of 1-litre bottles, or as filled swimming pools (≈ 128 Olympic pools/day at 2.5 ML each), labelled `ILLUSTRATIVE`.
- **Method:** real footage/photo + code card.
- **Sound:** open-air plant ambience, blower hum.
- **Why:** this is the TE beat equivalent to the EN tunnel surprise; the number lands harder as a physical volume.

### S07 · Screens and grit (EN 31.4–34.8 · TE 34.1–38.1)
- **Narration:** E09 "Here, screens catch rubbish and grit is removed." / T09 "ముందుగా ప్లాస్టిక్, చెత్త, ఇసుక లాంటివి వేరు చేస్తారు."
- **Sees:** (a) **footage:** brown water flows through steel bars; a wipe, a plastic wrapper and leaves pin against the bars while the water and our amber parcel slip through; a rake rises and lifts the debris (`ILLUSTRATION`). (b) **cutaway:** a grit chamber; sand and grit sink (heavy, fast) while lighter organic particles stay suspended and carry on with our water.
- **Moves:** debris stops, water continues (the user's requirement shown literally); particles separate by weight.
- **Camera:** low, close and water-level at the screen; then a side section of the grit chamber.
- **Transition:** our water exits the grit chamber, still murky → S08.
- **Method:** Gen G3 (shared) + Code 2D cutaway (shared, labels localized).
- **Sound:** rake clank + a metal scrape; aerated-grit bubbling; a sand hiss as it settles.
- **Why:** physical stopping is tactile, so footage. Density separation is invisible in footage, so a cutaway.

### S08 · The hard part (EN 34.8–39.1 · TE 38.1–41.7)
- **Narration:** E10 "But the pollution mixed into the water is much harder to remove." / T10 "కానీ నీళ్లలో కలిసిపోయిన మురికిని ఎలా తొలగిస్తారు?"
- **Sees:** a glass of the screened water held to the light (code macro/still): no debris now, yet it's still cloudy. A light pass reveals countless tiny particles and dissolved "haze" through it. Then a push into the **aeration tank surface** (Gen G4): brown water boiling with fine bubbles.
- **Camera:** a rack focus through the glass → a low skim across the churning surface → straight down into it.
- **Transition:** the bubbles fill the frame → the circular microscope eyepiece opens → S09.
- **Method:** Code macro + Gen G4 (shared).
- **Sound:** the blower roar rises; the music drops to one sustained note.
- **Why:** the question is "why can't screens do this?"; the glass proves the dirt is *in* the water, not *on* it.

### S09 · The real heroes (EN 39.1–44.3 · TE 41.7–47.5) · MAIN SPECTACLE, part 1
- **Narration:** E11–E12 "And that's where millions of tiny living workers come in. Microorganisms." / T11–T12
- **Sees:** inside the eyepiece circle, **real microscope footage of activated sludge** (R04): a brown floc and a bell-shaped stalked ciliate (*Vorticella*) snapping back on its stalk. Label `REAL MICROSCOPE FOOTAGE · ACTIVATED SLUDGE` + credit. On "Microorganisms" / "సూక్ష్మజీవులు", the camera flies *through* the eyepiece into the reconstructed floc world (G5): a vast brown, sponge-like floc of rod and round bacteria bound in glossy slime, filament strands like cables, air bubbles drifting overhead (`ILLUSTRATIVE · NOT TO SCALE`).
- **Camera:** a static eyepiece, then a push through the lens into a slow glide past the floc.
- **Method:** Real CC footage (native size inside the circle, → LAY-05) + Gen G5 from ChatGPT frames FJ-A07/A08.
- **Sound:** muffled underwater bubble texture (low-passed); a soft "snap" for the Vorticella contraction; a wondrous but restrained music lift.
- **Why:** starting from **real** footage earns the audience's trust, so the reconstruction that follows reads as explanation, not fantasy. No superheroes, no glowing spheres (the user's brief).

### S10 · How they clean it (EN 44.3–49.9 · TE 47.5–55.0) · MAIN SPECTACLE, part 2
- **Narration:** E13 "Air is pumped into enormous tanks, helping these organisms break down organic waste." / T13
- **Sees (the mechanism, accurately):**
  1. A bubble passes; oxygen dissolves out of it into the water (a faint blue shimmer moving *into* the water, not sparkles).
  2. Organic matter (our amber-tagged particles plus dissolved molecules) drifts against the floc. Large particles are **cut into small molecules outside the cells** (enzymes, drawn as cuts), then the small molecules are taken *in*.
  3. The bacteria use the oxygen and food: small CO₂ bubbles and water leave; **new cells appear and the floc grows heavier**.
  4. A time-lapse chip: `TIME-LAPSE · HOURS, NOT SECONDS` (→ the brief: never show instant consumption).
- **Moves:** oxygen in → food in → CO₂ out → the floc grows. One step at a time, at the words (→ DIR-03).
- **Camera:** a slow orbit around one floc, one focal point (→ DIR-15).
- **Transition:** the floc, now bigger and heavier, starts to **sink**, and the camera follows it down and out of the microscope into the tank → S11.
- **Method:** Gen G5 continuation as the background world; **code overlay** draws all the mechanism (molecule icons, O₂/CO₂, enzyme cuts, growth). This keeps the science exact and legible and avoids AI-invented biology.
- **Sound:** a continuous bubble bed; one subtle tick per step (one sound per job, → SD-03).
- **Why:** this is the memorable idea: **the microbes don't vanish the dirt, they turn it into more of themselves, and that's exactly why it can now sink.** It connects the micro world directly to the next stage (connected discoveries, → ST-15).

### S11 · Separation · CITY-SPECIFIC (EN 49.9–55.2 · TE 55.0–59.3)
- **EN · Newtown Creek (activated sludge + separate final settling):** E13 → E14 "The remaining solids settle, leaving much clearer water behind." The camera follows our floc out of a long aeration tank into a **separate final settling tank**: the flocs drift down into a sludge blanket, clear water spills over the edge weirs (our amber parcel goes with it), and a **return-sludge arrow** pumps part of the settled flocs back to the aeration tank (`SOME MICROBES GO BACK TO WORK`). No primary clarifiers (fact 11).
- **TE · Nagole (SBR, one tank does it all):** T14 "ఆ తర్వాత మిగిలిన మడ్డి అడుగున కూర్చుంటుంది." The **same basin**: a cycle dial (`నింపడం → గాలి → నిలకడ → పై నీళ్లు తీయడం`) moves from AIR to SETTLE, **and the blowers stop** (story moment: sudden quiet, about 0.8 s). The flocs sink together into a sludge blanket, and the **decanter arm** lowers to skim the clear top layer with our water. A small inset of 3 module icons shows staggered phases (one filling, one aerating, one settling), which is why an SBR can take a continuous flow.
- **Camera:** side section, same art style; the camera descends with the sinking floc, then rises with the clear water.
- **Method:** Code 2D/2.5D cutaway (two different builds, shared particle and water materials).
- **Sound:** EN: a flowing weir, calm; TE: blowers cutting out → quiet → a soft decanter motor.
- **Why:** the brief explicitly asks us to respect SBR vs conventional activated sludge. The two builds are honest; the shared physics and materials keep the cost down.

### S12 · Disinfection (EN 55.2–57.4 · TE 59.3–64.5)
- **Narration:** E15 "The water is then disinfected." / T15
- **Sees:** a serpentine **chlorine contact tank** in section: a dosing point; the water snakes through baffles; a few remaining germs (simple cream rod/virus glyphs) fade as the water travels. EN label `SODIUM HYPOCHLORITE · NYC DEP`; TE label `క్లోరిన్ కాంటాక్ట్ ట్యాంక్`.
- **Camera:** top-down travel along the serpentine.
- **Method:** Code (shared master, localized labels).
- **Sound:** a steady channel flow; a quiet dosing-pump pulse.
- **Why:** the narration is short; one clear image of "time + chemical = fewer germs" is enough, so it doesn't overstay (TE runs longer, so the travel is slower).

### S13 · Back to the river (EN 57.4–62.0 · TE 64.5–69.3)
- **Narration:** [about 0.8 s of river sound first] E16 / T16
- **Sees:** a **real river shot at the right place** (→ ART-01): **EN:** the East River at Greenpoint, Manhattan skyline across the water (R05). **TE:** the Musi near Nagole (R06). Our amber tracer flows out of the outfall line and **dissolves** into the river; the label fades. Daylight, open sky: the first time we've seen sky since the bathroom.
- **Camera:** rising from water level to a wide shot.
- **Method:** Real footage + code tracer.
- **Sound:** an open river ambience (EN gulls and a distant ferry; TE birds and distant traffic); the music resolves.
- **Why:** the journey is complete. The release from underground to open sky is the emotional payoff of the descent.

### S14 · Not every drop (EN 62.0–66.4 · TE 69.3–74.1)
- **Narration:** E17 "But not every drop makes it through this system." / T17
- **Sees:** a callback: **the same street from S04, now in heavy rain** (code rig, rain pass). In the cutaway, the street sewer swells. **EN:** at a regulator, the combined flow spills over a weir straight to an outfall into the river (`COMBINED SEWER OVERFLOW · ILLUSTRATIVE`), then a real photo of an NYC CSO outfall sign (R07). **TE:** a branch from untreated homes reaches an open nala that flows straight into the Musi, bypassing the plant (`ILLUSTRATIVE`), then real footage of a nala entering the Musi (R08).
- **Camera:** the same angle as S04 (recognition), then a hard cut to the real evidence.
- **Method:** Code callback + real evidence photo/footage.
- **Sound:** rain + thunder roll; an overflow gush; the music goes tense, low.
- **Why:** it reuses the viewer's own street to make the problem personal, and real evidence keeps the claim honest.

### S15 · The next story (EN 66.4–73.0 · TE 74.1–81.0)
- **Narration:** E18–E19 / T18–T19
- **Sees:** the polluted river surface after rain (the real R06/R08 shot or a real NYC waterway shot), slow. An eddy turns on the surface, the same rotation as the bowl vortex (match idea → S16).
- **Method:** Real footage. **HOLD** (purpose: the open question lands; the scene is alive with moving water, not a still).
- **Sound:** rain thinning; the music holds on an unresolved note.

### S16 · Closing (EN 73.0–78.5 · TE 81.0–86.5)
- The existing prerecorded closing line (EN-YT / EN-IG / TE-YT / TE-IG from `voice_lib`, `closing_reusable`), the realistic CTA card and the WHY? logo **over the moving river eddy** (→ FMT-04, BR-09, FMT-06). Optional loop: the eddy match-cuts to the bowl vortex of frame 1.

**Whole-film review:** no dead middle (S07→S11 is the densest stretch and changes technique at each beat); no slideshow beats; one HOLD (S15). The technique changes on the story's own seams: home (footage) → hidden pipes (section) → city (map) → place (real) → mechanism (micro) → place (real).

### Music cue sheet (→ MU-03)
Library first (→ MU-01): `the_quiet_meridian` or `beneath_the_rising_current` (to audition). Entry at S02 (curious, sparse) → thins under the sewer rush → a single sustained note at S08 → a restrained lift for the micro world (S09–S10) → silence under the TE blowers-off moment / a calm weir under EN → resolves at the river (S13) → low tension in the rain (S14) → unresolved hold (S15) → the closing.

---

## 5. Storyboard (12 representative frames)
ChatGPT will produce the art. These are the composition targets (9:16, captions at y≈1446).

| # | Time EN/TE | Frame |
|---|---|---|
| 1 | 0.2 / 0.2 | **Frame 1:** macro of a finger on the flush (NYC chrome lever / HYD dual-flush plate), bright, sharp, the object centre-frame |
| 2 | 2.5 / 2.8 | Top-down vortex filling the frame; the drain is a dark centre; the amber tracer just appearing on the spiral |
| 3 | 10 / 10 | The bathroom wall dissolving into a building section: flats stacked, our bathroom amber-lit, the stack running to the street at the bottom third |
| 4 | 16 / 19 | Mid-stack: an upstairs bathroom glows, a cream stream merging into our amber; the pipe visibly wider below |
| 5 | 22 / 27 | Map, top-down: a thin amber line joining thicker trunks; EN whole-city network + `6,000+ MILES`; TE the catchment converging on Nagole/Musi |
| 6 | 28 / 31 | EN: river section, ferry on the surface, tunnel deep below with amber flow · TE: the real Nagole SBR plant + the `32 కోట్ల లీటర్లు` card |
| 7 | 33 / 36 | Water-level close-up: a wipe and a plastic wrapper pinned to steel bars; the amber parcel slipping through |
| 8 | 40 / 43 | Microscope eyepiece circle on a dark field: a real floc and a Vorticella; a small credit label |
| 9 | 46 / 51 | The floc world: an oxygen shimmer leaving a bubble, molecules being drawn in, a `HOURS, NOT SECONDS` chip, one focal floc |
| 10 | 52 / 57 | EN: final settling tank section, flocs falling, clear water over the weir, return-sludge arrow · TE: an SBR basin with the dial on SETTLE, the decanter arm lowering |
| 11 | 60 / 67 | Real river at the right place; the amber tracer dissolving from the outfall; open sky |
| 12 | 64 / 71 | The S04 street in rain: the cutaway sewer overflowing into the river, labelled ILLUSTRATIVE |

---

## 6. Production methods, credits, feasibility, risks

### Methods (and why each beats the familiar default)
| Beat | Method | Why not the default |
|---|---|---|
| Flush, screen, aeration surface, floc world | ElevenLabs image-to-video (MiniMax H3 768p) from ChatGPT start/end frames | Tactile realism that code can't match; shared clips are generated once |
| Building + street + rain callback | `why_engine` section rig, stylised technical-illustration look | Continuous 3D descent + an exact callback; the stylised look avoids the engine's realism ceiling |
| City network | OSM map pipeline (the Maps Short) | Real geography, real catchment, already built |
| Tunnel, grit, SBR/CAS, chlorine | 2D/2.5D code cutaways (Python/Remotion) | Mechanisms need exact, labelled, controllable physics; a video model would invent tank layouts |
| Facilities, rivers, overflows, micrograph | Real licensed imagery | Named places must be real (→ ART-01); the micro world needs a real anchor |
| Tracer, numbers, labels, captions | Code | No AI text for facts (→ DIR-13) |
Not used: the 9 Python styles and the 30 Remotion effects as stock looks. None fits a continuous single-subject journey better than the above; the Isometric style's colours and safe zones are reused inside the cutaways.

### Estimated ElevenLabs credits (measured rates: video ≈ 363 cr/s at 768p; voice ≈ 1 cr/char)
| Item | Credits |
|---|---|
| Voices: EN ≈ 994 + TE ≈ 1,029 chars, one take per line (closing lines reused) | ≈ 2,050 |
| G1-NY flush 6 s · G1-HY flush 6 s | ≈ 4,360 |
| G3 bar screen 8 s (shared) | ≈ 2,900 |
| G4 aeration surface 6 s (shared) | ≈ 2,180 |
| G5 floc world 10 s (shared) | ≈ 3,630 |
| Story SFX (≈ 14 sounds) | ≈ 400 |
| Music | 0 (library) |
| **Planned total** | **≈ 15,500** |
| Reserve: one repair regeneration if a clip can't be fixed in edit (→ DIR-13) | ≈ 3,000 |
Images come from ChatGPT (0 ElevenLabs credits). The WF-02 opening preview uses the real production assets (G1-NY, G1-HY, the first 4 lines in each language, the flush SFX): about 4,700 of the total, not extra. The micro-sequence test uses G5 (about 3,630), also part of the total. The plan is far below the 35,000 target, so one quality upgrade is worth considering: G5 (the micro world, the main spectacle) at a higher-resolution model if one is available. I'll price it before any spend (→ CR-01).

### Feasibility
- All code techniques exist in the repo (section rig, OSM map, cutaways, tracer = the Maps location-dot method).
- The new build is about 4 cutaways + 2 city dressings of one rig. Comparable to the Maps Short.
- Previews (→ WF-02): (1) the opening 0–15 s in EN and TE with sound; (2) a micro-sequence test (S09–S10, 10 s, EN only, no voice needed beyond the existing take), because it's the new, risky main spectacle.

### Risks and mitigations
1. **Real Nagole imagery (highest risk).** There's no known licensed photo of the 320 MLD SBR plant. Options, in order: (a) a contact in Hyderabad films 10–20 s of the plant and the Musi from public ground (the Nagole bridge or road); (b) HMWSSB/Ramky official photos with written permission; (c) fallback: a labelled `ILLUSTRATION` of an SBR plant (never captioned as Nagole's photo). Never use the 172 MLD plant by mistake.
2. **Musi and nala footage** must be at the right place (R06, R08). The same contact capture would solve both.
3. **AI micro-biology hallucination.** Mitigated by the real-footage anchor, the strict FJ-A07/A08 prompts, code-drawn mechanism, and rejection criteria (no glowing orbs, no faces, no "eating" mouths).
4. **Disgust and platform safety.** No faeces or toilet contents anywhere; waste is shown as brown particles, debris as wipes/plastic. That keeps it ad-safe.
5. **TE is ≈ 8 s longer.** Absorbed in S04, S05, S10 and S12 (slower travel), never by slowing footage beyond 0.9–1.1×.
6. **Nagole details rest on secondary sources** (fact rows 4–6). The narration is cautious enough; confirm with HMWSSB if possible.
7. **768p generated clips** follow existing practice; full-frame stills must arrive at ≥1080×1920 (→ LAY-05, ART-06).
8. **Disclosure** (→ PUB-05): realistic generated scenes are present, so disclose on YouTube.

---

## 7. Asset requests for ChatGPT (one batch)

**Global style for every image:** premium documentary realism, natural light, muted palette that sits with the brand (ink #0A0A0A, cream #F4F1EA, amber #FFB224 accents only where noted). **No text, numbers, logos, brand marks or signage** (all text is added in code). No recognizable people; hands only where stated. No faeces or visible waste in toilets. Largest available size, 9:16 portrait unless noted, ideally ≥1080×1920.

| ID | Scene · purpose | Subject & composition | Angle | Aspect | Lighting / style | Background | Layers | Lang | Use |
|---|---|---|---|---|---|---|---|---|---|
| FJ-A01 | S01 · NYC flush start | Index finger about to press a chrome flush lever on a white ceramic toilet tank; tank lid edge, white hex/subway tile wall; object in the centre third | Tight 3/4 side, macro, lens at lever height | 9:16 | Bright soft morning window light, clean | Pre-war NYC bathroom, shallow depth of field | No | EN | Image-to-video **start frame** (G1-NY) |
| FJ-A02 | S01 · HYD flush start | Finger about to press a dual-flush button on a wall-mounted concealed-cistern plate above a wall-hung white commode; health faucet visible at the side; matte tiles | Same framing as A01 (matched, for one shared cut) | 9:16 | Same light as A01 | Modern Hyderabad apartment bathroom | No | TE | Image-to-video **start frame** (G1-HY) |
| FJ-A03 | S01–S02 · shared vortex | Top-down into a white bowl: clear water spinning in a strong vortex, the drain a dark centre, droplets; no contents | Straight top-down | 9:16 | Bright, crisp, high shutter | Bowl rim fills the frame | No | Both | **End frame** for G1-NY and G1-HY (continuity) |
| FJ-A04 | S07 · bar screen | Close, water-level view of vertical stainless bar-screen bars; murky brown water flowing through; a white wet wipe, a crumpled plastic wrapper and a few leaves pinned against the bars | Low, near water level, 30° to the bars | 9:16 | Overcast industrial daylight, wet metal sheen | A concrete channel, soft focus | No | Both | **Start frame** (G3); label ILLUSTRATION |
| FJ-A05 | S07 · bar screen | Same scene; rake tines rising out of the water carrying the wipe/wrapper upward | Same as A04 | 9:16 | Same | Same | No | Both | **End frame** (G3) |
| FJ-A06 | S08 · aeration surface | The surface of an aeration tank: brown water vigorously boiling with fine bubbles, foam patches; the concrete tank edge in the lower corner only | Low skim, 10° above the surface | 9:16 | Daylight, slightly overcast | Water to the horizon of the frame | No | Both | **Start frame** (G4) |
| FJ-A07 | S09–S10 · floc world | Scientific macro of an activated-sludge floc: an irregular brown, sponge-like cluster of rod and round bacteria embedded in glossy translucent slime; 2–3 thin filamentous strands; one bell-shaped stalked ciliate on a coiled stalk at the edge; air bubbles out of focus above; floating fine particles | Eye level with the floc, the floc in the centre-lower third | 9:16 | Soft volumetric light like dark-field microscopy; muted natural browns, cream and grey; **no glow, no neon, no faces** | Deep, dim water with particles | **Yes:** background water / floc / foreground particles | Both | **Start frame** (G5) + parallax layers; label ILLUSTRATIVE |
| FJ-A08 | S10 · floc world | Same floc, the camera 30% closer; the floc visibly larger and denser (growth); a few small bubbles leaving it | Same axis, closer | 9:16 | Same | Same | Yes, as A07 | Both | **End frame** (G5) |
| FJ-A09 | S10–S11 · floc sprites | 6 isolated macro-scale sludge flocs (brown flakes of different sizes) for the settling animations | Varied | Square, ≥2048 | Neutral, even light | **Transparent** | Separate files | Both | Animation layer |
| FJ-A10 | S03–S04, S14 · art-direction reference | Architectural section of a 5-storey East Village walk-up and its street: every bathroom visible, the soil stack, basement, building drain, a brick-arched sewer under the street; cream walls, fine ink lines, pipes the only saturated element (amber) | Straight-on orthographic section | 9:16 | Soft, even, editorial | Cream | No | EN | **Visual reference only** for the code rig |
| FJ-A11 | Same, HYD | The same section for a G+5 Hyderabad apartment block (stilt parking at ground level, balconies, overhead water tank on the roof) over a lane with an RCC sewer line | Same | 9:16 | Same | Cream | No | TE | **Visual reference only** |
| FJ-A12 | S03–S14 · textures | Seamless tiles: (1) old NYC brick sewer, (2) RCC concrete pipe interior, (3) wet concrete tank wall, (4) murky water surface | Flat, tileable | Square, 2048 | Even light | Full-frame texture | Separate files | 1–2 EN, 2–4 both | Code renderer textures |
| FJ-A13 | S06-TE · **fallback only** | An SBR sewage plant aerial: three modules of rectangular basins with decanter arms, a riverbank, Deccan light | High oblique aerial | 9:16 | Late-afternoon | A riverbank | No | TE | Used only if no real Nagole imagery; always labelled ILLUSTRATION, never "Nagole" |

### Real assets (owner / research, not generated)
| ID | Need | Source plan |
|---|---|---|
| R01 | Newtown Creek digester eggs, high-res photo | Wikimedia Commons CC (I'll search and register the licence after approval) |
| R02 | Newtown Creek aerial / site view | Wikimedia, NYC DEP press imagery (permission), or a labelled OSM footprint |
| R03 | **Nagole 320 MLD SBR plant**, video or photos | Owner's contact capture from public ground, or HMWSSB/Ramky with permission |
| R04 | Real activated-sludge micrograph video (floc + Vorticella), ≥1080p | Wikimedia Commons CC / university labs (licence check) |
| R05 | East River at Greenpoint, moving footage | Pexels / Wikimedia (exact location verified) |
| R06 | Musi River near Nagole, moving footage | Owner's contact capture (same trip as R03) |
| R07 | NYC CSO outfall sign photo | Wikimedia CC |
| R08 | A nala flowing into the Musi | Owner's contact capture |
| SFX | NYC tank-lever flush; HYD concealed-cistern flush; muffled upstairs flush; pipe gurgle; sewer rush; pump hum; tunnel rumble; bar-screen rake; grit-chamber bubbling; aeration blowers (+ blowers stopping); underwater bubble bed; dosing pump; NYC river ambience; Musi ambience; heavy rain + overflow gush | ElevenLabs SFX (→ SD-01) or user uploads to `sfx/`; existing `water_bubbles`, `rain_light_loop` and `machine_hum` checked first (→ ART-08) |

---

## 8. After approval (WF-01 order)
1. Owner + ChatGPT approve this proposal (with or without the optional E16 change) and the styles in §4 (→ DIR-01).
2. ChatGPT delivers FJ-A01–A12 in one batch; the owner arranges R03/R06/R08; I source and register R01, R02, R04, R05 and R07.
3. Voices (one take per line, `voice_lib` check, → CR-03) → the opening preview (S01–S03, EN + TE) + the micro-sequence test (→ WF-02).
4. Full render, QC, delivery, honest report (→ WF-06).
