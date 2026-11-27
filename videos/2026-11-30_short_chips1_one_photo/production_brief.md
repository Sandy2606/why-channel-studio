# Production brief: CHIPS · 1/6 · One photo, seven jobs

Rules revision: why-channel-studio main @ `fba4c5b71932a907b2fc592edee108e15f52d007` (the CHIPS season files were never pushed; see Decisions).
Status: **NOT ADOPTED (user, Nov 27, 2026).** The approved Short 1 (EN 1:16.5 / TE 1:25.5 preview, voices, music and SFX already paid for) stays the narrative and timing reference; this session upgrades visuals only. This draft is kept as a record and must not be voiced.

## Decisions (the user's words, dated)
| Date | Decision | Scope |
|---|---|---|
| Nov 21, 2026 | CHIPS season approved: "why are smartphone chips so expensive", illustrative characters Ravi and friend Kiran (both male), film Sun Nov 29, Shorts Nov 30 – Dec 5 | series |
| Nov 21, 2026 | Muted green circuit boards allowed for realistic electronics in this project; ink/cream/amber stay the identity | series |
| Nov 27, 2026 | Short 1 rewritten from scratch in this session ("Rewrite Short 1 here"); the earlier locked Short 1 text lives only in the "Smartphone chip documentary plan" chat and is replaced by this version once approved | this video |
| Nov 27, 2026 | The CHIPS film is done | series |
| Nov 27, 2026 | Mix real footage where it helps so the video looks real; 3D shots made in Three.js (code) instead of Blender for speed and sharpness | this video |

## Exceptions to shared rules
| Rule ID | What differs | Why | Approved (date) | Scope |
|---|---|---|---|---|
| CR-02 | Estimated ~3,100 credits for both languages, above the ~2,000–2,400 guide | Seven-step process plus two character voices; plan is ElevenLabs Pro (600k/month, user Nov 22) | **needs user OK** | this video |

## Central question and payoff (→ ST-01)
- **Question:** Ravi presses the shutter once. What actually happens inside his phone in that second, and why does it need such a complicated chip?
- **Payoff:** seven specialist jobs (sensor, image processor, AI engine, CPU, graphics, storage, modem) run in about a second; the main chip is many specialist parts on one piece of silicon with billions of switches. That complexity is why it is expensive, and the bill starts before the first chip exists (tease to 2/6).
- **Disputed / careful wording:** the modem is inside the main chip in some phones and separate in others (said in the voice). Transistor count is Apple's own figure for the A17 Pro (2023), not Ravi's phone. Design cost is an IBS estimate for a leading-edge chip design, not Ravi's processor.

## Beat map
| # | Beat | Asks or reveals | Why the next beat follows |
|---|---|---|---|
| 1–2 | Kiran asks for one photo; Ravi presses the shutter; freeze | "One second… a relay race inside" | Promise: show the race |
| 3 | Runner 1, sensor | Light becomes electrical signals | Kiran assumes it's done |
| 4–5 | Kiran: "photo's done?" → burst + image processor | It took many frames, not one | Who decides what looks good? |
| 6–8 | AI engine, 35 trillion ops; Kiran reacts; CPU + graphics | Scale of the work for one photo | Photo exists; now it must leave |
| 9–10 | Storage chip, Share, modem → tower | Two more chips, data leaves the phone | Count them all |
| 11 | Recap of seven jobs → one chip, 19 billion switches | Complexity = the real answer | So what does that cost? |
| 12 | Hundreds of millions before the first chip; tease 2/6 on series slide | Opens tomorrow's question | Loop line into beat 1 |

