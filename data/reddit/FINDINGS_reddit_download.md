# Reddit Ground-Truth Download — Scenario B (JLR)

**Generated:** 2026-08-13T08:40:26+00:00 · **Source:** Arctic Shift API (https://arctic-shift.photon-reddit.com/)
**Window:** 2025-08-28 → 2025-12-01 (Aug 28-31 is a pre-T0 margin, outside bands B1-B4.)

Raw material for the Reddit-sourced claims (**B, C, D, G1, H**) in `taxonomies/jlr_claims.md`.
Produced by `scripts/reddit_download.py`. **Nothing is filtered on relevance here** — building the
coding pool and attaching bands is the next step (`PLAN.md` Stage 2).

## What was downloaded

| Subreddit | Posts | of which JLR-incident | Comments | via body sweep | Band split |
|---|---|---|---|---|---|
| r/unitedkingdom | 23 | 20 | 773 | 40 | B1:2 · B2:109 · B3:452 · B4:122 |
| r/cars | 30 | 7 | 964 | 169 | B1:64 · B2:128 · B3:461 · B4:294 |
| r/cybersecurity | 15 | 15 | 289 | 12 | B1:22 · B2:25 · B3:218 · B4:24 |
| r/UKJobs | 0 | 0 | 6 | 6 | B1:0 · B2:1 · B3:0 · B4:5 |
| r/CasualUK | 1 | 0 | 12 | 11 | B1:1 · B2:5 · B3:1 · B4:5 |
| r/Jaguar | 223 | 18 | 2397 | 292 | B1:203 · B2:445 · B3:682 · B4:999 |
| r/landrover | 182 | 9 | 1229 | 51 | B1:92 · B2:214 · B3:254 · B4:640 |
| **Total** | **474** | | **5670** | | |

## Comments by timeline band

| Band | Dates | Comments |
|---|---|---|
| **B1** | 2025-09-01 → 2025-09-07 | 384 |
| **B2** | 2025-09-08 → 2025-09-21 | 927 |
| **B3** | 2025-09-22 → 2025-10-12 | 2068 |
| **B4** | 2025-10-13 → 2025-11-30 | 2089 |

*(Band counts cover every comment in a matched thread, including off-topic replies — they are an
upper bound on the coding pool, not the pool itself.)*

## Method

Two retrieval routes, both recorded per record in `_retrieval.route`:

1. **Thread expansion** (primary) — posts whose *title* matches a JLR token
   (`jlr`, `jaguar`, `rover`, `landrover`), then **every** comment in those threads.
   This route is load-bearing: in a sampled JLR thread only **9 of 100** comments contained the
   string "JLR", so comment-keyword matching alone would have missed ~91% of on-topic discussion.
2. **Body sweep** (secondary, best-effort) — comment full-text search for JLR mentions inside
   threads that are not themselves about JLR. The upstream body index times out frequently; the
   count of failed windows is in `manifest.json` per subreddit so the gap stays visible.

## Findings that affect the instrument

- **`r/JaguarLandRover` does not exist.** It is named in `PLAN.md`, `jlr_claims.md` and
  `reddit_codebook.md` §0. Verified against `/api/subreddits/search`. Substituted with the actual
  marque communities **r/Jaguar** (26k subscribers) and **r/landrover** (35k). *The subreddit set is
  a frozen-instrument item — confirm this substitution before flipping `jlr_claims.md` to v1.0.*
- **`r/UKJobs` carries almost no JLR-titled posts.** Claim **D4** ("fear about job losses spreads in
  worker-adjacent communities") names the *r/UKJobs / r/unitedkingdom slice* as its denominator. If
  the r/UKJobs slice stays this thin, D4 rests on r/unitedkingdom alone — decide before the freeze
  whether that is acceptable or the claim's denominator needs restating.
- Multi-word title queries (`"Jaguar Land Rover"`) time out upstream; single tokens are queried
  instead and phrase-matching is done locally. No coverage is lost — the token set is broader.

## Files (data/reddit/)

- `posts_<sub>.jsonl` / `comments_<sub>.jsonl` — raw records, one JSON object per line. Fields are
  Reddit's own, untouched, plus a single added `_retrieval` block (route, query token, timestamp)
  and, on posts, advisory `jlr_title_match` / `incident_title_match` flags for the filtering step.
- `manifest.json` — per-subreddit counts, byte sizes, and every failed request.
- `candidate_subreddit_probe.json` — JLR activity in subreddits *not* in the pinned set
  (`--probe`), for the pre-freeze decision on whether to widen the sample.
- `download_state.json` — resume state; delete (or pass `--force`) to re-pull.
