# Maps traffic Short · production brief (script v2, Dec 2, 2026)

**Question:** How does Google Maps know there's a traffic jam? · **Release:** Wed Dec 9, 2026 (weekly rhythm) · EN + TE, YT + IG · Rules: main `16dada9`.

## Visual language (decided at the script stage, DIR-15)
- **2.5D isometric city → clean 2D navigation map** carries the explanation (user, Dec 2): one fixed city layout (buildings, roads, signals, trees, real-looking cars) that transforms into a map of the same place; then speed colours, the route, a speed card and one chart. Our own design: no Google interface, logo or map tiles. Phone screens, clock, labels and numbers are rendered in code, never by the video model. One focal point per moment (DIR-15).
- **Cinematic footage** carries the human story (bedroom → car, then the drive): five short connected clips of the main character built from the user's own face photo (plan, "Main character"), joined to the map by the Reveal Lens.
- No 3D engine in this video.

## Main character
Built from the user's face photo (kept outside the repo; uploaded only to the ElevenLabs flow): a young professional in Hyderabad, office clothes, evening. Name **Sandeep** (user, Dec 2). Face, hairstyle, complexion and other identifying details from the private reference; consistent across every shot.

## Audiovisual script and storyboard (v2, user direction Dec 2)
Times are estimates for EN from measured speech rates; TE runs ≈ 14 s longer, absorbed in the explanation shots.

