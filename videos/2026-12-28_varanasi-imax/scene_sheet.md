# Scene sheet: Varanasi IMAX Short (v1, for script v3 with the 21 Dec corrections)

Runtime (estimated, voice not generated): TE about 2:40 at our measured pace (309 words), EN about 2:26 (431 words). Styles are agreed before render (→ DIR-01). Script files: `script_te_v3.txt`, `script_en_v3.txt`.

**One world, one style.** Every picture comes from our own C++ cinema renderer (`world/`, Embree + OIDN on CPU, zero credits): the auditorium, the battlefield, the film set and the Hyderabad recreation. Code graphics sit on top for labels, frame guides and counters. I considered the nine library styles (Maths Diagram for the 67% count, 3D Explainer for the ratios) and the lab's `cpp-3d-styles`. I kept the ratio demonstration inside the world, on the director's monitor, because the point of the film is one continuous camera from the seat, through the screen, onto the set. The CTA card is the existing `pipeline/style_v2/cta_card.py` (BR-09).

| # | Line (EN) | On screen: action, relationship, cause → effect | Style | HOLD? purpose | Assets | SFX (→ SD-02) | Music |
|---|---|---|---|---|---|---|---|
| 0–2 s | (frame 1) | Key still **A1**. A dark premium auditorium; the giant screen in a 2.2 band; వారణాసి in molten gold, మహేష్ బాబు × ఎస్.ఎస్. రాజమౌళి in electric blue; star ceiling, blue riser LEDs, gold sill. The band's edges start opening within 3 s | C++ world + crisp re-projected title card | no | title card (our lettering), ghats drawing (ours) | low cinema boom, room tone | trailer bed starts |
| 1 | What did S.S. Rajamouli ask IMAX… | Camera glides down the aisle between rows (framing change 1); heads in silhouette | C++ world | no | | crowd murmur | bed |
| 2 | He told TheWrap… | Cut to a low side angle; small label THEWRAP · FEB 2026 (TE: TheWrap · ఫిబ్రవరి 2026); house lights dim one step (lighting change) | C++ world + label | no | | soft tick on the label | bed |
| 3 | IMAX told him… never notices | The band widens quietly; nobody reacts | C++ world | no | | projector hum | bed thins |
| 4 | "Why should we make it unnoticeable?…" | Key still **A2**: on "గమనించేలా" the frame slams to full height; light floods the seats; heads tilt back (low off-axis angle under the towering screen) | C++ world + crisp title card | no | | trailer hit + crowd gasp | first hit |
| 5 | Watch what a frame change can do… | Screen drops to a thin band; camera pushes into it (enters the picture) | C++ world | no | | whoosh | riser |
| 6 | Thousands of soldiers on one side… one man | Key still **B1**: the 2.39 band. The king alone on a crag; the enemy's dark armour and crimson banners across the plain. Label: మన ఉదాహరణ · వారణాసి సీన్ కాదు | C++ world (battle) | no | | wind, slow heartbeat | drone |
| 7 | How can one man take on all of them? | Slow push-in that **stops before line 8 starts** | C++ world | no | | wind rises | drone |
| 8 | …who is he signalling? | Camera locked. Sword up, 0.5 s silence, then the frame opens down and up: key still **B2**, his army on the hillside below, golden banners, bronze. 2 s with no voice | C++ world (same render camera) | HOLD 2 s: the reveal must land | | war cry of thousands, drums | big hit |
| 9 | A second ago you felt sorry for him. Now? | Hold on B2 | C++ world | HOLD: let it sink in | | war cry tail | sustain |
| 10 | The camera didn't move… outside the frame | Faint dashed lines mark the old band edges, then fade | C++ world + guide lines | no | | soft chime on the lines | drop |
| 11 | Let's step onto the set… director | One continuous move back out through the screen over the seats and onto the set: key still **C1**. Label: ఉదాహరణ సెట్ | C++ world (theatre + set) | no | set render (ours) | whoosh, set ambience | lighter cue |
| 12 | In one version… hidden until the sword goes up | On the monitor: version A (army visible from the start, sword up, nothing changes), then version B (the reveal) | C++ world (monitor) | no | | click on each version | light |
| 13 | Same scene. Which version gave you goosebumps? | A and B freeze side by side; 1 s pause | C++ world + labels A/B | HOLD 1 s: the viewer decides | | | pause |
| 14 | The width… compared with its height… aspect ratio | Width and height arrows on the monitor picture | code graphics on the monitor | no | | | light |
| 15 | 2.39 … 1.90 … 1.43 | Key still **C2**: three guides light one by one, same width, same king size | C++ world + true-width guides | no | | tick per guide | light |
| 16 | …about 67% more picture | +67% counts up; label ఒకే వెడల్పు · మా డెమో | code graphics | no | | counter ticks | light |
| 17 | IMAX even released the Varanasi trailer in 1.43… | Card: వారణాసి IMAX ట్రైలర్ · 1.43 (IMAX YouTube). Silent share cue | code graphics | no | | | light |
| 18 | Can't any film be remastered…? It can… | The 2.39 band on the monitor gets cleaner and brighter | C++ world (monitor) | no | | | light |
| 19 | But if that army was never filmed… VFX | The strips above and below stay empty: no army appears | C++ world (monitor) | no | | low thud | light |
| 20 | Filmed for IMAX plans the bigger frame before shooting | The crane camera's viewfinder with the tall guides | C++ world (set) | no | | | light |
| 21 | Sinners… | Our own frame shape: guitarist silhouette under bulbs, light figures gather, band opens. Label: సిన్నర్స్ · ఫ్రేమ్ షేప్ మాత్రమే | C++ world (new small scene) | no | | guitar-like pluck (our own) | groove |
| 22 | Dune: Part Three… | Our own: a face in silhouette in a 2.20 band, then empty dunes as the frame opens (2.20 and 1.43 as labels only). Silent subscribe/follow card over the cut | C++ world (new small scene) + CTA card | no | | wind, deep swell | swell |
| 23 | Can changing the shape of a picture make a theatre erupt? | Night aerial move over a huge crowd towards the wall | C++ world (event) | no | | crowd swell | build |
| 24 | Hyderabad launch… about 100 ft… band… whole screen | Key still **D1**: open-air venue, LED wall about 130 × 100 ft, Varanasi replicas either side, tens of thousands, phone lights, fireworks; the picture starts as a band and fills the wall. Label: ఉదాహరణ చిత్రం · హైదరాబాద్ లాంచ్ | C++ world (event) | no | ghats drawing (ours) on the wall, not the film's teaser | | build |
| 25 | The crowd roared | Roar, phone lights rise. Silent like cue at the frame edge | C++ world | HOLD 1 s | | big crowd roar | peak 2 |
| 26 | He said that reaction proved his theory | Hold on the wall | C++ world | no | | | settle |
| 27 | Remember Shivudu… Bheem… we rose from our seats | Back in our theatre: the seated audience **leans forward in anticipation** in silhouette as the music swells (they do not stand yet; they rise only in line 28, with the army). No film images | C++ world | no | | | rise |
| 28 | Imagine Mahesh Babu… the frame opens up like this | Key still **D2**, new direction: from inside the auditorium we see **our** king on the screen in the band; at the musical peak he raises the sword, the frame opens, his army raises weapons, the audience rises at the same instant, gold light floods the room, and the camera pulls back to show both crowds. Label: ఊహ మాత్రమే · మన ఉదాహరణ. 2 s with no voice | C++ world (theatre with the battlefield on screen) | HOLD 2 s: the emotional payoff | B2 render on screen | war cry + audience roar together | final peak |
| 29 | Which scene? Only when the film comes out | Slow drift across the lit audience | C++ world | no | | | tail |
| 30 | Which Rajamouli scene deserved this technique?… | Comment card slides in from the side | code graphics | no | | | tail |
| 31 | And it all began… with one question | Camera settles on the screen as the title forms; the last frame is the frame just before frame 1 | C++ world | no | | boom swell into the loop | loops |

