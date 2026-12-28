# Behind You, v6: GT-style paper-cut film (Dec 27, 2026) - opening delivered for review
- Story: YOU build a man's ears, one fix at a time, to save him from a leopard. Script: `script_te_gt_v1.txt`, `script_en_gt_v1.txt` (17 lines, not yet approved).
- Look: Paper-Cut (repo style 2) redrawn as a night forest with paper puppets. All art is our own code: `gt/film.py`. Sound: `gt/sound.py`. Voice cutting: `gt/voice.py`.
- Delivered: Telugu opening, lines 1-9, 53 s. Ends on the third-ear joke.
- Sound idea: the night is muffled until the viewer attaches the first ear, then it opens up. No rain, clock or thunder.
- Credits: 399 spent on this take; 2,850 of the approved 3,000 used for this video.
- Next, if approved: lines 10-17 in Telugu, then English, covers and post copy.

## Sound redesign (Dec 27, after Sandeep's review: picture good, sound still belonged to the old version)
- Out: leather-on-stone footsteps, drone, heartbeat, breath, creak, boom.
- In: padded paws on dry leaves timed to the paper leopard's walk, a real throat growl, card and paper sounds for the puppets, a quiet cricket night (no rain).
- Score written to the picture in `gt/sound.py`: low plucked strings = leopard, marimba = ears being built, celesta run = sound travelling round the head (left to right), one short major-key phrase for the false relief, bassoon for the third ear.
- Instruments: FluidR3 GM samples via github.com/gleitz/midi-js-soundfonts (CC BY 3.0; credit in post copy). Fetch `<name>-mp3.js` into /tmp/sf before running.
- Credits: 63 for five sounds; 2,913 of the approved 3,000 used.

## Left/right and Why? identity (Dec 27, second review: "everything else is good")
- Anything on the left plays only in the left channel, anything on the right only in the right; moving sounds glide without a break. Narration stays centred except "one here, one there". Check with `gt/check_lr.py`.
- Why? identity: central question "Why do we have only two ears?" after the hook. The Why? hook flies in, asks it, and becomes the outline of the missing ear; its amber dot is the sound that travels to the ears. All on-screen question marks are the Why? mark. Captions: small, spoken word in amber.
- Payoff to build in the second half: the finished ear answers the question and the "?" becomes "!".
- Credits: 22 for the question line; 2,935 of the approved 3,000 used.

## Finished (Dec 27, approved by Sandeep: "Yes, go ahead")
- Four exports from `gt/build.sh <te|en> <yt|ig>`: TE 1:45.7, EN 1:47.6, about -14 LUFS, peaks at or below -2.0 dB. Covers: `gt/cover.py`. Copy: `BehindYou_Post_Copy.md`.
- Requests: subscribe/follow card (silent, 1:26), share tag at the finger-snap game, spoken comment request with a heart on the score bubble, loop back into frame one.
- Checks: speech check on both languages, left/right measured, first and last frames compared. Not checked by ear.
- Credits this round: Telugu lines 10-17 378, English 815, finger snap 3. Total for this video 4,131 of 4,135 approved.
