# Single source for the Kailasa script: writes plain scripts, timing and the doc sections.
import hashlib,os
# id, tag, TE, EN, visual, sound, hold seconds after the line
L=[
(1,"calm","ఈ గుడిని **కట్టలేదు**... కొండలోంచి **బయటకు తీశారు!**","This temple wasn't **built**. It was **carved out** of a mountain!","Frame 1: bare black hilltop, chisel raised. One blow, the rock breaks away and the tip of a carved spire is underneath. It reads with the sound off.","One real chisel strike, rock falling",.2),
(2,"warm","అది కూడా పునాది నుంచి కాదు. **శిఖరం** నుంచి!","And they didn't start at the bottom. They started at the **top!**","Fast pull back: the small spire tip sits on a huge uncut hill. Snap to real footage of the finished temple from above.","Wind opens up, low hit on the real shot",.3),
(3,"curious","మీ ఊరి గుడికి ముందు పునాది వేశారు, చివర్లో శిఖరం పెట్టారు. మరి ఎల్లోరాలో ఈ కైలాస ఆలయాన్ని... **తలకిందులుగా** ఎందుకు మొదలుపెట్టారు?","Your town's temple began with a foundation. The spire came last. So why did Ellora's Kailasa temple begin **upside down?**","A familiar village temple rises block by block. The picture flips over and becomes the Ellora cliff. Short India map locator (official outline) to Ellora.","Stone blocks landing, then the whole sound reverses",.3),
(4,"warm","పదండి, దాదాపు పన్నెండు వందల యాభై ఏళ్లు వెనక్కి వెళ్దాం. రాష్ట్రకూట రాజు కృష్ణుడి కాలం. ఎదురుగా కొండ. ఉలి మీ చేతిలో. ఈ గుడికి ప్రధాన శిల్పి... **మీరే!**","Let's go back about twelve hundred and fifty years, to King Krishna the First. In front of you, a hill. In your hand, a chisel. The master sculptor is... **you!**","First-person view from here on: your hands, the chisel with its amber edge, the cliff in front. Label: RECREATION.","City air fades into wind, birds and distant masons",.4),
(5,"curious","మొదటి దెబ్బ ఎక్కడ వేస్తారు? కిందా... **పైనా?**","Where does your first blow land? The bottom... or the **top?**","DECISION 1. Your view tilts from the foot of the cliff to the top. Two amber marks pulse. Nothing else moves.","Everything drops out except your breathing",1.5),
(6,"conversational","కింద నుంచి మొదలుపెడదాం. స్తంభాలు బాగానే వచ్చాయి! కానీ శిఖరం దాదాపు వంద అడుగుల పైన. అక్కడికి ఎలా **ఎక్కుతారు?**","Let's try the bottom. The pillars look great! But the spire is about a hundred feet up. How will you **reach** it?","The pillars appear in quick cuts. You look up: a ten-storey apartment outline fades in beside the cliff for scale. Label: WHAT IF.","Quick chisel rhythm, stops dead as you look up",.2),
(7,"slightly serious","ఎక్కినా... పైన కొట్టే ప్రతి రాయీ, కింద మీరు చెక్కిన స్తంభాల మీదే **పడుతుంది!**","And every rock you break up there falls on the pillars you **just finished!**","A boulder drops past the camera and smashes the pillars you were proud of. Dust fills the frame.","Rock tumbling, heavy crash, silence",.6),
(8,"warm","సరే, పైకి ఎక్కుదాం. ఇప్పుడు మీరు నిలబడిన కొండే మీకు **నేల**. కొంచెం చెక్కండి, కొంచెం కిందకి దిగండి. పెద్ద పరంజా అక్కర్లేదు!","So, up we go. Now the hill itself is your **floor**. Carve a little, step down a little. No giant scaffolding!","The dust clears and you are on top, looking down. The ground sinks one level at a time under your feet. Depth marker starts at 0 FT.","Footsteps on stone, chisel rhythm returns",.2),
(9,"conversational","ముందు మన రాయిని కొండ నుంచి విడదీద్దాం. మూడు వైపులా లోతుగా తవ్వితే... మధ్యలో ఒక పెద్ద **రాతి దీవి** మిగిలింది!","First, free your rock from the hill. Cut deep trenches on three sides... and a giant **island of stone** is left standing!","View from above: three trenches cut in, one, two, three, each on a beat. The island stands alone.","Three heavy cuts, one per trench",.3),
(10,"calm","ఇప్పుడు ఉలి పెట్టండి... అదిగో, **శిఖరం!** పైన గుడి. కింద ఇంకా కొండే.","Now, place your chisel. There it is... the **spire!** Temple above. Still a mountain below.","THE IMAGE OF THE FILM: finished carved spire on top, raw rock below, in one frame. Slow half orbit. Match cut to the real spire.","Chisel taps become music for the first time",.7),
(11,"conversational","కిందకి దిగుతున్నాం. మధ్యలో ఈ రాయి అడ్డంగా ఉంది. **కొట్టేద్దామా?**","Going down. This slab of rock is in the way. Shall we **knock it out?**","DECISION 2. A plain slab between two blocks fills the frame. Your chisel rises over it and waits.","Rhythm speeds up, then holds",1.4),
(12,"conversational","**ఆగండి!** అది అడ్డం కాదు... **వంతెన!** నంది మండపం నుంచి గుడిలోకి వెళ్లే దారి అదే.","**Stop!** That's not in the way. That's a **bridge!** It joins Nandi's pavilion to the temple.","The chisel freezes a finger's width away. The same slab turns into the carved bridge. Match cut to the real rock bridge.","Sharp stop, one held note",.2),
(121,"warm","మీ ఉలిని ఆపేశారా? అయితే ఒక **లైక్** కొట్టండి!","Did you stop in time? Then hit **like!**","People cross the bridge you saved. Small like icon taps once.","One soft tick",.2),
(13,"slightly serious","ఇక్కడే అసలు కష్టం. కట్టే గుడిలో రాయి పాడైతే, ఇంకోటి పెట్టొచ్చు. ఇక్కడ... కొట్టేసిన రాయి **తిరిగి రాదు.**","Here's the hard part. When you build, you can swap a bad stone. Here, the rock you cut **never comes back.**","Left to right: a mason swaps a cracked block. Then your view: a chip falls into the trench, and you watch it all the way down.","The chip's fall, long, then a tiny click",.5),
(14,"calm","అంటే పైన శిఖరం చెక్కేటప్పుడే... కింద వంతెన ఎక్కడ, స్తంభాలు ఎక్కడ, ఏనుగులు ఎక్కడ... అన్నీ **ముందే** తెలిసుండాలి.","So while carving the spire, you must **already know** where the bridge goes, the pillars, the elephants.","THE REVELATION: the solid rock turns to glass and the whole temple glows amber inside it, waiting. Bridge, pillars and elephants light up on their words. Label: MAIN TEMPLE PLANNED AS ONE DESIGN · M. K. DHAVALIKAR.","Music opens wide, a soft tone on each word",.6),
(15,"warm","ఇంకా కిందకి... **ఏనుగులు!** గుడి మొత్తాన్ని ఇవే మోస్తున్నట్టు లేవూ?","Further down... **elephants!** Don't they look like they're carrying the whole temple?","Rock falls away and one stone eye looks at you, then a trunk, then the full row. Match cut to the real elephants.","Rock slide, a distant elephant under it",.3),
(151,"conversational","ఎల్లోరాకి మీరు ఎవరితో వెళ్తారు? ఇది వాళ్లకి **పంపండి.**","Who would you go to Ellora with? **Send** them this.","Real visitors walking beside the elephants today. Small share icon.","Visitors' murmur, today",.2),
(16,"curious","ఇంతకీ ఎంత రాయి తీశామో తెలుసా? ఒక పరిశోధకుడి అంచనా ప్రకారం... ఆ కందకాల్లోంచి తీసిన రాయితోనే, పది టన్నుల లారీలు **పది వేలకు పైనే** నిండుతాయి!","And how much rock did we remove? Going by one archaeologist's estimate, the trenches alone would fill **more than ten thousand** ten-tonne trucks!","Rock pours into one truck. Pull back: the line of trucks runs out to the horizon. Label: 15–20 LAKH CUBIC FEET · ESTIMATE, M. K. DHAVALIKAR · TRUCKS: OUR CALCULATION.","One truck, then a growing convoy",.4),
(17,"calm","చివరి దెబ్బ... ఉలి **నేలని** తాకింది. ఇప్పుడు మొదటిసారి... తలెత్తి **పైకి** చూడండి.","The last blow... your chisel touches the **ground**. Now, for the first time... look **up.**","Depth marker reaches 107 FT. You are at the bottom for the first time. Slow tilt up the whole temple, model into real footage.","The rhythm we have heard all film stops. Two seconds of silence, then the music",2.0),
(18,"warm","పై నుంచి ఎందుకు మొదలుపెట్టారో ఇప్పుడు అర్థమైంది కదా? కొండే **నిచ్చెన** అయ్యింది. ఆ కొండే... **గుడి** అయ్యింది.","Now you know why they started at the top. The mountain was their **ladder**. And then... the mountain became the **temple.**","The descent replays in reverse in three seconds: ground to hilltop. The hill and the temple swap in one shot.","Chisel taps run backwards, resolve on 'temple'",.6),
(19,"calm","దాదాపు పన్నెండు వందల ఏళ్ల నాటి ఒక రాగి శాసనం ఏమంటుందంటే... పని పూర్తయ్యాక, ఆ శిల్పే ఆశ్చర్యపోయాడట. ఆహా! దీన్ని **నేనెలా చేశాను?** అని.","A copper plate, about twelve hundred years old, says even the architect was stunned by his own work. \"Oh, how was it that **I** built it!\"","The copper plate, lit by one lamp; the line glows as it is spoken. Then your own dusty hands, with the temple behind them.","Lamp, metal ring, near silence",.9),
(20,"warm","ఎలా చేశారా అని మీరు ఆశ్చర్యపోయిన గుడి ఏది? పేరు **కామెంట్** చేయండి. తర్వాతి కథ దానిదే కావచ్చు.","Which temple makes you wonder, how did they do that? **Comment** its name. Our next story could be that one.","Camera rises from your hands, up the temple wall, towards the rim of the cliff.","Wind returns",.3),
(21,"curious","మీ ఊరి గుడిని కట్టారు. కానీ...","Your town's temple was built. But...","Over the rim to the bare hilltop. Chisel raised: exactly frame 1.","Breath in, cut on the strike of line 1",0),
]
def pl(s): return s.replace('**','')
rate={'te':13.9,'en':16.2}
def timing(k):
    t=0;o=[]
    for r in L:
        x=pl(r[2 if k=='te' else 3]);d=len(x)/rate[k];o.append((r[0],t,t+d));t+=d+.18+r[6]
    return o,t
