# Platform rules (owner file)

Every entry carries a status and a verification source and date.
- **CONFIRMED** means checked against an official page or announcement.
- **SECONDARY** means only third-party sources were found; re-check before relying on it.
- **RECOMMENDATION** means advice, not a platform rule; it never fails a video.
- **NEEDS RE-CHECK** means the data is stale.

Before each publishing pass, re-verify any limit the copy depends on and record the date in the post-copy file (→ PUB-02, PUB-03).

## Limits
- **[PLT-01]** (P) **YouTube Shorts:** a square or vertical video up to 3 minutes is a Short (uploads from Oct 15, 2024). Status: CONFIRMED, YouTube Help "Understand three-minute YouTube Shorts" (support.google.com/youtube/answer/15424877), checked 2026-11-10. The channel's own limit is FMT-01.
- **[PLT-02]** (P) **Instagram hashtags:** at most 5 per post or Reel caption. Status: CONFIRMED as an Instagram announcement (Instagram's @creators account on Threads, reported by Social Media Today on 2025-12-18; rolled out gradually), checked 2026-11-10. No official Help Center page was found in this check.
- **[PLT-03]** (P) **Instagram caption:** 2,200 characters or fewer. Status: SECONDARY (third-party guides, 2026), checked 2026-11-10; the user's rule since Nov 10 (→ PUB-02).
- **[PLT-04]** (P) **YouTube tags:** 500 characters or fewer in total (Status: SECONDARY). Role in discovery (Status: CONFIRMED, YouTube Help "Add tags to videos", support.google.com/youtube/answer/146402, checked 2026-11-10): the title, thumbnail and description matter more; tags "play a minimal role" except for commonly misspelled content; excessive tags in a description break spam policy.
- **[PLT-05]** (P) **YouTube title:** 100 characters or fewer. Status: CONFIRMED, YouTube Help "Upload YouTube videos" (support.google.com/youtube/answer/57407), checked 2026-12-27. The description limit on the same page is 5,000 characters; the YouTube Data API counts 5,000 bytes (SECONDARY), and Telugu letters take 3 bytes each, so keep a Telugu description under 5,000 bytes.
- **[PLT-06]** (P) **Instagram Reels length:** the channel posts the same full video as on YouTube, under 3:00 (→ FMT-01, FMT-09). Re-check Instagram's current Reel length limit before relying on anything over 3:00. Status: NEEDS RE-CHECK.

- **[PLT-09]** (P) **YouTube altered or synthetic content.**
  - **Disclose:** making a real person appear to say or do something they didn't; altering footage of a real event or place; generating a realistic scene that didn't actually occur; AI-generated music that is the main focus of the video.
  - **No disclosure needed:** clearly unrealistic content (e.g. an AI-generated animation in a fully animated video); minor aesthetic edits (beauty, colour and lighting filters, audio repair); production assistance (e.g. a generated outline); cloning your own voice for voice-overs or dubs.
  - **Not addressed by the page:** historical reenactments, and cloned voices of other consenting people.
  - Status: CONFIRMED, YouTube Help "Disclosing use of altered or synthetic content" (support.google.com/youtube/answer/14328491), checked 2026-11-10. The page shows no last-updated date, so re-check before each publishing pass. How we apply it: PUB-05.

## Machine-readable limits (used by `pipeline/qc`)
The QC scripts read their limits only from this block; no script keeps its own copy. When a limit changes, update the PLT rule above **and** this block in the same commit (`check_rules.py` verifies that the block parses and cites existing rules). `checked` is the date the source was last verified; it is not a substitute for re-checking before publishing (→ PUB-02).

```json qc-limits
{
  "recheck_after_days": 30,
  "limits": {
    "short_max_seconds":    {"value": 180,  "rule": "PLT-01", "status": "CONFIRMED",  "source": "https://support.google.com/youtube/answer/15424877", "checked": "2026-12-27"},
    "ig_hashtags_max":      {"value": 5,    "rule": "PLT-02", "status": "CONFIRMED",  "source": "Instagram @creators on Threads, via https://www.socialmediatoday.com/news/instagram-implements-new-limits-on-hashtag-use/808309/", "checked": "2026-12-27"},
    "ig_caption_max_chars": {"value": 2200, "rule": "PLT-03", "status": "SECONDARY",  "source": "third-party guides (2026); no official page found", "checked": "2026-12-27"},
    "yt_tags_max_chars":    {"value": 500,  "rule": "PLT-04", "status": "SECONDARY",  "source": "third-party guides (2026); YouTube Help 146402 gives no number", "checked": "2026-12-27"},
    "yt_title_max_chars":   {"value": 100,  "rule": "PLT-05", "status": "CONFIRMED",  "source": "https://support.google.com/youtube/answer/57407", "checked": "2026-12-27"}
  }
}
```

## Scheduling data
- **[PLT-07]** (C) **Posting times** (set Oct 26 for an India audience; the user is in Texas). Status: NEEDS RE-CHECK against real audience data.

| Post | IST | CST (from Nov 1) |
|---|---|---|
| Long video | 5:00 PM | 5:30 AM |
| IG Reel | 7:00 PM | 7:30 AM |
| YT Short | 8:00 PM | 8:30 AM |

  Metricool (Oct 26): the brand "whytelugu" (id 7312248) holds Telugu IG and one YT channel, and the English accounts weren't connected then. Status: NEEDS RE-CHECK. Best-time data is generic until there are 2–3 weeks of history.

## Recommendations (not rules)
- **[PLT-08]** (C, Claude's Oct 30 audit; RECOMMENDATION) Speak the hook in the first 2 s, with no slow text-only open. Keep one why per Short. End IG Reels with an on-screen question. Post a daily Story with a poll for the next why. Put keywords in the IG Name field (e.g. "Why? | Facts, Money & Science Explained"). None of these is a guaranteed growth method.
