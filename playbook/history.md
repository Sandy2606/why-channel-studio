# History (record only — NOT instructions)

> **Historical record. Nothing here is an active instruction.** Sessions never load this file as rules (see the master playbook). Current rules live in their owner files; find them by ID in the master's rule index.

Entry statuses: **SUPERSEDED** (replaced by a newer approved rule), **DROP** (tried and failed; never repeat), **EVIDENCE** (scores, measurements, lessons), **TEST** (a lesson awaiting approval or a second confirmation), **EXCEPTION (closed)**, **PROPOSAL (not adopted)**.

## Rule revisions (user, 2026-11-28): lessons from the bag-journey preview

User's words (Nov 28): "understand that this is for the whole video not just this one ... what mistakes you are making in the GitHub Repo you keep it clear this shouldn't be made next time for every video". Corrections approved: earlier first-two-second action with clear direction; a tag-number continuity error missed in QC (0122456789 vs 0123456789) to be fixed with code tools and motion tracking, never AI text; closer object consistency; the tag sequence too long without information progression; larger captions and labels connected to the object; footage sized to Telugu, no noticeable slowdowns; reuse and composite before regenerating; production under 42K credits.

- [BAG preview · EVIDENCE] Preview v1 scored by the user's ChatGPT review EN 7.8, TE 7.5. Defects: ordinary first 2.5 s; ambiguous travel direction at the curtain; ~10 s on the same tag (longer in TE, slowed to 0.68×); tag number changed between shots; suitcase handle and ribs drift between clips; labels small and detached. My own review missed the tag-number change: I checked frames but did not read the digits.

New rule: QC-07 (generated-footage review).

### DIR-13 (earlier version) · SUPERSEDED by DIR-13 new version (2026-11-28)
- Old text:

```text
- **[DIR-13]** (P, user Nov 27) **Generated footage plays like one continuous film.** For AI video (ElevenLabs), lock a reference sheet for every recurring object or character and wire it into every clip; keep lighting, physics, scale and camera direction consistent from clip to clip so the camera feels like it physically travels with the subject. Randomly generated clips stitched together fail. Something meaningful happens on screen about every 2 s (a camera move, a mechanical action, a reveal or an overlay; not necessarily a new clip). Captions, numbers, diagrams and branding are drawn with the code tools (Remotion/Python), never left to the video model.
```

### LAY-02 (earlier version) · SUPERSEDED by LAY-02 new version (2026-11-28)
- Old text:

```text
- **[LAY-02]** (P, v3 user Nov 11; earlier Nov 10) **Captions are always readable and never hide essential information.**
  - 9:16: captions sit at y≈1446 by default, above the YouTube/Instagram overlay.
  - Captions may sit over maps, diagrams, moving graphics and full-frame pictures, with an outline, a shadow or a subtle local gradient behind the words (never a full-width band or box). They must never become unreadable.
  - Captions never cover essential information: an inset picture or document panel, a card, a label, a count or a credit. Moving elements (coins, formations, map lines, figures) are softened or routed around the caption line so they don't compete with it.
  - Captions are word by word, synced, with the active word in amber, spelled exactly as the script.
```

## Rule revision (user, 2026-11-27, third round)

User's words (Nov 27): "Connected Curiosity does not mean avoiding questions. Use questions wherever they naturally create curiosity and make the viewer want to discover the answer. Do not impose a fixed number of questions across videos."

### ST-12 v2 sub-point · SUPERSEDED by ST-12 v3 (2026-11-27)
- Old text:

```text
  - Explicit questions are a tool, not a format: use them only where they regain attention. The story decides how many.
```

## Rule revisions (user, 2026-11-27, second round)

User's words (Nov 27): "I approve the new WHY? production direction and Monday, Wednesday and Saturday as our initial publishing schedule." "Connected Curiosity means logically connected storytelling, not a continuous series of spoken questions and answers." "Generate and save four reusable closing lines for English and Telugu, YouTube and Instagram. Keep the CTA animation and WHY? logo over the final moving scene. Avoid a separate static ending where possible." "ElevenLabs-generated sound effects, native clip audio and existing recorded sounds are permitted, provided they are realistic, appropriate to the scene and do not interfere with narration." "Use vidIQ and search trends as supporting research, not mandatory selection gates." "Target 35K credits, with a normal ceiling of 42K per bilingual story, including previews." "Create a 15–20-second preview of the actual opening sequence in both languages after script approval."

New rule: ST-13 (topic selection). Also reworded: SD-05 "Real recorded ambience" → "Realistic ambience (→ SD-01)"; sound checklist item 1.

### FMT-02 (earlier version) · SUPERSEDED by FMT-02 v3 (2026-11-27)
- Reason: Monday, Wednesday and Saturday confirmed as the posting days.
- Old text:

```text
- **[FMT-02]** (P, v2 user Nov 27) **Three standalone Shorts a week**, each a different topic and a complete story on its own (one question, one journey, one satisfying answer; → ST-12). No weekly seasons, no connected episodes and no Sunday film by default. Posting days are set by the user (proposed: Monday, Wednesday, Saturday); each video is ready at least a day before it posts. A season or a long film happens only when the user approves one for a topic.
```

### FMT-04 (earlier version) · SUPERSEDED by FMT-04 v3 (2026-11-27)
- Reason: four reusable closing lines; CTA animation and logo over the final moving scene, no separate static ending.
- Old text:

```text
- **[FMT-04]** (P, v2 user Nov 27) Shorts have no mid-video subscribe card. Every Short ends with one short spoken **follow hook line** after the payoff, inviting viewers to follow for the next question (YouTube version says subscribe, Instagram says follow; separate takes, voice library first, → CR-03), together with the realistic CTA card (→ BR-09) and the WHY? logo, so viewers always know which channel they watched.
```

### FMT-06 (earlier version) · SUPERSEDED by FMT-06 v4 (2026-11-27)
- Reason: ending plays over the final moving scene.
- Old text:

```text
- **[FMT-06]** (P, v3 user Nov 27) **Standalone ending:** payoff → follow hook line with the CTA card and WHY? logo (→ FMT-04) → optional loop line into the opening (if used, the last frame equals the first). The text stays readable on a phone. The series slide (YOU'RE HERE n/6, NEXT, full-film pointer) is used only in an approved season.
```

### WF-02 (earlier version) · SUPERSEDED by WF-02 v2 (2026-11-27)
- Reason: the preview is the actual opening sequence in both languages, to test engagement and storytelling.
- Old text:

```text
- **[WF-02]** (P, user Nov 10) For an upgraded edit or a new or risky sequence, render 10–20 s previews of the key sequences in both languages with sound. Approval of the previews covers the full render.
```

### CR-02 (earlier version) · SUPERSEDED by CR-02 v3 (2026-11-27)
- Reason: budget includes previews; ElevenLabs also for sound effects.
- Old text:

```text
- **[CR-02]** (P, v2 user Nov 27) **ElevenLabs is the production studio:** voice (one take per line), video, images and music; sound follows SD-01. Expensive visuals are generated once and shared by EN and TE. Budget per bilingual Short: target about 35,000 credits, normal ceiling about 42,000; anything above is approved individually (→ CR-01). Before the full spend, generate a 15–20 s preview of the key sequence (→ WF-02). Captions, numbers, diagrams and branding stay in the code tools (→ DIR-13). Report credits used and credits left after every video. Measured rates are kept in `roles/editor.md` (method).
```

### ST-12 (earlier version) · SUPERSEDED by ST-12 v2 (2026-11-27)
- Reason: Connected Curiosity means logically connected storytelling, not a chain of spoken questions and answers.
- Old text:

```text
- **[ST-12]** (P, user Nov 27) **Connected Curiosity**, the default for every Short: one question, one journey, one satisfying answer.
  - HOOK: something familiar the viewer has never understood.
  - DISCOVERY: show what happens; answer the first question while naturally raising the next.
  - CONNECTION: explain why it happens; every beat leads logically into the next, never a list of facts.
  - REVELATION: something unexpected worth remembering and sharing.
  - PAYOFF: answer the original question in a satisfying way, then the follow hook line (→ FMT-04).
  - No compulsory host appearances, chapter cards or series introductions; everything serves the story.
  - Telugu is written as natural spoken Telugu, not translated line by line; prefer simple Telugu over English loanwords where it sounds natural.
  - Claims stay accurate in wording: no absolutes ("always", "no human") unless the source supports them.
```

### SD-01 (earlier version) · SUPERSEDED by SD-01 v2 (2026-11-27)
- Reason: ElevenLabs SFX and native clip audio allowed alongside recorded sounds.
- Old text:

```text
- **[SD-01]** (P, user Oct 2026) Use real recorded sounds only. No generated or AI SFX, no hissy whooshes or risers, and no "kids' video" pings, bells, sparkles or pops.
```

## Rule revisions (user, 2026-11-27): Connected Curiosity relaunch

User's words (Nov 27): "keep the template we have created like the color palette or the tone we have fixed the text font and the CTA we have created like the following the subscribe those things at the end and at the end give a hook line for every video that says everybody to follow so these kind of things so that it gives an idea which channel they were watching ... and add these rules also to our GitHub repo". He shared and agreed with a ChatGPT review proposing three standalone Shorts a week, the Connected Curiosity formula, ElevenLabs for the whole production, a 35K/42K credit budget and a four-week test. Earlier the same evening (Nov 27) he approved the standalone format and ElevenLabs production for the bag-journey test Short.

New rules: ST-12 (Connected Curiosity), DIR-13 (generated-footage continuity). Plan: plans/2026-12_connected_curiosity.md. Scope: channel-wide.

### FMT-02 (earlier version) · SUPERSEDED by FMT-02 v2 (2026-11-27)
- Reason: weekly seasons (Sunday film + six connected Shorts) replaced by three standalone Shorts a week.
- Old text:

```text
- **[FMT-02]** (P, user Oct 29, Nov 6) The film posts on Sunday and Shorts Monday–Saturday; each video is made at least a day before it posts. Each week is a connected season: the Sunday film plus six connected Shorts.
```

### FMT-03 (earlier version) · SUPERSEDED by FMT-03 v2 (2026-11-27)
- Reason: long films paused; only when the user approves one.
- Old text:

```text
- **[FMT-03]** (C, user Oct 26) The film is a complete deep-dive, not a stitch of the Shorts; split it into parts if it is too big. Shorts carry the most interesting angles, add facts the film doesn't have, and drive viewers to it.
```

### FMT-04 (earlier version) · SUPERSEDED by FMT-04 v2 (2026-11-27)
- Reason: every Short now ends with a spoken follow hook line plus CTA card and WHY? logo.
- Old text:

```text
- **[FMT-04]** (P, user Nov 1) Shorts have no mid-video subscribe card and no spoken schedule or subscribe lines. The schedule appears only on the series slide.
```

### FMT-06 (earlier version) · SUPERSEDED by FMT-06 v3 (2026-11-27)
- Reason: standalone ending replaces the series slide; series slide only in an approved season.
- Old text:

```text
- **[FMT-06]** (P, v2 user Nov 1, Nov 8 and Nov 10) Shorts other than a season's last end with the phone-readable series slide: YOU'RE HERE n/6, NEXT n+1/6 with tomorrow's tease, and the full-film pointer (YT "FULL FILM · RELATED VIDEO", IG "FULL FILM ON YOUTUBE · LINK IN BIO"). It carries the platform-correct on-screen Subscribe/Follow button, and its text stays readable on a phone. Then a loop line runs into the opening, and the last frame equals the first.
```

### FMT-07 (earlier version) · SUPERSEDED by FMT-07 v2 (2026-11-27)
- Reason: every Short answers its own question; season teaser only in an approved season.
- Old text:

```text
- **[FMT-07]** (P, user Nov 10) The last Short of a season answers its own central question with a satisfying conclusion. It may then build anticipation for the next season with a question or teaser. A loop is optional.
```

### FMT-08 (earlier version) · SUPERSEDED by FMT-08 v2 (2026-11-27)
- Reason: no fixed next-Short tease; optional when the next topic is planned.
- Old text:

```text
- **[FMT-08]** (C, user Oct 29) Each Short's tease names the next Short, so the week's topics are planned up front. No likes targets (engagement bait).
```

### CR-02 (earlier version) · SUPERSEDED by CR-02 v2 (2026-11-27)
- Reason: ElevenLabs becomes the production studio (voice, video, images, music); per-Short budget target 35K, ceiling 42K.
- Old text:

```text
- **[CR-02]** (P, user Oct 27–28) ElevenLabs is for voice (anything else only under CR-01). Generate one take per line. Budget about 2,000–2,400 credits per Short for both languages. Report credits used and credits left after every video. Measured rates are kept in `roles/editor.md` (method).
```

### MU-01 (earlier version) · SUPERSEDED by MU-01 v2 (2026-11-27)
- Reason: ElevenLabs Music allowed alongside the user's Gemini tracks.
- Old text:

```text
- **[MU-01]** (P, user Nov 6) All music is the user's own Gemini generations, kept in `music/`. Ask him for more by mood and length.
```

## Rule revision (user, 2026-11-14)

User's words (Nov 14): "Curiosity, human connection, viewer understanding and retention are the creative priorities. The production techniques must remain flexible." "Don't limit creative writing to the movements the current host artwork supports." "Don't automatically rewrite a good line just because it's difficult to visualize. Find a meaningful visual treatment first, and revise the line when that genuinely improves the story." Scope: channel-wide.

### WF-01 step 3 v2 · SUPERSEDED by WF-01 step 3 v3 (2026-11-14)
- Old sentence: "A line that can't be shown is rewritten at script stage. The host, the WHY? reveal and evidence cards are optional per story, never forced."
- Also changed: methods/host_led.md (host-appearance numbers and the move list are now starting points, not limits).

## Rule revisions (user, 2026-11-13)

User's words (Nov 13): "from now on as we already made the full video so while scripting only will choose way to incorporate our character we have created so that it will be clear instead of adding some other lines for it after developing the complete script and redoing everything it will be clear before the voice generation"; "Everything is changeable as per our convenience are primary goal is to make audience curious about the content we are making and get more views … keeping our channel essence … don't think the character cannot move". Scope: channel-wide.

### WF-01 step 3 (earlier version) · SUPERSEDED by WF-01 step 3 v2 (2026-11-13)
- Reason: audiovisual scripting. The host, characters and on-screen plan are written with the story, before voice.
- References updated: ST-07 (v2), templates/production_brief.md.
- Old text:

```text
  3. Write the full English and Telugu scripts (→ ST-07) in the production brief, with sources, a visual beat under each line and the estimated credits.
```

### DIR-09 (earlier version) · SUPERSEDED by DIR-09 v2 (2026-11-13)
- Reason: host-led editorial added to the toolkit as a tested, optional treatment (pilot approved Nov 13). Method: methods/host_led.md.
- Old text:

```text
- **[DIR-09]** (C, user Nov 1 and approved videos) **Toolkit**, used where it fits:
  - named people as moving avatars against a threshold line;
  - an OLD vs NEW or before/after scoreboard;
  - evidence flashes: one sentence highlighted, the rest dimmed, about 1.5 s, corrections ≤ 5 s;
  - staged calculations;
  - 1/N progress chips;
  - a chain strip for "why" stories;
  - place cards and big numbers;
  - an evidence board with real clippings;
  - single-object loops.
```

## Final rule decisions (user, 2026-11-10)

Inherited-rule revisions, the P/C scope safeguards and disclosure v3. Each old version is verbatim. Scope: channel-wide.

### FMT-06 (earlier version) · SUPERSEDED by FMT-06 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[FMT-06]** (P, user Nov 1; slide Nov 8) Shorts other than a season's last end with the phone-readable series slide: YOU'RE HERE n/6, NEXT n+1/6 with tomorrow's tease, and the full-film pointer (YT "FULL FILM · RELATED VIDEO", IG "FULL FILM ON YOUTUBE · LINK IN BIO"), plus the on-screen Subscribe/Follow button, held about 5 s. Then a loop line runs into the opening and the last frame equals the first. Keep the whole ending short (8 s or less); never a long static end screen.
```

### LAY-04 (earlier version) · SUPERSEDED by LAY-04 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[LAY-04]** (P, playbook) **Captions are the main text.** No headlines that paraphrase the voice.
```

### DIR-08 (earlier version) · SUPERSEDED by DIR-08 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[DIR-08]** (P, playbook) Frame 1 is bright, full-screen and meaningful, with no fade-in and no black first frame. The promise appears on screen from the first second.
```

### DIR-11 (earlier version) · SUPERSEDED by DIR-11 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[DIR-11]** (C, playbook) **Long-film structure:**
  - a chapter progress bar matching the YouTube chapters;
  - chapter cards;
  - at least one proof card per chapter;
  - an end card of at least 5 s with room for end-screen elements.
```

### DIR-05 (earlier version) · SUPERSEDED by DIR-05 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[DIR-05]** (P, user Nov 4) **A film, not slides.**
  - Use one continuous drawn world with a camera where the story allows.
  - Cartoons talk: mouths move naturally with their own lines (never drum-like flapping), and they blink.
  - Characters reuse the Anna and Chelli rigs, recast per story; never stick figures.
  - Body explanations go inside the body, follow the substance step by step, and start from human scale.
```

### DIR-07 (earlier version) · SUPERSEDED by DIR-07 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[DIR-07]** (P, user Oct 2026) Shorts get explainer graphics for their ideas too.
```

### MU-02 (earlier version) · SUPERSEDED by MU-02 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[MU-02]** (P, user Oct 24) Music stays calm under the voice; no busy music.
```

### MU-03 (earlier version) · SUPERSEDED by MU-03 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[MU-03]** (C, Phase 2A approval) Write a cue sheet per video: the mood per section, entries, changes and silences, matched to the story's shape. The number of changes is a judgment for each video.
```

### RS-07 (earlier version) · SUPERSEDED by RS-07 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[RS-07]** (P, playbook) Use monetisation-safe material only: Pexels, CC BY/BY-SA with attribution, our own AI images, and the user's music.
```

### PUB-05 (earlier version) · SUPERSEDED by PUB-05 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[PUB-05]** (P, v2 user Nov 10; follows YouTube's official policy → PLT-09) Decide YouTube's "altered or synthetic content" setting per video, against the official policy as checked in PLT-09, and record the decision and its reason in the post-copy file.
  - **Disclose** realistic content a viewer could mistake for real: a real person shown saying or doing something they didn't; altered footage of a real event or place; a realistic generated scene that didn't actually happen (for example a photoreal AI reconstruction of a historical scene); AI music that is the main focus of the video.
  - **No disclosure needed** for clearly unrealistic or stylised content (animation, our cartoon characters, illustrated or paper-cut styles), minor edits (colour, lighting, filters, audio repair), production assistance (outlines, scripts), or the user's own cloned voice for narration and dubbing.
  - **Ask the user** when a case is unclear. Two examples the policy page doesn't address directly: semi-realistic "DRAMATIZED" illustrations, and Sowmya's consented voice clone speaking a fictional character.
```

