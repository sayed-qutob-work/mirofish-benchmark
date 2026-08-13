# Reddit Coding Pool — Scenario B (JLR)

**Generated:** 2026-08-13T12:41:08+00:00 ·
**Seed:** `20260813` · **Sample:** 150 comments (30 pilot)

Built by `scripts/build_coding_pool.py` from the raw Arctic Shift download. This is the list a human
reads. The instrument was frozen (v1.0, 2026-08-13) **before** this pool was drawn.

## Filtering — what happened to 5,670 downloaded comments

| Stage | Removed | Reason |
|---|---|---|
| Outside bands B1–B4 | 202 | pre-T0 margin or after 30 Nov — no claim covers them |
| Not about the incident | 4,260 | thread isn't JLR-incident related *and* the comment doesn't mention it |
| Mechanically uncodeable | 65 | see below |
| **Kept in pool** | **1,143** | |

| Uncodeable reason | Count |
|---|---|
| empty/deleted | 49 |
| moderator | 7 |
| bot | 9 |

64 of 474 downloaded threads were JLR-incident relevant. The rest are ordinary
marque chat from r/Jaguar and r/landrover, which match a title token but not the incident.

> **What these filters do NOT do.** They never judge what a comment *means*. The A0 on-topic gate,
> sentiment, blame and all other axes stay human decisions per `reddit_codebook.md`. A comment can sit
> in a JLR-incident thread and still be coded `OFFTOPIC` by the coder — that judgement is the coder's.

## Coverage by band

| Band | Dates | In pool | In sample |
|---|---|---|---|
| **B1** | 2025-09-01 → 2025-09-07 | 56 | 37 |
| **B2** | 2025-09-08 → 2025-09-21 | 166 | 37 |
| **B3** | 2025-09-22 → 2025-10-12 | 772 | 39 |
| **B4** | 2025-10-13 → 2025-11-30 | 149 | 37 |

**Shortfalls:** None — every band had enough comments to fill its quota.

## Coverage by subreddit

| Subreddit | In pool | In sample |
|---|---|---|
| r/unitedkingdom | 605 | 60 |
| r/cybersecurity | 275 | 31 |
| r/cars | 127 | 8 |
| r/Jaguar | 115 | 42 |
| r/LandRover | 20 | 9 |
| r/UKJobs | 1 | 0 |

## Sampling design

Stratified by band with **equal allocation** (37 per band), drawn with a
fixed seed (`20260813`) so the draw is reproducible and demonstrably not cherry-picked.

Equal allocation rather than proportional: every Reddit-sourced claim is a **within-band** share
("plurality in B1", "≥15% in B3–B4"), so each band needs comparable precision. A proportional draw
would starve B1 and over-sample B3. Because thresholds are within-band, **no re-weighting is needed**
at analysis time — but the pool's band distribution is reported above so the imbalance is visible.

The sample is shuffled, so comments are coded in random order rather than chronologically — this
stops a coder's sense of "how the story went" drifting their labels over a session.

## Files

- `coding_pool.jsonl` — the full filtered pool (1,143 comments).
- `coding_sample.jsonl` — the 150 drawn for coding, in `coding_order`; the first
  30 carry `pilot: true` and are the pilot round.
- `POOL_REPORT.md` — this file.
