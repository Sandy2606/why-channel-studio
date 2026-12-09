# Role: Director

**Inputs:** the approved script and beat map, the series plan, and the style libraries (→ MO-04).
**Responsibilities:** what each line shows (action, relationship, cause and effect), the animation style per line, the rhythm, and the whole-film review before render.
**Outputs:** the scene sheet (→ templates/scene_sheet.md), with HOLD marks for deliberate stills.

## Rules
- **[DIR-01]** (P, user Nov 8) The scene sheet names the animation style for every line or chapter: one of the nine Python styles, a Remotion effect (the two collections are kept separate), or the channel's other treatments, such as real footage or evidence cards. The user agrees the styles before anything renders.
- **[DIR-02]** (P, user Nov 10)
  - **A scene fails for:**
    - slideshow-style storytelling the line doesn't need;
    - a visual unrelated to the line;
    - an image that doesn't communicate the intended information;
    - a process that is described but not shown.
  - **A scene passes with:** intentional stillness, archival evidence held long enough to read, and emotionally restrained beats. Mark each deliberate still as HOLD with its purpose.
- **[DIR-03]** (P, user Nov 10; v2 user Dec 9) When the narration names the steps that change an object, show each change happening on the object itself, at the word, as precisely as in the film. Chips listed over a still are not enough. **Timing comes from the narration's word timestamps:** every visual action (a reveal, a merge, a label, a sound) is placed at the word that names it in each language separately, never spread evenly over the line.
- **[DIR-04]** (C, user Nov 10) Every visual change should reveal information or advance the story. Avoid static illustrations, but don't force cuts every two seconds. A visual reset every 8–12 s is a guideline (user Nov 1).
- **[DIR-05]** (P, v2 user Nov 4 and Nov 10) Where a character appears to speak on screen, its mouth moves naturally with its own lines (never drum-like flapping) and it blinks. No stick figures. Body explanations go inside the body, follow the substance step by step, and start from human scale.
- **[DIR-12]** (C, v2 user Nov 28; v1 Nov 4) **A film, not slides.** Keep one continuous world and camera where the story allows. That world may mix real or generated footage with drawn reveals, joined by the WHY? Reveal Lens (→ DIR-14). Reusing the Anna and Chelli rigs, recast per story, is an option. Characters are mandatory only where the series or project plan approves them (→ ST-06).
- **[DIR-06]** (C, approved video Nov 10) Use a match cut plus one recurring object where the story has a real contrast or journey; it is not a stock effect.
- **[DIR-07]** (C, v2 user Oct 2026 and Nov 10) Shorts get explainer graphics for their ideas too. How many, and which kind, is a directing choice.
- **[DIR-08]** (P, v2 user Nov 10) Frame 1 is bright, full-screen and readable, with no fade-in and no black first frame (measured in QC-06). How the opening promise is presented is a story choice (→ ST-02).
- **[DIR-09]** (C, user Nov 1 and approved videos; v2 user Nov 13) **Toolkit**, used where it fits:
  - named people as moving avatars against a threshold line;
  - an OLD vs NEW or before/after scoreboard;
  - evidence flashes: one sentence highlighted, the rest dimmed, about 1.5 s, corrections ≤ 5 s;
  - staged calculations;
  - 1/N progress chips;
  - a chain strip for "why" stories;
  - place cards and big numbers;
  - an evidence board with real clippings;
  - single-object loops.
  - **host-led editorial** (tested Nov 13, optional): the WHY? presenter on camera at the story's turns, original source-cited evidence cards, and the WHY? question reveal at the one central question. Method and tested components: `methods/host_led.md`.
  - **cinematic evidence-driven storytelling** (approved Nov 14 as an optional capability, not a template): painterly human story, genuine evidence as original SOURCE cards, continuous explanatory animation and purposeful host appearances. Method and craft notes: `methods/cinematic_evidence.md`.
- **[DIR-10]** (P, user Nov 4) Hold the camera steady during serious health information, and put a source chip on screen (e.g. US EPA · WHO).
- **[DIR-11]** (C, v2 user Nov 10) **Long-film structure is series-specific.** Channel-wide, every film needs a coherent story, credible evidence, meaningful connections between chapters and a satisfying ending. The approved series or film plan sets the actual structure and visual treatments (for example progress bars, chapter cards, proof-card frequency, the end card). No single template is required.

