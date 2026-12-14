# Production brief · "Why is Hampi in ruins?" (standalone Short, EN + TE)

Rules: main `536f703` (Dec 14, 2026). Playbook loaded per WF-08.
- **Status:** WF-01 steps 2–3 done: research and script v1 for the owner's review. Nothing voiced, rendered or spent.
- **Topic agreed:** Dec 14, 2026. The owner chose Hampi from three options ("Let's go with Hampi").
- **Slot:** Monday Dec 21, 2026 (FMT-02). Mumbai islands is Sat Dec 19.
- **Format:** Connected Curiosity (ST-12).
  - **Tracked subject (owner Dec 8; DIR-16):** **THE STREET**, Hampi's chariot bazaar in front of the Virupaksha temple, seen from the same angle in 1520, 1565, 1567 and today.
  - **Recurring object:** the **temple chariot**. It rolls in 1520, the street is empty in 1567 and the chariot rolls again today (callback).
  - No presenter or character; the place is the better subject here (ST-14).
- **Experiential plan (ST-15):** the viewer hears the street change. A loud bazaar (ox bells, carts, haggling) → festival drums and ropes → silence and wind → a tiger's footsteps → the same drums returning today.
- **Length (FMT-01):** EN ≈ 2:05, TE ≈ 2:15 with the closing (EN 285 words at 2.4 words/s; TE measured against past TE/EN ratios). This is under 3:00 but longer than recent Shorts. Trim candidates if the owner wants it tighter: beats 4, 9 and 12.
- **Sensitivity:** told as politics, war and its consequences, never as a religious conflict. No gore: the battle and the sack are shown from a distance (miniature scale, smoke, falling roofs, an empty street). The coalition is named only as "an alliance of the Deccan sultanates". Disputed details are left out (defecting generals, casualty numbers, the "hundred millions sterling" valuation).

## Central question → payoff
- **Question:** A traveller in 1520 said this city looked as large as Rome. So why is it ruins today?
- **Revelation:** Hampi had been attacked before and never captured. It wasn't taken by breaking its walls. It lost its army in a single battle far to the north. Its rulers left with the treasury, and the people were left defenceless.
- **Payoff:** it was looted for about six months; two years later the houses stood empty, with only "tigers and other wild beasts"; the capital moved south, the city never filled again and only the stone stayed.
- **Coda:** one thing that traveller saw in 1520 still happens: every year a temple chariot is pulled down this same street.

## Script v1: audiovisual (N = Sandeep EN/TE clones; light tags, ST-08)
**World (proposed, decided at the scene sheet → DIR-01):** one **Hampi miniature world** built on the C++ 3D Styles #612 tilt-shift engine (our 8/10 proof; `filmmaking_lab/animation_library/cpp-3d-styles/`). It holds granite boulder hills, the Tungabhadra river, the Virupaksha gopuram at the street's west end, two-storey pillared pavilions along the street and the city walls. Eras are parameters of the same world: 1520 bustle, 1520 festival, 1565 departure and sack, 1567 empty, today. **Evidence cards** (WHY? style) carry the travellers' words. **Map cards** use the existing map style.