## Source register (→ RS-01 – RS-06)
| ID | Claim | Source | Date checked | Wording note |
|---|---|---|---|---|
| C1 | The lens focuses light onto the image sensor, which turns it into an electrical signal; millions of pixels | Google Store, "How phone cameras work", store.google.com/gb/magazine/how-smartphone-cameras-work | Nov 27, 2026 | general, any phone |
| C2 | Phones capture a burst of frames, align and merge them for better quality (noise, blur) | Delbracio et al., "Mobile Computational Photography: A Tour", arXiv 2102.09000, §3.3 | Nov 27, 2026 | "many phones"; on screen "MOST PHONES TODAY" avoided |
| C3 | A18 Pro 16-core Neural Engine: 35 trillion operations per second | Apple via Tom's Hardware (Sep 2024) and TechCrunch (Sep 9, 2024) | Nov 27, 2026 | on screen "APPLE A18 PRO · APPLE FIGURE"; Ravi's phone is generic |
| C4 | A phone chip has separate processing units: CPU for general processing, GPU for graphics, Neural Engine for AI | AppleInsider, "Compared: A18 vs A18 Pro" (Sep 11, 2024) | Nov 27, 2026 | — |
| C5 | Photos are stored on a separate storage (flash) chip | General phone architecture; to show as "STORAGE CHIP" with "illustrative layout" | Nov 27, 2026 | **flag:** add a teardown source at the asset stage |
| C6 | Some flagship chips integrate the modem (Snapdragon 8 Elite with integrated X80); others use a separate modem | Qualcomm, Snapdragon 8 Elite product page | Nov 27, 2026 | voice says "some phones / others" |
| C7 | "About a second" for capture-to-saved | Illustrative pacing | — | **wording:** "in about a second" refers to the capture; sharing time depends on network, so it isn't counted in the recap line |
| C8 | A17 Pro: 19 billion transistors | Apple, iPhone 15 Pro launch (Sep 12, 2023), via Tom's Hardware and TechRadar | Nov 27, 2026 | "Apple's A17 Pro", not Ravi's phone |
| C9 | Designing a leading-edge (3 nm) chip: up to about $590M (IBS estimate) | IBS via ETNews (Mar 31, 2022); Semiengineering notes headline figures may be inflated | Nov 27, 2026 | voice: "can cost hundreds of millions"; on screen "IBS ESTIMATE · LEADING-EDGE DESIGN" |

## Script (→ ST-07)
Who: NARRATOR = Sandeep EN/TE clones · RAVI and KIRAN = the two young Indian male library voices picked for the film (**voice IDs to confirm at voice stage**; Ravi has no spoken line in this Short) · no host appearance in this Short (the host is optional; the beats are carried by process visuals).
Real footage is Pexels only (→ RS-07); Ravi and Kiran are shown with stock footage of two young Indian men, tagged ILLUSTRATIVE EXAMPLE, matching the film's Ravi and Kiran as closely as available.

### ENGLISH

**1** · KIRAN · NEW
[teasing] Okay… **one** photo. ⏸ Make me look good.
- SEE: real footage: a street or college corner in warm evening light; Kiran poses; over Ravi's shoulder we see the phone screen with the camera viewfinder. Tag: ILLUSTRATIVE EXAMPLE.
- WHY: an everyday moment every viewer has lived.

**2** · NARRATOR · NEW
[warm] Ravi presses the shutter. ⏸ For him, it's **less** than a second. ⏸ But inside his phone… a **relay race** just started.  `[📸 SHUTTER]`
- SEE: thumb presses the shutter (real close-up); the frame freezes; amber outline traces the phone; **3D dive (Three.js):** through the back of the phone, across the green board, to the main chip.
- WHY: hook: a hidden race inside a familiar action.

**3** · NARRATOR · NEW
[curious] Let me show you. ⏸ First runner: the **camera sensor**. ⏸ Light hits **millions** of tiny pixels… and each one turns it into an electrical signal. [C1]
- SEE: real macro footage of a phone lens → 2.5D: light rays pass the lens onto a pixel grid; pixels light up and send small pulses down a trace. Runner chip "1 · SENSOR".
- WHY: starts the relay with something physical.

**4** · KIRAN · NEW
[curious, quick] So… the photo's done?
- SEE: real footage, Kiran leaning over to see the screen.
- WHY: the viewer's own assumption.

**5** · NARRATOR · NEW
[conversational] Not even close. ⏸ Your phone didn't take **one** picture. ⏸ It grabbed a quick **burst** of frames… and the **image processor** lines them up and merges them, ⏸ to clean up noise and blur. [C2]
- SEE: 2.5D: 6–8 slightly different translucent frames of Kiran's photo fan out, slide into alignment, merge into one sharp frame; noise grain fades. 3D die: the "IMAGE PROCESSOR" block lights. Runner "2 · IMAGE PROCESSOR".
- WHY: first surprise: one tap = many photos.

**6** · NARRATOR · NEW
Then the **AI engine** steps in. ⏸ It finds Kiran's **face**, the sky, the shadows… and tunes each part separately. ⏸ In Apple's A18 Pro, this engine can do **35 trillion** operations a second. [C3]
- SEE: the merged photo; soft amber masks outline face, sky, shadows in turn and each adjusts (brightness/colour). Then card: "35 TRILLION OPERATIONS / SECOND · APPLE A18 PRO · APPLE FIGURE". 3D die: "AI ENGINE" block lights. Runner "3 · AI ENGINE".
- WHY: the scale of the work.

