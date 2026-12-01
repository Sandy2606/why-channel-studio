# Production brief: What happens in the 2 seconds after you scan a UPI QR? (standalone Short, Mon Dec 7, 2026)

- Rules revision: why-channel-studio main @ adca3f4
- Plan: plans/2026-12_connected_curiosity.md (Monday · Hidden systems). Topic agreed Dec 1 ("one by one": UPI first, then Maps traffic, then the flush).
- Format: standalone Short, EN + TE, YT + IG (FMT-09). Technique per scene (DIR-14): AI footage follows Ravi (ST-14, recurring character); the WHY? engine shows the hidden journey of the payment; the Reveal Lens joins them.
- Status: SCRIPT v1 for approval. Nothing generated.
- Lessons applied from the elevator review: the hidden world is a network of messages and banks, not machines or people, so it plays to the engine's strengths (clean graphics, light, data) instead of primitive human or mechanical models; every label is width-checked against the mobile safe area in both languages before rendering; any reused earlier shot carries a REPLAY tag; graphics over footage are timed to the footage; TE captions and labels get a word-level sync check before delivery.

## Story
- Question: Ravi pays ₹15 for chai and the stall's speaker says "received" two seconds later. What happened in those two seconds?
- Journey (one payment, in order): scan → PIN locked on the phone → app's bank → the central UPI switch (NPCI) → find the seller's bank from the QR → Ravi's bank checks the PIN and balance and takes ₹15 → the seller's bank adds ₹15 → confirmations → phone and speaker say done → twist: the banks haven't paid each other yet → they settle up later, in batches, at the Reserve Bank → scale (hundreds of millions a day).
- Payoff: "To Ravi, it's one cup of chai. To the system, it's one of millions of perfectly timed messages."
- Recurring subject: Ravi (same face, light-blue shirt, navy backpack, lanyard), now at a roadside chai stall after work.

## Script v1: English + audiovisual plan
1. Ravi scans a QR code to pay fifteen rupees for chai. Two seconds later, the stall's speaker says, "Received fifteen rupees." What happened in those two seconds?
   - Clip A (AI): Ravi at a busy roadside chai stall in the evening, phone up, scans the printed QR on the counter (first 2 s), taps, types a PIN (screen not legible, no app logos), green tick. Engine overlay: a timer starts at 0.00 s on the scan. Why: the person, an action everyone knows, the question.
2. When Ravi types his PIN, it's encrypted right on his phone, so only his bank can read it.
   - Reveal Lens into the phone → engine: the PIN digits become a locked capsule (padlock), labelled ONLY RAVI'S BANK CAN OPEN THIS. Why: the first hidden step, and a trust question viewers have.
3. The request goes to the app's bank, then to one central switch run by NPCI, the National Payments Corporation of India.
   - Engine (3D network): the capsule leaves the phone as a light pulse, through the app's bank, into a large central hub labelled UPI SWITCH · NPCI. Why: the hidden middle that connects every bank.
4. The QR code holds the stall's UPI ID, so the system can find the seller's bank account.
   - Engine: the QR "unfolds" into a UPI ID card (generic, e.g. chaistall@bank, invented); a lookup beam finds SELLER'S BANK among many bank towers. Why: what the QR actually contains.
5. Then the switch asks Ravi's bank: is the PIN right, is there enough money? His bank checks, and takes fifteen rupees out.
   - Engine: the pulse reaches RAVI'S BANK, the padlock opens (PIN ✓), BALANCE ✓, the account number ticks down by ₹15. Why: who really checks, and the debit.
6. Next, the seller's bank is told to add fifteen rupees to his account.
   - Engine: pulse to SELLER'S BANK, his account ticks up ₹15. Why: the credit.
7. Both banks report back, and Ravi's phone and the stall's speaker both say done.
   - Engine: two return pulses converge on the hub, then split to Ravi's phone and the stall's speaker; the timer stops near 2 s (labelled ILLUSTRATIVE TIMING) → Reveal Lens out → Clip B (AI): the speaker by the counter (we add the announcement sound), the seller hands Ravi his chai. Why: closing the loop the viewer saw.