| # | EN | TE | On screen (and why) | Sound |
|---|---|---|---|---|
| 1 | [quiet] Hampi. ⏸ Streets like this one once sold **rubies**, **diamonds** and **pearls**. [C3] | [quiet] ఇది హంపి. ⏸ ఒకప్పుడు ఇలాంటి వీధుల్లోనే **కెంపులు**, **వజ్రాలు**, **ముత్యాలు** అమ్మేవాళ్లు. | TODAY: the street at golden hour, empty pavilions, boulders, the gopuram at the end; a slow tilt-shift glide. Chip: HAMPI · KARNATAKA. *Why:* a strong first frame plus a contrast (gems vs emptiness). | Wind; a distant temple bell |
| 1T | — | తెలుగులో ఆముక్తమాల్యద రాసిన శ్రీకృష్ణదేవరాయల రాజధాని ఇదే. [C14] | TE only: the same glide continues; chip KRISHNADEVARAYA · 1509–1529. *Why:* an instant connection for Telugu viewers (deliberate EN/TE difference). | — |
| 2 | In **1520**, a Portuguese traveller climbed a hill here... and wrote that the city looked **as large as Rome**. [C2] | పదిహేను వందల ఇరవైలో, ఒక పోర్చుగీసు యాత్రికుడు ఇక్కడ ఒక కొండ ఎక్కి చూసి... ఈ నగరం **రోమ్ అంత పెద్దగా** కనిపించిందని రాశాడు. | The camera climbs the hill and looks over the whole valley, now in its 1520 state. Evidence card: "as large as Rome, and very beautiful to the sight" · DOMINGO PAES, c. 1520 (tr. Sewell, 1900). | Wind up high, then the city's hum below |
| 3 | [curious] So how does a city like that... end up like **this**? | [curious] మరి అలాంటి నగరం... ఇలా ఎలా అయిపోయింది? | Reveal Lens wipe on the same street: 1520 bustle ↔ today's ruins. Question card: WHY IS HAMPI IN RUINS? *Why:* the central question within about 10 s. | The bustle cuts to silence on "this" |
| 4 | Let's go back to that street. ⏸ The year is **1520**. | ఒక్కసారి ఆ వీధికే వెనక్కి వెళ్దాం. ⏸ సంవత్సరం పదిహేను వందల ఇరవై. | The pavilions get their roofs back, stalls open, people fill in. Year chip runs back to 1520. | `ticker_run` → bazaar rises |
| 5 | Merchants everywhere. ⏸ So many loaded oxen, he wrote, you had to **wait** for them to pass. [C4] | ఎటు చూసినా వ్యాపారులు. ⏸ సామాన్లు మోసే ఎద్దులు ఎన్ని అంటే... అవి వెళ్లేదాకా **ఆగాల్సి** వచ్చేదని ఆయనే రాశాడు. | Lower angle (closer to street level): an ox caravan blocks the street and people wait; gem and cloth stalls. *Why:* the viewer lives the traffic jam. | Ox bells, cart wheels, haggling |
| 6 | And once a year, a giant **temple chariot** was pulled through the streets. [C5] | ఏడాదికి ఒకసారి, ఒక పెద్ద **గుడి రథాన్ని** ఈ వీధుల గుండా లాగేవాళ్లు. | Festival: the chariot rolls toward the gopuram with crowds on the ropes. Hold this framing: it returns at the end. | Drums, rope creak, wheels on stone |
| 7 | [conversational] Now here's the thing. ⏸ This city had been **attacked** before... and never **captured**. [C6] | [conversational] ఇక్కడే అసలు విషయం ఉంది. ⏸ ఈ నగరం మీద ఇంతకు ముందూ **దాడులు** జరిగాయి... కానీ ఎవరూ దీన్ని **గెలవలేకపోయారు**. | Pull up and out: rings of stone walls threading the boulder hills (amber outline). *Why:* sets up the twist. | Low, steady drum |
| 8 | Then, in **January 1565**, its army marched north... against an alliance of the Deccan sultanates. [C7] | పదిహేను వందల అరవై ఐదు జనవరిలో, ఈ సైన్యం ఉత్తరం వైపు బయలుదేరింది... దక్కన్ సుల్తానుల కూటమితో యుద్ధానికి. | Long columns leave the north gate. Map card: HAMPI → north → KRISHNA RIVER (RAKKASAGI–TANGADAGI). | Marching, distant horns |
| 9 | And almost every **cart** and **ox** in the city... went with it. [C9] | నగరంలో దాదాపు ప్రతి **బండి**, ప్రతి **ఎద్దు**... సైన్యం వెంటే వెళ్లాయి. | Our street: the ox caravan from beat 5 joins the column and the street empties of carts (callback). *Why:* a plant for beat 12. | The ox bells fade away |
| 10 | On **23 January**, in one battle by the Krishna river... their leader, **Rama Raya**, was captured and killed. ⏸ The army broke. [C7][C8] | జనవరి ఇరవై మూడున, కృష్ణా నది దగ్గర జరిగిన ఒకే యుద్ధంలో... సైన్యాన్ని నడిపిన **రామరాయలు** పట్టుబడి చనిపోయాడు. ⏸ సైన్యం చెల్లాచెదురైపోయింది. | Miniature battlefield from high above: two masses, a royal canopy falls, one side scatters. Chip 23 JAN 1565. No close combat. | Distant battle roar → it collapses into wind |
| 11 | [slightly serious] Back in the city, people didn't even know yet. ⏸ But within hours, the royal family packed the treasury... and **left**. One account says it took **five hundred and fifty elephants**. [C10] | [slightly serious] నగరంలో ఇంకా ఎవరికీ తెలియదు. ⏸ కానీ కొన్ని గంటల్లోనే, రాజకుటుంబం ఖజానా అంతా సర్దుకుని... **వెళ్లిపోయింది**. దానికి **ఐదు వందల యాభై ఏనుగులు** పట్టాయని ఒక పాత కథనం చెబుతుంది. | An elephant train with chests leaves through the south gate. Card: "550 ELEPHANTS OF TREASURE" · DIOGO DO COUTO (Portuguese chronicler), via SEWELL 1900 · ONE ACCOUNT. | Heavy footfalls, chains, a creaking gate |
| 12 | No army. No king. And with no carts left... most people **couldn't leave**. [C10] | సైన్యం లేదు. రాజు లేడు. బండ్లు కూడా లేవు... చాలామంది **బయటికి వెళ్లలేకపోయారు**. | Our street: people standing still in the half-empty bazaar, looking toward the gate. | The bazaar murmur drops to near silence |
| 13 | Days later, the victors reached the city. ⏸ And for about **six months**, it was looted... and torn down. [C11] | కొన్ని రోజుల్లోనే, గెలిచిన సైన్యాలు నగరానికి చేరాయి. ⏸ దాదాపు **ఆరు నెలల** పాటు, ఈ నగరాన్ని దోచుకుని... కూల్చేశారు. | Wide shot: smoke over the city, pavilion roofs falling, the street emptied; month counter 1 → 6. No people harmed on screen. | Low rumble, stone falls, fire crackle |
| 14 | Two years later, an Italian traveller came here. ⏸ The houses still stood, he wrote... but **empty**. Only **tigers** and other wild beasts lived there. [C12] | రెండేళ్ల తర్వాత, ఒక ఇటాలియన్ యాత్రికుడు ఇక్కడికి వచ్చాడు. ⏸ ఇళ్లు ఇంకా నిలబడే ఉన్నాయి... కానీ **ఖాళీగా**. వాటిలో **పులులు**, అడవి జంతువులు తప్ప ఎవరూ లేరని రాశాడు. | OUR STREET, 1567: silent, roofless, weeds; **a tiger walks down the middle of the bazaar** (the memorable image). Card: "the houses stand still, but emptie… Tygres and other wild beasts" · CAESAR FREDERICK, 1567. | Wind, the tiger's soft footsteps, one low breath |
| 15 | [warm] So Hampi didn't fall because its walls were broken. ⏸ It fell in one battle, far away... when it lost its army, and then its **people**. | [warm] అంటే హంపి గోడలు బద్దలై పడిపోలేదు. ⏸ ఎక్కడో దూరంగా జరిగిన ఒకే యుద్ధంలో... ముందు సైన్యాన్ని, తర్వాత తన **జనాన్ని** కోల్పోయి పడిపోయింది. | Payoff image: a high aerial; the walls are still standing (the amber outline from beat 7 returns) around an empty city. | A beat of silence, then the music lifts |
| 16 | The capital moved south. ⏸ The city never filled again. Only the **stone** stayed. [C13] | రాజధాని దక్షిణానికి మారిపోయింది. ⏸ నగరం మళ్లీ ఎప్పుడూ నిండలేదు. **రాళ్లు** మాత్రమే మిగిలాయి. | Map: arrow south to PENUKONDA; the world fades to today's ruins at the opening angle. | Wind |
| 17 | But one thing that traveller saw in 1520... still happens. ⏸ Every year, a **temple chariot** is pulled down this same street. [C15] | కానీ పదిహేను వందల ఇరవైలో ఆ యాత్రికుడు చూసిన ఒకటి... ఇప్పటికీ జరుగుతోంది. ⏸ ప్రతి ఏడాదీ, ఒక **గుడి రథాన్ని** ఇదే వీధిలో లాగుతారు. | TODAY: the Virupaksha chariot festival on the ruined street, crowds on the ropes; the beat 6 framing (callback). | Beat 6's drums and ropes return |
| CL | Closing line, voice library (EN/TE × YT/IG) | | CTA card and WHY? logo over the final festival aerial (FMT-04) | click, bell |