T={k:timing(k) for k in rate}
ver='v1'
for k,i in (('te',2),('en',3)):
    open(f'script_{k}_{ver}.txt','w').write('\n'.join(f'{r[0]}\t{pl(r[i])}' for r in L)+'\n')
m=lambda s:f'{int(s//60)}:{int(s%60):02d}'
def cr(k): return sum(len(pl(r[2 if k=="te" else 3])) for r in L)
for k in rate: print(k,cr(k),'chars',m(T[k][1]),'credits',round(cr(k)*.53)); print([ (a,m(b)) for a,b,c in T[k][0]])
num={121:'12b',151:'15b'}
n=lambda x:num.get(x,str(x))
te="## Telugu script\n\nEstimated length "+m(T['te'][1])+". ⏸ shows the seconds held after the line. **Bold** words carry the stress.\n\n"
en="## English script\n\nEstimated length "+m(T['en'][1])+". Pictures and sounds are the same as in the Telugu version, timed to the English voice.\n\n"
for r,a,b in zip(L,T['te'][0],T['en'][0]):
    h=f" ⏸ {r[6]:.1f} s" if r[6]>=.9 else ''
    te+=f"**{n(r[0])} · {m(a[1])} · [{r[1]}]** {r[2]}{h}\n\n- *On screen:* {r[4]}\n- *Sound:* {r[5]}\n\n"
    en+=f"**{n(r[0])} · {m(b[1])} · [{r[1]}]** {r[3]}{h}\n\n"
open('doc_te.md','w').write(te);open('doc_en.md','w').write(en)
