# Production brief · "Why is there no pillar under Howrah Bridge?" (standalone Short, EN + TE)

Rules: main `82d7f50` (Dec 16, 2026). Playbook loaded per WF-08. **WF-01 step 4: script v2 (the owner's EN/TE script, Dec 16, with one revision: `script_en_v2.txt`, `script_te_v2.txt`), awaiting approval. The v1 below is superseded.**
- **v2 CTA plan (owner Dec 16):** a spoken like line where the viewer finishes building the cantilever (with the like tap on screen); a spoken share nudge after the earthquake; a comment question on stopping spitting; a closing reason to subscribe/follow. Each is under 3 s and at least 20 s apart.
- **v2 facts:** checked against BBJ (caissons 26.53/31.41 m, two-foot plunge, Kidderpore seismograph, riveted, solitary tram), the Tata Steel 2018 press release (26,500 t, 23,500 t Tata) and The Constructor (suspended span 171 m, cantilevers 142 m, anchors 99 m). Traffic-volume and "biggest threat" claims are removed.
- **v2 length:** TE 376 → 324 words (estimated 2:30–2:50 with closing, from Hampi's measured 1.95–2.2 words/s); EN 416 words (≈ 2:20–2:35). Measured exactly after voicing; trimmed further if TE exceeds 2:45.
- **Topic agreed:** Dec 16, 2026. The owner chose Howrah Bridge from three options.
- **Slot:** Wednesday Dec 23, 2026 (FMT-02). Hampi is Mon Dec 21.
- **Format:** Connected Curiosity (ST-12).
  - **Tracked subject (DIR-16):** **ONE CROSSING**: you, getting off a train at Howrah station and crossing to Calcutta, in 1900, in 1943 and today. Same river, same camera positions.
  - **Recurring object:** the **ship** that once stopped you (callback at the payoff).
  - No presenter or character.
- **Experiential plan (ST-15):** the viewer feels the crossing change. Station noise and creaking pontoons, then waiting while a ship's horn sounds and the bridge opens. Next, the deep rumble of a caisson dropping, then rivet hammers. Then one tram bell in a silent wartime night, today's traffic roar and the payoff ship horn.
- **Visual plan (decided at the scene sheet):** the C++ world from Hampi (deterministic geometry), rebuilt as the Hooghly. It has Howrah station, the 1874 pontoon bridge and the 1943 cantilever on the same banks. A then/now match uses a real present-day photo, as Hampi did.

## Howrah-specific production decisions (owner, Dec 16; this video only, not rules)
- Tools: the Hampi C++ world (+ its x-ray mode) and the existing Python compositing/finalization only. No Blender, Colab, Three.js, Remotion, new engines or external compute.
- SFX: 4 new ElevenLabs sounds (steamship horn, steam train, rivet hammering, tram bell), 2 takes each = 66.7 credits (ceiling 100). Library reused for the rest.
- Pillar-free river visible in the first 3 s; the 1900 world has no 1905 station building; pontoon crossing per Leslie's 1874 design (1528 ft, 48 ft roadway + 2 x 7 ft footways, 160 ft pontoons, 3 x 160 ft bowstring shore spans per end, 200 ft centre section floated out), matched to the 1905 postcard.
- K-trusses in anchor and cantilever arms, N-truss in the suspended span; real erection order (anchor arms first, cantilever arms panel by panel from the towers, suspended halves from the arm tips, joined). The tipping outline is labelled SIMPLIFIED DEMONSTRATION.
- Labels on the silt animation, seismograph trace and reconstructions; the steamer is a period-type callback, not a specific vessel.
- Previews (WF-02): EN opening, TE opening, EN construction (shots 11-14). Full film only after preview approval.

## Decisions (the owner's words, dated)
| Date | Decision | Scope |
|---|---|---|
| Dec 16 | Topic: Howrah Bridge | this video |
| Dec 16 | Views and retention are fine but few subscribers, likes and shares. Test three CTA changes: a share nudge after the biggest reveal; a closing line that gives a reason to subscribe; a specific comment question | this video (TEST, → AN-02) |

## Exceptions to shared rules
| Rule ID | What differs | Why | Approved | Scope |
|---|---|---|---|---|
| FMT-04 / FMT-06 | One 2 s share nudge mid-video (voice and on-screen, no card) | Owner's CTA test | Dec 16 (test chosen) | this video only |
| FMT-04 (closing lines) | New closing lines EN-YT/IG and TE-YT/IG (a reason to subscribe), not the saved ones. The old lines stay in voice_lib | Owner's CTA test | Dec 16 | this video; becomes a rule only if the data supports it (WF-05) |

## Central question and payoff (→ ST-01)
- **Question:** 26,500 tonnes of steel, and not one pillar in the river. Why?
- **What we know:** the Hooghly was Calcutta port's highway. The old floating bridge had to open for ships, and permanent piers could cause silting [C3, C4]. So the bridge had to cross about 457 m of river touching only the banks: a balanced cantilever [C5].
- **Twist:** what threatens it today isn't ships or bombs but spit [C11].
- **Disputed or uncertain:** Japanese bombing claims vary ("131 bombs" appears in one popular source only). The script says only that the opening was kept quiet because of fear of air raids [C9]. Traffic figures vary by year; the script says "about a lakh vehicles" [C10].

## Beat map
| # | Beat | Asks or reveals | Why the next beat follows |
|---|---|---|---|
| 1 | Today: 26,500 t of steel, no pillar in the water | Why? | We go back to before it existed |
| 2 | 1900: you cross on a floating bridge, then it stops and opens for a ship | Why not a proper bridge? | The river answers |
| 3 | The river is the port's road; piers block it and silt | So how do you cross without touching it? | The engineers' trick |
| 4 | Balanced cantilever: two arms reach out and meet | How do the towers stay up? | The foundations |
| 5 | Caisson plunges, seismograph records an earthquake | **Biggest reveal → share nudge** | War brings a new problem |
| 6 | War: steel from Tata, riveted, no nuts and bolts | When does it open? | The night opening |
| 7 | 3 Feb 1943: no ceremony; one tram in the night | You cross again, no waiting | Today |
| 8 | Today: about a lakh vehicles a day; the enemy is spit | Payoff + comment question | Closing |

## Source register (→ RS-01 – RS-06)
| ID | Claim | Source | Checked | Wording note |
|---|---|---|---|---|
| C1 | 26,500 t steel; 23,000 t Tiscrom from Tata Steel | Wikipedia "Howrah Bridge"; The Wire; Gulf Times (Tata 23,500 of 26,500) | Dec 16 | Say "most of it from Tata" |
| C2 | Pontoon bridge 1874 (Bradford Leslie); unfastened to let ships pass, from June 1906 also at night | Wikipedia; Cambridge Univ. repository (Massey 1918 photo) | Dec 16 | "opened to let ships through" |
| C3 | Calcutta port depended on the Hooghly channel; piers could hurt navigation through silting | Cambridge repository caption (pontoons "to obviate possible silting which permanent piers might have caused"); conference slides "Saga of a Steel Bridge" (secondary) | Dec 16 | "could block the channel / cause silt" |
| C4 | No piers in the river | Studio Matrx (Jul 2026), Wikipedia (main span between towers) | Dec 16 | |
| C5 | Main span ~457 m; anchor arms 99 m, cantilever arms 143 m; towers 85 m | Wikipedia | Dec 16 | "about 457 metres" |
| C6 | Caissons 26.5–31.4 m deep; one plunged two feet; Kidderpore seismograph recorded it as an earthquake | Wikipedia (history section) | Dec 16 | |
| C7 | No nuts and bolts; riveted | Wikipedia; The Quint; Deccan Herald | Dec 16 | |
| C8 | War made steel from England hard to get; Tata supplied | The Wire | Dec 16 | |
| C9 | Opened 3 Feb 1943 with no ceremony, for fear of air raids; first vehicle a single tram, at night | Wikipedia; Tata Steel 75th-anniversary booklet | Dec 16 | |
| C10 | ~100,000 vehicles and 150,000+ pedestrians a day | Wikipedia | Dec 16 | "about a lakh vehicles" |
| C11 | Gutkha/paan spit halved the 6 mm steel hoods (2007–2011); fibreglass casings fitted | Wikipedia; Deccan Herald (PTI); Business Standard (PTI) | Dec 16 | "halved in about four years" |
| C12 | Spitting continues despite a ban | Gulf News | Dec 16 | Used only in the comment question |

## Script v1: audiovisual (N = Sandeep EN/TE clones; light tags, ST-08)
On screen, each historical shot is labelled RECONSTRUCTION.

**1 · Hook** [CURIOUS · quick]
- EN: Twenty-six thousand tonnes of **steel** ⏸ … and not **one** pillar in the river. **Why?** [C1][C4]
- TE: ఇరవై ఆరు వేల టన్నుల **ఉక్కు** ⏸ … కానీ నదిలో ఒక్క **స్తంభం** కూడా లేదు. **ఎందుకు?**
- Screen: a real photo of Howrah Bridge today. The camera drops under the deck to the open water; amber chips: 26,500 T STEEL · 0 PILLARS.
- Why: the number and the impossible-looking fact land in the first 3 s.

**2 · 1900** [STORY · warm]
- EN: Let's go back to 1900. You've just got off a train at Howrah station, and Calcutta is right across the river. ⏸ To get there, you walk across a bridge that **floats**. [C2]
- TE: 1900 కి వెళ్దాం. మీరు హౌరా స్టేషన్‌లో ట్రైన్ దిగారు, ఎదురుగా నది అవతల కలకత్తా. ⏸ అక్కడికి వెళ్లాలంటే నీళ్ల మీద **తేలే** వంతెన మీదుగా నడవాలి.
- Screen: RECONSTRUCTION, then a POV walk from the station onto the pontoons; the boards rise and fall with the tide.
- Sound: station crowd, creaking pontoons.

**3 · The stop** [SURPRISE · lighter]
- EN: Halfway across, everything **stops**. ⏸ The middle of the bridge swings open… so a **ship** can pass. And you wait. [C2]
- TE: సగం దూరం వెళ్లగానే అంతా **ఆగిపోతుంది**. ⏸ వంతెన మధ్య భాగం తెరుచుకుంటుంది… ఒక **ఓడ** వెళ్లడానికి. మీరు వెయిట్ చేయాలి.
- Screen: the centre section unfastens and swings; a steamer funnel slides through the gap. The crowd waits.
- Sound: a ship horn, chains, then silence.

**4 · The river is the road** [EXPLAIN · clear]
- EN: Why not just build a proper bridge on pillars? ⏸ Because this river was Calcutta's **highway**. Ships came up the Hooghly to the port, and pillars in the water could trap **silt** and choke the channel. [C3]
- TE: మరి స్తంభాల మీద మామూలు వంతెన కట్టొచ్చుగా? ⏸ కుదరదు. ఈ నదే కలకత్తాకి **హైవే**. ఓడలు హుగ్లీ నదిలోంచే పోర్ట్‌కి వచ్చేవి. నీళ్లలో స్తంభాలు పెడితే **ఒండ్రు మట్టి** పేరుకుపోయి దారి మూసుకుపోయే ప్రమాదం.
- Screen: a map pull-out showing the sea → Hooghly → Calcutta port with ships in line. A ghost pier appears and silt piles up around it; the channel narrows (red-free amber warning).

**5 · The trick** [REVEAL · confident]
- EN: So the engineers had to cross four hundred and fifty-seven metres of river ⏸ without **touching** it. [C5]
- TE: అంటే ఇంజనీర్లు నాలుగు వందల యాభై ఏడు మీటర్ల నదిని ⏸ ఒక్కసారి కూడా **తాకకుండా** దాటాలి.
- EN: Their answer: a tower on each bank, each holding out an arm over the water, balanced by another arm on land. ⏸ The two arms reach out… and **meet** in the middle.
- TE: వాళ్ల ఐడియా: రెండు ఒడ్డుల మీద రెండు టవర్లు. ఒక్కొక్కటి నది మీదికి ఒక చేయి చాపుతుంది, వెనక నేల మీద ఇంకో చేయి బ్యాలెన్స్ చేస్తుంది. ⏸ రెండు చేతులూ ముందుకొచ్చి… మధ్యలో **కలుస్తాయి**.
- Screen: Style B, a technical cutaway. A person holding a heavy bag at arm's length with a counterweight → morphs into the tower and its arms; the arms grow toward each other and lock. Chip: 457 m · NO PIERS.

**6 · The earthquake** [TENSION → AWE]
- EN: But each tower stands on a giant concrete box, sunk about **thirty metres** into the riverbank. ⏸ One night, one of them suddenly dropped **two feet**. ⏸ The ground shook so hard, a seismograph across the city recorded it as an **earthquake**. [C6]
- TE: ప్రతి టవర్ కింద పెద్ద కాంక్రీట్ డబ్బా, దాదాపు **ముప్పై మీటర్ల** లోతుకి ఒడ్డులో దించారు. ⏸ ఒక రాత్రి అందులో ఒకటి ఉన్నట్టుండి **రెండు అడుగులు** కిందికి జారిపోయింది. ⏸ ఆ దెబ్బకి నేల ఎంతగా కదిలిందంటే, నగరంలో ఉన్న సీస్మోగ్రాఫ్ దాన్ని **భూకంపం** అని రికార్డ్ చేసింది.
- Screen: a section through the bank; the caisson slides down in a night shot; dust; a seismograph needle scribbles.
- Sound: a deep rumble, then the needle's scratch.

**7 · Share nudge (CTA test 1)** [LIGHT · quick, smiling]
- EN: Send this to your friend from **Kolkata**, I bet they didn't know that one.
- TE: మీ **కోల్‌కతా** ఫ్రెండ్‌కి ఇది పంపండి. ఇది వాళ్లకి కూడా తెలిసుండదు.
- Screen: no card. The seismograph trace briefly turns into the platform's share arrow, then the story continues.
- Why: placed right after the most surprising fact, when viewers most want to pass it on. Two seconds, no break in the story.

**8 · War** [MOMENTUM]
- EN: Then World War Two. ⏸ Steel from England couldn't get through, so most of it came from **Tata Steel** in India. ⏸ And all of it was joined with **rivets**: not a single nut or bolt. [C1][C7][C8]
- TE: అప్పుడే రెండో ప్రపంచ యుద్ధం. ⏸ ఇంగ్లాండ్ నుంచి ఉక్కు రావడం కష్టమైంది, అందుకే ఎక్కువ భాగం ఇండియాలోనే **టాటా స్టీల్** నుంచి వచ్చింది. ⏸ దాన్నంతా **రివెట్లతో** కలిపారు, ఒక్క నట్టు, బోల్టు కూడా లేదు.
- Screen: steel plates stamped TISCROM; a red-hot rivet flies to the bucket, is hammered home and cools; the lattice fills in.
- Sound: rivet guns (real recordings, SD-01).

**9 · The night opening** [HUSHED]
- EN: It opened on the third of February, 1943, with no ceremony, because the city feared **air raids**. ⏸ The first thing to cross was a single **tram**, at night. [C9]
- TE: 1943 ఫిబ్రవరి మూడున, ఏ వేడుకా లేకుండా తెరిచారు. యుద్ధంలో **బాంబు దాడులు** జరుగుతాయేమో అని భయం. ⏸ మొదట దాటింది రాత్రి వేళ ఒకే ఒక్క **ట్రామ్**.
- Screen: a dark bridge under searchlights; one lit tram crosses alone. Chip: 3 FEB 1943.
- Sound: wartime silence, one tram bell.

**10 · You again** [RELIEF]
- EN: And now you cross again. ⏸ No floating, no waiting. Ships pass right **underneath** you. [C4]
- TE: ఇప్పుడు మళ్లీ మీరు దాటుతున్నారు. ⏸ తేలడం లేదు, ఆగడం లేదు. ఓడలు మీ **కిందనుంచే** వెళ్తున్నాయి.
- Screen: the same POV as beat 2, now on the steel deck; a ship slides below (the callback to beat 3).
- Sound: the ship horn returns, now from below.

**11 · Today's twist** [WRY]
- EN: Today, about a **lakh** vehicles cross it every day. ⏸ And its biggest enemy turned out to be… **spit**. Paan and gutkha spit ate through its steel covers until they were **half** as thick. [C10][C11]
- TE: ఇప్పుడు రోజూ దాదాపు ఒక **లక్ష** వాహనాలు దీని మీదుగా వెళ్తాయి. ⏸ దీనికి అసలు శత్రువు ఎవరో తెలుసా… **ఉమ్ము**. పాన్, గుట్కా ఉమ్ముకి దాని ఉక్కు కవర్ల మందం **సగానికి** తగ్గిపోయింది.
- Screen: today, then a macro of a hanger base: 6 mm → 3 mm gauge; fibreglass hoods slide on.

**12 · Payoff + comment question (CTA test 3)** [WARM]
- EN: So that's why there's no pillar in the river: the river had to stay open, so the bridge learned to **reach**. ⏸ There's already a ban on spitting. So why does it still happen? Tell me in the comments.
- TE: అందుకే నదిలో స్తంభం లేదు. నది ఓడలకి తెరిచే ఉండాలి, అందుకే వంతెన చేతులు **చాపింది**. ⏸ ఉమ్మడం మీద నిషేధం ఉంది. అయినా ఇంకా ఎందుకు జరుగుతోంది? కామెంట్‌లో చెప్పండి.
- Screen: a wide dusk shot of the bridge with a ship below; the 1900 pontoon fades in as a ghost and out.

**13 · Closing (CTA test 2; new lines, EN-YT / EN-IG / TE-YT / TE-IG)**
- EN-YT: Every week, three whys like this. Subscribe so you don't miss the next one.
- EN-IG: Every week, three whys like this. Follow so you don't miss the next one.
- TE-YT: ప్రతి వారం ఇలాంటి మూడు "ఎందుకు"లు. తర్వాతది మిస్ అవ్వకుండా subscribe చేయండి.
- TE-IG: ప్రతి వారం ఇలాంటి మూడు "ఎందుకు"లు. తర్వాతది మిస్ అవ్వకుండా follow అవ్వండి.
- Screen: the CTA animation (BR-09) and WHY? logo over the final moving scene (FMT-04). If the next topic is fixed before voicing, the line names it: "Next: why …".

## Duration and credits
- EN ≈ 360 words ≈ 2 min 25 s including the closing; TE measured after voicing. Under 3:00 (FMT-01), nothing rushed.
- Voice library (CR-03): no reusable sentences except the old closing lines, which this test replaces. All 4 closing lines are new.
- Estimated ElevenLabs credits: voice EN ≈ 1,000, TE ≈ 1,050, closings ≈ 250, plus about 5 SFX takes ≈ 40, **≈ 2,350 in total**. Visuals: built in code, 0 credits. Real photos: Wikimedia Commons or Unsplash, licence checked.
