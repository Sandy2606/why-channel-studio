# Itemized production budget v1 (Dec 3, 2026)

Nothing below is authorized until the owner approves it. **Retry rule:** each item has a maximum number of attempts. When they are used up, I stop and present the listed alternative. I never regenerate beyond the cap.

## 1. Verified rates (ElevenLabs, this workspace)
| Model | Use | Resolution / duration available | Rate | Min billable | How verified |
|---|---|---|---|---|---|
| Veo 3.1 | hero video | 720p / 1080p / 4K; **4, 6 or 8 s**; start + end frame | **1,212 cr/s** at 1080p | 4 s = 4,848 | charged ×6 today |
| Veo 3.1 Fast | standard video | same options | **606 cr/s** at 1080p | 4 s = 2,424 | free estimate today (8 s = 4,848) |
| Veo 3.1 Lite | drafts | 720p / 1080p; 4, 6, 8 s; start + end | **303 cr/s** at 1080p | 4 s = 1,212 | free estimate today; quality untested |
| Seedance 2.5 | not used | up to 4K, 4–30 s | ≈ 7,500 cr/s 1080p; ≈ 3,360 cr/s 720p | — | free estimates today: too expensive |
| MiniMax H3 | not used | 768p max | ≈ 363 cr/s | — | repo-measured (Maps Short) |
| gpt-image-2.6 sunburst | plates | 2K 9:16 = 1152×2048 | **275 / image** | 1 image | charged ×4 today |
| gpt-image-2.5 sunburst (edit/reference) | plate variants | 2K 9:16 | **518 / image** | 1 image | charged ×6 today (+2 of them wasted at 16:9) |
| gpt-image-2 custom | tall plates | 1280×3840 | **976 / image** | 1 image | free estimate today |
| gpt-image-2 custom | wide plates | 3840×1920 | 1,965 / image | — | free estimate; **not used** (too costly; replaced by 9:16 plates) |
| SFX v3 | sounds | 0.5–30 s | **3.33 cr/s** | 0.5 s | charged ×16 today |
| eleven_v4 TTS | narration | — | **≈ 1.0 cr/char** | — | free estimate: full EN script = 1,012 |
| Music | library tracks | — | 0 | — | repo library |

**Model choice:** Veo 3.1 **Fast** for new video. It's half the price of Veo 3.1 with the same 1080p, 9:16, durations and start/end frames. Full Veo is reserved only if Fast fails its first take on the main-spectacle shot. Lite is untested, so it's not used on any hero shot.
**Image budgeting:** plates are budgeted at **518** (the reference-guided price), not 275, because they'll be rendered from ChatGPT's approved look frame.

## 2. Paid items by shot (Tier B, recommended)
| Item | Shots | Model / spec | Expected | Attempts allowed | Max | If it fails |
|---|---|---|---|---|---|---|
| **V-04** floc world (shared) | N-S10-1, H-S10-1 | Veo 3.1 Fast, 1080p 9:16, **8 s**, start SH-A02 + end SH-A03 | 4,848 | 2 | 9,696 | Real micrograph (R-02) held longer + code overlay; no generated world |
| SH-A02 floc start | V-04 | 2K plate | 518 | 2 | 1,036 | ChatGPT frame at its size (V-04 output is 1080p anyway) |
| SH-A03 floc end | V-04 | 2K edit of SH-A02 | 518 | 2 | 1,036 | Run V-04 with a start frame only |
| SH-A04 grit slice | N/H-S07-2 | 2K plate | 518 | 2 | 1,036 | Code-drawn section on a ChatGPT texture |
| SH-A05 chlorine channel | N/H-S12-1 | 2K plate | 518 | 2 | 1,036 | ChatGPT frame, 1.15× upscale |
| NY-A01 bathroom slice | N-S01-1/3, N-S02-1 | 2K plate | 518 | 2 | 1,036 | ChatGPT frame + local upscale |
| NY-A02 building section | N-S02-2, N-S03-1 | 1280×3840 | 976 | 2 | 1,952 | Two 9:16 plates joined at a floor slab |
| NY-A03 14th St slice | N-S03-2, N-S04 | 2K plate | 518 | 2 | 1,036 | ChatGPT frame + local upscale |
| NY-A03b storm | N-S14-1 | 2K edit | 518 | 2 | 1,036 | Storm built in code on NY-A03 (grade + rain + water) |
| NY-A06 aeration underwater | N-S09-1 | 2K plate | 518 | 2 | 1,036 | Reuse the EXIST HYD underwater (crop) with a NYC grade |
| NY-A07 final settling | N-S11-1 | 2K plate | 518 | 2 | 1,036 | Reuse the EXIST HYD settling with a grade (loses NYC specificity) |
| NY-A08 NYC outfall | N-S13-1 | 2K plate | 518 | 2 | 1,036 | Cut straight to the real river |
| HY-A01 bathroom slice | H-S01-1/3 | 2K plate | 518 | 2 | 1,036 | ChatGPT frame + local upscale |
| HY-A02 apartment exterior | H-S02-1, H-S03-1 | 1280×3840 | 976 | 2 | 1,952 | Two 9:16 plates |
| HY-A03 triple-decker | H-S04 | 2K plate | 518 | 2 | 1,036 | ChatGPT frame + local upscale |
| HY-A03b monsoon | H-S14-1 | 2K edit | 518 | 2 | 1,036 | Monsoon in code on HY-A03 |
| HY-A05 Nagole aerial | H-S06-1 | 2K plate | 518 | 2 | 1,036 | Code map aerial (OSM footprint) |
| HY-A08 Musi outfall | H-S13-1 | 2K plate | 518 | 2 | 1,036 | Cut straight to the river |
| Voice EN | all NYC | eleven_v4, 1 take/line | 1,012 | +30 % retakes | 1,316 | — |
| Voice TE | all HYD | eleven_v4, 1 take/line | 1,029 | +30 % retakes | 1,337 | — |
| SFX NYC (~12) | see register | SFX v3, 2 takes | 470 | 2 | 700 | EXIST sfx library |
| SFX HYD (~10) | see register | SFX v3, 2 takes | 410 | 2 | 600 | EXIST sfx library |
| **Tier B total (new)** | | | **17,491** | | **33,093** | |

