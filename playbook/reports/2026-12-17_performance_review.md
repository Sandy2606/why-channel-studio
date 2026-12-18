# Performance review: Dec 17, 2026 (Mumbai, Hampi first hours, channel totals)

Record only, not rules. Source: the owner's YouTube Studio figures, sent Dec 17, 2026. Claude did not pull or check them independently. Windows are kept as reported and never added together.

## Channel totals
| Measure | WHY? Telugu, last 28 days | WHY? English (window not stated) |
|---|---|---|
| Views | 11,626 | 5,430 |
| Engaged views | 6,799 | 3,217 |
| Watch hours | 175.81 | 77.19 |
| Stayed to watch | 75.71% | 69.27% |
| Average percentage viewed | 60.89% | 53.74% |
| Net subscribers | 67 | 19 |

## Videos
| Video | Window | Views | Engaged views | Stayed to watch | Average view duration / % viewed | Likes | Shares | Net subs |
|---|---|---|---|---|---|---|---|---|
| Mumbai TE (2:34) | ≈51 h | ≈7,489 | not given | 80.97% | 1:42 / 66.37% | 246 | 65 | 60 |
| Mumbai EN | since publish (length not stated) | 1,628 | 1,077 | not given | not given | not given | not given | not given |
| Hampi TE | first 2 h | 788 | not given | not given | not given | not given | not given | not given |
| Hampi EN | first 2 h | 322 | not given | not given | not given | not given | not given | not given |

**Mumbai TE per 1,000 views (calculated):** likes 32.8, shares 8.7, net subs 8.0.

**Retention at the ending:**
| Video | Before | After | Drop |
|---|---|---|---|
| Mumbai TE | 47.07% at 2:28 | 17.96% at 2:32 | 29.1 points |
| Mumbai EN | 45.81% at 2:10 | 24.34% at 2:14 | 21.5 points |

**Comments:** 4 of the 6 retrieved Mumbai comments (both channels) are about the inaccurate India map. One Mumbai viewer asked for Vizag history.

## Lessons (→ AN-02)
All provisional: one strong video, different windows.
| Lesson | Evidence | Stage | Status | Rule change |
|---|---|---|---|---|
| Indian history and place-transformation topics start stronger than recent everyday science | Mumbai, Hampi first 2 h | Topic | TEST | None until the ten-video review |
| Participatory storytelling (problem → solution → visible result) holds attention | Mumbai retention stays fairly stable through construction and reclamation | Script | TEST | None |
| The first 30 s can improve: central curiosity at once, no introductory explanation | Owner's reading of retention | Script | TEST | None |
| A separate closing request may cost the ending. Viewers may also simply leave after the payoff | Ending drops above | Script / edit | TEST (Howrah) | None |
| The map error did not demonstrably help distribution. Never introduce errors to get comments | Owner, Dec 17 | Research / QC | KEEP | None (ART-05 already requires the official outline) |

## Map error: likely cause
- `pipeline/why_engine/productions/mumbai/media/india.js` draws India from **Natural Earth**, whose outline does not follow India's official boundary in Jammu & Kashmir and Ladakh. This breaks ART-05.
- Hampi's scene sheet, asset register and code use the repository's official outline (`videos/2026-11-08_long_golden_sparrow_s1/visuals/pipeline/india_official.json`).
- Do not reuse Mumbai's `india.js` outline. Check every map in the rendered video, even when it is on screen briefly.

## Benchmarks (experimental; not guarantees or publishing gates)
| Measure | Telugu | English |
|---|---|---|
| Views in the first 2 h | 500+ | 300+ |
| Stayed to watch | 75%+ | 70%+ |
| Average percentage viewed | 65%+ | 65%+ |
| Likes per 1,000 views | 35+ | 25+ |
| Shares per 1,000 views | 8+ | 5+ |
| Comments per 1,000 views | 2+ | 2+ |
| Net subs per 1,000 views | 8+ | 5+ |

Compare videos at equal ages: 2 h, 24 h, 48 h, 4 days, 7 days. Record total views and engaged views separately.

## Howrah CTA timestamps (for retention analysis)
From the final edit timing (`videos/2026-12-23_howrah-bridge/edit/beats.json`, `film.py`). Seconds in the finished video.
| CTA | EN (133.1 s) | TE (161.6 s) | As delivered |
|---|---|---|---|
| Like, after the bridge joins | 63.1–66.1 | 75.9–79.3 | Spoken + 1.6 s icon starting on the word "like" |
| Share, after the earthquake | 82.4–84.3 | 100.5–103.3 | Spoken + 1.6 s icon starting just after "Kolkata" |
| Comment question | 120.4–125.9 | 146.3–152.7 | Spoken |
| Subscribe / follow | from 126.6 to the end | from 153.4 to the end | Spoken closing line + CTA card |

**Differences from the owner's Dec 17 CTA plan** (Howrah was already finished):
- The like prompt is spoken as well as visual.
- Subscribe comes as a closing line and card, not as a silent prompt during the completed-bridge crossing.
- So Howrah tests the like and share placement, but not an ending without a closing request. A later Short has to test that.
