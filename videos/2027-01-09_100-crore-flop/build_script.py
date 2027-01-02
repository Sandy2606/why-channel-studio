import re,hashlib,os
# tag, telugu, english, on screen + sound
S=[
("THE POSTER",[
("curious","ఈ పోస్టర్ చూడండి. **వంద కోట్లు!** ఫ్యాన్స్... పండగ చేసుకుంటున్నారు.","Look at this poster. **A hundred crores!** The fans are celebrating.","Real theatre crowd and whistles. Our own invented poster, '₹100 CR', fills the frame. Readable with the sound off."),
("slightly serious","కానీ ఈ సినిమా కొన్న మనిషి మాత్రం... తల పట్టుకుని కూర్చున్నాడు. **ఎందుకు?**","But the man who bought this film... is sitting with his head in his hands. **Why?**","Crowd sound cuts dead. Quiet office, one table lamp, a man from behind (no face)."),
("conversational","తెలుసుకోవాలంటే... ఆ కుర్చీలో **మీరు** కూర్చోవాలి.","To find out... **you** have to sit in that chair.","Chair scrape. We move into his seat: the table is now in front of the viewer. This table stays for the whole film."),
]),
("YOU BUY THE FILM",[
("","సినిమా ఇంకా రిలీజ్ కాలేదు. రెండు తెలుగు రాష్ట్రాల్లో ఆడించే హక్కులు... మీరు కొన్నారు. **డెబ్బై కోట్లు!**","The film isn't out yet. You've bought the rights to run it in both Telugu states... for **seventy crores!**","A contract is stamped. '₹70 CR PAID' stays pinned at the corner of the table until the payoff. Map of AP and Telangana."),
("","రిలీజైంది. వసూళ్లు... వంద కోట్లు! అంటే... ముప్పై కోట్లు లాభం. కదా? ⏸","It releases. Collections... a hundred crores! So that's thirty crores profit. Right? ⏸","100 bundles land on the table, 1 bundle = ₹1 crore. Viewer decides in the pause."),
]),
("THE TABLE EMPTIES",[
("curious","అయితే... ఆ వంద కోట్లు మీ టేబుల్ మీదే ఉన్నాయి. తలుపు **ఎవరో కొడుతున్నారు.**","Okay. The hundred crores are on your table. And someone's **at the door.**","Three real knocks."),
("","గవర్నమెంట్! వంద రూపాయలు దాటిన ప్రతి టికెట్ మీద... పద్దెనిమిది శాతం జీఎస్టీ. దాదాపు **పదిహేను కట్టలు**... వెళ్లిపోయాయి.","The government! Every ticket above a hundred rupees carries eighteen percent GST. About **fifteen bundles**... gone.","A real ticket, GST line circled. 15 bundles slide off. Counter: 100 → 85."),
("conversational","పర్లేదు. ఇంకా ఎనభై ఐదు ఉన్నాయి... లాభమే! కానీ... మళ్ళీ తలుపు.","That's fine. Eighty-five left. Still a profit! But... the door again.","Same three knocks. The viewer now dreads them."),
("","థియేటర్! స్క్రీన్ వాళ్లది, ఏసీ వాళ్లది, కరెంట్ బిల్లు వాళ్లది. అద్దెగానో, వాటాగానో... ఇంకో **ఇరవై ఏడు కట్టలు!**","The theatre! Their screen, their AC, their power bill. As rent, or as a cut... another **twenty-seven bundles!**","Real projector, hall, ticket counter. 27 bundles go. Counter: 85 → 58."),
("slightly serious","ఇప్పుడు లెక్కపెట్టండి. మీకు మిగిలింది... **యాభై ఎనిమిది.** మీరు పెట్టింది... డెబ్బై! ⏸","Now count. What's left for you... **fifty-eight.** What you paid... seventy! ⏸","Silence. 58 on the table, 12 empty outlines beside it."),
("","పోస్టర్ మీద వంద కోట్లు. మీ జేబులో... **పన్నెండు కోట్ల నష్టం!**","A hundred crores on the poster. In your pocket... **a twelve crore loss!**","Same poster, same whistles, now heard from your silent room. Silent LIKE chip."),
("calm","పోస్టర్ మీద ఉండేది గ్రాస్... మనం టికెట్లకి పెట్టిన మొత్తం డబ్బు. మీ చేతికి వచ్చేది... **షేర్.** ఆట తేల్చేది... ఈ రెండోదే!","The poster shows the gross: everything we paid for tickets. What reaches your hand... is the **share.** And the second one decides the game!","GROSS 100 and SHARE 58 as two stacks."),
]),
("IT REALLY HAPPENED",[
("","ఇది కేవలం లెక్క కాదు. 2025లో... వార్ టూ. ప్రపంచమంతా కలిపి... **మూడొందల కోట్లకి పైనే** వసూలు చేసిందని అంచనా.","This isn't just arithmetic. 2025. War 2. Worldwide, it's estimated to have collected **more than three hundred crores.**","Real trailer and poster shots, credited. 'ESTIMATE · 2025'."),
("","తెలుగు హక్కులు అరవై ఎనిమిది కోట్లకి కొన్నానని... నాగవంశీ గారే చెప్పారు. తిరిగొచ్చిన షేర్? **ముప్పై ఐదు నుంచి నలభై కోట్లే!**","Producer Naga Vamsi said it himself: he bought the Telugu rights for sixty-eight crores. The share that came back? **Just thirty-five to forty!**","His own interview clip, if you can send it. 68 against 35–40 on the same table."),
("conversational","మరి ఆయన మునిగిపోయారా? లేదు! సినిమా తీసిన కంపెనీ... పద్దెనిమిది కోట్లు వెనక్కి ఇచ్చింది. ముందే అలా మాట్లాడుకున్నారు కాబట్టి... **బయటపడ్డారు.**","So did he go under? No! The company that made it gave back eighteen crores. They'd agreed on it beforehand... and that **saved him.**","18 bundles return to the table."),
]),
("THE TWIST",[
("curious","మరి... తక్కువ వసూలు చేసిన సినిమా, పెద్ద హిట్ అవ్వగలదా? **అయ్యింది!**","So can a film that collects less... be the bigger hit? **One was!**","The poster flips over."),
("","2026లో... ఇరుముడి. వసూళ్లు, వార్ టూ కంటే తక్కువే. కానీ తెలుగు హక్కులు... పదిహేను కోట్లే! ట్రేడ్ అంచనా ప్రకారం... ఐదు రోజుల్లోనే షేర్, **నలభై ఐదు కోట్లు!**","Then came Irumudi, in 2026. It collected less than War 2. But the Telugu rights cost... just fifteen crores! By trade estimates, the share in just five days... **forty-five crores!**","Worldwide totals side by side, about 240 against 300+. Then 15 bundles become 45. 'TRADE ESTIMATE · 2026'."),
("calm","అంటే... హిట్టా, ఫ్లాపా చెప్పేది... ఎంత వచ్చింది అని కాదు. **ఎంతకి కొన్నారు** అని!","So hit or flop isn't about how much came in. It's about **how much it was bought for!**","The pinned '₹70 CR PAID' note moves to the centre. Silent SHARE chip: 'Send this to the friend who argues about collections'."),
("slightly serious","ఇంతకీ ఆ పోస్టర్ నంబర్ అయినా నిజమేనా? హీరోల కోసం, ఫ్యాన్స్ కోసం... పెంచి వేస్తారని, నిర్మాత **దిల్ రాజు గారే** అన్నారు!","And is the number on that poster even real? Producer **Dil Raju himself** says they get inflated... for the heroes, and for the fans!","Headline card, Deccan Chronicle, June 27, 2026. The ₹100 on our poster flickers."),
]),
("YOUR TURN, AND THE LOOP",[
("conversational","చివరి లెక్క మీది. నలభై కోట్లకి కొన్నారు. పోస్టర్ మీద వంద కోట్లు. హిట్టా... ఫ్లాపా? **కామెంట్ చేయండి.**","The last one's yours. Bought for forty crores. The poster says a hundred. Hit... or flop? **Tell me in the comments.**","'PAID 40 · POSTER 100'. Answer, pinned in comments: about 58 back, so a hit."),
("curious","సంక్రాంతి సినిమాలు వచ్చేస్తున్నాయి. మీ ఫోన్‌కి కూడా ఒకటి వస్తుంది... అప్పుడు...","The Sankranti films are coming. Soon your phone will get one too. And when it does...","A phone lights up on the dark table. The poster on it grows to fill the frame: the first frame. Runs into 'Look at this poster'."),
]),
]
strip=lambda t:t.replace("**","").replace(" ⏸","")
n=0;te=[];en=[];body=""
for h,ls in S:
    body+=f"\n## {h.capitalize()}\n"
    for tag,t,e,v in ls:
        n+=1; te.append(f"{n}\t{strip(t)}"); en.append(f"{n}\t{strip(e)}")
        tg=f" [{tag}]" if tag else ""
        body+=f"\n**{n}.**{tg} {t}\n\n{e}\n\n*On screen:* {v}\n"