**Word counts (measured):** EN 285 words (1,612 characters); TE 238 words (1,760 characters), with years spelled out.

## Source register (RS-01; historical claims rest on primary accounts and scholarship; checked Dec 14, 2026)
| ID | Claim | Source | Checked |
|---|---|---|---|
| C2 | Paes c. 1520: from a hill the city "seemed to me as large as Rome, and very beautiful to the sight" | Domingo Paes, tr. R. Sewell, *A Forgotten Empire (Vijayanagar)*, 1900, Paes narrative (Project Gutenberg #3310) | 2026-12-14 |
| C3 | A street with many merchants where "you will find all sorts of rubies, and diamonds, and emeralds, and pearls" | Paes, ibid. Worded "streets like this one", because the exact street Paes meant can't be matched to today's Hampi Bazaar | 2026-12-14 |
| C4 | "The streets and markets are full of laden oxen without count… you have to wait for them to pass" | Paes, ibid. | 2026-12-14 |
| C5 | A carved "triumphal car" dragged once a year through the city's streets at a festival | Paes, ibid. | 2026-12-14 |
| C6 | Besieged several times but never captured; stormed and sacked only when left undefended after the 1565 defeat | *Vijayanagara in History and Memory* (Mapin; issuu excerpt) | 2026-12-14 |
| C7 | Battle of 23 Jan 1565 at Rakkasagi–Tangadagi near the Krishna; Rama Raya's army routed by the combined armies of Bijapur, Ahmadnagar and Golconda (some sources add Bidar and Berar; we say only "an alliance of the Deccan sultanates") | NCERT Class 12, *Themes in Indian History* ch. 7; Wikipedia "Battle of Talikota" (cites Nilakanta Sastri); The Week, Mar 2026. **Disputed:** exact site and date (some say 26 Jan). We use 23 Jan, the majority date in scholarship, and show only the river area | 2026-12-14 |
| C8 | Rama Raya captured and killed in the battle | NCERT ch. 7; Wikipedia "Vijayanagara" | 2026-12-14 |
| C9 | The pack-oxen and carts had almost all followed the forces to the war | Sewell 1900, ch. 15 (drawing on Couto and Ferishta). Worded as "almost every cart and ox"; a narrative source, flagged | 2026-12-14 |
| C10 | Within hours the royal princes left with the treasure; "five hundred and fifty elephants, laden with treasure"; the people were left defenceless and unable to flee | Sewell 1900, ch. 15, after Diogo do Couto. Voiced as "one account says" (RS-04); the "hundred millions sterling" valuation is deliberately left out | 2026-12-14 |
| C11 | "Pillaged over a period of six months before being abandoned"; the victors arrived on the third day | UNESCO WHC 241 (Group of Monuments at Hampi); Sewell ch. 15 ("for a space of five months"). We use UNESCO's "about six months" | 2026-12-14 |
| C12 | Caesar Frederick (Cesare Federici), 1567: "the houses stand still, but emptie, and there is dwelling in them nothing, as is reported, but Tygres and other wild beasts" | Quoted in Sewell 1900, ch. 15 (Hakluyt translation) | 2026-12-14 |
| C13 | Capital moved to Penukonda (1565–1592); the city remained in ruins; an attempt to repopulate it failed | Wikipedia "Vijayanagara Empire" (capitals); Sewell ch. 15; UNESCO ("abandoned") | 2026-12-14 |
| C14 | Krishnadevaraya (r. 1509–1529) wrote the Telugu poem *Amuktamalyada* and ruled from Vijayanagara | Wikipedia "Amuktamalyada" and "Krishnadevaraya"; Reddy, *The Āmuktamālyada of Kṛṣṇadevarāya* (eScholarship) | 2026-12-14 |
| C15 | The Virupaksha temple "is in constant worship"; its annual car festival (March/April) pulls the chariot along the main street of Hampi Bazaar | UNESCO WHC 241; Incredible India (Govt of India), "Hampi Bazaar"; hampi.in festivals. We do **not** claim the tradition is unbroken since 1520 | 2026-12-14 |

**Left out (RS-02, RS-06):** population figures (estimates vary widely); "richest city in the world" (unsourced superlative); the "two generals switched sides" story (disputed); casualty numbers; religious framing.

## Credit estimate (CR-02)
- **Voice:** EN about 1,400 characters, TE about 1,900, so **≈ 3,300 credits**, one take each. The closing lines are reused from voice_lib (CR-03).
- **New SFX** (ox bells, chariot ropes and wheels, festival drums, elephant footfalls, stone collapse, tiger footsteps): about 6 × 150 = **≈ 900**. They are priced and asked for at step 7; owned sounds come first (SD-04).
- **Visuals:** built in code (C++ 3D Styles world + WHY? cards), so **0 credits**. The CPU render is roughly 1–2 hours in the workspace (measured 1.4 s per frame at 1080 × 1920 for the city proof).
- **Total ≈ 4,200 credits**, against the ~35K target.

## Next gates
1. **WF-01 step 4:** the owner reviews script v1 and asks for changes until he approves the final script.
2. Voices (step 5) → voice edit (step 6).
3. Scene sheet + resources (step 7): consult the whole filmmaking lab, name the style for every line and confirm the one-world plan. Street-level framing in the miniature engine is still a *proposed* capability, so it gets a WF-02 opening preview (EN + TE, 15–20 s, with sound) before the full render.