**7** · KIRAN · NEW
[lightly insistent] Trillion? ⏸ For **one** photo of me?
- SEE: real footage, Kiran's raised eyebrow.
- WHY: humour + re-engagement at the turn.

**8** · NARRATOR · NEW
[warm] For one photo of **you**. ⏸ Meanwhile, the **CPU** runs the camera app and keeps everything in order… ⏸ and the **graphics** part draws the finished photo on the screen. [C4]
- SEE: 3D die: "CPU" block lights, thin amber paths to the other blocks (conductor); then "GRAPHICS" block lights and the photo paints onto the phone screen line by line (real phone screen comp). Runners "4 · CPU", "5 · GRAPHICS".
- WHY: completes the inside-the-chip team.

**9** · NARRATOR · NEW
The photo is saved on a **separate** storage chip. ⏸ Then Ravi taps **Share**.  `[👆 TAP]`
- SEE: 3D board: a packet slides from the main chip to a second chip labelled "STORAGE CHIP"; cut to real close-up: Share → chat → send. Runner "6 · STORAGE". Label "ILLUSTRATIVE LAYOUT".
- WHY: the photo now leaves the chip.

**10** · NARRATOR · NEW
[clear] The app **squeezes** the file smaller… ⏸ and the **modem** turns it into radio waves for the nearest tower. ⏸ In some phones the modem sits **inside** the main chip; ⏸ in others, it's a separate one. [C6]
- SEE: the file icon compresses; 3D board: the packet runs to a "MODEM" chip; radio rings leave the antenna line → real footage of a mobile tower against the evening sky. Runner "7 · MODEM".
- WHY: last runner; careful accuracy on modem placement.

**11** · NARRATOR · NEW
[slightly serious] Sensor. ⏸ Processor. ⏸ AI. ⏸ CPU. ⏸ Graphics. ⏸ Storage. ⏸ Modem. ⏸ So the main chip isn't **one** thing. ⏸ It's a team of specialists on one piece of silicon. ⏸ Apple's A17 Pro packs **19 billion** transistors… tiny switches. [C8]
- SEE: the seven runner chips snap into a row as each is named; 3D: camera pulls back from the lit die (all blocks glowing) to the whole chip; card "19 BILLION TRANSISTORS · APPLE A17 PRO · APPLE, 2023".
- WHY: the answer to today's question: complexity.

**12** · NARRATOR · NEW
[curious] And here's the expensive part. ⏸ Before even **one** chip like this is made… ⏸ just designing a leading-edge chip can cost **hundreds of millions** of dollars. [C9] ⏸ Tomorrow: where all that money goes.
- SEE: a blueprint of the chip draws itself in cream lines; a price counter climbs to "$590M · IBS ESTIMATE · LEADING-EDGE DESIGN". Then the series slide (→ FMT-06): YOU'RE HERE 1/6 · NEXT 2/6 "THE BILL BEFORE THE FIRST CHIP" · FULL FILM pointer · Subscribe/Follow button.
- WHY: opens Short 2.

**13** · NARRATOR · NEW (loop line)
So the next time someone says, "just one photo"…
- SEE: back to the real street shot; Ravi raises the phone again; last frame = first frame. Loops into beat 1 "Okay… one photo."
- WHY: loop (→ FMT-06).

### TELUGU (native wording; same screen plan per beat; Telugu on-screen text → BR-06)