open("script_te_v1.txt","w").write("\n".join(te)+"\n"); open("script_en_v1.txt","w").write("\n".join(en)+"\n")
ct=sum(len(x.split("\t")[1]) for x in te); ce=sum(len(x.split("\t")[1]) for x in en)
print(n,"lines TE",ct,"EN",ce,"est credits TE",ct*1379/5449,"EN",ce*1211/2467)
head="""# ₹100 కోట్లు వచ్చినా... సినిమా ఫ్లాప్ ఎందుకు?

Script v1 for review. Why can a ₹100 crore film still be a flop? Telugu on Saturday, January 9; English on Sunday, January 10. Running time about 2:15.

## What needs your yes

- The script below, in both languages.
- Up to 2,500 ElevenLabs credits for both voices, one take each (estimate: about 2,300). Nothing else paid.

## Eight-point check

| Point | This film |
|---|---|
| First two seconds | A ₹100 crore poster and a roaring crowd, then sudden silence |
| One question | Why can a ₹100 crore film be a flop? |
| That's me | Anyone who has argued about collections |
| You take part | You buy the film, guess the profit, and judge the last one |
| New reward each step | The pile on your table shrinks with every knock |
| Requests | Like: silent, line 11. Subscribe or Follow: silent, small, between lines 15 and 16. Share: silent, line 18. Comment: spoken, line 20 |
| What you learn | Hit or flop depends on the price paid and the share, not the poster |
| Loop | The last line runs into the first, poster to poster |
"""
tail="""
## Look and sound

Real footage from the first frame: theatre crowds, projectors, ticket counters, a real table. The bundles are the one thing we follow. The crowd is loud outside and the room is quiet inside; the three knocks are the sound people will remember. No music under the count.

## Facts and sources

All checked January 2, 2027.

| Claim | Source and limits |
|---|---|
| GST is 18% above ₹100 and 5% at ₹100 or less | [Busy, October 2026](https://busy.in/gst-rates/movie-tickets/). On ₹100 crore of tickets above ₹100, GST is ₹15.25 crore |
| About 58 of every 100 reaches the buyer in the Telugu states | [Sacnilk](https://www.sacnilk.com/news/film-distribution-in-india-mg-commission-and-distributor-share-explained). Its working assumption, from three films between 55.4% and 60.5%. Shown as an estimate |
| The theatre's 27 | Our subtraction: 84.75 after GST, minus 58. Many single screens take fixed rent, so the real figure varies |
| The ₹70 crore film | Invented example, labelled on screen |
| War 2: bought for ₹68 crore, share ₹35–40 crore, ₹18 crore refunded | Naga Vamsi's own statement, in [Deccan Chronicle](https://www.deccanchronicle.com/tabloid/hyderabad-chronicle/yrf-compensates-telugu-distributors-for-war-2-losses-1926471) and [India.com](https://www.india.com/entertainment/naga-vamsi-breaks-his-silence-on-hrithik-roshan-jr-ntr-starrer-war-2-financial-loss-says-yash-raj-films-called-me-to-refund-rs-18-crore-8246000/). He also said he "hardly" lost anything, so the script never says he did |
| War 2 worldwide, above ₹300 crore | Estimates run from about ₹303 to ₹364 crore ([Wikipedia](https://en.wikipedia.org/wiki/War_2_(film))) |
| Irumudi: rights ₹15 crore, share ₹45 crore in five days | [Bollywood Hungama](https://www.bollywoodhungama.com/news/box-office-special-features/irumudi-box-office-economics-ap-telangana-delivers-stunning-rs-45-cr-distributor-share-against-rs-15-cr-rights-in-just-5-days-generates-rs-30-cr-above-theatrical-acquisition-price/). Trade estimate, not confirmed by the makers, and the weakest number here. The voice says it is an estimate |
| Irumudi collected less than War 2 | About ₹240 crore worldwide at closing ([M9](https://www.m9.news/movienews/irumudi-box-office-rs-240-crore-worldwide-run/)); other trackers say up to ₹252 crore. Both are below War 2's lowest estimate |
| Posters are inflated for heroes and fans | Dil Raju, in [Deccan Chronicle, June 27, 2026](https://www.deccanchronicle.com/entertainment/dil-raju-opens-up-about-numbers-game-ballooning-budgets-1966632) |

The sums leave out the buyer's own publicity costs, which would make the loss bigger. No hero is named, to keep fan wars out of the comments.
"""
d=head+body+tail
open("Script_v1_review.md","w").write(d)
p=os.path.abspath("Script_v1_review.md"); print(len(d),"sha256:"+hashlib.sha256(d.encode()).hexdigest()+":"+p)
