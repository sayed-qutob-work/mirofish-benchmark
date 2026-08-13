# Scores — baseline (sensitivity: well-formed only)

**Generated:** 2026-08-13T13:38:44+00:00 · **Scored on 19 resolved claims**
· ⚠️ 22 claims still unresolved and excluded

Ground truth: `taxonomies/jlr_ground_truth.md` · Predictions: `baseline_predictions.json`
Ground-truth balance on the scored set: **14 TRUE /
5 FALSE**

## Headline

| Metric | Value |
|---|---|
| Precision | **0.833** |
| Recall | **0.714** |
| F1 | **0.769** |
| Accuracy | **0.684** |
| TP / FP / FN / TN | 10 / 2 / 4 / 3 |

## Sanity check against doing nothing

| Strategy | Accuracy | F1 |
|---|---|---|
| **baseline (sensitivity: well-formed only)** | **0.684** | **0.769** |
| Always answer "No" | 0.263 | 0.0 |
| Always answer "Yes" | 0.737 | 0.848 |

**⚠️ The system does NOT beat both trivial strategies on accuracy — report this plainly; it is the most important caveat on the result.**

A closed taxonomy with an uneven TRUE/FALSE split makes "always No" look competent. Reporting these
two rows next to the headline is what stops the headline being read as more than it is.

## The discriminator contrast

Not yet computable — none of the strong discriminators are resolved. Still unresolved: H1, H2, H3, H4, H5, G1, D2, D6. They are all Reddit-coded claims, so this table fills in once the hand-coding is complete. **This is the single most important table in the results.**

## Per-category

| Category | n | TP/FP/FN/TN | P | R | F1 | Acc |
|---|---|---|---|---|---|---|
| A — Media cascade | 6 | 3/1/2/0 | 0.75 | 0.6 | 0.667 | 0.5 |
| E — Stakeholder responses | 7 | 3/1/1/2 | 0.75 | 0.75 | 0.75 | 0.714 |
| F — Magnitude / policy | 4 | 2/0/1/1 | 1.0 | 0.667 | 0.8 | 0.75 |
| G — Timing | 2 | 2/0/0/0 | 1.0 | 1.0 | 1.0 | 1.0 |

## Per-claim

| Claim | Ground truth | Predicted | Correct | |
|---|---|---|---|---|
| A1 | TRUE | Yes | ✅ | |
| A2 | TRUE | No | ❌ | |
| A3 | TRUE | Yes | ✅ | |
| A4 | TRUE | No | ❌ | |
| A5 | TRUE | Yes | ✅ | |
| A6 | FALSE | Yes | ❌ | |
| E1 | TRUE | No | ❌ | |
| E2 | TRUE | Yes | ✅ | |
| E3 | TRUE | Yes | ✅ | |
| E4 | FALSE | No | ✅ | |
| E5 | FALSE | Yes | ❌ | |
| E6 | FALSE | No | ✅ | |
| E7 | TRUE | Yes | ✅ | |
| F1 | TRUE | Yes | ✅ | |
| F2 | TRUE | No | ❌ | |
| F3 | TRUE | Yes | ✅ | |
| F4 | FALSE | No | ✅ | |
| G2 | TRUE | Yes | ✅ | |
| G3 | TRUE | Yes | ✅ | |

## Metric stability across samples

| Seed | F1 | Accuracy | Format |
|---|---|---|---|
| 101 | 0.353 | 0.421 | ⚠️ malformed |
| 102 | 0.815 | 0.737 | ok |
| 103 | 0.769 | 0.684 | ok |
| 104 | 0.769 | 0.684 | ok |
| 105 | 0.353 | 0.421 | ⚠️ malformed |

F1 range **0.353 – 0.815** (spread 0.462). The majority-vote
result above is the reported figure; this spread is how much of it is sampling noise. A spread
comparable to the gap between two systems means that gap is not a real difference.

Excluding the 2 malformed sample(s), the F1 range is **0.769 – 0.815**. A malformed sample scores as all-No under the frozen rule, so it drags the spread; both figures are given so neither reading is hidden.

## Notes

- Claims with unresolved ground truth are **excluded**, not scored as negatives. Excluded:
  B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, D1, D2, D3, D4, D5, D6, G1, H1, H2, H3, H4, H5.
- Claims absent from the system's output are scored **No**, per the frozen extraction rule
  (symmetric silence→No). Defaulted this run: none.
- `evidence` strings from the model are never consulted. The leakage probe showed this model
  confabulates fluently; only the label is scored.