### Fallback pool (separate approval, used only if free stock fails)
| Item | Shots | Spec | Expected | Max | If it fails |
|---|---|---|---|---|---|
| V-01 bowl vortex (shared) | N/H-S01-2 | Veo 3.1 Fast, 6 s, + SH-A01 (518) | 4,154 | 8,308 | Drop the macro; extend the slice shot (N/H-S01-3) |
| V-02 bar screen (shared) | N/H-S07-1 | Veo 3.1 Fast, 6 s, + SH-A06 start/end (1,036) | 4,672 | 9,344 | Plate + code (rake and debris sprites) |
| HY-A07 Musi plate | H-S13-2 | 2K plate | 518 | 1,036 | REAL generic river footage |
| **Fallback total** | | | 9,344 | **18,688** | |

## 3. Totals

**Already spent on this project: 55,908**

| | NYC film | HYD film |
|---|---|---|
| Video | 19,392 | 29,088 |
| Images | 3,488 | 3,488 |
| SFX | 253 | 200 |
| **Spent** | **23,133** | **32,776** |

**New cost (shared items split 50/50):**

| | Estimate | Max authorized |
|---|---|---|
| NYC new | 9,026 | 17,104 |
| HYD new | 8,465 | 15,989 |
| **Project new (Tier B)** | **17,491** | **33,093** |

**Cumulative (spent + new):**

| | Estimate | Max authorized | Max + full fallback pool |
|---|---|---|---|
| NYC | 32,159 | 40,237 | — |
| HYD | 41,241 | 48,765 | — |
| **Bilingual project** | **73,399** | **89,001** | **107,689** |

**Against the monthly allowance:** 600,000 ÷ 12–13 projects ≈ **46,000–50,000 per bilingual project**.
- This project has **already spent 116 %** of a fair share.
- Tier B would end at about **153 %** (estimate), **185 %** at the cap.

### Tier A: minimum (the alternative, if the overrun isn't acceptable)
- No new paid video: V-04 is replaced by the real micrograph + code.
- **ChatGPT delivers all plates** (if it can reach ≥1080×1920; otherwise I upscale ≤1.15× locally and accept slightly softer plates).
- Tall plates become two 9:16 plates.
- New cost: voice 2,041 + SFX 880 = **2,921 estimate / 3,953 max**.
- Cumulative **58,829 / 59,861** (about 122 % of a fair share).
- **Trade-off:** no generated floc world (the micro sequence becomes real footage + overlay), and plates are possibly softer.

**My recommendation:**
- **Tier B for images and voice. Decide V-04 separately**: the floc world is the only new generated video, worth it only if the micro sequence is the creative peak you want.
- Without V-04 (and its two frames SH-A02/A03): Tier B new = 11,607 estimate / 21,325 max → cumulative 67,515 / 77,233.