| Time (s, EN) | Line | English | Telugu | Picture | Sound |
|---|---|---|---|---|---|
| 0.0–2.0 | — |  |  | Footage C1 (start: outside the bedroom window at dawn → end: bedroom): the camera glides in through the window. | Birds, distant city; the alarm starts at ~1.2 s |
| 2.0–3.5 | — |  |  | C1 cont.: code-rendered phone alarm screen insert 6:00 AM; Sandeep's hand switches it off; he sits up (face established). | Alarm ringing, its own moment, then silence |
| 3.5–7.0 | N1 | Six in the morning. Sandeep is getting ready for work. | పొద్దున ఆరు గంటలు. సందీప్ ఆఫీస్‌కి రెడీ అవుతున్నాడు. | C2 + C3 match cuts: buttoning his shirt at the mirror → picking up the car keys → the front door closing behind him. | Shirt rustle, keys, footsteps, door |
| 7.0–9.0 | — |  |  | C4 (car interior): door shuts, he opens Maps; code-rendered phone screen insert: route home→office with a red stretch and +15 min. | Car door thunk; soft unbranded navigation alert |
| 9.0–11.5 | R | Oh, shit! Fifteen minutes of traffic? | అబ్బా! ఇంకో పదిహేను నిమిషాల ట్రాఫిక్కా? | Phone insert holds while his own voice reacts; then his face, exasperated (no lip sync needed). | His reaction only |
| 11.5–13.0 | — |  |  | C4 cont.: he looks out through the windshield: the street outside is empty at dawn. | Quiet street, birds |
| 13.0–23.7 | N2 | But wait. He hasn't even started driving. He hasn't seen the traffic. So how does his phone already know there's a traffic jam two kilometres ahead? Come, let's find out. | కానీ ఒక్క నిమిషం. తను ఇంకా కారు స్టార్ట్ కూడా చేయలేదు. ఆ ట్రాఫిక్‌ని చూడలేదు. మరి రెండు కిలోమీటర్ల అవతల ట్రాఫిక్ జామ్ ఉందని తన ఫోన్‌కి ఎలా తెలిసింది? రండి, చూద్దాం. | Slow push to the phone in his hand; on "Come, let's find out" the Reveal Lens enters the phone → the 2.5D isometric city at his parked car; the camera follows his route north. | Soft lens chime; city hum rising |
| 23.7–29.0 | N3 | Two kilometres away, hundreds of cars are crawling. And inside many of them is a phone. | రెండు కిలోమీటర్ల అవతల వందల కార్లు నెమ్మదిగా కదులుతున్నాయి. వాటిలో చాలా కార్లలో ఒక ఫోన్ ఉంది. | Arrive 2 km ahead: the jam street, two lanes of real-looking cars crawling under red signals. | Horns, idling engines |
| 29.0–37.6 | N4 | When drivers navigate with location on, their phones share location data. Combined from many phones, it shows how fast each road is moving. | డ్రైవర్లు లొకేషన్ ఆన్ చేసి నావిగేషన్ వాడితే, వాళ్ల ఫోన్లు లొకేషన్ డేటా పంపుతాయి. చాలా ఫోన్ల డేటా కలిపితే, ప్రతి రోడ్డు ఎంత వేగంగా కదులుతోందో తెలుస్తుంది. | Location pins pop above many of the cars; they rise as small data dots and combine into one reading for the street. | Soft ticks as pins appear |
| 37.6–48.2 | N5 | Usually, traffic here moves at about forty kilometres an hour. Now it's barely doing eight. With reports of crashes and closures too, Maps spots the jam, and the road turns red. | ఇక్కడ మామూలుగా గంటకి దాదాపు నలభై కిలోమీటర్ల వేగంతో వెళ్తారు. ఇప్పుడు ఎనిమిది కూడా కష్టమే. ప్రమాదాలు, రోడ్డు మూసివేతల రిపోర్టులు కూడా కలిపి, మ్యాప్స్ జామ్‌ని గుర్తిస్తుంది. రోడ్డు ఎర్రగా మారుతుంది. | Speed card: usual ≈40 km/h vs now 8 km/h (ILLUSTRATIVE); a small crash/closure report icon joins; the camera rises, buildings flatten, the city becomes the navigation map; the street turns orange then red; legend (Google Maps Help). | Ambience falls away into the map |
| 48.2–58.0 | N6 | But Sandeep isn't there yet. So Maps combines live traffic with how this road usually behaves, and uses machine learning to predict the traffic when he arrives. | కానీ సందీప్ ఇంకా అక్కడికి చేరలేదు. అందుకే మ్యాప్స్ ఇప్పటి ట్రాఫిక్‌ని, ఆ రోడ్డు మామూలుగా ఎలా ఉంటుందో దానితో కలిపి, మెషీన్ లెర్నింగ్‌తో తను చేరేసరికి ట్రాఫిక్ ఎలా ఉంటుందో అంచనా వేస్తుంది. | Sandeep's blue dot at home; a time slider moves him forward; a 6 am speed-by-hour curve for this road (ILLUSTRATIVE) + live reading → "by the time you get there" prediction (machine learning, Google/DeepMind 2020); a green alternative route lights up. | — |
| 58.0–67.2 | N7 | Here's a surprise. In 2020, an artist in Berlin pulled ninety-nine phones down a street in a handcart. Google Maps showed a jam. On the road, no cars. | ఇంకో విచిత్రం. 2020లో బెర్లిన్‌లో ఒక ఆర్టిస్ట్ తొంభై తొమ్మిది ఫోన్లని తోపుడు బండిలో పెట్టి రోడ్డు మీద లాక్కెళ్లాడు. గూగుల్ మ్యాప్స్ జామ్ చూపించింది. రోడ్డు మీద ఒక్క కారూ లేదు. | Labelled recreation "Berlin, 2020 · recreation": an empty street, a handcart with 99 phones walking; the map beside it turns red; split card: map = jam / road = no cars. Credit: Simon Weckert, "Google Maps Hacks". | Handcart wheels on cobbles; the navigation alert again (callback) |
| 67.2–74.1 | N8 | So Sandeep takes another route. And as he drives, his phone can help Maps understand the road for the drivers behind him. | అందుకే సందీప్ ఇంకో రూట్‌లో బయలుదేరాడు. తను వెళ్తుంటే, తన ఫోన్ కూడా వెనకాల వచ్చే డ్రైవర్లకి రోడ్డు గురించి తెలియడానికి సాయం చేయొచ్చు. | Lens out to footage C5: Sandeep taps the green route, phone in the dash mount, drives off; map overlay: his dot joins the moving dots. | Engine start, indicator, road |
| 74.1–81.4 | N9 | So the next time a road turns red, remember: your phone isn't just showing you the way. It's helping show everyone else's. | సో, ఈసారి రోడ్డు ఎర్రగా మారితే గుర్తుంచుకోండి: మీ ఫోన్ మీకు దారి చూపించడమే కాదు, మిగతా వాళ్లకి దారి చూపించడానికీ సాయం చేస్తుంది. | C5 cont. on the open road; overlay fades to thousands of tiny phone dots across the city. | Music resolves |
| 81.7–86 | closing |  |  | Approved follow line + CTA card + WHY? logo. | — |