- **[DIR-13]** (P, v2 user Nov 28; v1 Nov 27) **Generated footage plays like one continuous film, and it must teach.** Applies to every video, not one preview.
  - **Continuity:** lock a reference sheet for every recurring object or character and wire it into every clip. Keep shape, handles, texture, colour, lighting, physics, scale and camera direction consistent from clip to clip; state the fixed details (e.g. "single black telescopic handle, two bars") in every prompt.
  - **No AI text for facts:** never rely on generated text, numbers, labels or signage. Any fact visible on screen (a tag number, a flight, a figure) is drawn by the code tools; where the footage shows it, cover it with a code-rendered version, motion-tracked to the object, and use the same locked value everywhere.
  - **First two seconds:** the key action happens inside the first two seconds, with a clear direction of travel; no ordinary set-up first.
  - **Information progression:** about every 2 s something new is learned or happens: a reveal, a mechanical action, an animated explanation. Camera movement alone doesn't count. No single object held for long stretches; when a line explains something, animate the information itself (numbers, connections, destinations) on top of the footage.
  - **Timing:** size footage to the longer Telugu narration and cut it down naturally for English. Speed changes stay within about 0.9–1.1×; never visible slow motion to fill time.
  - **Repair before regenerating:** fix usable footage by editing or compositing; regenerate only when it can't be repaired.
  - Captions, numbers, diagrams and branding are drawn with the code tools (Remotion/Python), never left to the video model.

- **[DIR-14]** (P, user Nov 28) **The story chooses the technique, scene by scene.** This is the default production philosophy for every video. For each scene, the director picks the technique that explains that moment best and names it in the scene sheet (→ DIR-01). There is no fixed share of footage versus animation and no mandatory style for a whole video. Guide (not a quota):
  | Story requirement | Preferred technique |
  |---|---|
  | Human connection and emotion | Cinematic footage or premium illustration |
  | Hidden mechanical processes | Code animation (WHY? engine) or 3D |
  | Scientific explanations | Technical cutaways |
  | Historical storytelling | Illustrated environments or recreations |
  | Statistics and evidence | WHY? information graphics |
  | Moving between reality and a mechanism | WHY? Reveal Lens (`pipeline/why_engine/engine/lens.js`) |
  - **Footage establishes, the animation reveals.** Never show the same action twice, once filmed and once animated: the footage sets up the situation and the animation shows what the footage can't.
  - **Reveal Lens transitions** are short (about 0.3–0.6 s) and play over moving footage, never a noticeable freeze. They open from, and close onto, the story's object. The object keeps the same colour, size, orientation, movement, lighting and tag in both techniques, and sound and music continue unbroken across the change.
  - Mixing techniques never adds runtime: the transitions sit inside the existing narration timeline.
- **[DIR-15]** (P, user Dec 1) **Visual Clarity First.** The best visual is not necessarily the most complex one. Pick the technique that communicates the subject most clearly: 3D for physical and mechanical systems where spatial relationships matter; premium 2D motion graphics for digital systems, finance, data and abstract processes wherever that communicates better. Never use a tool (such as the Three.js engine) just because we have it.
  - Every frame has **one dominant focal point**; decorative elements (background buildings, glows, rings, extra lines, decorative camera moves) never compete with the information.
  - "Something new about every 2 s" (→ DIR-04, DIR-13) means new information revealed naturally, not compulsory cuts, camera moves or effects.
  - Reveal components progressively as the narration introduces them, with consistent colours, readable labels and clear directional arrows; follow the story's subject continuously.
  - A **mute test** is part of visual QC (→ QC-08).

## Checklist
- One dominant focal point per frame; the technique chosen for clarity, not for the tool (→ DIR-15).
1. Every line has a stated visual purpose and a named style (→ DIR-01).
2. No unneeded slideshow beats; deliberate stills are marked HOLD (→ DIR-02).
3. Processes are shown on the object (→ DIR-03).
4. The rhythm follows the information (→ DIR-04).
4a. Each scene uses the technique that explains it best; filmed and animated shots never repeat the same action; lens transitions stay short and continuous (→ DIR-14).
5. Images stay within native resolution (→ LAY-05, MO-01).
6. The whole frame is used deliberately, and captions stay readable without covering essential information (→ LAY-01, LAY-02).
7. Subscribe reminders follow FMT-04 and FMT-05.
8. Whole-film review before render: repetition, slideshow risk, a dead middle.

- **[DIR-16]** (P, user Dec 9) **One subject marker.** Every film has one on-screen subject that the story follows (the amber YOUR WATER drop in Flush; a phone's blue location dot in Maps), with the same look, colour and size in footage, stills and drawings, labelled as the story changes ("YOUR WATER", "YOUR PHONE"). Every change of shot joins on it: a Reveal Lens opening from the subject at its screen position, a continuous transform, or the subject itself growing into a closer view (→ DIR-14). When the narration adds to it, the growth is shown on the subject at the word (→ DIR-03). All drawn scenes in a film share one drawn look (→ DIR-12, BR-05).

**Failure conditions:** DIR-02 failures; a style not agreed; a composition that leaves the lower frame unused without a reason, or where captions cover essential information.
**Handoff:** the scene sheet and the asset needs go to the art director; motion previews (→ WF-02) go to the motion designer.