**1** · కిరణ్ · NEW · [teasing] సరే… **ఒక్క** photo. ⏸ నన్ను బాగా చూపించు.
**2** · NARRATOR · NEW · [warm] రవి shutter నొక్కాడు. ⏸ తనకి అది ఒక్క క్షణం **కూడా** కాదు. ⏸ కానీ phone లోపల… ఒక **relay race** మొదలైంది.  `[📸 SHUTTER]`
**3** · NARRATOR · NEW · [curious] ఒక్కసారి చూడండి. ⏸ మొదటి runner: **camera sensor**. ⏸ వెలుతురు **లక్షలాది** చిన్న pixels మీద పడుతుంది… ⏸ ప్రతి pixel దాన్ని ఒక electrical signal గా మారుస్తుంది. [C1]
**4** · కిరణ్ · NEW · [curious, quick] అంటే… photo అయిపోయిందా?
**5** · NARRATOR · NEW · [conversational] ఇంకా లేదు. ⏸ మీ phone **ఒక్క** photo తీయలేదు. ⏸ క్షణంలో కొన్ని frames **వరుసగా** తీసింది… ⏸ **image processor** వాటిని సరిగ్గా అమర్చి, ఒక్కటిగా కలుపుతుంది. ⏸ noise, blur తగ్గించడానికి. [C2]
**6** · NARRATOR · NEW · తర్వాత **AI engine** వస్తుంది. ⏸ కిరణ్ **ముఖం**, ఆకాశం, నీడలు… ఒక్కోదాన్ని విడిగా సరిచేస్తుంది. ⏸ Apple A18 Pro లో ఈ engine సెకనుకు **35 లక్షల కోట్ల** operations చేయగలదు. [C3]
**7** · కిరణ్ · NEW · [lightly insistent] లక్షల కోట్లా? ⏸ నా **ఒక్క** photo కోసమా?
**8** · NARRATOR · NEW · [warm] అవును, **నీ** photo కోసమే. ⏸ ఈలోపు **CPU** camera app ని నడిపిస్తూ, అన్నీ సరైన క్రమంలో జరిగేలా చూస్తుంది… ⏸ **graphics** భాగం తయారైన photo ని screen మీద చూపిస్తుంది. [C4]
**9** · NARRATOR · NEW · photo ఒక **వేరే** storage chip లో save అవుతుంది. ⏸ తర్వాత రవి **Share** నొక్కాడు.  `[👆 TAP]`
**10** · NARRATOR · NEW · [clear] app ఆ file ని ఇంకా **చిన్నగా** చేస్తుంది… ⏸ **modem** దాన్ని radio waves గా మార్చి దగ్గర్లోని tower కి పంపుతుంది. ⏸ కొన్ని phones లో modem main chip **లోపలే** ఉంటుంది; ⏸ మరికొన్నింట్లో వేరే chip గా ఉంటుంది. [C6]
**11** · NARRATOR · NEW · [slightly serious] Sensor. ⏸ Processor. ⏸ AI. ⏸ CPU. ⏸ Graphics. ⏸ Storage. ⏸ Modem. ⏸ అంటే main chip **ఒక్క** భాగం కాదు. ⏸ ఒకే silicon ముక్క మీద పని చేసే నిపుణుల team. ⏸ Apple A17 Pro లో **1,900 కోట్ల** transistors ఉన్నాయి… చిన్న చిన్న switches. [C8]
**12** · NARRATOR · NEW · [curious] అసలు ఖర్చు ఇక్కడే మొదలవుతుంది. ⏸ ఇలాంటి **ఒక్క** chip కూడా తయారవకముందే… ⏸ ఒక advanced chip ని design చేయడానికే **వందల మిలియన్ల** dollars ఖర్చవ్వచ్చు. [C9] ⏸ రేపు: ఆ డబ్బంతా ఎక్కడికి వెళ్తుందో చూద్దాం.
**13** · NARRATOR · NEW (loop) · కాబట్టి ఈసారి ఎవరైనా "జస్ట్ ఒక్క photo" అంటే…

Telugu notes: "35 trillion" = 35 లక్షల కోట్లు (35 × 10¹²) ✔; "19 billion" = 1,900 కోట్లు ✔; "hundreds of millions of dollars" kept as "వందల మిలియన్ల dollars" (unambiguous; the card shows $590M).

## Duration and credits
- **Runtime (measured rates: EN ≈ 2.4 words/s, TE ≈ +15%):** EN 273 words ≈ 1:54 + pauses/SFX ≈ **2:05**; TE ≈ **2:20**. Both under 3:00 with margin (→ FMT-01).
- **Voice library (→ CR-03):** checked `voice_lib/index.json` (781 lines): no exact sentence matches; all 13 lines new in both languages.
- **Credits (≈1 credit per TTS character, measured):** EN ≈ 1,570 · TE ≈ 1,550 · **total ≈ 3,100** (Kiran 3 short lines each language included). Above the CR-02 guide; flagged in Exceptions.

## Visual approach (detailed in the scene sheet after approval, → DIR-01)
- **Real footage (Pexels):** Ravi and Kiran street scene, shutter and Share close-ups, lens macro, mobile tower at dusk.
- **Three.js 3D:** phone → board → chip dive (from the approved test), die with labelled blocks lighting per runner (adds IMAGE PROCESSOR; "ILLUSTRATIVE LAYOUT · NOT TO SCALE"), board packet runs to STORAGE and MODEM chips.
- **2.5D:** light onto pixels, burst frames merging, AI masks, compression, radio rings, runner counter 1–7, evidence cards.