Notes:
- "Oh, shit!" is a single moderate swear in the video, not in the title or cover; YouTube's July 2025 update made even strong profanity in the first 7 s eligible for full ads.
- Phones are not the only source: line N5 names incident reports; Google Maps is the documented example, not every navigation app.
- Berlin: a labelled recreation of our own; the original video is a factual reference only.

## Length and credits (v2)
- Estimated length: EN ≈ 1:26, TE ≈ 1:40 (measured rates: EN ≈16 chars/s, TE ≈14.8 chars/s, plus the alarm, reaction, look-out and Berlin sound moments and the closing line).
- Credits ≈ 18,100: images (face-based character + 4 start frames) ≈ 2,165; footage 36 s at 768p ≈ 13,100 (C1 8 s, C2 6 s, C3 6 s, C4 10 s, C5 8 s); voices ≈ 2,560 (EN 1,217 + TE 1,317 characters); story sounds ≈ 300 (approved).
- Opening preview (WF-02) uses the real production assets (images + C1–C4 + the opening voice lines): ≈ 13,700 of the total, not extra.

## Opening preview — built Dec 2 (WF-02)
- Flow `Lh28yoCsvR8Sp83JeGNX` (private): face reference uploaded by the user; frames F1–F5 (gpt-image-2.5-sunburst, 9:16); clips C1 8 s (F1→F2), C2 6 s, C3 6 s, C4 10 s (minimax-h3 768p); voices N1, R, N2 EN + TE (eleven_v4, one take, saved to voice_lib); story SFX: colony dawn, traffic jam, alarm, keys + door, car door + belt, nav alert. Footage and frames stay in `/home/claude/private_refs/maps`, never in the repo.
- City: `pipeline/why_engine/productions/maps/city2.*` — real OSM geometry (Erragadda → SR Nagar → Ameerpet; route 2.03 km to the jam start, jam 0.9 km on the Mumbai Highway SE carriageway under the metro), built by `osm_prep.py` → `media/city.json` (ODbL, see `media/ATTRIBUTION.md`). Phone screens (alarm, Maps +15 min on the same route): `phones.html`.
- Edit: `edit/compose_open.py <lang>`. Speeds on screen now match the script (8 km/h jam, 40 km/h normal).
- Credits used so far: 13,681 (images 2,164 · SFX 93 · clips 10,908 · voices 516). Left in the approved ceiling: 6,319 (C5 8 s ≈ 2,909 + remaining voices ≈ 2,000).

## Script v3 + opening v3 — approved plan, built Dec 2
- User (Dec 2, after ChatGPT review): problem first. 0 s Maps +15 MIN + nav alert + reaction R → "EARLIER · 6:00 AM" flashback (alarm → STOP, shirt, keys, door; ≈ 3.3 s, desaturated memory) → car door → narrator question (v3 wording) over the empty lane → push into the red road → Reveal Lens on "Come, let's go there" (EN 15.3 s, TE 15.9 s) → city3 driver's-eye shots on the real route → hard cut to the jam on "There it is!" (EN 20.9 s, TE 21.5 s) → into a car → the phone on "Your phone." Old N1/N2 takes unused (kept in voice_lib).
- City v3 (`city3.*`): camera at 1.25 m in its lane; queue backs up onto the route's highway stretch; lane kept clear at build time (no trees/vehicles in the camera path); extruded car bodies, wheels on all vehicles; brighter light; larger, brighter phone with ILLUSTRATIVE; pins: one car, then six nearby, everyone else as collective dots; LIVE TRAFFIC · ILLUSTRATIVE chip; thicker map ribbons and larger labels.
- Edit: `edit/compose_open2.py <lang>`. Credits so far: 14,205 (v3 voices 524).