**Telugu:** the same shots with Telugu on-screen text (BR-06). Key stills are rendered in Telugu. The English film uses the English title card (VARANASI, MAHESH BABU × S.S. RAJAMOULI) and English labels.

## Locks for the reveal (lines 6–10)
- B1 and B2 come from **one render camera**: B1 is the 2.39 crop of the same 1.43 frame, so camera position, focal length, perspective and the king's size are identical by construction.
- The push-in of line 7 ends before line 8. During the expansion nothing moves except the frame edges, the sword and then the army.
- Terrain is built for the strip the taller frame adds: a steep hillside below the king's crag, falling faster than the band's lower edge, so his army stands in exactly the region only 1.43 can see.
- **Hidden-army check:** every soldier, spear tip and banner is tested against the band edge before it is placed. A render without the army differs from B1 in only 6 band pixels (faint bounce light on a helmet and the rock): no figure, tip, flag or shadow enters the band.
- **Identities:** enemy = near-black armour, dark crimson banners, facing us. King's army = bronze armour, golden banners matching the king's golden cape and bronze-gold armour, facing the enemy.

## Sounds to request (SD-04: topic-specific extras for `sfx/`)
War cry of thousands; a full cinema crowd cheer/roar; open-air stadium roar; sword raised (metal ring); war drums; wind on a ridge; projector/room hum; fireworks bursts. No film music or film clips anywhere (Content ID).