### ED-05 (earlier version) · SUPERSEDED by ED-05 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[ED-05]** (P, playbook) Anchor scenes to spoken phrases, not to fixed times.
```

### ED-01 (earlier version) · SUPERSEDED by ED-01 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[ED-01]** (P, user Oct 24–25) Give the audio a professional edit: remove silences and noises. Shorts get a tight, engaging pace. Long films use the Why? Pace Model v2 (user-approved Oct 25) and never the Shorts squeeze. Never use even 0.5 s pauses after every sentence.
```

### ED-02 (earlier version) · SUPERSEDED by ED-02 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[ED-02]** (P, user Oct 30) Information lines and branding lines run a little faster; the Subscribe/Follow line itself runs at regular pace.
```

### ST-10 (earlier version) · SUPERSEDED by ST-10 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[ST-10]** (C, playbook) One idea per line. In long films, re-hook every 30–45 s.
```

### ST-05 (earlier version) · SUPERSEDED by ST-05 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[ST-05]** (P, user Nov 4) **Story Shorts use characters.** A person or family lives the problem. A second character asks the question a normal viewer would ask before each section, and the narrator answers. Side characters are tagged ILLUSTRATIVE EXAMPLE.
```

### ST-06 (earlier version) · SUPERSEDED by ST-06 (current, 2026-11-10)
- Reason: user's final Phase 2A rule decisions (Nov 10).
- Old text:

```text
- **[ST-06]** (P, user Oct 30) **Long-film format:** a 2D two-character story.
  - Cast: ANNA, the explainer (the user's clones), and CHELLI, who is curious, has a "?" over her head and is voiced by Sowmya's clones.
  - Opening: a cold open where Chelli fires all her questions → "Slow down, one at a time" → a title slide linking the questions → chapters, with the characters returning between them.
  - Anna's phone records the answers ("Let me record this"), and he sometimes speaks to camera.
  - Ending: the next-year questions, then the like/comment ask.
  - Old customs are explained as what our ancestors built around their lifestyle; no line implies only women do housework.
```

## Rule revisions after the reorganisation

Each entry: the replaced version (verbatim), the replacement, the reason and date. Scope: channel-wide.

### RS-01 v1 · SUPERSEDED by RS-01 v2 (2026-11-10)
- Reason: User Nov 10: recency applies to time-sensitive facts only; historical claims rest on primary records and scholarship.
- Old text:

```text
- **[RS-01]** (P, user Oct 31) Before any script goes to the user, verify every law, rule, rate, date and number against a source dated within the last few months; search "current", "2026", "amended", "repealed", "replaced by". Never rely on memory for laws or regulations. Put the check date next to each source.
```

### PUB-01 v1 · SUPERSEDED by PUB-01 v2 (2026-11-10)
- Reason: User Nov 10: limits are ceilings, not targets; no filler to use the full tag or caption allowance.
- Old text:

```text
- **[PUB-01]** (P, user Oct 2026) Write one block per language (English, then Telugu) and per platform.
  - **YouTube:**
    - a hooky, keyword-led title (#shorts for Shorts; Telugu titles mix in English keywords);
    - a description that opens with the hook question, gives a one-line takeaway per point and the ending, then the fixed CTA (→ PUB-06), SOURCES (outlet, date, headline, full URL; legends noted as beliefs), CREDITS (CC photos with author and licence, stock, AI illustrations labelled) and hashtags;
    - tags that use the full limit, mixing broad, specific and regional terms.
  - **Instagram:** use the full caption limit, with a short recap, an engagement question, the CTA, a sources line ("full links on YouTube") and the credits.
```

### PUB-05 v1 · SUPERSEDED by PUB-05 v2 (2026-11-10)
- Reason: User Nov 10: follow YouTube's official disclosure policy (PLT-09), not a photorealism-only rule.
- Old text:

```text
- **[PUB-05]** (P, playbook) Mark YouTube "Altered or synthetic content" only when AI images look photoreal; otherwise say no and give the reason.
```

### SD-05 v1 · SUPERSEDED by SD-05 v2 (2026-11-10)
- Reason: User Nov 10: restrained real ambience is allowed under explanations and reconstructions where it supports the scene (the approved Golden Sparrow sound worlds).
- Old text:

```text
- **[SD-05]** (C, playbook) Ambience is only faint real ambience under real event footage, never in the explaining parts. Reject recordings with modern gunfire, intelligible modern speech or engine hum.
```

### PUB-06 v1 · SUPERSEDED by PUB-06 v2 (2026-11-11)
- Reason: User Nov 11 chose the standard Telugu CTA (Option A, the wording used in all Golden Sparrow copy). Older Telugu wording used in earlier weeks (Diwali, Gold), kept here as a record: "మీకు 'ఎందుకు' అని మొదలయ్యే ఏ ప్రశ్న వచ్చినా కింద కామెంట్ చేయండి. మేము రీసెర్చ్ చేసి ఆన్సర్ చెప్తాం." (sometimes followed by a follow line).
- Scope: channel-wide.
- Old text:

```text
- **[PUB-06]** (P, user Oct 2026) The fixed CTA: "Whenever you get a question that starts with why, just comment it below. We'll do the research and get you the answer." Use the channel's Telugu CTA in the Telugu copy.
```

### PUB-01 v2 · SUPERSEDED by PUB-01 v3 (2026-11-11)
- Reason: User Nov 11 (account-skills audit, decision D1): "Long-film YouTube chapter timestamps and relevant end-screen planning. Derive timestamps from the final render." (from the older `why-channel-video` skill, which the user kept).
- Scope: channel-wide, long films.
- Old text:

```text
- **[PUB-01]** (P, v2 user Nov 10; v1 user Oct 2026) Write one block per language (English, then Telugu) and per platform. Platform limits are ceilings, not targets: never add text just to fill an allowance. Prioritise readability and relevance.
  - **YouTube:**
    - an accurate, compelling title, keyword-led where natural (#shorts for Shorts; Telugu titles may mix in English keywords);
    - a description that opens with the hook question, gives the key takeaways and the ending, then the fixed CTA (→ PUB-06), SOURCES (outlet, date, headline, full URL; legends noted as beliefs), CREDITS (CC photos with author and licence, stock, AI illustrations labelled) and hashtags;
    - a short list of genuinely relevant tags. YouTube says the title, thumbnail and description matter more, and tags help mainly with commonly misspelled terms (→ PLT-04).
  - **Instagram:** a concise, platform-native caption: a short recap, an engagement question, the CTA, a sources line ("full links on YouTube") and the credits.
```

### AN-01 v1 · SUPERSEDED by AN-01 v2 (2026-11-11)
- Reason: User Nov 11 (decision D4): "Use available verified information when vidIQ credits or transcripts are unavailable. Never invent analytics or pretend inaccessible data was checked."
- Scope: channel-wide.
- Old text:

```text
- **[AN-01]** (P, user Nov 10) Don't treat performance as diagnosed until the actual retention and viewed-versus-swiped-away figures are in. Make no performance claims without data. Analytics access (vidIQ, Metricool) is not yet verified.
```

### AN-03 v1 · SUPERSEDED by AN-03 v2 (2026-11-11)
- Reason: User Nov 11 (decision D5): "Perform an initial retention review around 48 hours after publishing when actual analytics are accessible. Keep the existing weekly review. Early findings are provisional."
- Scope: channel-wide.
- Old text:

```text
- **[AN-03]** (C, user Nov 1) After posting, watch the replay rate on loops and any dips at correction or legal-flash beats.
```

### LAY-01 v1 · SUPERSEDED by LAY-01 v2 (2026-11-11)
- Reason: User Nov 11 (GS 6/6 composition correction, approved after before/after frames): "Please treat the entire 1080×1920 frame as a professional director's canvas… Do not enforce a fixed rectangular working area that leaves the lower part unused… Distribute visual information naturally across the top, centre and lower portions… Intentional negative space is fine when it improves the story, but unused space should be a deliberate directorial choice—not a fixed layout limitation."
- Scope: channel-wide (the user's wording is general; recorded as channel-wide pending his confirmation in the PR #2 report).
- Old text:

```text
- **[LAY-01]** (P, user Oct 2026 and Nov 10) **Use the whole frame.** Full-screen pictures, maps and graphics fill the frame to every edge: no dark band, bottom fade, masked area or heavy dim, and no visuals shrunk into bands or boxes. Compose so the caption lane falls on a calm part of the picture.
```

### LAY-02 v2 · SUPERSEDED by LAY-02 v3 (2026-11-11)
- Reason: User Nov 11 (GS 6/6): "Do not leave large, permanently dark or empty regions simply because captions appear near the bottom. Captions may sit over moving visuals with appropriate contrast, outlines, shadows or subtle local gradients. They should never become unreadable." and "Make sure moving coins, military formations, maps and graphic lines do not obscure subtitles or critical information." The v2 limit "content stays above ~1360" and "captions never sit on a picture" conflicted with this.
- Scope: channel-wide (as LAY-01 v2).
- Old text:

```text
- **[LAY-02]** (P, user Nov 10) **Captions have their own lane** and never sit on a picture, document, map label, card or credit.
  - 9:16: the lane is centred at y≈1446, above the YouTube/Instagram overlay (roughly the bottom 400 px). Content stays above ~1360, and credits sit at y≈1330 with the picture they describe. If a scene needs the lane, move the caption to the next free space instead of over the content.
  - Captions stay readable with a text shadow or outline, with no caption box, band or fade.
  - Captions are word by word, synced, with the active word in amber, spelled exactly as the script.
```

## Superseded rules

Each entry: old text (verbatim, with old playbook line numbers), replaced by, reason and date, scope. Unless noted, the scope is channel-wide and the reorganisation date is 2026-11-10.

### PB:8 · SUPERSEDED by BR-07
- Reason: handle "@whyeveryquestion" wrong; description moved to master
- Old text:

```text
Channel: "Why?" (YouTube @WhyEveryQuestionHasaStory, Instagram @whyeveryquestion) plus "Why? Telugu". Faceless explainers that answer a "Why…?" question.
```

### PB:11 · SUPERSEDED by QC-03
- Reason: 8/10 target raised to 8.5 (user Oct 28), now a target beside the QC-02 gate (user Nov 10)
- Old text:

```text
- **Target: every video scores at least 8/10** on the scorecard. If the pre-render self-check predicts less than 8, fix it before rendering.
```

### PB:17 · SUPERSEDED by WF-05
- Reason: after-delivery update now goes to history; rules change only by approval (Phase 2A, Nov 10)
- Old text:

```text
- **Living playbook.** After each review, update the KEEP / DROP log and propose the updated skill.
```

### PB:23 · SUPERSEDED by ST-02
- Reason: hook formula retired as mandatory (user Nov 10, decision 6)
- Old text:

```text
| Hook (first 2 s) | 20% | Frame 1 is bright, full-screen and meaningful (no fade-in). Shocking fact first, then the question, then "Let me explain". |
```

### PB:24 · SUPERSEDED by DIR-04
- Reason: fixed cut cadence and hold caps replaced (user Nov 10: don't force cuts; intentional stillness allowed); dead-air part kept in ED-01
- Old text:

```text
| Pacing / editing | 15% | A visual change every 1.5–2.5 s (Shorts) or 2–4 s (long). No hold over 3 s (Shorts) or 4.5 s (long, unless it is an animation). No dead air over 0.15 s in Shorts; long videos follow the Pace Model. |
```

### PB:28 · SUPERSEDED by FMT-01
- Reason: "Shorts are 45–60 s" replaced (user Oct 28, Oct 31, Nov 10)
- Old text:

```text
| Script / story | 10% | Conversational, one clear payoff, tight wording. Shorts are 45–60 s. |
```

### PB:30 · SUPERSEDED by FMT-04
- Reason: mid-video nudge in Shorts removed (user Nov 1); endings now FMT-06/07
- Old text:

```text
| CTA / growth | 5% | Mid-video nudge plus an end button. Platform-correct wording (IG = FOLLOW, YT = SUBSCRIBE). Ending of 8 s or less. Shorts point to the long video. |
```

### PB:43 · SUPERSEDED by BR-01
- Reason: red accents dropped (user Oct 27, Nov 10)
- Old text:

```text
- Colours: black #0A0A0A, cream #F4F1EA, amber #FFB224 accent, red for strikes and the subscribe button.
```

### PB:47 · SUPERSEDED by ST-02
- Reason: hook formula retired as mandatory (user Nov 10, decision 6)
- Old text:

```text
  - Open with the shocking fact, then the question, then "Let me explain."
```

### PB:50–52 · SUPERSEDED by FMT-06
- Reason: spoken subscribe ending replaced by the v3 ending (user Nov 1); voice is generated, not recorded (user Oct 28)
- Old text:

```text
- **Ending, 8 s or less:** full-video pointer (Shorts only), then a follow/subscribe line, then "comment your why".
  - EN: "Subscribe for a new why every day, and comment your why below. We'll do the research and get you the answer."
  - The user records both FOLLOW and SUBSCRIBE takes; IG versions use FOLLOW, YT versions use SUBSCRIBE.
```

### PB:53–54 · SUPERSEDED by FMT-04
- Reason: red pill / mid-video nudges replaced (user Nov 1, Nov 10; long films FMT-05)
- Old text:

```text
- **Subscribe/follow prompts, ALWAYS:**
  - A mid-video nudge: in Shorts, a red pill around 25 s; in the long video, a full-screen ask with a tap animation timed to the voice.
```

### PB:59–61 · SUPERSEDED by FMT-02
- Reason: Monday long-video model replaced (user Oct 29)
- Old text:

```text
- **Sunday:** record the long video plus Monday's Short.
- **Monday:** post the long video plus Short part 1.
- **Monday to Saturday:** one Short a day, each recorded the evening before and scheduled.
```

### PB:83 · SUPERSEDED by LAY-01
- Reason: dark band behind captions replaced (user Nov 10: whole screen, no masked bottom)
- Old text:

```text
  - Bright footage with dims scaled to about 50–60%, and a soft dark band only behind the captions.
```

### PB:86 · SUPERSEDED by MO-01
- Reason: fixed punch-in replaced (user Nov 10: native resolution; rhythm follows information)
- Old text:

```text
  - Punch-in of about 7% (5% in 16:9) halfway through long shots.
```

### PB:107 · SUPERSEDED by ART-05
- Reason: one land mass with no borders replaced (user Nov 10, decision 4)
- Old text:

```text
- **Maps:** draw land as ONE mass with NO political borders, so the Kashmir border can never be an issue.
```

### PB:108 · SUPERSEDED by FMT-05
- Reason: fixed mid-video ask replaced (user Nov 10: story breaks)
- Old text:

```text
- **Mid-video ask** (after roughly 45% of the video): a "WAIT." card, then a "HOW OLD?" style tease, then a full-screen SUBSCRIBE button tapped on "I'm hoping you did". The music dips to about 25% during the ask.
```

### PB:109 · SUPERSEDED by MU-03
- Reason: two-track bed was one video's choice; cue sheet per video (Phase 2A)
- Old text:

```text
- **Music:** two calm tracks. Track 1 plays up to the ask; track 2 starts as the story resumes.
```

### PB:113 · SUPERSEDED by BR-08
- Reason: three-panel thumbnail replaced by cover rules + series layouts (user Oct 28–29)
- Old text:

```text
- **Thumbnail (1280x720):** three AI panels for the three subjects with amber name pills, at most 4–5 words of text (e.g. "DUSSEHRA IS NOT / ONE STORY"), plus a Telugu version.
```

### PB:117–119 · SUPERSEDED by SD-04
- Reason: pack attached per session / sfxlib path / old lists replaced by sfx/ + catalog (CLAUDE.md)
- Old text:

```text
- **Real recorded library only.** Generated SFX (code or AI) sounded "kiddy" (pings/bells/pops) or hissy. The user keeps the pack and attaches it each session; the catalog lives at sfxlib/catalog.json (role, hit point).
  - Have: impact_big (hit at 2.17 s), impact_trailer (0.93 s, use once per video), sub_knock, heartbeat, riser (ends at 2.53 s), woosh_deep, swoosh_slow, page_turn, paper_slide, tick, ticker_run.
  - Still needed: keyboard typing, key press, mouse click, camera shutter, polaroid, rubber stamp, marker scribble, highlighter, thumbtack/pin, map unfold, sub drop.
```

### PB:132 · SUPERSEDED by BR-01
- Reason: "red marker" conflicts with no-red rule (user Nov 10); rest kept in methods/audio.md
- Old text:

```text
- **Design new animations for these sounds:** typewriter text for quotes and dates, a red marker circling the key word, a highlighter sweep, stamped verdicts, polaroid photo drops, page-turn chapters.
```

### PB:141–148 · SUPERSEDED by CR-02
- Reason: recording tips obsolete: voice is generated in ElevenLabs (user Oct 27–28)
- Old text:

```text
- Recording tips:
  - record one chapter at a time;
  - on a stumble, pause and redo the whole line (keep recording);
  - smile on hook and ask lines;
  - talk to one friend;
  - questions go up at the end, names and numbers a touch slower;
  - same room and mic distance every session;
  - read each chapter once silently first.
```

### PB:164 · SUPERSEDED by QC-03
- Reason: "8.5 minimum" as a stand-alone pass mark replaced (user Nov 10)
- Old text:

```text
14. Give one short honest report: score (8.5 minimum), mistakes, credits used, credits left.
```

### PB:167 · SUPERSEDED by WF-01
- Reason: phased workflow replaced by the Nov 8 order (user Nov 8)
- Old text:

```text
## Workflow (phased; do not skip ahead)
```

### PB:169–170 · SUPERSEDED by ST-01
- Reason: "use the hook formula" replaced (user Nov 10)
- Old text:

```text
2. **Script.** Write English and natural spoken Telugu.
   - Use the conversational voice and the hook formula.
```

### PB:197 · SUPERSEDED by WF-02
- Reason: sample clips replaced by motion previews (user Nov 10)
- Old text:

```text
     - Send 3 sample clips (hook → explaining, ask → next chapter, ending) for approval before the full render.
```

### PB:300 · SUPERSEDED by DIR-02
- Reason: "holds over 4 s" as a fail rule replaced: intentional stillness allowed, marked HOLD (user Nov 10)
- Old text:

```text
- Holds over 4 s.
```

### PB:305 · SUPERSEDED by ART-05
- Reason: "political borders on maps" replaced by the map convention (user Nov 10, decision 4)
- Old text:

```text
- Political borders on maps.
```

### PB:336 · SUPERSEDED by WF-01
- Reason: Oct 28 workflow replaced by the Nov 8 order
- Old text:

```text
- **Workflow (replaces record-first):** topic → Claude script (EN+TE, visual beat under each line, sources + exact lines to screenshot, credit estimate) → user humanizes & approves → Claude generates both voices in ElevenLabs (cloned "Sandeep English" / "Sandeep Telugu", eleven_v4, ONE take each, generations_count=1) → visuals/music/SFX/screenshot list → user sends assets → render 4 versions (EN/TE × YT/IG) → one-block report (score, issues, credits used, credits left).
```

### PB:337 · SUPERSEDED by CR-02
- Reason: 0.46 credits/char estimate replaced by measurement; reuse → CR-03
- Old text:

```text
- **Credits:** ~0.46 credits/char (eleven_v4). Telugu ≈ 1,200/Short, English ≈ 450/Short. Budget 121k/month: ~30 Shorts + 4 long (~10 min). Reuse the saved CTA lines (voice_lib/te_gold3_take2_source.wav, 75.30–86.64 s: subscribe/follow/comment) instead of regenerating. ElevenLabs is for voice ONLY.
```

### PB:338 · SUPERSEDED by QC-03
- Reason: score target restated as a target beside the gate (user Nov 10)
- Old text:

```text
- **Target score: 8.5/10.**
```

### PB:356 · SUPERSEDED by FMT-01
- Reason: merged into FMT-01 (user Nov 10)
- Old text:

```text
- **Length (user, Oct 28):** Shorts may run up to 3 min if interesting — don't trim content just to hit 60 s; don't count length as an issue in reviews.
```

### PB:365 · SUPERSEDED by FMT-05
- Reason: twice-per-Short and every-2-minutes replaced (user Nov 1, Nov 10); card details kept in FMT-05
- Old text:

```text
- **CTA placement (user, Oct 29, all videos):** Shorts: the animated card at least twice — once mid-video, once at the end — plus a third time if the length allows. Long videos: **every 2 minutes** (user, Oct 30: "add that subscribe every 2 minutes in the full videos") — at ~2:00, 4:00, 6:00… snapped to the nearest Anna payoff line end (never after a question). Mid-video cards keep the click/bell/pop SFX at low volume (~50% of the end card) with no extra narration, are smaller and placed where they don't cover the key visual; drop them right after a payoff beat, never in the first 15 s. The end card stays synced to the spoken CTA line.
```

### PB:367–369 · SUPERSEDED by FMT-06
- Reason: spoken schedule line replaced by the v3 ending (user Nov 1)
- Old text:

```text
- **New ending (from Gold 6):** series slide (week name, full-video thumbnail "▶ FULL VIDEO · on the channel", all Shorts 1/6–6/6 with covers + short titles, current one "YOU'RE HERE", next ones blurred "TOMORROW") + schedule CTA line, reused from voice_lib:
  EN: "If you like learning things like this, we post a full video every Sunday and a new Short the other six days. So there's always something new. Subscribe (IG: Follow), and we'll make it worth it."
  TE: "ఇలాంటి కొత్త విషయాలు నేర్చుకోవడం నచ్చితే, ప్రతి ఆదివారం ఒక full video, మిగతా ఆరు రోజులు రోజుకో Short పెడతాం. ఎప్పుడూ ఏదో ఒక కొత్తది ఉంటుంది. Subscribe చేయండి (IG: Follow అవ్వండి), మీకు నచ్చేలా చేస్తాం."
```

### PB:379 · SUPERSEDED by PUB-03
- Reason: "2 niche + 2 searchable + #whyeveryquestion" replaced (user Nov 10, decision 5); limit → PLT-02; advice → PLT-08; no short IG cuts → FMT-09
- Old text:

```text
- **Instagram rules (Oct 30 audit):** max **5 hashtags** per post/Reel (Instagram limit since Dec 2025) — 2 niche + 2 searchable + #whyeveryquestion. Spoken hook in the first 2 s (no slow text-only open). One why per Short. NO short IG cuts (user, Oct 30: keep the full information); keep IG = same full video. End IG Reels with an on-screen question. Daily Story with a poll for the next why. IG Name field should carry keywords (e.g. "Why? | Facts, Money & Science Explained").
```

### PB:393 · SUPERSEDED by FMT-01
- Reason: 2:45/2:50 runtime targets removed (user Nov 10, decision 1)
- Old text:

```text
  - Process: scene sheet approved before render; runtime ≤ 2:45 EN / ≤ 2:50 TE measured after the standard Shorts edit.
```

### PB:395 · SUPERSEDED by FMT-01
- Reason: hard limit kept; 2:45/2:50 targets removed (user Nov 10, decision 1); budgeting → methods/editing.md
- Old text:

```text
- **Shorts HARD LIMIT (user, Oct 31): every Short/Reel must be under 3:00, both languages. Target ≤ 2:45 EN and ≤ 2:50 TE including the end card.** Budget the script by real speech rate BEFORE recording (Sandeep EN ≈ 2.4 words/s; Telugu runs ≈ 15% longer than EN), never by a guess. Diwali 1/6 was scripted as "≈2:30 / ≈3:00" but recorded 3:12 / 3:41. If a draft is over budget, cut at script stage, not after voicing.
```

### PB:134 · SUPERSEDED by SD-05
- Reason: v2, user Nov 10: restrained ambience allowed under explanations and reconstructions
- Old text:

```text
- **Ambience:** only faint real ambience under real event footage (fire under burnings, crowd/drums under processions), and never in the explaining parts.
```

### PB:225 · SUPERSEDED by PUB-05
- Reason: v2, user Nov 10: official YouTube policy (PLT-09)
- Old text:

```text
- Flag YouTube "Altered or synthetic content" only when AI images look photoreal.
```
### Partly superseded lines (the rest of each line is CURRENT, see MIGRATION.md)

- PB:284: its "soft bottom fade" part → SUPERSEDED by LAY-01 (user Nov 10); the lane itself is LAY-02.

  ```text
  - **Captions get their own lane (user, Nov 10, GS 4/6):** captions must never sit on a picture, document, map label, card or credit. In 9:16 the lane is centred at y≈1446, above the YouTube/Instagram overlay (roughly the bottom 400 px); every scene keeps its content above ~1360 and credits sit at y≈1330 with the picture they describe. No black caption box: text with a drop shadow over a soft bottom fade (not a band). If a scene genuinely needs the lane, move the caption to the next free space rather than over the content. `layout.check()` flags any caption touching an image panel or registered text.
  ```

- PB:252: its "Subscribe/follow nudges" part → SUPERSEDED by FMT-04 (user Nov 1); separate exports are FMT-09.

  ```text
  - Subscribe/follow nudges, and separate IG/YT exports.
  ```

- PB:266: its "graphic scenes get a slow 4–5% push-in" as a rule → now a method option (methods/motion.md); freezedetect kept in QC-06 with HOLDs exempt (user Nov 10).

  ```text
  - **Static-hold QA (Nov 8):** run freezedetect (n=0.003, d=1.5) on every render. Graphic scenes get a slow 4–5% push-in so nothing sits frozen. The loop hold zooms frame 0 back to 1.0 so the last frame still equals the first.
  ```

- PB:370: its "card clicks exactly on the spoken Subscribe/Follow" part → SUPERSEDED with the spoken line (FMT-04, user Nov 1); on-screen comment text is FMT-10.

  ```text
  The animated subscribe/follow card clicks exactly on the spoken "Subscribe/Follow". "GOT A WHY? COMMENT IT" stays as on-screen text only (no voice).
  ```

- PB:371: its "6th Short and the Sunday full video end with 2–3 open questions" part, for the 6th Short → SUPERSEDED by FMT-07 (user Nov 10, decision 2); teasers are FMT-08.

  ```text
  - **Teasers & open questions (user, Oct 29):** Shorts 1/6–5/6 end with a one-line hook for the next Short ("Tomorrow: why …?"), also shown on the series slide's "TOMORROW" card, so the whole week's topics are planned up front. The 6th Short and the Sunday full video instead end with 2–3 open questions on the same topic: "…that's a why for another day. If you want it, comment below." (TE: "అది ఇంకో రోజు చెప్పుకునే why. కావాలంటే, comment చేయండి.") No likes targets (Instagram demotes engagement bait).
  ```

- PB:396: its "(the every-2-min card is for long videos only)" part → SUPERSEDED by FMT-05 (user Nov 10).

  ```text
  - **Shorts visual rules (from ChatGPT storyboard review, Oct 31, agreed):** say the promise on screen in the first second; corrections ≤ 5 s; clippings are evidence flashes (zoom to one sentence, highlight 4–8 words, blur the rest, ~1.5 s); people get a simple avatar and move physically (above/below a line); reveal calculations in stages; show progress (1/3, 2/3…) for lists; no mid-video subscribe card in Shorts (the every-2-min card is for long videos only); visual reset every 8–12 s.
  ```

- PB:384: its "source dated within the last few months" for every date and number → SUPERSEDED by RS-01 v2 (user Nov 10): recency applies to time-sensitive facts; historical claims rest on primary records and scholarship.

  ```text
  - **Research rule (user, Oct 31 — after the Diwali bonus miss):** before ANY script goes to the user, verify every law, rule, rate, date and number against a source dated within the last few months (search "current", "2026", "amended", "repealed", "replaced by"). Never rely on memory for laws or regulations — the Diwali long cited the Payment of Bonus Act 1965 a year after it was repealed by the Code on Wages (21 Nov 2025). Put the check date next to each source in the script.
  ```

- PB:91: mandatory progress bar → series-specific (DIR-11 v2), user Nov 10.

  ```text
  - **Chapter progress bar** across the top, about 12 chapters, matching the YouTube chapter timestamps in the description.
  ```

- PB:92: mandatory chapter cards → series-specific (DIR-11 v2), user Nov 10.

  ```text
  - **Chapter cards** ("STORY 1 · RAMA VS RAVANA") over a dimmed image.
  ```

- PB:110: fixed end-card format → series-specific (DIR-11 v2), user Nov 10.

  ```text
  - **End card:** at least 5 s with WHY?, a subscribe tap and "COMMENT YOUR WHY BELOW", leaving room for YouTube end-screen elements.
  ```

- PB:111: proof card per chapter as a channel rule → series-specific (DIR-11 v2), user Nov 10.

  ```text
  - **Proof cards:** at least one per chapter (UNESCO pages, traveller accounts, news), not just one in the whole video.
  ```

- PB:171: "re-hooks every 30–45 s" → natural story turns (ST-10 v2), user Nov 10.

  ```text
  - One idea per line, with re-hooks every 30–45 s in the long video.
  ```
### Saved notes and account-skill variants · SUPERSEDED
- "CTA card in long videos once every 2–3 minutes" (a saved-notes variant of PB:365) → SUPERSEDED by FMT-05 (user Nov 10: story breaks, no fixed interval).
- Account skill `why-channel-post-copy`: "Use at most 30 hashtags" (older text) and "2 niche + 2 searchable + #whyeveryquestionhasastory" → SUPERSEDED by PUB-03 and PLT-02 (user Nov 10). The skill itself changes only in Phase 2B.
- Saved instruction (Oct 2026) and the old `why-channel-post-copy` skill: "use the full limits when writing post copy (YouTube tags up to 500 characters; Instagram captions up to 2,200)" → SUPERSEDED by PUB-01 v2 (user Nov 10: limits are ceilings, not targets).
- Account skill `why-channel-video` (266-line older copy) → SUPERSEDED as a rule source by the repository files (CLAUDE.md rule 2); pointer update in Phase 2B.

## Proposals not adopted

- Phase 1 audit (Nov 10): "2:45/2:50 as a planning target, not a fail" → PROPOSAL (not adopted). The user decided on Nov 10 to keep only the 3:00 limit (FMT-01).
- Phase 1 audit (Nov 10): "long videos every 2 min" as the proposed current rule → PROPOSAL (not adopted); see FMT-05.

## Closed exceptions

- GS 4/6 (approved Nov 10): a constant soft bottom fade under the caption lane. EXCEPTION (closed), that video only. Replaced for later videos by LAY-01 (user Nov 10: "use the whole screen; no masked bottom").

## DROP log (verbatim)

- [PB:290 · DROP · enforced by BR-05] Epic/cinematic style.
- [PB:291 · DROP · enforced by LAY-01] Visuals in bands or boxes.
- [PB:292 · DROP · enforced by ED-01] Basic take-picking with natural pauses.
- [PB:293 · DROP · enforced by MU-02] Busy music (e.g. "under the marigold arch").
- [PB:294 · DROP · enforced by SD-01] Hissy noise whooshes and risers.
- [PB:295 · DROP · enforced by LAY-01] Heavy dims.
- [PB:296 · DROP · enforced by DIR-08] Fade-in or a black first frame.
- [PB:297 · DROP · enforced by FMT-06] Long static or black end screens (Shorts).
- [PB:298 · DROP · enforced by LAY-04] Headlines that paraphrase the voice.
- [PB:299 · DROP · enforced by FMT-09] "SUBSCRIBE" on Instagram.
- [PB:301 · DROP · enforced by ART-01] Wrong-place footage.
- [PB:302 · DROP · enforced by ST-03] "Hey / Do you know" openers.
- [PB:303 · DROP · enforced by FMT-06] Endings over 8 s.
- [PB:304 · DROP · enforced by ED-04] Patching whisper spellings word by word.
- [PB:306 · DROP · enforced by SD-01] Generated or synthetic SFX: pings, bells, sparkles, pops ("kids' video"); AI-generated SFX packs (hiss).
- [PB:307 · DROP · enforced by SD-02] Literal ambience matched to spoken words (trees for "Jammi", elephant for "Mysuru").
- [PB:308 · DROP · enforced by ED-01] Even 0.5 s pauses after every sentence ("sounds slow, can't hold interest").
- [PB:309 · DROP · enforced by ED-01] Shorts-style pause squeezing on long videos (204 wpm, "sounds like reading").
- [PB:345 · DROP · enforced by BR-01] **DROP:** red accents; "?" mascot with eye; recreated screenshots; two-take TTS generations.

## KEEP log (Oct–Nov 2026, verbatim; each item now lives in the rule shown in MIGRATION.md)

- [PB:245] Real sources and proof cards.
- [PB:246] Pro voice edit with tight pauses.
- [PB:247] Word-by-word captions aligned to the script.
- [PB:248] Bright full-screen footage.
- [PB:249] Place cards and big pop numbers.
- [PB:250] AI art for mythology.
- [PB:251] Calm, EQ-carved music, e.g. "the quiet meridian", "where the river bends", "before the world wakes".
- [PB:252] Subscribe/follow nudges, and separate IG/YT exports.
- [PB:253] Real effigy and event photos at climaxes.
- [PB:254] 2D brand animations for the explaining parts (long video).
- [PB:255] Phrase-anchored scene timing.
- [PB:256] Why? Pace Model for long videos: fast hooks, lists and asks; explaining pace with natural pauses; beats after questions and before reveals (user: "it's good").
- [PB:257] One explainer graphic per idea in Shorts too (user asked "add graphics for explanation"): element chain stopping at iron, balance scale, collapse, sugar-cube counter, spectrum, element tiles, Earth cutaway, timeline (Gold Short 1).
- [PB:258] NASA SVS animations (public domain, credit Goddard/CI Lab) for space events; for 16:9 clips with moving subjects, use a wide feathered band over a starfield instead of a tight 9:16 crop (the subjects leave a tight crop).
- [PB:259] Clips sent as original MP4s straight from Pexels/NASA (never through Descript: free-plan watermark).

## Evidence: score history, measurements and lessons (verbatim)

- [PB:250 · EVIDENCE] AI art for mythology.
- [PB:253 · EVIDENCE] Real effigy and event photos at climaxes.
- [PB:271 · EVIDENCE] **Golden Sparrow 2/6 "The cloth the world wanted" (Nov 10): EN 2:27 / TE 2:51, approved.** Thread chain SPINNER→PORT, sequential broker callouts, legal timeline, globe-arcs. Holding back: the kalam step shown as chips over a still (fixed for the future, see above), a static end slide, the 1686 entry tight under the chain. Credits 395.
- [PB:275 · EVIDENCE] **Golden Sparrow 3/6 "Diamonds made the legends, cloth filled the ships" (Nov 10): EN 1:44 / TE 2:02, visuals approved.** Diamond-first order, brighter frame 1 (82/255), real-geography maps (Krishna journey, ship routes, thread network), Tavernier evidence card, illustrative fleet reveal. Holding back: mine and evidence sections less dynamic than the payoff, simple ship cutouts on maps, short 1–1.7 s still moments. Credits 368.
- [PB:276 · EVIDENCE] **Golden Sparrow 4/6 "Follow the money" (Nov 10): EN 1:49 / TE 2:16, approved, honest 8.7.** Strengths: one coin carried through an uncluttered isometric money chain (farmer → collectors → treasury → armies/courts → bankers), careful revenue label (assessed demand, varied, often cash), museum-label annotations on the real farman, Virji Vora loans as arrows, Deccan/Mughal map that folds the sultanates as the front passes, restrained famine (rains fail → Mundy's own page → "historical estimates" → empty loom, near silence), thread from loom to port to sea routes, archival "EARLIER · 1498" cartouche. First video under the professional visual-QC gate (shared badge, caption lane, automated layout checks, defect log). Holding back: bottom fade read as a dark mask under full-screen pictures (fixed rule for next time: fill the whole screen), several revision rounds before render (red stamp, split-flap, badge, captions) that the QC gate should now catch earlier, flat vector maps score low on the sharpness metric (expected, not soft). Credits 1,037 (three historical corrections + the Telugu Madanna–Akkanna line).
- [PB:317 · EVIDENCE] Golden Sparrow S1 v5 APPROVED (Nov 7): editorial thread cards (vary the reveal: doc / photo / pair / map), typed setup lines, payoff knots, vetted Pixabay ambience + sound bridges (reject recordings with modern rapid gunfire, intelligible modern speech, engine hum). Thumbnail: 2×3 contact sheet of the six chapter photos, undivided subcontinent in gold on the right, 'OUR TRUTH / BEFORE / BRITISH', Golden Sparrow pill, WHY? mark; Telugu in Noto Sans Telugu Black. Deliver masters >400 MB as byte-exact split parts (copy /b or cat).
- [PB:318 · EVIDENCE] Golden Sparrow S1 full films v3 (Nov 7): EN 13:51, TE 16:54, 1920×1080, −14 LUFS. v1 was rejected by the user as "a narrated slideshow" (painting → slow push-in → next painting, depth warp bending faces, plain subscribe pill, famine narration over an unrelated painting). v3 rebuilt only the edit, no new images and no paid video: explanations animated from real artwork (the Met palampore "made" on screen: mordant lines → red only where the mordant was → indigo → wax, labelled ILLUSTRATIVE RECONSTRUCTION), living stills (wheel spins with motion blur, lamp flicker, harbour water, crane bale sway, vat ripple), word-timed multi-cut sequences per line, documentary red marker on real documents (1721 Act, Mundy "great dearth"), maps with ships sailing in and bales flowing from villages to the port, dot armies (1 dot ≈ 100 soldiers), the 1765 revenue line swinging from emperor to Company, the channel's animated subscribe card at a chapter break, synced spot SFX. KEEP: one 'seq' renderer per line with cuts on word cues (EN word timestamps; TE phrase + character position) and a cue-miss log; resumable 50 s chunk rendering (atomic rename) + server-side watchdog check-ins; byte-exact split of masters for >400 MB delivery; speech-band SNR check per second against the no-SFX mix. DROP: depth parallax on any image with people; a whole line on one still; fully procedural "photo-real" textures (label them as graphics); chips that repeat what a diagram already says; parallel workers writing a shared cache without atomic rename; the 2-hour Telugu Whisper check on a 2-CPU box.
- [PB:319 · EVIDENCE] Golden Sparrow S1 film + 6 Shorts, narration recorded (Nov 6, picture not yet built): film EN 13:51 / TE 16:54. Shorts EN 1:22–2:39, TE 1:29–2:47, every one under 3:00. Recorded at natural pace (no atempo, no squeeze). Planning model was within 1–2% (EN est 13:42, TE 16:40). KEEP: a listening test (cold open + final question, both languages) before the full recording; a source-verification pass with cautious wording before any credits are spent; per-line takes reused for the Shorts, with only hook/bridge/tease pickups recorded new; narration measured ≥ 20 dB above the music in speech regions (duck 65%, bed 0.20); a darker ending (track −2 semitones, lowpass 2.6 k) under the cliffhanger; Shorts end 1.1 s after the last word; Whisper QC on every EN take; TE take-length vs model QC. DROP: urlencoding ElevenLabs signed URLs (403); calling Madanna/Akkanna "Telugu brothers" (origin debated); rupee figures in the voice that we cannot read in the source.
- [DR4 · EVIDENCE] **Delhi Rain 4/6 "Rain tonight, smog by…?" (Nov 18): EN 1:55 / TE 2:15, awaiting final viewing approval.** Adjustments: 4.7 cut before "all winter"; HYPOTHETICAL label on Anu's puddle morning (new consistent illustration, 380 credits); IIT Kanpur's drop beside the objections, with no causal claim; Solapur = rainfall enhancement, not proof of cleaner air; recovery lanes labelled typical, not deadlines. Voice 635 credits.
- [DR5 · EVIDENCE] **Delhi Rain 5/6 "Solapur did it. Why can't Delhi?" (Nov 19): EN 1:43 / TE 2:04, awaiting final viewing approval.** Corrections applied: ≈18% shown as a relative RAINFALL INDEX (not seeded 100, seeded ≈118) with the 100 km² downwind, 2-hour and suitable-cloud conditions; 150/122 labelled radar-analysis samples; film line 5.10 replaced by a new line 13 (clearest evidence = winter mountain clouds; results can't simply be transferred between cloud types); neutral ILLUSTRATIVE AIRCRAFT; undivided Andhra Pradesh (today's AP + Telangana, DataMeet) tied to why randomised tests matter. Voice 1,293 credits. QC 0 FAIL on all four files; one sharpness REVIEW each (flat diagram / soft smog, known false positive).
- [DR6 · EVIDENCE] **Delhi Rain 6/6 "Delhi is trying again" (Nov 20): EN 2:01 / TE 2:25, awaiting final viewing approval.** Script v2 after the user's Nov 20 HT lead: the Nov 14 flight, the contractor's own post-flight report vs independent results, the passing western disturbance and air improving outside the flight path (no causal claim), Nov 23–25 flights planned; costs as two separately scoped estimates; IIT Delhi preliminary verdict; precise answer line; Anu's balcony; Option A bridge with no season promised. Film 6.2–6.3 dropped as outdated. Voice 1,786 credits. QC 0 FAIL on all four files.
- [DR3 · EVIDENCE] **Delhi Rain 3/6 "Delhi's worst air, the wrong sky" (Nov 16): EN 2:10 / TE 2:40, awaiting final viewing approval.** Three corrections applied (80% as the analysis's benchmark at ≈1.5 km; 90% for peak pollution events only; soft smog gradient, no barrier, rain passes through). Subscribe/Follow reminders every ~30 s, per user. Credits 1,046.
- [DR2 · EVIDENCE] **Delhi Rain 2/6 "Can smoke make rain?" (Nov 16): EN 1:59.8 / TE 2:20.7, awaiting final viewing approval.** Cinematic evidence treatment across the whole science chain (particles, droplets, freezer bottle analogy, lattices, two faces zoomed in turn, template, salt jar analogy, collisions, checklist, WMO comparison). Lab finding and 2026 caveat both on screen. All files −14.0 LUFS, TP ≤ −1.5. Credits 942 (four new lines per language).
- [PB:320 · EVIDENCE] Ravana Short (Oct 23): not scored.
- [PB:321 · EVIDENCE] Saturday Short (Oct 24): v2 6.5, v3 about 7.5. The gaps were in the script: a question-first hook, and 75 s long.
- [PB:322 · EVIDENCE] Sunday Short "Why burn Ravana" (Oct 25): v1 8.0, v2 8.4. Remaining: an 8 s static end grid, estimated Telugu caption timing, and a 6 s AI image hold.
- [PB:323 · EVIDENCE] Gold Short 1 "Your gold came from dead stars" (Oct 26): EN 8.3, TE 8.0. Strong graphics and proof card. Holding it back: no on-screen hook text for the first 1.7 s, the iron-vs-gold scale is on screen only 1.5 s, Telugu caption timing is estimated, the meteor/panning clips are 1080p upscales, and the subscribe pop crowds the panning shot.
- [PB:324 · EVIDENCE] Gold Short 2 "Why gold never rusts" (Oct 27): EN 8.2, TE 8.0. Strong: friend-to-friend script, 2026 study proof card, iron-vs-gold O2 graphics, hexagon lattice, jar/medal story graphics. Holding it back: 79-83 s long, the voice says "rusty is" (caption fixed), the 1940 scene is a magazine page rather than one photo, Telugu caption timing estimated. User-sent 'acid fizz / jar / medal' WAVs were synthetic and rejected; Mixkit real ones used.
- [PB:325 · EVIDENCE] Diwali Short 5/6 "₹7 lakh crore of festive trade: where does it all go?" (Nov 6): EN 1:15, TE 1:24, ~9.0 (pre-review). Strong: shrink a huge number to "follow ₹100" with jars that fill (gold jar wobbles first, groceries overtakes it), running total to 100, a persistent "what this is a share of" heading, services shown as part of the headline (goods shelf fades back), only grocery coins flow to the kirana example, single-object loop (₹100 note placed back on the counter). KEEP: label every estimate with year + who estimated it ("2025 · CAIT ESTIMATE", "2026 FORECAST"); in voice, attribute each number in the same sentence. DROP: per-person division of a trade forecast (reads like average household spend); leading trim on lines that start with a soft nasal ("Now meet" lost its m: skip trim on that line); tealign on units split at ":" (collapsed timings; split TE units on . and ? only, with a proportional fallback).
- [PB:326 · EVIDENCE] Diwali Short 6/6 v6 (finale, story version, Nov 7): EN 2:26, TE 2:46. ~8.8 (honest: the first two visual passes were rejected; final uses the long-video characters plus a real-image body sequence). KEEP: questions asked by a character, real-looking anatomy, true-scale comparisons. DROP: stick-figure mouths, cartoon organs. Mistakes caught late: Telugu font boxes (µ ≈ ≤) that were already in the v3 render, and a blink on frame 0.
- [PB:327 · EVIDENCE] Diwali Short 6/6 (finale) "Why does Delhi's air get so bad around Diwali?" (Nov 7): EN 2:15, TE 2:40 (longer by design: problem → 3 reasons → effects → government action → how far → Beijing → fix, plus a mid-video channel note), ~9.1 (pre-review). Strong: one continuous 2D world with a drone camera (India map → Delhi top-down → Raju's flat → street → side-view sky slice → back out), log-zoom camera moves instead of cuts, a locator chip + progress strip (PROBLEM · WHY · EFFECTS · ACTION · BEIJING · FIX) so the viewer always knows where they are; SPIKE/TRAP/BUILD pins carried from the WHY section to the payoff; only two paper clippings, each with a tiny source chip; Beijing on its own regional card (no world map). KEEP: official India outline with full J&K and Ladakh (svg-maps/india, checked) for every India shot; abstract dot grids instead of invented city positions; PM2.5 amber vs PM10 teal badges; night overlay must go under the haze layer or the city never reads as night; randomise particle phases (phase tied to index draws diagonal streaks). DROP: comparing farm-fire counts in the voice when the window does not match the event (moved to the pinned comment); calling a baseline year "worst" without a source.
- [PB:328 · EVIDENCE] Diwali Short 4/6 "Why India's stock market opens on Diwali, for 70 minutes" (Nov 5): EN 1:09, TE 1:21, ~9.0 (pre-review). Strong: argument strip MUHURAT → NEW YEAR → NEW BOOKS → FIRST DEAL → 70 MIN, Samvat calendar flip 2082 → 2083, red Chopda Pujan ledger (kumkum swastika with dots + शुभ लाभ, never a stark black symbol), staged highlight across two rows of one real schedule table, data shown at fake zoom then true scale ("every move under 1%"), single-object loop (one diya lit in its frame-0 spot). KEEP: crop a source capture before any claim we have found to be wrong (Angel One "NSE 1992"); "EXAMPLE" tag on composite characters; year-vs-year bars, not OLD/NEW, when nothing permanently changed; 3–4 accelerating ticks instead of one tick per box. DROP: trusting repeated secondary dates (NSE "1992" is incorporation; equities began 3 Nov 1994). Check the primary/older record.
- [PB:329 · EVIDENCE] Diwali Short 3/6 "Why every home gets deep-cleaned before Diwali" (Nov 4): EN 1:17, TE 1:31, ~8.8 (pre-review). Strong: one causal chain shown as a running top strip (MONSOON → MOISTURE → MOULD → DRY → LIME, past words dim-amber, current word an amber pill), BELIEF + TIMING as equal cards (no "debunk" framing), staged highlights on ONE clipping (IMD: "withdrawn from the entire country" first, then the NE-monsoon/South India line with its own note), germs fading one by one (two stay: "can inactivate many", not "kills all"), zoomed clipping (wpx > frame width, centred on the highlight) for one-line quotes, loop via the same object (broom slides into its exact frame-0 spot, then the room fades in around it). KEEP: chain strip for "why" stories with 4–6 causes; qualifiers on screen when the voice says "much of India / many places". DROP: cairo arc() without new_path() (draws a stray line from the previous point).
- [PB:330 · EVIDENCE] Diwali Short 2/6 "That India-from-space photo? Not Diwali." (Nov 3): EN 1:21, TE 1:35, ~8.7. Strong: 3 visual sections (family-group gag → colour legend/years → NASA image + pixel), real page captures taken with Playwright (NASA EO paragraph, exact highlight rects from DOM ranges), legend that lights one colour at a time (HSV masks + glow), hero text "11 YEARS vs 1 NIGHT", loop. KEEP: Playwright element screenshots + Range.getClientRects() for clippings (real, exact highlights, narrow viewport = bigger text). DROP: hard scene cuts right on the last word (hold the hook ~0.6 s into the next line so stamps can land).
- [PB:331 · EVIDENCE] Diwali Short 1/6 "Is your Diwali bonus a gift… or the law?" (Nov 2): EN 2:36, TE 2:47, ~8.4. Strong: people avatars (Ravi below / Arjun above the ₹21,000 line), OLD vs NEW scoreboard, staged calculation, 1/4–4/4 progress chips, evidence-flash clippings (dim everything but the quoted words), loop ending (last line runs into the first, final frame = frame 0), on-air correction. Holding it back: avatars are simple, TE anchors partly by word-length estimate, the space teaser uses a blurred composite. KEEP: loop ending; Telugu on-screen text via te_text.py (EN→TE map, PIL+RAQM, cached). DROP: estimating Shorts runtime from raw takes without the standard squeeze + 1.08/1.10 pace (cost ~1,500 credits of needless re-voicing).
- [PB:332 · EVIDENCE] Gold long "Why Is Gold So Expensive?" (Oct 28): EN 8.4, TE 8.2. Strong: 8-chapter structure with progress bar, Johnny-Harris-style paper/clippings title sequence after "Let's go", periodic-table elimination, central-bank and price charts, NASA kilonova footage, Pace Model v2 with 6.6 s title gap. Holding it back: some chapter middles are graphic-on-dark for long stretches, Telugu captions estimated (no word timestamps), TE fusion/price anchors set by fractions. KEEP: TE take list keyed by EN piece prefixes so one cue file drives both languages.
- [PB:333 · EVIDENCE] Long video "Dussehra Is NOT One Story. It's Three." (Oct 26): v1 8.3 on visuals, but the pacing was too fast (204 wpm). v3 final: Pace Model v2 (172 wpm), chapter pause plus boom, motion-graphics SFX, faint real fire/crowd/drums. The user felt the SFX were still one-note; the next video uses the real-SFX system.
- [PB:344 · EVIDENCE] **KEEP:** evidence clippings + highlighter sync (Gold 3), relativity ON/OFF switch payoff, drawn objects (metals, gold bar, spectrum, atom) when stock is missing, real Pexels clips for hook/key beats.
- [PB:348 · EVIDENCE] Ravana new-style test (Oct 27): v1 ~8.0 (red + mascot rejected), v2 approved style.
- [PB:349 · EVIDENCE] **Golden Sparrow 1/6 "Was India really the golden sparrow?" (Nov 8): EN 1:33 / TE 1:43, approved, honest 8.5.** Strengths: two-territory GDP panels, Anna–Chelli question structure, cotton reveal, loop. Holding back: simple Paper-Cut figures and a nearly static paper background, end slide static for about 1.5 s after the click, chart opens near-empty for 0.5 s, IG captions shipped with 30 hashtags (limit 5). Credits 523.
- [PB:350 · EVIDENCE] Gold Short 3 "Why is gold yellow?" (Oct 28): EN/TE ~8.0. Holding back: soft BBC screenshot text, music not the gold-week bed, TE 69 s, TE captions sentence-level timing, no cover delivered.
- [PB:353 · EVIDENCE] Gold Short 4 "Why is India bringing its gold back home?" (Oct 28): EN/TE ~8.3. First fully generated-voice video (both clones, eleven_v4, one take, mood tags work in Telugu too). Real print-to-PDF captures → crops found by text (clipkit.py: pdftotext -bbox → crop + exact-phrase highlight). Credits 2,167 (EN 1,164 incl. one-time EN CTA; TE 1,003). Real rate ≈1 credit/char. Holding back: TE runs 62 s; the board ending is busy; wide map makes cities small; EN "RBI" may sound slurred (check).
- [PB:357 · EVIDENCE] Gold Short 5 "Why do Indians trust gold more than banks?" (Oct 29): EN/TE ~8.4. Template: kinetic data + evidence (flag race of the top-10 central banks with a running total → combined bar vs Indian homes; ₹ counter + price line; gold vs FD bars; $1 = ₹45 → ₹95 flip; rupee-vs-gold log chart; stopwatch loan; Mint clippings; taped family photos → "saving it for the future"). Credits 2,388 (EN 1,182, TE 1,206), ending lines reused from voice_lib. Holding back: ABC table clipping text is small, USD/INR yearly path is approximate (endpoints sourced), the ICMAI clipping lists Turkey as 10th while the voice says Netherlands (footnote "10th place varies by date"), TE captions sentence-level timing.
- [PB:361 · EVIDENCE] **KEEP:** kinetic-data template for money topics; source footnote on screen when a ranking changes by date; reuse ending lines from voice_lib.
- [PB:372 · EVIDENCE] Gold Short 6 "Why is gold falling right now?" (Oct 30): EN/TE ~8.5. First video with: variable pacing (info 1.12×, questions/wrap/schedule 1.10×, the Subscribe/Follow line at regular pace), animated subscribe/follow card mid (quieter SFX) + end (click lands on the spoken word), open-question ending ("a why for another day"), animated series slide (week + full video + 6 covers, YOU'RE HERE, NEXT · NEW SERIES THIS SUNDAY). Credits 4,020 (EN 1,942, TE 2,078; estimate was 3,100 — count TTS chars, numbers spelled out in Telugu add a lot). Holding back: captions hidden during the series slide; the 1st chart is two sourced points only; CERN capture is the home.cern substitute (original ALICE link dead).
- [PB:375 · EVIDENCE] **KEEP:** series slide, open questions with real-image cards, per-segment pacing, CTA card in-frame (no overlay pass needed).
- [PB:381 · EVIDENCE] Diwali long "DIWALI, EXPLAINED" (Nov 1, first 2D two-character video): EN 7:46 / TE 8:48, both -14 LUFS, frame 1 bright (mean 91). EN/TE ~8.3. Strong: cast + room set with lip-sync and REC framing, cold-open question cards → evidence-board title, 6 chapter cards + progress bar (6 dots + 3 locks), one graphic per idea (moon strip, drift band, adhik maas, watch, Sankranti vs Eid, Amavasya diyas, humidity gauge, lime wash, checklist, 12+1 tiles, ₹ formula, counter, jobs grid, NOT DIWALI stamp + legend, NASA panel, ticker board, chopda, trade tap, map, lid, Mumbai vs Delhi, IIT graph), real PDF clippings with highlights in every chapter, subscribe card every 2 min, series slide + end card. Holding back: some graphics go static after their animation for 6–8 s (lime wash, then/now split) → add slow camera pushes on gfx scenes; characters have one standing pose (no walk/sit), Anna's gesture is a single arm; IIT graph is illustrative (labelled); TE captions spread by length (no ASR); no sound auditioned by ear.
- [PB:383 · EVIDENCE] **KEEP:** two-character 2D format; per-line voice clips (re-timing, reuse in Shorts); scene list keyed by script line numbers.

- [GS5 · EVIDENCE] **Golden Sparrow 5/6 "Europe didn't discover India" (Nov 11): EN 2:17 / TE 2:46, approved.** Strengths: one map with one line of light (the busy Indian Ocean built people by people, a Roman-coins-to-1498 time rail, da Gama's route plugging into the old network); big wind arrows at the monsoon reversal; the pilot as an evidence trail with one exhibit at a time (the crew's journal manuscript alone, then the separate 1898 translation; 'CHRISTIAN'; Barros 1552 → MALEMO CANAQUA → a title, not a name; IBN MAJID? → unlikely; a hedged Gujarat verdict); a diplomacy-and-force ledger for both powers. Holding back: six script/review rounds; Telugu voice 14 s over estimate; held cards in the first Telugu render caught by freezedetect. Credits 2,072.
- [GS6 · EVIDENCE] **Golden Sparrow 6/6 "The company that came to trade" (season finale, Nov 11): EN 2:51.9 / TE 2:52.6, approved ("perfect").** Strong: one season line (1608 ASKED → 1613 APPROVED → 1686 WAR LOST → 1717 FARMAN → 1740s WARS → 1757 PLASSEY → 1765 TAXES) through every scene, completed at the end; Plassey as counted dots (1 dot ≈ 500 men, National Army Museum figures) with Mir Jafar's cavalry leaving a visible gap; the payoff as a top-to-bottom chain (imported silver bullion → Indian cloth → Bengal's fields rising as revenue after 1765). Holding back: two composition rounds (the 60–70 % working area was rejected → LAY-01 v2, LAY-02 v3); four windows re-rendered after QC (sepoys over the caption line, two Telugu holds, label-edge and overlap defects). Credits 257.
- [GS6 · EVIDENCE] Golden Sparrow Season 1 complete (Nov 11): film + six Shorts approved.

- [HOST · EVIDENCE] **Host-led editorial pilot (Nov 13): Delhi Rain Solapur beat, 9:16, EN 18.7 s / TE 20.87 s, approved as a successful pilot.** User/ChatGPT review: concept 8.5, v2 visuals 8.5 (v1 7.8 → v2 polish). Built from three approved voice_lib clips per language, 0 credits. Strong: the host on camera at the turn (brow raise on the question, amber strike-through on the answer, a point that motivates the cut to the evidence); an original evidence card with a labelled baseline and the +18% drawn on the spoken number; the WHY? question reveal. v1 defects fixed in v2: the Telugu chart was half-built for about 6 s (both bars now rise together, the difference is drawn on "18"); evidence text too small; the value read as cloud counts (now RAINFALL INDEX · UNSEEDED = 100); the chart was static between chips (now a restrained push-in); empty lower frame. Holding back: prototype mouth shapes, one gesture, a soft-focus background (the plate is shorter than 9:16), mixed Telugu labels.
- [DR · EVIDENCE] **Delhi Rain host-led full film "Why Can't Delhi Make It Rain?" (Nov 14, for Nov 15): EN 9:17 / TE 11:00, both −14.0 LUFS (peaks −1.7 / −1.8 dBFS), approved by the user ("they are good"; no score given).** Built on the approved rev3 film and the continuous original mix, 0 new credits. Changes: an on-camera hook before Anu's story (the old 0.10 line removed), the host at points of purpose through chapters 1–7 (board shots with the layers diagram, Solapur and the dominoes; a point on "lasting"), one extra recorded host line in chapter 4 (H3), and a goodbye built from existing CTA takes over the room bed into the end card. QC: every 2 s of audio mapped back to the mix (only 0.10 + title missing, as intended); all 74 lines present; every cut in a measured pause (0.25–1.57 s); 0 decode errors. Defects found and fixed on the way: the sample ran 0.9 s into line 4.1; caption doubled for about 0.3 s in four soft dissolves; subscribe cards missing in host shots (click and bell without the card); a mirrored rickshaw sticker (moot in the final, since 7.4 plays on camera); the first full EN render failed on a full disk. Known limit left by design: the series tag overlaps the host's head for about 1 s in wide board shots. The format is approved for Delhi Rain only, not as the permanent standard. Private likeness and mouth assets were exported as a private ZIP and kept out of this public repository.

- [DR1 · EVIDENCE] **Delhi Rain 1/6 "Delhi's first rain plan wasn't in 2025" (Nov 14, posts Nov 16): EN 1:55.8 / TE 2:19.8, delivered; honest EN 8.3 / TE 8.1 before review.** First Short written with audiovisual scripting and the host-led method (Mix A+C opening: 2025 card lifted to reveal 1957, camera pan into the 1957 lawn, illustrative grandfather match cut). Voice 2,494 credits (3 lines + hook reused from the film). Strong: 1957 card visible from frame 1; 18-dot 12/2/4 evidence with "tendencies, not proof"; board timeline 1957 / 1971–72 / 2025; flight map. Holding back: long studio-board stretch (EN ≈28 s, TE ≈34 s), ≈3 s still loop tail, studio plate enlarged 1.34× under blur (open LAY-05 decision), no `reg()` layout coverage.

- [DR1 v2 · EVIDENCE] **Delhi Rain 1/6 v2 "cinematic evidence-driven" rebuild (Nov 14): EN 1:55.8 / TE 2:19.8 delivered for the user's final review; honest EN 8.8 / TE 8.6 before review.** User review of v1: the host filled about half the Short with long unchanging shots ("I felt like swiping away"). v2 keeps the voice, the human story and the research, and adds: explanatory overlays on the 1957 lawn; an original SOURCE card for Roy et al. 1961; the 1971–72 continuous animation (timeline → self-drawing generator → calendar → balance with uncertainty); S1b monsoon and G6 flares (new user art); a smoggy balcony with the parents where the goal is not shown as a result; the real Business Standard headline (wording checked) in our layout; a 68-year counter. Host appears where the story needs him. Optional treatment documented: `methods/cinematic_evidence.md`, DIR-09 toolkit item.

- [DR1 v3 · EVIDENCE] **Delhi Rain 1/6 v3 (Nov 14), round 2 after the user's review of v2:** rewind from TODAY 2026 to 1957 replaces the zoom out of the board; the painting develops and opens with soft edges; subtitles move per chunk to free space; spacing fixed; India → Delhi-region map with Survey of India boundaries (DataMeet), an India inset and an India Gate landmark; small subscribe/follow reminders about every 30 s at the user's request (conflicts with FMT-04; rule change pending approval). Delivered for final review, not published.

- [UPI · EVIDENCE · Dec 1] User review of the UPI previews: the footage was good, but the video explained the process instead of letting the viewer experience it (no recognizable soundbox moment, a sudden jump into the network, long static settlement shots, IOU slips without meaning, a dark RBI building). Approved as permanent rules ST-15 Experiential Storytelling and SD-06.

- [UPI · EVIDENCE · Dec 1] Delivered v3.1 (script approved Dec 1): EN 122.9 s, TE 135.4 s, 4 exports, covers, post copy, QC. Credits 15,701 / 16,000. Score: awaiting the user's review.

- [UPI · EVIDENCE · Dec 1] User review of the v3.1 delivery: 6.8/10 (topic 9, human connection 8, script 8.5, footage 8.5, visual clarity 5, animation composition 5, information presentation 6, pacing 5.5, thumbnails 5). The 3D banking city made a simple digital process visually complicated: the payment got lost among skyscrapers, rings, lines and camera moves; the NPCI cylinder didn't say what NPCI does; the ₹15 − ₹10 = ₹5 discovery was surrounded by clutter; covers had three competing subjects and a misleading lock. Approved as permanent rules DIR-15 Visual Clarity First and QC-08 Mute test. Redesign in 2D motion graphics; covers redesigned with UPI dominant.

- [UPI · EVIDENCE · Dec 1] v4 delivered: 2D motion-graphics journey (one payment-request card; components appear as named; zoom-through close-ups into an NPCI UPI ID lookup, Ravi's bank account screen with PIN check, balance check and −₹15 debit, the stall account's +₹15 credit, and Ravi's phone), a separate navy settlement treatment (done vs not yet, ₹15/₹10 → ₹5 discovery, "our ₹5 example" pinned when zooming out to many banks with their own amounts, RBI settlement accounts). Audio trimmed from existing takes (pauses capped at 0.3 s, gaps shortened, the repeated "Ravi's bank now owes…" sentence dropped): EN 1:57 (was 2:03), TE 2:09 (was 2:15), short of the 1:50 / 2:00 wish without cutting approved lines. Covers v5 (UPI dominant, WHY? logo, phone −10%, Ravi visible, inside the IG 3:4 grid). Credits unchanged at 15,701. The user declined to approve sign-off until seeing the final videos; asked for the UPI logo on covers (not drawn: it's NPCI's trademark artwork).

- [UPI · EVIDENCE · Dec 2] Production closed: the user moved to the next topic after the v4 delivery (2D motion graphics, covers v5). Final credits 15,701.

## TEST (lessons awaiting approval)
- [BAG v1 · TEST] Generated footage: decide the shot list from the Telugu voice durations before generating; it let every shot play at 0.90–1.03× with no visible slow motion.
- [BAG v1 · TEST] When an AI clip shows a fact (tag number), fix it with a code overlay tracked on the white region (contour fill, not pixel count, because the barcode breaks the blob); where two white objects touch (tag + boarding pass), cut to a code panel instead.
- [BAG v1 · TEST] Overlays keyed to source-clip times must clamp to the shot that contains them; an end time outside the trimmed shot silently dropped two overlays until checked.
- [BAG v1 · TEST] Code explanation panels need continuous gentle motion (grid drift, float, pulses); static panels tripped freezedetect for 2–3 s.


- [GS5 · TEST] Evidence exhibits: one primary document at a time with clean cuts; a large key term (≈90 px) first, then the document, then a small source line (≥24 px); a manuscript shown alone and labelled before any translated quote, never a translation over the manuscript; web clippings captured narrow (≈430 CSS px at 2.4×) and cropped on whole lines; a stand-in object labelled "illustrative example, not the excavated original".
- [GS5 · TEST] DROP: wind as streaks only (use large direction arrows); routes and wind at the same visual weight.
- [GS5 · TEST] Telugu cue timing: align script words to a Telugu Whisper pass split at pauses (`words_te2.py`), then check every Telugu exhibit cue on the frame; run freezedetect on both languages and give every hold over 2.5 s meaningful motion.
- [GS6 · TEST] An archive picture that can't fill the frame sharply sits on a heavily blurred, darkened copy of itself (texture only), or uses a native-pixel crop that fills the full height (Hayman 2400×1870 at 1.0; Jahangir darbar 2327×3286).
- [GS6 · TEST] Telugu fonts have no ≈ or → glyphs: spell out దాదాపు or use a dash. Telugu small labels run about 1.2× the English pixel size; kickers ≥ 30 px and secondary labels ≥ 26 px read at phone size.
- [GS6 · TEST] Late defects: re-render only the affected windows between keyframes and splice frame-exactly by stream copy (`videos/2026-11-14_short_gs6_company_came_to_trade/pipeline/patch.py`), then re-run every QC check.
- [HOST · TEST] Comparison charts: show the full comparison as the card lands, then draw the difference on the spoken number; never leave a half-built chart on screen while the voice catches up (Telugu word order puts numbers late).
- [HOST · TEST] Label what a chart's numbers are (index, baseline) from the card's first frame; keep secondary labels to two lines; the citation goes under the captions with the DOI as secondary text.
- [DR · TEST] Host shots must carry every overlay whose sound is in the mix (subscribe and follow cards, end card), not only the picture of the host.
- [DR · TEST] A soft dissolve between shots that place captions differently: blend captionless frames and draw one caption over the blend.
- [DR · TEST] An excerpt or sample ends inside a measured pause before the next line, with a fade of about 0.45 s, never on a fixed timestamp.
- [DR · TEST] Long renders: check free disk first, measure loudness on the audio and normalise in the single final mux, and delete the intermediate video at once. Run one heavy render at a time.
- [DR1 · TEST] After every render, scan words.json for collapsed alignments (one word over ≈1.3 s, or out-of-order starts); a prompted Whisper pass can fail on reused takes, so re-run it unprompted and map it to the script tokens.
- [DR1 · TEST] Key drawn animations (flight lines, fills) to the line's spoken start and end (T0/T1), not to fixed durations: Telugu lines run longer, and a fixed duration leaves a dead hold.
- [DR1 · TEST] Long renders in this environment: render in 16 s chunks (two in parallel) and splice frame-exactly with one input per segment and an accurate seek (multi-trim of one input ran out of memory).
- [DR1 v2 · TEST] Explain inside the picture: leader-line labels, diagram windows and flowing arrows on a painted plate carry a 12 s narration better than cuts or a host stand-up.
- [DR1 v2 · TEST] Build Telugu beats in Telugu order (finding before source, "to compare" before the second group); check Telugu frames separately for empty dark space and enlarge the key objects.
- [DR1 v2 · TEST] Clear the deferred text list at the start of every frame; a section that never flushed leaked its labels into later sections.
- [DR1 v3 · TEST] Fill narration pauses with the next meaningful step (the 1957 painting starts developing in the pause after "1957") rather than holding a static card.
- [DR2 · TEST] When a comparison has two subjects (two crystal faces), zoom into each one full-frame as the voice names it, then bring both side by side for the verdict; it fills the vertical frame and makes each label readable on a phone.
- [DR2 · TEST] Measure loudness on the whole final file, never on a preview excerpt: a 20 s excerpt read −15.4 / −14.6 LUFS, while the full mixes measure −14.0.
- [DR2 · TEST] When freezedetect flags a hold, measure the motion inside it before adding anything. If the hold is a reading moment with live story motion, mark it as a HOLD; add motion only when it carries the story (camera closing in before the tap, vapour flowing into salt, repeated seeding flights), never decoration.
- [DR2 · TEST] Clusters of semi-transparent circles (clouds) fade in as one group (push_group, then paint_with_alpha); faded one by one, their overlaps show.
- [DR3 · TEST] Telugu word order changes when the evidence should appear: key the source card to the attribution words, not the line start (Telugu says the number first and the source last), and key Telugu-only phrases (ఒక తెలుగు కుటుంబం) to their own picture.
- [DR3 · TEST] A long fact line (15–20 s) needs one reveal per clause in spoken order (source → where it was measured → the number → the benchmark → the gap). A gauge alone leaves 10 s of held frame.
- [DR3 · TEST] Platform-specific overlays (Subscribe vs Follow) are never baked into shared body chunks: render the body once and overlay per platform after splicing (`rem_overlay.py`).
- [DR3 · TEST] Drawn smog over a native-pixel plate must stay readable at frame 1 (the building as a ghost), then thicken on the spoken cue; smog that hides everything at frame 1 reads as a blank grey frame.
- [DR4 · TEST] When a reused film take carries a phrase the user wants gone ("all winter"), cut the take at its delivered pause and confirm the cut with Whisper; deleting the words from the caption alone isn't enough.
- [DR4 · TEST] When a needed character illustration isn't accessible and can't be passed as a reference, a text prompt that lists the character's fixed traits (hair, glasses, clothes, colours, style) gave a consistent result on a flat background; label it as new in the asset register.
- [DR4 · TEST] A recovery timeline reads best when each lane traces out as its figure is spoken, labelled TYPICAL · NOT DEADLINES; a static chart left 4–5 s holds.
- [DR5 · TEST] A reused film line whose context the reviewer finds misleading is cheaper to replace with one new line per language than to patch with on-screen caveats; keep the screen plan and swap only the voice.
- [DR5 · TEST] The Telugu font has no ≈, ≠, ² or → glyphs: spell them out in Telugu strings (దాదాపు, చ.కి.మీ, 'వర్తించదు') and check TE stills for tofu boxes before rendering.
- [DR5 · TEST] Freeze windows were fixed with motion that carries meaning: bars growing to the spoken figure, conditions revealed as spoken, a dashed 'carry over' arrow that gets crossed out at "can't be copied", drifting smog while the narration says 'look at the sky'. Pure reading moments (key result, source stamp, conclusion before the WHY? card) were marked as HOLDs with reasons.
- [DR5 · TEST] When Telugu narration runs longer than English, scene reveals keyed to English-paced word anchors leave empty frames in TE; key each reveal to min(word anchor, scene start + ~0.9 s).
- [DR6 · TEST] Re-check a status line on the day the script is written, and again after any user lead: a planned 'no newer reports' line was wrong within hours. Separate an operator's own report from independently verified results, and show a coinciding cause (here a western disturbance) side by side with no arrow between them.
- [DR6 · TEST] Two cost figures with different scopes (an actual trial vs a hypothetical programme) read correctly as two separate cards with their own labels, never one scale.
- [DR6 · TEST] Dark vector evidence boards still read as frozen to QC; a slow push-in (≤ 1.06) on vector-only scenes and a slow pan across a wider source (native pixels, no scaling) fixed most freezes without decorative motion.
- [DR6 · TEST] In cairo, c.paint() leaves the current path in place: start every scene's drawing with c.new_path() after painting a background, or the next fill also fills the full frame.
- [BAG-DOC · TEST] WHY? engine trial (Nov 28, 2026): an opening (EN 18.6 s / TE 20.5 s) and a sorting-machine sequence (≈8.7 s) were drawn entirely in code (pipeline/why_engine/) with the existing voices, music and captions. Picture cost 0 credits; 13 airport sounds cost 590 credits (estimate said 2,153). Awaiting the user's quality verdict before the engine becomes a preferred method.
- [BAG-DOC · TEST] Scale people to the set before anything else: a 1.75 m adult beside a waist-high counter, suitcase ≈ 0.4 × their height. The first counter frame had the traveller standing "in a pit" with the bag above his head.
- [BAG-DOC · TEST] Wide perspective shots leave the floor empty; fill the lower third with soft-focus foreground people or props crossing close to camera (DOF layer) instead of pulling the camera higher.
- [BAG-DOC · TEST] Keep one time base per component: the sorter mixed local and global seconds, so the tray never tilted. Pass scene-local time into components and convert cue times once.
- [BAG-DOC · TEST] Key the "bag right behind it" to the word, not to the next tray: place it the right number of pitches upstream so it reaches the chute on "behind".
- [BAG-DOC · TEST] A label must never sit on the object it names; pin it above the object with a leader line (the ANOTHER FLIGHT chip covered its bag).
- [BAG-DOC · TEST] A match cut from a camera push-in to a clean info-size object (small tag → big tag) reads as premium when the world behind blurs heavily and the small copy is hidden at the cut.
- [BAG-DOC · TEST] Generated one-shot sounds have their main hit anywhere in the file; measure hit_at, store it in sfx/catalog.json and align cues by hit (align: 'hit').
- [BAG-DOC v2 · TEST] Characters stop looking like puppets when every part is a curved shape with a cel shadow and rim light (clip the part to itself, shift a lighter and a base copy), and the head is a real profile (brow, nose, lips, chin, ear, almond eye with iris and lid). Achieved in code with no paid generation.
- [BAG-DOC v2 · TEST] A see-through floor reads clearly when it sweeps out radially from the story's object (blurred mask circle + glowing rim), the network glows, and people and counters fade to ghosts while it is on.
- [BAG-DOC v2 · TEST] "The bag right behind it" must be the very next tray: set the line speed so the next tray reaches the chute on the word "behind" (speed = pitch ÷ (behind − tilt)), instead of skipping empty trays.
- [BAG-DOC v2 · TEST] A scanner arch with a front post blocks the action once the line slows; use a cantilevered reader so nothing stands between the camera and the hinge/chute.
- [BAG-DOC v2 · TEST] Show a hinge with three things at once: visible bearing blocks, a glowing ring on the pivot and a curved rotation arrow while the tray tips; then slide the object along the tilted tray before the chute so the motion is continuous.
- [BAG-DOC v2 · TEST] Engine styles A (story), B (technical), C (evidence), D (cinematic clip) share the WHY? identity; a clip scene plays an MP4 under the SVG, seeked frame-exactly in render, so AI/3D shots get the same chips, grain and captions.
- [BAG-DOC full · TEST] Full code-animated video (20 scenes, EN 100 s / TE 118 s) rendered with 0 paid credits; production about 64 min including two full renders (about 10 + 12 min on 2 CPUs) and finalising. QC: exports, loudness and sync PASS; 3 defects found on 0.5 s sheets and fixed.
- [BAG-DOC full · TEST] Fix a finished engine render by re-rendering only the affected seconds (`RANGE=a:b node render/render.js …`) and splicing them in frame-exact (`render/splice.py`); far cheaper than a full re-render.
- [BAG-DOC full · TEST] A sourced stat must hold long enough for its source line: show the source from the first number word, not after the last word, and end the scene after the final label has been readable for at least 0.5 s.
- [BAG-DOC full · TEST] Labels in lower-middle frame (y > 1350) collide with captions; pin story labels beside their object, not below it.
- DIR-12 v1 (user Nov 4): "**A film, not slides.** Use one continuous drawn world with a camera where the story allows. Reusing the Anna and Chelli rigs, recast per story, is an option. Characters are mandatory only where the series or project plan approves them (→ ST-06)." → SUPERSEDED by DIR-12 v2 and DIR-14 (user Nov 28: the story chooses the technique scene by scene; footage and drawn reveals may share one world).
- [BAG-V3 · TEST] Hybrid V3 (final): V1 footage with overlays as a film track and four V2 engine reveals joined by the WHY? Reveal Lens. 0 paid credits; about 80 min end to end. Only the engine windows were rendered (EN 644 frames, TE 759) and spliced into the film; durations unchanged. QC: exports, sync and loudness PASS; one defect (black first frame of the first lens) found on the 0.1 s lens strips and fixed.
- [BAG-V3 · TEST] A reveal works when it starts where the footage runs out: open the lens on the real object (suitcase in the CT ring, under the reader, the floor under the seat), and time-warp the reused engine scene so it opens already revealed instead of repeating an action.
- [BAG-V3 · TEST] Renders that start mid-timeline must warm up the film video (seek twice) before capturing the first frame, or that frame is black. Joining many sections with one ffmpeg filter graph gets killed for lack of memory; splice piece by piece with the concat demuxer (`render/splice.py`).
- [BAG-V3 · TEST] Keep sound continuous across techniques: dip the film ambience under a reveal (never cut it), play the engine cues inside it, and mark each lens with a soft woosh.
- [MW · EVIDENCE] Microwave Short (Dec 2, 2026), hybrid: 2 AI clips (MiniMax H3) + a 3D science sequence in Three.js. 14,269 ElevenLabs credits in total (image 190, ceramic-bowl redo 433, voice 2,738, two clips 10,908; ceiling 15,000). Bag journey cost 40,659. Preview scores (user): opening 7.5, molecules 8.5, cutaway 6 → rebuilt.
- [MW · TEST] Larger 3D machines look cheap next to photoreal footage unless they share its world. Same counter texture, the location's own frame blurred as a backdrop, the same warm key, rounded satin and gloss materials, real sub-parts (flange, fins, magnets, laminations, harness), and the story's object (the bowl) kept inside. Match the first and last 3D frames to the footage at each lens.
- [MW · TEST] Never recolour atoms to show heat (CPK colours identify them). Put the glow behind them: additive halos drawn first in the opaque pass (renderOrder −1, depthTest off), plus sparks and a thermometer.
- [MW · TEST] Key every 3D move and label to word timings, not proportional estimates. faster-whisper (local, free) gives good English word stamps; it cannot transcribe Telugu, so anchor TE beats on the script's punctuation pauses in the audio. This fixed the late TE MICROWAVES label (+0.9 s).
- [MW · TEST] Frame-capturing a WebGL page in software runs at about 0.7–1.3 s per frame for a detailed oven scene and about 0.3 s for instanced molecules. Two renders in parallel on 2 CPUs nearly double the throughput. Re-encode 3D clips with a short GOP (-g 10) before a page seeks them per frame, or the hybrid render crawls (1.4 fps).
- [MW · TEST] A hybrid render is faster as ffmpeg cuts (footage + 3D windows) plus engine renders only for the lens transitions and overlay sections, spliced frame-exact: about 300 engine frames instead of 2,600.
- [MW · TEST] Use an unused part of an existing clip for a new beat (clip A's door swinging shut for "And the door?") instead of repeating a shot the viewer has already seen.
- [EL · TEST] Elevator script: v1 (87/108 s) → v2 with a person + hook (96/118 s) → v2.1 tightened to 77/92 s by letting visuals carry the mechanism (lines 3–5) and dropping repeated qualifiers. Every new beat must pay for itself in seconds.
- [EL · EVIDENCE] Elevator Short (Dec 5, 2026), hybrid: Ravi in 2 AI clips (MiniMax H3) + the WHY? 3D engine (speed hook, shaft cutaway, montage, recap). 13,925 ElevenLabs credits (maximum 16,000). Preview scores (user): opening EN 8 / TE 8, deceleration 7.5; human connection 9, hook 8.5, 3D model quality 6.5 → rig, figure and sequence rebuilt in code. Finals EN 79.07 s, TE 93.70 s.
- [EL · TEST] A number on screen must match the motion it describes: drive the 3D car, speedometer, distance left and levelling gauge from one position model s(t), play the braking phase in real time and label any slowed-down part. A speed shown next to a slow-motion countdown reads as an error.
- [EL · TEST] Make speed felt, not stated: track the moving object at its real speed past regular references (floor slabs every 4.5 m rush by at 21 m/s), and let one big number dominate instead of several stats at once.
- [EL · TEST] Show "precision" with a magnified side-on view along the gap between the two edges that must meet (car sill vs landing sill), next to a gauge with an out-of-range state, rather than a wide shot.
- [EL · TEST] A faceless primitive figure breaks the spell next to photoreal footage. A sculpted figure (lathe torso, tapered limbs, quiet features) is better; during machinery shots turn the person into a translucent silhouette. For hero close-ups, use a licensed rigged human model (open item: evaluate commercially licensed human and mechanical asset libraries for the engine).
- [EL · TEST] When a later shot (re-levelling) belongs to the footage, time the graphic to the footage (the colleague stepping in), not to the narration word, and put it as an inset over the film.
- [EL · TEST] A camera key placed at the same time as a lens cut can leak into the lens frames: check lens frames at 0.15 s steps before finalising (the lens-out first showed the next shot's macro view).
- [EL · TEST] Covers and QC frames that show a recurring AI character stay outside the public repository (the character's likeness rule); commit only the reports.
- [EL final · EVIDENCE] User review of the finals (Dec 1): overall 8.3/10 (hook 8.5, human connection 8.5, footage 8.5, 3D quality 7, explanation 8.5, graphics 8.5, progression 8, payoff 8, efficiency 9.5). Approved for Dec 5; the user posts the delivered version unchanged. Defects noted, left in this video by the user's choice, to avoid next time:
  - Re-levelling inset started dipping before the passengers were inside and faded out as they entered. Next time: start the dip only once the weight is on board (read the footage frame by frame for the moment both feet are in), hold the dip, then lift to level, and keep the gauge on screen until after LEVEL ✓.
  - COUNTERWEIGHT · HELPS BALANCE ran past the right edge (EN ≈ 24–25 s). Next time: check every chip's width against the mobile safe area in both languages before rendering (a long label gets a shorter text or the small size), not only TE.
  - The button-press callback (≈ 71–73 s) reused clip A without a REPLAY tag, so Ravi seemed to be back on floor 1. Next time: keep a REPLAY / FLASHBACK indicator on any reused earlier shot.
  - TE captions and labels are pause-anchored; do a word-level TE sync check before delivery, not after.
- [EL final · TEST] Open item (user, Dec 1): the next major improvement is asset quality inside the engine, not new effects. Before buying anything, research and document commercially licensed reusable 3D human models (rigged, natural motion), mechanical component assets, realistic PBR materials and lighting: licence terms, Three.js/glTF compatibility and rendering cost in our software renderer.
- New lessons from each delivery are added here (→ WF-05, AN-02).
- [UPI · TEST] Estimate a revised script's length from measured speech (seconds per character of the same voice) plus the planned pauses and story sounds; the v3 estimate (+8 s) was really +37 s.
- [UPI · TEST] Lens transitions in a concat edit: make the film piece that feeds a Reveal Lens 0.5 s longer than its slot, so the 3D window that follows starts on its own first frame (a 0.5 s drift was caught by the duration check).
- [UPI · TEST] Portrait framing: two subjects about 28 units apart need the camera about 80 units away at fov 40 (or move the subjects closer); closer shots cut one of them off.
- [UPI · TEST] Telugu pause-anchored word timing: choose the pauses that keep the speaking rate most even across sentences, not simply the longest pauses.
- [UPI · TEST] A generated "device" voice (soundbox) for Telugu should be a native Telugu voice; the English library voice mispronounced it.
- [UPI · TEST] Keep explanatory cards (ledgers, statistics) above the caption band (y < 1400) and away from the 3D tokens they describe.
- [UPI · TEST] Decide the visual language (3D vs 2D motion graphics vs map/data) at the script stage, per DIR-15, before any render; the UPI 3D city cost a full render cycle.
- [UPI · TEST] 2D explainers feel cinematic, not like a flowchart, when the camera zooms through a component into its own interface (account screen, lookup, phone) at the moment the narration is about it, then back out.
- [UPI · TEST] Animated arrows: draw the arrowhead at the tip of the growing line (no SVG end-markers), or the head appears before the line arrives.
- [UPI · TEST] Close-ups and cards that hold longer than ~1.5 s need a slow push (2–4 %) or live detail, or QC flags a freeze.
- [MAPS · EVIDENCE] Opening preview v2 (Dec 2): beautiful footage, but the user (with ChatGPT's review) did not approve it — 29 s (EN) of normal morning before the central question, so no curiosity. Fixed by re-editing the same footage, no new generation: the problem first (Maps +15 MIN, nav alert, his reaction in the first 2 s), then a 3–4 s "EARLIER · 6:00 AM" flashback, then the question and the journey (city at ≈ 15 s). No new rule: the existing first-2-seconds rules were not applied.
- [MAPS · TEST] Judge every opening shot by storytelling value, not cinematic value: a beautiful 5 s establishing shot is worth less than a 2 s shot that creates curiosity. Order: curiosity → connection → experience → explanation → discovery. A cold open + short flashback is one way, not a template.
- [MAPS · TEST] Code-built street journeys: keep the camera at a real driver's eye (≈ 1.25 m) in its own lane on a real route, cut between a few connected shots instead of flying high over the whole distance, and keep the lane clear at build time (no trees or moving vehicles placed in the camera's path) rather than hiding objects that the viewer would see disappear.
- [MAPS · TEST] Reveal on the word: a hard cut to the discovery ("There it is!" → the jam) with the ambience already swelling just before it makes the viewer discover it with the narrator.
- [MAPS · TEST] Map data: aggregate many vehicles as collective dots and colour, with only one then a few individual pins; dozens of pins on a phone screen read as clutter.
- [MAPS · TEST] Camera movement is not storytelling (user review, Dec 2): a journey through empty streets loses curiosity unless each shot discovers something. Give every shot a job (establish the distance, feel the road, reveal the scale, find the source) and let the narration lead the camera ("Come, let's follow that red line… There it is!").
- [MAPS · TEST] Reveal scale from above: a top-down shot of the whole queue (lanes, junction, dozens of vehicles) delivers the promised discovery; a low shot behind two bikes does not. Keep tall structures (the metro viaduct) from covering the subject — ghost them from the start of the shot rather than letting them vanish mid-shot.
- [MAPS · TEST] Explain the mechanism, not the result: show positions changing over time (a breadcrumb per second, 10 s sped up: 111 m ≈ 40 km/h vs 22 m ≈ 8 km/h, labelled illustrative) before the road turns red; another map on a phone explains nothing.
- [MAPS · EVIDENCE] Full Short built Dec 7 after the user's "Go ahead" on sample4: EN 1:41, TE ≈ 2:00; opening + question + Reveal Lens + city4 + a 2D tail (prediction chart, faster route on real OSM roads, Berlin 2020 recreation with an ON THE MAP / ON THE STREET split, C5 payoff, red road resolving into phones). −13.9 LUFS. Credits ≈ 19,059 of 20,000. Score: pending owner review.
- [MAPS · TEST] A three.js city at ≈ 3 s/frame should be rendered in resumable 10 s chunks (RANGE) and joined with the concat demuxer: a container restart lost a 25-minute single-file render; heavy renders and edits should not run in parallel on the 8 GB machine.
- [MAPS · TEST] A dark-mode phone screen as the first frame fails DIR-08 (frame-1 brightness 18/255): composite it over a blurred, bright frame of the same scene (68/255) instead of black.
- [MAPS · TEST] Prediction charts read best on a "minutes from now" axis (NOW, +10, +20, +30) with the arrival marked, not clock times; keep the card above the caption band.

## 2026-12-03 · Flush Journey — Telugu (HYD) film delivered for review; NYC assembly lines 1–16 (TEST)
- Narration: 38 lines generated once (EN 1,026 + TE 1,059 = 2,085 credits; approved max 2,653), saved to voice_lib tag `flush_journey`. Cumulative film spend 57,993.
- Method: fixed artwork plates as virtual sets (ESRGAN x4, free/local) + code motion fitted to each plate (flow maps, cutaway slots, floc extraction from HY-X02, real OSM maps, lens inserts labelled as illustration). No paid images or video.
- Known defects: EN line 17 TTS reads "through the system" (script "this system") — retake needed (≈48 credits, within the approved max); the flush and sewer sounds are built from library water recordings (no real toilet-flush recording in sfx/); the NYC ending (lines 17–19) and NYC settling/outfall/CSO plates are still missing.

## 2026-12-03 · Flush Journey v2 (TE Hyderabad + EN New York), treatment-correction revision
- EVIDENCE: Delivered both revised films. TE 1:56 (1.10×), EN 1:58 (1.08×); YT and IG masters at −14.1 LUFS, true peak −2.7 / −1.8 dBFS. Score: pending owner review.
- EVIDENCE: Treatment now shown step by step: rake lifting debris + conveyor sound, grit section, oxygen lens and floc formation, HYD SBR stage dial with withdrawal cutaway, NYC final settling on plate A (chain-and-flight band tiled along the floor run), return/excess sludge insert, digester → biogas → gas network (B), chlorine contact with dose_two only in NYC (E), submerged outlets (C), combined sewer regulator dry/wet (D). No dips to black; whip blur cut to ~25 %.
- EVIDENCE: Mixed-media pattern works: render the supplied SVGs once with static dashes removed, animate flows in code; small context crops shown at native size on a blurred fill (LAY-05), then the full-width cutaway at y 330–1380 so captions stay at 1446.
- DEFECT: EN line 23 retake still says "through the system" (ASR, two takes); captions match the audio.
- DEFECT: C/D/E context crops are small (412–801 px wide); they read as insets, not full-frame plates.
- Credits this revision: 0 new (narration v2 spent earlier: 2,347). Film total ≈ 60,340.

## 2026-12-08 · Flush Journey remake (Short, Sat Dec 12) — "follow your water", delivered for review
- EVIDENCE: Script v4 (approved Dec 8) makes the water the subject of every line, like the ₹15 in UPI. Full Short built EN 2:30, TE 2:45; four exports at −14 LUFS; check_exports PASS; post copy check_copy PASS (human review pending). Score: pending owner review.
- EVIDENCE: Opening v1 preview (separate Remotion looks: cream isometric, dark map, blue blueprint; lines drawn on footage) was rejected by the owner: "voice and explanation are connected, but the visuals are separate, no pattern", "drops from different flats should merge into a bigger drop", "visuals not matched to the audio". Fixed in opening v2 with no new credits, then carried through lines 8–21.
- TEST: One subject + one join + one drawn look makes a hybrid film read as one film (DIR-12/14/15): a single amber YOUR WATER drop with the same size and colour in footage and drawings; every cut is a Reveal Lens opening from the drop at its screen position (or the drop itself growing into a magnified "inside your water" view); all drawn scenes in one WHY? engine look.
- TEST: Show growth on the subject at the word: drops from upper flats fall in, lower flats join from their tracked branch pipes, each merge with a splash sound; pipes widen on each "bigger"; the camera pulls back on "thousands of homes". Track real features in generated footage (branch pipes, the stack bend) from a few sampled frames rather than placing overlays by guess.
- TEST: Footage establishes, the drawing reveals (DIR-14): bar-screen clip ("bottles, plastic, cloth" chips on the real debris) → drawn cross-section (big things stop at the bars, the drop passes, PROTECTS THE PUMPS) → back to the clip for "a rake drags it out".
- TEST: Check every glyph against the font before rendering: WhyTelugu Black has no → ↘ ↔ ₂ ≈, Space Mono has no ✕ (found on the cover; fixed before the Telugu render).
- TEST: Drawn scenes need motion after their last event (clumped flakes, a dirt blob waiting for its word), or qc_video flags freezes; intentional stillness ("Everything goes still") is marked HOLD.
- Credits: v4 narration 4,309 + 7 frames/stills 1,330 + 3 clips 6,545 = 12,184 (approved ≈ 12,076). Video total 26,438 (target 35,000).

## 2026-12-09 · Rule changes approved by the user (WF-05)
User, Dec 9: "Add those rules to the playbook and make sure for making every video it should follow the playbook as the primary rule and follow the steps as stated in the playbook."
- NEW **DIR-16** One subject marker (director.md). NEW **BR-10** Glyph check (brand.md). NEW **WF-08** Playbook first, every video, every step (master playbook).
- SUPERSEDED **DIR-03 v1** (user Nov 10) → DIR-03 v2 (Dec 9), scope channel-wide. Old text: "When the narration names the steps that change an object, show each change happening on the object itself, at the word, as precisely as in the film. Chips listed over a still are not enough." Reason: add timing from word timestamps per language (Flush remake lesson).
- SUPERSEDED **QC-08 v1** (user Dec 1) → QC-08 v2 (Dec 9), scope channel-wide. Old text: "Mute test. Watch the video (or its frame sheets in order) with the narration off and check that the essential actions, relationships and sequence are understandable from the picture alone: what moves, from where to where, what changes, and the result. Report it as performed with method, or NOT PERFORMED (→ DIR-15)." Reason: frame sheets in both languages, subject traceable, HOLD marks.

## 2026-12-09 · Maps fresh — opening preview (lines 0–6) rejected by the owner
- DEFECT: Owner: "one of the worst videos… the bridge… the road and the maps, everything was worst… you're not following any rule." Score: fail.
- DEFECT: The scene sheet set aside the nine ready styles and the Remotion effects and replaced the proven Flush method (footage + high-quality artwork plates moved in code) with a new procedural 3D engine (flat grey boxes, a block figure, plain roads). Technical QC passed; the look was not watchable.
- DEFECT: No still of any drawn scene was shown to the owner before rendering, and "choose the best option" (an answer about 2K vs 768p) was treated as approval of the whole look. CLAUDE.md item 7 says rendering waits until the owner has agreed the style of every scene.
- TEST: Before any render, send one full-size still per scene in its final look and wait for approval. Never introduce a new drawing engine mid-production; use footage, artwork plates, the ready styles or the existing map pipeline.
- Kept: script v2, EN/TE narration, word timings, V1/V2 2K clips (credits so far 15,118).

## 2026-12-09 · Maps fresh v3 — rebuilt after the rejected preview, delivered for review
- EVIDENCE: Stills board (one frame per line) approved by the owner before any render ("if you are certain, go ahead"). Exports EN 1:53, TE 2:14; four files check_exports PASS; qc_video PASS (flat-map sharpness REVIEWs only). Score: pending owner review.
- TEST: Footage for the story moments (Berlin R1 2K, Sandeep V1, other driver V2) + the channel's existing 3D Hyderabad engine (city5 = city4 re-timed to the new words; page time = film time − start of line 6) + a ready style (3D Data Chart) reads as one film; far stronger than a new procedural engine.
- TEST: Re-time an existing engine page by writing a new beats file from word timings and adding only the beats the script lacks (L11 2 km counter, L14 real OSM detour, L16 city dots + rings, L17 route flicker) instead of rebuilding scenes.
- TEST: Phone screens over footage use label-free page stills (clean=1) zoomed on the subject so explainer labels and other subjects never appear on a nav screen.
- DEFECT (process): edits while a render job was running produced a corrupt chart file and a cut-off line; stop the job, then edit, then restart. Inline comments after ';' in one-line Python statements cut the statement.
- Credits: frames 793 + 275, SFX 60, clips 11,029 + 4,727, narration 3,236 = 20,120 (target 35,000).

## 2026-12-10 · Maps scrapped by the owner
- EVIDENCE: Owner: "this video is not interesting. The concept we have chosen is not interesting… scrap this." Honest review (WF-06) scored v3 5.5/10: strong Berlin hook, then a map-and-label lecture; 1:53 EN / 2:14 TE was too long for one answer.
- TEST: Choose topics where the answer itself is surprising and personal to the viewer (a twist they can repeat to a friend), with a person or a place they know. "How a system works" topics turn into diagrams; avoid them unless the answer has a twist.
- Credits spent before scrapping: 20,120.

## 2026-12-12 · Mosquito Magnets — made end to end under the owner's delegation
- EVIDENCE: The owner delegated every decision ("Take every decision yourself and give me the final output. But follow all the rules."). Script v2 came after the owner's ChatGPT critique, which was evaluated point by point: the myth is spoken by the friend; ×100 is stated exactly; the soap claim was cut because iScience 2023 contradicts it.
- EVIDENCE: Exports EN 1:22, TE 1:35. check_exports PASS; qc_video PASS on all automated checks (−13.6 LUFS); check_copy PASS. Score: pending owner review.
- TEST: One subject marker that is an idea, not an object: an amber "YOUR SMELL" scent marker that travels arm → nylon → box → chart → skin → box → terrace, with every join a Reveal Lens from it. The opening slap is a hard cut, matched on the arm.
- TEST: Opener = the macro clip's last 0.6 s (mosquito about to bite) under the whine, then a hard cut to the slap on T1's first frame. The clip's slap happened at frame 0, so the sound needed a picture before it.
- TEST: 5 short 2K clips (40.6 s) + moving plates of their last frames + one ready style (3D Data Chart) cover a 95 s Short with no freezes. Plates must keep pushing in and add a chip or marker change within ~2 s.
- DEFECT (fixed before export): the chart_3d `start` was keyed to "hundred", so the scene opened with ~4 s of empty bars. Start the bars on the scene's first spoken item.
- DEFECT (caught by BR-10 before render): WhyTelugu Black has no → or ≈. Run the glyph check on the compose script's strings before the first TE render, not after.
- Story sounds added to `sfx/` (ElevenLabs SFX v2): mosquito_whine, skin_slap, amb_rooftop_evening, amb_lab.
- Credits: voices 1,082 + frames ≈ 336 + clips ≈ 7,880 (list 15,756, 50% MCP discount) + SFX 47 ≈ 9,350 (target 35,000).


## 2026-12-12 · Charminar ("Why is Charminar in the middle of the road?") — first 3D City-Builder Short
- EVIDENCE: The owner chose the style from a @youbuild3dcity reference (technique only) and delegated the topic. Script v1 → one revision (v2) after the owner's ChatGPT review: the payoff was corrected to "Hyderabad was planned around Charminar" (the Golconda–Machilipatnam trade road existed before), dates and names moved to screen, the pedestrianisation ending was dropped, and historical scenes were labelled RECONSTRUCTION · ILLUSTRATIVE. Script, 3D direction and opening previews were approved by the owner ("one of the best visual approaches we have achieved").
- EVIDENCE: One Three.js world (`pipeline/why_engine/productions/charminar/film.js`) shared by EN and TE: only labels, the year chip and the map text change language; every beat is keyed to word timings (`media/beats.js`). Exports EN 1:24, TE 1:35. qc_video PASS on all automated checks (−14.2/−14.4 LUFS); check_exports PASS; check_copy PASS; check_sources PASS (C4/C5 shown visually only). Score: Claude 8.5 (against our earlier videos); owner + ChatGPT 7/10 against the external reference (Dec 12). Approved for release after the human audio checks; no remake.
- TEST: City-builder timelapse as the storytelling device: TODAY → the city un-builds on "take the whole city away" → 1591 fields with the old road → survey cross → construction inside scaffolding → streets pave out of the arches → growth to TODAY → streets glow into the centre (payoff). The subject marker (DIR-16) is THE SPOT ring at the crossing.
- TEST: Life layer for a code-built city: houses with facade/roof textures, rooftop water tanks (modern only), shops with awnings and goods, street trees, market stalls, autos/buses, pigeons around the minarets, workers + crane during the build. Owner/ChatGPT test feedback: plain white boxes and flat light read as a "toy city"; these fixed it.
- DEFECT (fixed before delivery): camera keyframes keyed to word times went out of order in one language (TE asks the question before the "traffic, shops" line; EN "trade" vs "port −2.2"), causing a hard camera jump (TE ~0:11) and a dip into the fields (EN ~0:29). Build keys from min/max of the beats and assert they are monotonic per language before any render. Fixed stretches were re-rendered and spliced (`render/splice.py`).
- DEFECT (fixed before preview approval): the TE line "తీసేద్దాం" ran straight into the Golconda line, so the rewind had no room. A breath after line 3 (EN 1.0 s, TE 1.8 s) was inserted in the voice edit (ED-01), with all later beats shifted.
- DEFECT: ElevenLabs SFX nodes default to ~1 s unless `duration_seconds` is set (24 credits wasted). Set duration (and loop for ambiences) before running an SFX node.
- Render: software WebGL at ≈1–2 frames/s on the workspace; EN+TE rendered in parallel; full film ≈ 35 min wall time. New `render/render3d.js` (render.js with SwiftShader flags).
- Story sounds added to `sfx/amb/`: oldcity_traffic, stone_masons, fountain_trickle (catalogued).
- Credits: voices 1,210 + SFX 71 = 1,281 (target 35,000). Visuals 0.
- EVIDENCE (owner review, Dec 12): "a good 3D explanation, while the reference feels like experiencing history." Weak points: 24–40 s (Golconda, map, empty land) loses momentum and the build only starts at ~44 s; one beige/green palette and repeated house design; mostly aerial, so no human scale; the ending repeats the opening aerial with no wow moment. For the next films: richer environments, stronger visual progression, human-scale shots, a memorable payoff; let the story choose the visuals; build our own identity, not a copy of the reference.

## 2026-12-13 · Mumbai ("Mumbai was 7 islands. How did they become one city?") — participatory city-builder on the real coastline
- EVIDENCE: The owner wrote the participatory script (viewer and narrator build the city: problem → decision → visible result → next problem); Claude's v1/v2 documentary scripts were rejected. Cycle: first previews (OK, "no feeling") → a cinematic sample (ground-level huts, spray, flooded fields, long holds, dramatic score) REJECTED ("excessive pauses, empty moments, artificial close-ups") → recovery rough cut (back to the first visuals, sentence-level trims, light holds) "acceptable, better paced" → final pass approved by the owner: "that looks good".
- EVIDENCE: What made the final pass work (owner): geographic identity and reality. Real Mumbai footage first, an India locator zooming in, the public-domain 1843 map registered onto the world, island shapes traced from that map, today's coastline from BMC ward boundaries, 1-second then/now flash cuts from the same camera, an islands → city rush at the end, and a dissolve from the last 3D frame into real dusk footage framed the same way.
- TEST: For place stories, build the world on real geodata and register historical maps onto it (fit1843.py: mask + Nelder–Mead similarity fit, IoU 0.73). Prefer public-domain maps for geometry; CC BY-SA maps (TIFR) only for checking.
- TEST: Then/now = same camera, the land's state flipped for ~0.25 s phases over ~1 s (stateTime(t) in film.js); the era chip follows the state so the flash reads by itself.
- TEST: Trim narration by cutting whole sentences out of the existing take at the quietest point (prep.py CUTS), never by speeding up. TE 3:22 → 2:34, EN 2:11 → 2:15 with the new opening, no regenerated voice.
- DEFECT: the TE voice generation silently stopped after line 29 (the text was ~5,900 chars). Nobody noticed until timings collapsed. Check every take's last words against the script right after generation.
- DEFECT: a "cinematic" pass made the film slower, emptier and more artificial; the owner preferred moving construction with narration overlapping. Avoid ground-level shots of code-built people/huts and particle "waves"; rolling foam-crest strips and surf lines on the terrain read better.
- DEFECT: 930 credits of dramatic score were generated and dropped. Music must be auditioned against picture by the owner, or chosen on character (major key, pulse, brightness), not loudness alone.
- Licences: coastline geometry from DataMeet BMC wards (CC BY-SA 2.5 IN) is credited in the description; footage Pexels (free, credited anyway); 1843 map and Natural Earth public domain.
- Render: ≈1 fps full-res, TE 4,612 frames ≈ 75 min; draft mode (?draft=1, half-res canvas) ≈ 2.4 fps for rough cuts.
- Credits: voices 2,361 + TE tail 262 + new openings 157 + SFX 121 + dropped score 930 = 3,831.

## 2026-12-14 · Hampi ("Why is Hampi in ruins?") — C++ world, same-street then/now, full films delivered (awaiting owner score)
- EVIDENCE: Scene sheet v1 approved 9/10; opening previews liked for format and look, with two major defects: (1) the then/now comparison did not show the same street; (2) rocks and static objects moved.
- DEFECT → fix: the same-street match needs a present-day photo of the actual street. Used Commons "Virupaksha Temple and Bazar, Hampi" (Balajiworld, CC BY-SA 3.0) and calibrated the reconstruction camera to it (position, telephoto width, the foreground pavilion placed where the photo has one); checked with overlays.
- DEFECT → fix: "shaking rocks" were camera-dependent generation (boulders and terrain sampled around the camera's focus/span, and a shadow-map region that followed the camera). All permanent geometry now comes from fixed world bounds and fixed seeds, with a fixed shadow region; a locked-camera frame diff shows only people and the flag changing.
- TEST: QC of the whole film by per-frame difference scan: every spike above 3× the local median fell on a planned cut; consecutive-frame strips were inspected for the opening, aerial, news, night, sack time-lapse, empty city and payoff.
- DEFECT: Telugu two-line quote chip in an opaque-box ASS style overlapped itself (tall glyphs); split into one event per line.
- Render: CPU only, 2 cores, ≈2.2 s per full-res frame per process; 45-frame resumable chunks survived an environment restart. Workspace renders are never pushed (public repo).
- Credits: voices 1,868 + SFX ≈100. Visuals 0.

## 2026-12-16 · Howrah Bridge ("Why is there no pillar under Howrah Bridge?") — C++ world, CTA test, full films delivered (awaiting owner score)
- EVIDENCE: Previews scored 6.7/10 (ChatGPT review) → corrected excerpts 8.2/10 and approved as the visual baseline (commit d035176); full film target 8.5–9.
- DEFECT → fix (P0): people vanished on the station platform. Root causes in code: a per-frame distance cull near the camera, crowd paths that wrapped with frac(), and a 20 m/s camera walk. Fix: persistent agents on continuous world-space paths; anyone whose path passes within ~2 m of the camera path is excluded for the whole shot. Verified by renderer logging (TRACK=1): every person's screen position every frame; 0 disappearances in frame across 16 crowd shots (EN+TE).
- TEST: matched cameras by overlay (the 2025 photo and the 1905 postcard): the world's handedness meant the matching camera was on the opposite side of the axis from first guess; overlay before rendering.
- TEST: leader lines from labels to parts, from anchor points the renderer projects (LABELS=1).
- DEFECT: a light attached to a short-lived object (hot rivet) switched the whole plate's lighting off in one frame; caught by the frame-difference scan, fixed by removing the light.
- DEFECT: lambdas capturing shot-local variables by reference ran after the scope ended (missing rivet, hood, night site); capture by value.
- CTA test (this video only): spoken like ask + 1.6 s tap prompt, spoken share nudge + 1.6 s share prompt, a specific comment question, closing with a reason to subscribe/follow. Compare per-1,000-view likes/shares/comments/subs with Mumbai and Hampi after 7 days.
- Render: CPU only, 2 workers, ≈1.0–1.4 s wall per 1080×1920 frame (EN 2,716 new frames in 2,807 s; TE 3,992 in 4,810 s). Approved preview chunks reused by key.
- Credits: voices 2,513 + SFX 66.7 ≈ 2,580. Visuals 0.

## 2026-12-17 · Analytics review (owner's YouTube Studio figures): Mumbai, Hampi first hours, channel totals
- EVIDENCE: full figures, windows, benchmarks and Howrah CTA timestamps are in `playbook/reports/2026-12-17_performance_review.md`. Mumbai TE ≈7,489 views in ≈51 h, 80.97% stayed, 66.37% viewed.
- TEST: integrated CTAs and a 6/3/1 topic mix for the ten Shorts after Howrah (plan: `plans/2026-12_connected_curiosity.md`). No permanent rule changed.
- DEFECT: Mumbai's India locator used a Natural Earth outline (`productions/mumbai/media/india.js`), against ART-05; 4 of 6 retrieved comments were about the map. Use `india_official.json` and check each map in the rendered video.

## 2026-12-18 · Vizag Harbour Short (EN 2:09, TE 2:35) delivered, Ending B
- EVIDENCE: owner liked the model's look; his priority was that people from Vizag recognise the place. Done with real terrain and satellite coast in one model, the same camera heading for today and the 1920s, and real RK Beach footage with the TU-142 and INS Kursura in frame.
- DEFECT: silent previews were sent although the script was approved. Voices come first, then previews are cut to them.
- DEFECT: the ending comment card covered the RK Beach landmarks; plain deck filled 40% of the arrival shot; Ending A had no caption on line 22. All fixed before delivery or in `edit/film.py`.
- TEST: the viewer's comment opens the story and returns over the real place at the end; the wave carries the last frame into the first. Compare comments and replays with Howrah after 7 days.
- Render: `world/` C++ model, 2 cores, about 3,000 frames at 900×1600 in roughly 5 h. Credits: voices 2,395; vidIQ 2 (footage search); no ElevenLabs or Flow video.

## 2026-12-18 · Rule revisions approved by the owner: script checklist, requests, loop
His words: "Implement the proposed eight-point scripting checklist in the identified GitHub production rules. Resolve the two conflicting existing rules as proposed." and "These are mandatory script-review requirements, not corrections to be discovered after production."
Reason: hook, participation, requests and loop were being corrected after approved scripts had been voiced and rendered (Vizag).
- New rule: ST-16, with `templates/script_checklist.md`; WF-01 steps 3 and 4 now gate on it.

### FMT-04 (v3) · SUPERSEDED by FMT-04 v4 (2026-12-18)
```text
- **[FMT-04]** (P, v3 user Nov 27) Shorts have no mid-video subscribe card. Every Short ends with one of **four reusable closing lines** (EN-YT, EN-IG, TE-YT, TE-IG), generated once and saved in the voice library (→ CR-03), spoken after the payoff. The realistic CTA animation (→ BR-09) and the WHY? logo play over the final moving scene, so viewers always know which channel they watched. Avoid a separate static ending wherever possible.
```

### FMT-06 (v4) · SUPERSEDED by FMT-06 v5 (2026-12-18)
```text
- **[FMT-06]** (P, v4 user Nov 27) **Standalone ending:** payoff → closing line with the CTA animation and WHY? logo over the final moving scene (→ FMT-04) → optional loop into the opening (if used, the last frame equals the first). Text stays readable on a phone. The series slide (YOU'RE HERE n/6, NEXT, full-film pointer) is used only in an approved season.
```

## 2026-12-19 · Vizag Harbour Short revised (EN 2:30, TE 2:54), four platform films
- EVIDENCE: the owner approved the v5 previews: the familiar hill, the port beside it and the return to RK Beach "are working well now".
- DEFECT: captions were at y=1640 and under 80 px, against LAY-02 and LAY-03, in the Dec 18 delivery and in the previews. Found by rereading the rules at the final check, not at the first still. Now y=1446, 80/84 px, spoken word in amber.
- DEFECT: the edge of the model's dredged channel showed as a dark band at the end of the hook and of the towing shot; reframed. Repeated frames in slowed shots; now blended. A 50 ms hole in the sound at the loop; fixed by mixing past the end.
- DEFECT: five labels, lines and the like badge appeared together over the satellite view. Labels now arrive one at a time with the narration and leave before a request.
- TEST: one amber outline carries Dolphin's Nose from the real photo to the satellite view to the 1920s model. Compare retention at 0:18–0:32 with Howrah.
- TEST: the comment request shows a fillable example ("Your town + One question"). Compare comments with Howrah after 7 days.
- Credits: voice pickups about 405; nothing else.


## Varanasi IMAX Short (Dec 21 2026): B1/B2 rebuild and Test B
- EVIDENCE: ChatGPT review of the first key stills scored 5.8/10 overall (B1 5, B2 6, C1 3). Main defects: toy-like king, enemy reading as hedges, a flat orange wash and overscan crops shown as if they were true ratios.
- EVIDENCE: B1/B2 pass 2 in the same C++ engine. Detailed king, three levels of detail for soldiers, standards and pennants facing the camera, a steeper hidden slope so the standards clear the spears, split-tone grade and a dark theatre surround in the empty phone areas. Concealment was verified at equal samples, including the push-in start.
- DEFECT: banners were first built edge-on to the camera (cloth in the y-z plane), so they read as thin strips. Check a banner's facing in a test render before placing hundreds.
- DEFECT: ffmpeg alimiter's default auto-level pushed the test mix to 0 dBFS. Use level=0.
- TEST: Test B reveal (10 s) is waiting for review.
- Credits: voices 2,537 (EN + TE, one take per half); visuals 0.

## Varanasi IMAX Short (Dec 21 2026): Step 2B hybrid feasibility test
- TEST: B1_v3/B2_v3 at true ratios (1080×452 / 1080×755) from one master camera, in `videos/2026-12-28_varanasi-imax/experiments/step2b/`. Production assets untouched. Waiting for review against the Gemini art-direction target.
- EVIDENCE: the hidden-army test now checks every vertex of every soldier, weapon and standard through the camera, rather than one height formula. The formula missed forward-tilted spears, whose tips sit farther from the camera and project higher.
- EVIDENCE: with and without the army, the B1 band differs only by indirect light on the king and rock. Primary visibility is 0 px and no shadow enters the band.
- EVIDENCE: a hybrid test (Gemini sky and far distance behind our 3D) gave the biggest realism gain per hour of work. A clean plate has been requested.
- Credits: 0.

## Varanasi IMAX Short (Dec 21 2026): Step 3 hybrid motion test
- TEST: a 6 s playable reveal (540×960, 72 frames) in `videos/2026-12-28_varanasi-imax/experiments/step3_hybrid/`. One locked Gemini plate (B) plus a real 3D king, friendly army and standards, with a holdout card, shadow catcher and premultiplied grade. Waiting for review.
- EVIDENCE: 77.8 s for 72 frames at 540×378 spp 16 (1.08 s per frame). Trace+denoise is about 74% of the time and the per-frame BVH about 22%. 1080×755 takes 3.8 s per frame at spp 16 and 7–9 s at spp 48.
- EVIDENCE: the vertex-level concealment check holds in motion. 0 army pixels before the opening; the first appears during the opening (frame 47). King projection identical on every frame.
- DEFECT: the army reads as a spear forest with weak helmet and shield readability compared with the Gemini reference. The sword-movement cue is unfilled (no library sound) and the army roar is a temporary crowd bed.
- DEFECT: `-shortest` with a 5.79 s mix cut the video to 69 frames. Pad the audio to the video length (apad whole_dur) instead.
- Credits: 0.

## Varanasi IMAX Short (Dec 21 2026): v4 real-footage edit, Telugu preview
- EVIDENCE: the owner rejected the generated 3D/hybrid visuals ("bullshit") and asked for real trailers, posters and event footage. Scene sheet v4 uses the IMAX 1.43 trailer, the Hyderabad event, Baahubali, RRR, Sinners, Dune, Magadheera, a real TheWrap capture and repo effects.
- EVIDENCE: no real 16:9 or letterboxed clip could carry the original "hidden army" demo; films protect their framing for 2.39. The demo was rewritten around Rudhra's entry in the IMAX trailer (spire tops and ground outside the 2.39 band). Lines 6–10, 12, 16, 19, 28 changed and a like line was added (script v4, 32 lines).
- DEFECT: the first v4 draft called Mahesh Babu "వాడు/వీడు". The owner flagged that fans would object; the hero is now named by his character, Rudhra, with elevation wording.
- TEST: the TE track was spliced from the old takes plus 10 new single-line takes and played at tempo 1.042 to stay under 3:00 (177.3 s). Check whether the speed-up is noticeable.
- Credits: ElevenLabs 852 (TE 406, EN 446); visuals 0.

## Varanasi IMAX Short (Dec 21 2026): v5 premium editorial revision, Telugu review
- EVIDENCE: the owner and a ChatGPT review (6.5/10) rejected v4 for four reasons: the loop ending ("ఇదంతా మొదలైంది…"), a score that dominated the narration, cheap-looking text, and RRR barely shown. The v5 brief was applied in `edit_v5/`; v4 is untouched.
- EVIDENCE: the event videos carry speech in every loud window (periodicity ≥ 0.24), so no clean crowd reaction exists. Line 25 uses no crowd sound.
- EVIDENCE: single-pass loudnorm acted as an AGC and flattened the payoff peak (LRA 3.4). v5 measures integrated loudness, applies one linear gain, then a limiter.
- DEFECT: the music bed was first set 30 LU under the voice, which is inaudible. Measuring short-term loudness per stem gave 23.5 LU under narration; v4 is estimated at about 16. Measure the stems before rendering.
- DEFECT: "→" has no glyph in Noto Sans Telugu and showed as a box. Use words or "vs" in Telugu labels.
- DEFECT: Baahubali 182.9–185.4 is the villagers watching, not the lift; the complete wide lift is 185.4–187.8. The Magadheera upload carries a channel logo inside the picture's top-left (crop x≥90, y≥80). Check sources on a 1 s contact sheet before placing shots.
- TEST: the music's surge lands on the exact frame where the Mahesh frame opens, after a 0.4 s drop. Check whether the payoff now lands.
- TEST: phrase captions (SemiBold 84, gold key word) instead of amber word-by-word, used for this video only under the brief (exception to LAY-02, not a rule change).
- Credits: 0.

## Varanasi IMAX Short (Dec 21 2026): v6 final, four masters
- EVIDENCE: the owner and the ChatGPT director review approved v5 creatively. The owner wanted the films' own music on Instagram ("ఎద్దుది మ్యూజిక్", the RRR jump, the crowd moment), not a generated bed that doesn't sync. v6 delivers IG masters on original film audio and YT masters on the own track. Each language also gets a clean backup.
- EVIDENCE: aligning each film's audio to its key frame works because the cuts are known: the trailer hit at 2:58.65 on the IMAX opening (the charge plays in sync), the Baahubali wide lift, the RRR cage leap, and the trailer's loudest cue at 3:13.95 on the Mahesh opening.
- DEFECT: amb/horses.mp3 had an audible whinny at 0:29 in both v5 exports. Never use a library clip without checking its contents; v6 uses synced source audio (IG) or synthesized hoof impacts (YT).
- DEFECT: the old English transcript put some words in the wrong line (for example "…ratio. Many | films"), so line starts ran late and "1.43" was missing from the timings. English is now aligned script-to-transcript as a whole, and line ends come from the voice audio.
- DEFECT: libx264 4:2:0 rejects odd heights (1080×755); intermediates use yuv444p.
- TEST: a seamless loop. The last montage shot dissolves into the opening poster with a small logo, a whoosh leads into the opening boom, and the IG tail plays the second of trailer audio just before the hook's. In the play-twice test, last frame = first frame and there is no silence at the seam. Compare replays per viewer with the Vizag Short.
- TEST: the film-audio bed sits 16 LU under the voice (TE; 15.4 LU EN), with a +6 dB lift in gaps and peaks on the key moments. The owner should check the balance by ear.
- Credits: vidIQ transcript lookup 5 (the trailer has no captions); otherwise 0.
- EVIDENCE (v6.1, same day): the owner rejected the v6 IG mix: "one song looped" and Varanasi music under Sinners. He meant documentary-style natural sound. Every clip carries its own synced audio low under the narration (Rajamouli's own voice when he is on screen, Sinners' music on Sinners), and only the elevation shots build up to a hit. ChatGPT's brief had turned this into "cinematic underscore without competing dialogue"; the owner's own words outrank that reading. Rebuilt as per-shot segments: speech about 25 LU under the voice, music about 21 LU under, crescendos landing on each elevation frame.
- Post copy and covers delivered (`Varanasi_Post_Copy.md`, `cover_Varanasi_EN/TE.jpg`). The covers show the IMAX 1.43 charge frame at native size with the 2.39 band marked, from 2:54.0 of the trailer (rider far away, no recognisable face). check_copy: all limits PASS.

## 2026-12-22 · Kailasa: first full preview REJECTED by the owner
- DEFECT: "photos and clips just moved here and there"; the uncut hill reads as a plain wall; explanations had no explanatory picture; no context; it did not feel like one film. The silent preview should have been stopped at the first still of the hill.
- DEFECT: captions went back to the heavy word-by-word style although the owner had approved the light phrase captions on Varanasi v6. Start each video from the latest approved look, not from the older rule text.
- TEST: rebuild on one locked camera (hill, three trenches, half carved, finished) made as matching pictures and first/last-frame clips: `videos/2026-12-30_kailasa/Generate_List.md`.

## 2026-12-22 · Kailasa: rebuilt film delivered (TE 2:27, EN 2:26), awaiting the owner's score
- TEST: one locked camera from hill to temple (pictures made as aligned edits of the real photo, clips made between them with first and last frames). The opening runs it backwards, the payoff runs it forwards.
- TEST: explanation drawn on the real picture with one thin gold line and one word at a time (three trenches, "temple / mountain", "carved / still rock"). No boxes.
- DEFECT: background renders are cut off after ten minutes in this workspace; start long renders detached.
- Credits: 2,253 (voices only).

## 2026-12-24 · Kailasa: owner's verdict, NOT POSTED
- EVIDENCE: "one of the weakest works of ours. I didn't like anything from the scripting or anything." Claude had scored it 8.7; that score was wrong.
- LESSON (EVIDENCE): the script was the main fault: instructions and facts, nobody to care about, nothing at stake. Better pictures could not rescue it.
- Topic direction from the owner: the viewer must learn something new and feel it on their own phone; no cashing in on an earlier hit; Telugu first, English a day later.

## 2026-12-24 · TV motion: free visual test before any script or credits
- TEST: one 24 fps live-action shot against the same shot interpolated to 60 fps. Picture movement per displayed frame 16 px against 5.5 px; a made-up frame beside a real one cannot be told apart by eye.

## 2026-12-24 · TV motion: first Telugu cut delivered, awaiting the owner's verdict
- Owner's note: the script and the pictures shown did not match. The film was rebuilt from what the footage can prove, and the script was rewritten around those shots (script_te_v2).
- DEFECT (first test): the half-speed smoothed half used a 120 fps interpolation, which exaggerated the effect. Fixed: every made frame is held twice. Measured on export: 24 against 60 new pictures a second; 12-13 against 30-31 at half speed.
- TEST: a tracking shot with a centred subject (background moves 30-45 px a frame) instead of a slow pan; a genuine interpolation failure (gun breaks up in made frame 69 of the rope shot); two 3D rooms rendered in Blender; full-screen shots cut from the 4K master of Tears of Steel (CC BY 3.0).
- Credits: 710 ElevenLabs (Telugu voice, one take). English voice not generated.

## 2026-12-24 · TV motion: owner's verdict on the Telugu cut, REJECTED, NOT POSTED
- EVIDENCE: "It was just empty... I don't have a question, or an answer, or an explanation." He had never noticed the difference himself, on TV or in a theatre, and expects most viewers haven't either.
- LESSON (EVIDENCE): the topic failed, not only the edit. The film answered a question the viewer never had. Sources proved the effect exists; nobody checked that the audience feels it. Craft could not rescue it.
- TEST for the next topic: before any script, test or credits, the owner is asked one thing: "have you ever wondered this yourself?" No clear yes, no video.

## 2026-12-24 · Film leak Short, Telugu review cut v1 (EVIDENCE)
- 2:29, 1080x1920, -14.0 LUFS, peak -1.9 dB. Six Google Flow clips from Sandeep; our film placed on every green screen.
- Defects found and fixed before sending: captions drawn onto a cached frame doubled up (return a copy); blended in-between frames doubled seat numbers (use optical flow or render them); stray seat plate 816 competed with the hidden seat W17.
- Awaiting his verdict. Not posted.

## 2026-12-24 · Film leak Short, delivered (EVIDENCE)
- Owner verdict on the Telugu cut: "Yeah, I like it. Make the other versions too."
- Delivered: TE 2:29 and EN 2:33, each for YouTube and Instagram (-14.0 LUFS, peak -1.9 dB), two covers, post copy. The sound mark reads 472 in all four files.
- Disclosure: YES (six realistic AI-generated shots).
- Cover note: the actor on the cinema screen was thrown out of focus (BR-08, and he could be mistaken for someone in 24).

- **EVIDENCE (Dec 27, 2026, "Behind You").** Sound-only and Blender versions were rejected as plain or slow. The paper-cut film told in the GT Explains way (the viewer builds the answer, each fix creates the next problem) was liked. User's notes that improved it: redesign the sound whenever the script or style changes; put left and right fully on their own side; work the Why? mark into the story (the "?" hook became the ear, its dot became the sound). Not yet published, so no performance data.

## 2026-12-28 · Copy Raju (why the shopkeeper checks a ₹500 note): delivered, awaiting the owner's verdict (EVIDENCE)
- Delivered: TE 1:54.5 and EN 1:48.9, each for YouTube and Instagram; two covers; post copy. Credits: 2,192 of the 2,400 approved (voices and two sounds).
- TEST: a 3D paper world rendered in Blender as stop-motion (12 poses a second, about 490 pictures). Clips are rendered in their own time and one cut list (`film/cuts.py`) fits them to each language, so English needed only one new picture (the bank sign).
- Owner's note on the opening: "the pacing is slow. Make it a little bit faster." Voice 1.17x (Telugu), pauses cut, walking music faster. A silent beat before the light reveal was kept on purpose.
- DEFECTS found and fixed: the first fake note used the genuine watermark and thread; the thread colours washed out on the teal set; captions were hard to read on pale paper (now a soft shadow, never a box); the sound limiter let AAC peaks reach -1.0 dBFS (now -2.2).
- DEFECT: background renders stop when the session pauses. Make them resumable, one file per picture, and copy finished pictures to a second folder.
- OWNER'S VERDICT on the delivered film (Dec 28, 2026): NOT APPROVED, do not post. "It was too fast and there is no reality connection it feels like a make up story than the real note story"; "the note doesn't feel real". Causes: an invented "Bank of Why?" note stood in for the real ₹500 for about 100 seconds, Raju was fictional, the real facts came only at the end, and the voice was sped up 1.17x.
- TEST for the rebuild: film a genuine ₹500 note for the three checks; hang the story on a real case (Belagavi, March 16, 2026: a shopkeeper's suspicion led police to 495 fake notes); return the voice to natural speed.

## 2026-12-28 · The real ₹500 (rebuild of Copy Raju): delivered, awaiting the owner's verdict (EVIDENCE)
- Delivered: TE 2:08.5 and EN 2:02.5, each for YouTube and Instagram; two covers; post copy. -13.9 LUFS; peaks -1.7 (TE) and -2.2 dBFS (EN). Instagram differs from YouTube only in the Follow card.
- Score: none given. Claude's own scores have been wrong before (Kailasa), so the owner's verdict is the score.
- Approved before production: a free look sample on genuine notes, then script v1 with the voice cost.
- TEST: genuine ₹500 footage and photos for the three checks, a real case (Belagavi, March 16, 2026) as the story, voice at natural speed with longer pauses, and a first and last frame that match for the loop.
- Limits: the watermark in the light is drawn onto a genuine note and labelled; shop and bazaar shots are labelled illustrations; the news reports do not say what made the shopkeeper suspicious, so the film does not either.
- DEFECTS found and fixed: the shopkeeper walks out of the stock clip after 4.4 s (only that part is used); stamp text, labels and photo credit overlapped; English word timing missed spoken dates.
- Credits: 1,830 for the voices (1,769 approved, the rest from what was left of the earlier 2,400).

## 2026-12-29 · Why Cuba Short, delivered (EVIDENCE)
- Owner approved the opening and asked for one change: Trump's subtitles follow his voice, the spoken word in yellow. Used in both clips.
- Voices 2,592 credits (one take each). One slip in the Telugu take ("పేనుడు") was cut by removing the sentence.
- QC found three defects after rendering: a map label under a second text line, a boom tail covering "How?", a low hit covering "bombs". The label had passed a still check taken a second too early.
- [TEST] Check stills at the moment each scene's last text appears, not mid-scene. Not a rule until the owner approves it.

## Why flop / War 2 gross vs share Short (Jan 2 2027): final
- EVIDENCE: the owner rejected two looks. Rendered desk: "doesn't feel anywhere good". Stock crowd (Holi) as a picture that shrinks: "feels like some random video". He said only the Naga Vamsi part was interesting: a real person, a real film, real numbers.
- EVIDENCE: his own opening fixed it: the real clip first, then check whether it is true. Investigation beat explanation.
- DEFECT caught before delivery: the interview cut began and ended on the interviewer, under Naga Vamsi's name. Check the first and last frames of every supplied clip.
- DEFECT caught before delivery: `impact_big.wav` peaks 2.2 s in, so short trims were nearly silent. `hit()` in `film/sound3.py` lands a recording's loudest point on the cue.
- DEFECT caught before delivery: Noto Sans Telugu has no "approximately equal" sign.
- TEST: the 43 to 36 GST reveal as the signature visual. Score: waiting for the owner.
- Credits: 2,852 for both voices.