8. But here's the surprise: the banks haven't actually paid each other yet. Ravi's bank now owes the seller's bank fifteen rupees.
   - Engine over a freeze of clip B (REPLAY-style tag not needed; it's a pause): an IOU slip "RAVI'S BANK → SELLER'S BANK · ₹15" floats between the two towers. Why: the twist most people don't know.
9. Several times a day, NPCI adds up millions of these IOUs, and the banks settle the difference through their accounts at the Reserve Bank of India.
   - Engine: thousands of IOU slips stream in and collapse into a few net arrows; the arrows land on accounts inside a building labelled RESERVE BANK OF INDIA · SETTLEMENT ACCOUNTS (generic, no RBI logo). Labelled SIMPLIFIED. Why: how the money really moves.
10. In October, UPI handled about 822 million payments a day. To Ravi, it's one cup of chai. To the system, it's one of millions of perfectly timed messages.
   - Engine: zoom out from one pulse to a map of India lit with pulses, counter "≈ 9,500 / SECOND"; back to clip B: Ravi sips, walks on into the evening street. Closing line + CTA over the moving shot. Why: scale, then back to the human payoff.
Closing: voice library (EN-YT / EN-IG), 0 credits.

## Script v1: Telugu
1. రవి పదిహేను రూపాయల చాయ్‌కి QR స్కాన్ చేశాడు. రెండు సెకన్లలో షాప్ స్పీకర్ "పదిహేను రూపాయలు అందాయి" అంది. ఆ రెండు సెకన్లలో ఏం జరిగింది?
2. రవి PIN టైప్ చేయగానే, అది ఫోన్‌లోనే ఎన్‌క్రిప్ట్ అవుతుంది. దాన్ని చదవగలిగేది రవి బ్యాంక్ ఒక్కటే.
3. రిక్వెస్ట్ ముందు యాప్ బ్యాంక్‌కి, అక్కడి నుంచి NPCI నడిపే ఒక సెంట్రల్ స్విచ్‌కి వెళ్తుంది.
4. QR లో షాప్ UPI ID ఉంటుంది. దానితో చాయ్‌వాలా బ్యాంక్ అకౌంట్‌ని సిస్టమ్ కనిపెడుతుంది.
5. తర్వాత స్విచ్ రవి బ్యాంక్‌ని అడుగుతుంది: PIN కరెక్టేనా, డబ్బులున్నాయా? బ్యాంక్ చెక్ చేసి, పదిహేను రూపాయలు తీసేస్తుంది.
6. తర్వాత చాయ్‌వాలా బ్యాంక్, అతని అకౌంట్‌లో పదిహేను రూపాయలు వేస్తుంది.
7. రెండు బ్యాంకులూ ఓకే అంటాయి. రవి ఫోన్, షాప్ స్పీకర్ రెండూ "డన్" అంటాయి.
8. కానీ ట్విస్ట్ ఏంటంటే, ఆ రెండు బ్యాంకులూ ఇంకా ఒకదానికొకటి డబ్బులు కట్టలేదు. రవి బ్యాంక్, చాయ్‌వాలా బ్యాంక్‌కి పదిహేను రూపాయలు బాకీ.
9. రోజుకి కొన్నిసార్లు NPCI ఇలాంటి కోట్ల బాకీలని కలిపి లెక్కేస్తుంది. ఆ తేడాని బ్యాంకులు రిజర్వ్ బ్యాంక్‌లోని తమ అకౌంట్ల ద్వారా సెటిల్ చేసుకుంటాయి.
10. అక్టోబర్‌లో UPI ద్వారా రోజుకి దాదాపు 82 కోట్ల పేమెంట్లు జరిగాయి. రవికి అది ఒక కప్పు చాయ్. సిస్టమ్‌కి మాత్రం, కోట్ల మెసేజ్‌లలో సరిగ్గా టైమ్ అయిన ఒక్కటి.
Closing: voice library (TE-YT / TE-IG), 0 credits.

## Duration (measured rates: EN 2.93 words/s, TE 12.3 chars/s; 0.3 s gaps; closing included)
EN about 80 s, TE about 100 s, closing included (targets as the elevator: EN 75–90, TE 90–105). The "≈ 9,500 a second" figure is shown on screen, not spoken.

## Facts and sources (RS-01)
| Claim | Source |
|---|---|
| UPI processed 25.47 billion transactions in October 2026, an average of 822 million a day (≈ 9,500 a second) and over ₹1 lakh crore a day | NPCI data as reported by Entrepreneur India, Nov 3, 2026: https://india.entrepreneur.com/business-news/upi-hits-record-25-47-bn-transactions-in-october-daily-value-crosses-inr-1-l-cr · NewsBytes, Nov 1, 2026. The NPCI statistics page blocks automated reading; check it in a browser before publishing (npci.org.in → UPI → Product statistics). |
| The UPI PIN is encrypted on the device; only the customer's own bank can verify it. Apps must not store the UPI PIN | PCI SSC Asia-Pacific presentation on UPI security (NPCI flow): https://www.pcisecuritystandards.org/apcm_wed_08_kulkarni_final/ · NPCI circular OC 32/2017-18: https://www.npci.org.in/PDF/npci/upi/circular/2017/UPI%20Circular%20no%2032_Multi-Bank%20Approach_15th%20Sept.pdf |
| QR payment flow: app (third-party app) → its sponsor PSP bank → NPCI UPI switch → payee side maps the UPI ID to the account → payer's (remitter) bank checks and debits → beneficiary bank credits → confirmations back | PCI SSC presentation (above); PhonePe PG, "What is UPI switch": https://business.phonepe.com/articles/what-is-upi-switch-benefits-for-businesses-explained |
| Interbank settlement happens later: NPCI, as settlement agency, nets each bank's positions and debits/credits the members' settlement accounts at RBI | NPCI, "UPI Settlement Process": https://www.npci.org.in/PDF/npci/others/UPI-Settlement-Process.pdf |
| Settlement runs in cycles during the day (4 cycles from Dec 2016; cut-over times changed since) | NPCI circular OC 65 (2019): https://www.npci.org.in/PDF/npci/upi/circular/2019/UPI%20OC%2065.pdf (the script says "several times a day", not a number) |
Wording guards: "two seconds" is the story moment in the footage, not a claimed system average (on screen: ILLUSTRATIVE TIMING); no bank, app, soundbox or NPCI logos; the UPI ID on screen is invented.

## Credits (estimate)
| Item | Made by | Credits |
|---|---|---|
| EN + TE voices, 10 lines each, 1 take | ElevenLabs (your clones) | ≈ 2,800 |
| Ravi at the chai stall: one consistent edit of his reference still (stays inside the ElevenLabs flow) | ElevenLabs image | ≈ 433 |
| Clip A: Ravi scans the QR, types the PIN, green tick (15 s) | MiniMax H3 | ≈ 5,450 |
| Clip B: the seller hands him the chai, Ravi sips and walks on (15 s) | MiniMax H3 | ≈ 5,450 |
| Engine sequences, music, SFX, closing lines | code + libraries | 0 |
| **Total** | | **≈ 14,150** (proposed maximum 16,000) |

## After approval (WF-01)
Voices → scene sheet with styles → previews (opening in EN and TE, plus the settlement twist) → full render, QC, covers, post copy.