**Previews needed (WF-02):** lines 6–10 (the reveal timing, and that the band change reads on a phone) and line 28 (the two-crowd payoff). Both after the key stills are approved.
**Whole-film review:** risk of a dead middle in lines 14–20 (technical). Each line there has its own picture change on the monitor; keep them short. The subscribe card sits on the 22→23 cut, not on a payoff.

## Key stills, 21 Dec (zero credits)
Files: `stills/A1.png … D2.png`, `stills/B1_vs_B2.png`, `stills/all_eight_sheet.png`. Each renders in 10–30 s at 1080 × 1920 on our two cores.

| Still | Works | Looks artificial | Needs |
|---|---|---|---|
| A1 | Names and title readable at phone size; reads as cinema at once; gold and blue accents | Lower half is dark seat backs; title glow slightly heavy | Lift the room a little; trim glow; more visible audience edge light |
| A2 | Real drama: the full-height screen towers at a low angle; star ceiling | "Light floods the seats" is barely visible; audience lost in the dark | A brighter flood pass on seats and faces; or a reverse cut to lit faces |
| B1 | Clean, cinematic, lonely king; the band contains no trace of the army (verified) | Enemy blocks read as dark hedges; crimson banners too small to register; hazy flat sky | Closer enemy, bigger crimson banners, more contrast in the grade |
| B2 | The reveal works: same camera, the army appears only in the new strip, golden banners | Soldiers are low-poly; the strip is short (about 210 px), so it reads as a dense crowd, not individuals; banners form one line | Vary banner heights more; dust between ranks; a stronger rim light on bronze |
| C1 | Theatre edges plus the set picture inside the screen | Weakest still: the set looks like a basic 3D scene; the prop rock is blotchy; the theatre context is thin | Rebuild the set lighting and prop; frame the screen edge so the "through the screen" move reads |
| C2 | Clear: the monitor shows the true-width guides (2.39, 1.90, 1.43) with the king the same size | Guide labels small; a black crane box intrudes near the label | Bigger guide labels; reframe |
| D1 | Strong: the wall's scale against the crowd, replicas either side, phone lights, fireworks | Replica buildings are blocky; the crowd is a dark mass | More architectural detail on the replicas; rim light on the crowd |
| D2 | The two-crowd idea reads: raised arms silhouetted against our king on screen | Raised arms are stiff sticks; the room is not yet flooded with gold; foreground seat backs heavy | Better arm poses, gold spill on walls and faces, haze glow from the screen |
