# TV motion Short: script v1 plan (awaiting owner approval)
Rules read at commit c8dd3a2.
## Checklist (ST-16)
| # | Question | This script |
|---|---|---|
| 1 | First two seconds | A living-room TV playing a film shot; the same shot flips from film look to TV look. Works with sound off |
| 2 | One question | Why does a film look like a serial on a new TV? Answer: the TV makes extra pictures between the real ones |
| 3 | "That's me" | Anyone who has bought a new TV and felt something was off |
| 4 | Viewer decisions | Did you see the change (7); which picture is fake (12, 2-second pause); is yours on or off (21) |
| 5 | New reward each step | full-screen A/B, half speed, frames laid out, the fake picture, serial look, the Top Gun message, real menus |
| 6 | Requests | table below |
| 7 | One sentence learned | Some of what you see on your TV was never filmed, and you can switch it off |
| 8 | Loop | "And the next time someone asks you..." runs into line 1; the last picture is the living-room TV just before the first frame |
## Requests (FMT-04)
| Request | Line | Form | Why here |
|---|---|---|---|
| Like | 13 | silent: "You got it right? Like" / "కరెక్ట్‌గా చెప్పావా? లైక్" | they have just played |
| Share | 19-20 | silent: "Send to someone with a new TV" / "కొత్త TV కొన్నవాళ్లకి పంపు" | it is useful to that person |
| Subscribe / Follow | 13 to 14 | silent, small, over the transition | |
| Comment | 21 | spoken: on or off? | one-word answer, after checking their own TV |
## What is on screen, and sound
| Lines | Picture | Sound |
|---|---|---|
| 1-3 | Living-room TV, film shot on it, look flips; push into the screen | room tone, remote click |
| 4-6 | Full screen: 24, then 60 | film ambience, one click at the switch |
| 7-8 | Both together, half speed | motion drops to a low hum |
| 9-11 | The shot stops; its real pictures slide apart; a new one forms in each gap | shutter ticks 24, then soft fills |
| 12-13 | Two pictures side by side, 2 s pause, right one marked | silence in the pause, one hit |
| 14-16 | Same shot, serial look then film look | old TV switch-on |
| 17 | Cruise and McQuarrie's own message, source label | their own voice low |
| 18-19 | Sport shot smooth, film shot as filmed | crowd, then film ambience |
| 20 | Real menu screens, one per brand, path written small; "names vary by model" | remote clicks |
| 21-22 | Remote in hand, living room, loop | room tone into line 1 |
## Accuracy
- Line 3 says "may": a film can look odd for other reasons, and Samsung's default is Auto.
- Line 10 describes our 60 fps version; a 120 Hz TV makes more. A TV with smoothing off repeats real pictures instead.
- The demo is made with ffmpeg motion interpolation. On-screen label: "Recreated with software". No TV brand is shown as its maker.
- Film shot: Tears of Steel, CC BY 3.0, (CC) Blender Foundation | mango.blender.org. Its music is not used.
## Sources (checked 24 Dec 2026)
| Lines | Source |
|---|---|
| 9, 20 | samsung.com/us/support/answer/ANS10006969 (24 fps films; Picture Clarity; default Auto) |
| 18 | same Samsung page (live TV such as sport) |
| 11 | sony.ca support article 00153243 (Motionflow inserts additional frames between images) |
| 15 | whathifi.com, What is the soap opera effect (video at 25/30 fps, interlaced, motion sampled 50/60 times a second) |
| 17 | empireonline.com and aceshowbiz.com (posted 4 Dec 2018 from the Top Gun: Maverick set) |
| 20 | lg.com/ca_en CT20098005 (TruMotion path and Off); sony.ca 00153243 (Motionflow; not adjustable on every model); consumerreports.org (Filmmaker Mode turns smoothing off) |
