# GDELT Ground Truth (gdeltdoc re-pull) — Scenario B (JLR)

**Generated:** 2026-06-19T16:52:30 · **Source:** GDELT DOC 2.0 via `gdeltdoc` · **Window:** 2025-08-01 → 2025-11-30
**Supersedes** the feasibility probe (`FINDINGS.md`) for resolving claims **A1–A6**: this run is
deduped and series-pinned. Tone is dictionary-based and noisy — validate a sample of the saved
article lists before treating tone as final.

Pre-incident baseline (broad series, 2025-08-01–2025-08-28):
**10.0 articles/day (median, baseline-of-record)** — mean is 15.18, inflated by a few
routine-automotive-news outlier days, so median is used for the spike ratios below.

## Resolves claims A1–A6 (see taxonomies/jlr_claims.md)

| Claim | Test | Result | Provisional label |
|---|---|---|---|
| **A1** | B1 (Sep 1–7) peak ÷ baseline ≥ 5 | peak 75 on 2025-09-02 = 7.5× | **TRUE** |
| **A2** | overall coverage peak after B1 | peak 161 on 2025-10-06 | **TRUE** |
| **A3** | cyber-series mean tone < −1.0 | mean -2.04 | **TRUE** |
| **A4** | cyber-series most-adverse day ∈ B4 | min -7.97 on 2025-10-21 (B4) | **TRUE** |
| **A5** | broad-series most-adverse day ∈ B1 | min -4.78 on 2025-09-03 (B1) | **TRUE** |
| **A6** | volume back to ≤2× baseline within 4 wks | all Sep 8–28 ≤ 20.0? False | **FALSE** |

> These are the binding inputs for A1–A6 in `taxonomies/jlr_ground_truth.md`. Copy the labels there
> (with these values as evidence) once a tone sample has been manually spot-checked.

## Saved artifacts (data/gdelt/)
- `broad_volume.csv`, `broad_tone.csv`, `cyber_volume.csv`, `cyber_tone.csv` — daily series.
- `broad_articles_deduped.csv`, `cyber_articles_deduped.csv` — article samples (URL-deduped).
- `gdelt_pipeline_stats.json` — machine-readable version of the table above.
