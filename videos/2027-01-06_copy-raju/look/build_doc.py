import hashlib
rd=lambda l:[x.rstrip('\n').split('\t')[1] for x in open(f'script_{l}_v1.txt',encoding='utf8') if '\t' in x]
te,en=rd('te'),rd('en')
V=[("Night shop, one bulb. Uncle lifts the note, bends it left, then right. **The clue is here: its thread stays green.**","bulb hum, crisp note snap"),
("The note flies at us, turns over and becomes blank paper on your table. Your hand comes in.","paper flip, chair pull"),
("Each thing lands on the note as it is named. Camera swings through the window: Copy Raju grins behind his machine.","stamp thuds; Raju's sly bassoon tune starts"),
("Scan light sweeps the whole screen. Two identical notes shuffle like cards. Half-second pause for you to guess.","scanner sweep, card shuffle"),
("Raju's scan light becomes a torch. Everything it touches gets copied. One dark corner stays safe.","music drops to a tick"),
("Dive inside the paper: wet fibres pile up into hills and valleys that form our ? mark.","water, soft pulp"),
("Back out: plain blank paper. Your two hands start lifting it. **Music stops for one second.**","near silence"),
("**The signature shot.** The bulb rises behind the screen, the whole phone turns into glowing paper, and the ? appears from inside.","one warm chord swells with the light"),
("Raju draws his own ?, badly, tongue out. Hurried customers walk past and nod.","pencil scratch, cheeky bassoon"),
("Freeze on the machine's single eye. It blinks once. One-second gap to think.","one shutter click"),
("The note in Raju's hand turns into a flat photo print, and it curls.","camera shutter"),
("Two notes side by side, tilting together. Yours flows green to blue; his stays green.","glassy run on blue, dull tap on the copy"),
("Score sticker: YOU 2, RAJU 0. Then the power goes. Full black. A white cane taps in.","power-down, cane taps, crickets"),
("Black screen. A fingertip slides down and lights one amber line per count: 1, 2, 3, 4, 5.","one low note per line, rising"),
("The light returns to the shop. Uncle's three tests play as one move: lift, tilt, touch.","the three earlier sounds return in order"),
("Raju's note droops like a cheap photo. Yours stands up straight. The ? becomes !","score resolves"),
("Your note splits into three glowing parts, each with its RBI source label. Counter runs to 1,41,907.","note-counter flutter"),
("Uncle lowers the note and looks straight at us. ? mark: real, or fake? Your hand offers the note again, and it is frame 1.","bulb hum returns: loop")]
M=['CURIOUS','PLAYFUL','PROUD, THEN SLY','AMUSED','THINKING','CONFIDING','QUIET','WONDER','AMUSED','CURIOUS','REVEAL','CONFIDENT','SERIOUS','GENTLE','CLEAR','SLOW, FIRM','PLAIN','PLAYFUL']
def tbl(L):
    o='| # | Voice | Mood |\n| --- | --- | --- |\n'
    for i,x in enumerate(L):o+=f'| {i+1} | {x} | {M[i].capitalize()} |\n'
    return o
sec={}
sec['s1']='''## The idea

**Question:** what is the shopkeeper looking for when he lifts your ₹500 to the light?

**Journey:** you are the bank. Copy Raju lives across the street and owns a machine that copies anything it can see. Each time you improve your note he answers, until you understand why he can't win.

**Answer in one line:** a copy can look like a note, but it can't behave like one.

**The sting:** the note in the first shot is itself a fake, and the clue is on screen. By the end viewers know enough to go back and catch it.
'''
sec['s2']='''## Checklist

| Check | This film |
| --- | --- |
| First two seconds | A note goes up to a bulb and an uncle squints at it; clear with sound off |
| One question | What is he looking for? |
| "That's me" | Everyone has stood at that counter, waiting |
| Viewer's decisions | Which note is yours? How many times does the machine look? Real or fake? |
| New sight at each step | Machine, inside the paper, light, colour, darkness, touch |
| Payoff | A copy looks right but doesn't behave right |
| Loop | "Hand it over again..." runs into "Your ₹500 note..." |

**Requests**

| Request | Where | How |
| --- | --- | --- |
| Like | Line 13 | Silent heart on the score sticker, "మీరు 2, కాపీ రాజు 0" |
| Subscribe / Follow | Between 14 and 15 | Silent small card as the lights return |
| Share | Line 17 | Silent tag: "దుకాణం నడిపే ఫ్రెండ్‌కి పంపండి" / "Send this to a friend who runs a shop" |
| Comment | Line 18 | Spoken: real or fake? |
'''
sec['s3']='## Telugu script (about 2:10)\n\n'+tbl(te)
sec['s4']='## English script (about 2:20)\n\n'+tbl(en)
sec['s5']='## Scene and sound plan\n\nEvery scene uses the paper-cut style from Behind You, in new worlds: warm shop, blue street, glowing paper, black.\n\n| # | On screen | Sound |\n| --- | --- | --- |\n'+''.join(f'| {i+1} | {a} | {b} |\n' for i,(a,b) in enumerate(V))
sec['s6']='''## Facts and sources

Checked 27 December 2026.

| Claim | Source |
| --- | --- |
| The ₹500 has a watermark, a thread that turns green to blue when tilted, and five raised lines on each side | [RBI, ₹500 note](https://paisaboltahai.rbi.org.in/rupees-five-hundred.aspx) |
| Raised printing is there for people who can't see | [RBI, ₹500 note](https://paisaboltahai.rbi.org.in/rupees-five-hundred.aspx) |
| A watermark is thick and thin paper; thin areas look lighter with light behind | [US patent 8221586](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8221586) |
| 1,41,907 fake ₹500 notes were detected in 2025-26 | [Business Upturn on RBI's annual report](https://www.businessupturn.com/sectors/banking/counterfeit-rs-500-notes-detected-by-banking-system-rise-20-5-to-1-42-lakh-in-2025-26-rbi) |

**Safety:** we show an invented WHY? note, never a real ₹500, because Indian law penalises documents that resemble currency ([BNS section 182](https://devgan.in/bns/section/182/)). The film uses only features RBI teaches the public, and shows no way to beat them. The post copy will say that one sign is not enough, and to take a doubtful note to a bank.
'''
sec['s7']='''## Cost and next steps

| Item | ElevenLabs credits |
| --- | --- |
| Telugu voice | about 950 |
| English voice | about 1,100 |
| New sounds | about 150 |
| Limit for the whole video | 2,400 |

Pictures, animation and music are made with our own tools, so they cost nothing.

1. Telugu voice, then the opening 20 seconds with sound for review
2. Full Telugu film, then English
3. YouTube and Instagram versions, covers and post copy
'''
open('plan_v1.md','w',encoding='utf8').write('# Copy Raju (Wed Jan 6, 2027): script and plan v1, awaiting approval\nRules revision: f5d764d\n\n'+'\n'.join(sec.values()))