## v4 — focused explanation sample (user's 2nd review, Dec 2)
- New connecting lines (EN + TE, user's wording; TE natural equivalent): Q (question, shorter), F "Come, let's follow that red line.", D "Just two kilometres from where he's sitting…", V2 reused, A "But the answer isn't just in the cars. It's inside them. Their phones.", then script v3 scene 3 S1–S4. Credits for these 16 lines: 1,262 → total 15,467.
- city4: overhead route with a live 0 → 2.0 KM counter · one driver's-eye shot · hard cut to a top-down reveal of the whole queue (multi-lane, junction, accident at the head) on "There it is!" · descend into one car (see-through roof, glowing phone) on "Their phones" · its location dot + pings (S1) · everyone's data as small dots, no pins (S2) · speed demonstration: 10 s sped up, one breadcrumb per second, 111 m ≈ 40 km/h (opposite carriageway) vs 22 m ≈ 8 km/h (the queue), labelled illustrative, ticking clock (S3) · the road turns red from that car outward, then the city flattens into the map; accident + closure reports, LIVE TRAFFIC · ILLUSTRATIVE (S4).
- Visual quality: canopy trees (several lumps, varied greens) incl. courtyard trees between buildings, varied roofs (white, terracotta, blue tarps), metro ghosted in aerial shots, tilt-shift miniature blur in aerials, queue moves at 8 km/h.
- Beats from voice timings: `edit/beats_city4.py`; edit: `edit/compose_city4.py`.

## v5 — full production (user "Go ahead", Dec 7)
- New lines (EN + TE, one take each, saved to voice_lib tag `maps_v5_*`): P1, P2 (prediction), B1, B2 (Berlin), E1 (his route), E2 (ending). Plus C5 6 s (he taps a new route, smiles, drives off; minimax-h3 768p from F5). Batch: 3,593 credits → total ≈ 19,059 of the 20,000 ceiling. No further paid generation.
- Tail (`pipeline/why_engine/productions/maps/tail.*`, 2D canvas, same dark map identity as city4's final map; beats from `edit/beats_tail.py`):
  - P1: a ghost of his dot travels to the jam; NOW vs WHEN HE GETS THERE? and a "?".
  - P2: chart card (speed vs minutes from now): USUAL (past weeks) on "past traffic patterns", LIVE dot, machine-learning graphic on "machine learning", PREDICTED dashed line to the WHEN HE ARRIVES marker; then the faster route on real OSM roads (`osm_altroute.py` → `media/city_alt.json`, 3.06 km avoiding the jammed carriageway) with FASTER ROUTE · 26 MIN vs VIA THE JAM · 32 MIN, all ILLUSTRATIVE.
  - B1/B2: BERLIN · 2020 · RECREATION, a man pulling a handcart, phone counter to 99; the map version of the street turns red (TRAFFIC JAM); split screen ON THE MAP / ON THE STREET on "But there wasn't an actual jam!" with NO CARS!; credit "Based on Simon Weckert, 'Google Maps Hacks' (2020)".
  - E1: C5 footage (dissolve in).
  - E2: back to the map; zoom into the red road, which resolves into many slowly moving phone dots on "you know how it got there"; one turns blue, YOUR PHONE, and sends rings outward on "It can help other drivers too"; the closing line + CTA play over this moving scene.
- Edit: `edit/compose_full.py <lang>` (opening from compose_open2 + the sample4 question/lens + city4 + tail + C5), captions `edit/caps_full.py`, exports `edit/final.sh`, covers `edit/cover.py` (the city with the road turning red, no face, no Google UI). Music: `music/before_the_world_wakes.mp3`, in from the lens, ducked under the voice.
- Delivered Dec 7: EN 1:41 (100.5 s), TE 2:01 (121.2 s); −13.9 / −13.7 LUFS; qc_video: no black frames, no freezes, frame 1 68/255, no dropouts; check_exports PASS; check_copy PASS (one REVIEW: provisional limits). Loop seam not used (FMT-06 optional). Human visual checklist (QC-01): pending owner review.
