# Single-Model Baseline Run — Scenario B (JLR)

**Generated:** 2026-08-13T13:39:31+00:00 · **Model:** `qwen2.5:7b-instruct`
**Sampling:** temperature 0.7, 5 seeds [101, 102, 103, 104, 105] ·
**Vote:** majority, ties → No · **Prompt sha256:** `75a3aa143737e20d`

This is [DECISION 1] variant **(a)**, the strong baseline: the model is handed the frozen claim list
and answers each id directly. The prompt is assembled from `taxonomies/jlr_trigger_corpus.md` §3 and
`taxonomies/jlr_claims.md` at run time — never restated here — so the executed prompt cannot drift
from the pre-registered instrument. The exact text is saved as `baseline_prompt.txt`.

## Per-sample behaviour

| Seed | Time | "Yes" count | Missing ids | Format |
|---|---|---|---|---|
| 101 | 0.0s | 3 | 35 | ⚠️ renumbered ids |
| 102 | 0.0s | 28 | 0 | ok |
| 103 | 0.0s | 31 | 0 | ok |
| 104 | 0.0s | 26 | 0 | ok |
| 105 | 0.0s | 3 | 35 | ⚠️ renumbered ids |

## ⚠️ Response validity — read this before the numbers

**2 of 5 samples were malformed.**

The dominant failure is not refusal or hedging: the model answers all 41 questions but
**renumbers them sequentially** (`A1`…`A41`), discarding the real claim ids. Its position-*n*
is then not claim-*n*, so those answers cannot be mapped back — including where a key coincidentally
matches, which is why such samples are not partially salvaged.

The frozen extraction rule says an id missing from the response scores **No**, and that rule is
applied here unchanged. But a malformed sample is not the model forecasting "No" 41 times —
it is the model failing to hold 41 structured keys. **Report the two separately.** A 7B model
at this instruction-following load is at the edge of its competence, and that is itself a finding
about what a cheap local baseline can and cannot be asked to do.

*If this rate is high, the honest options are (a) report as-is under the frozen rule, with the
malformed rate stated, and/or (b) re-run with a hardened output format — chunking the claim list, or
requesting a flat `id: label` list instead of nested JSON — and report both runs. Option (b) changes
only the output format, never a claim, a threshold or the vote rule, so it does not touch the freeze.
Do not silently drop the malformed samples.*


## Run-to-run consistency

| Measured over | Claims that changed answer |
|---|---|
| All 5 samples | 33 of 41 (80%) |
| **Well-formed samples only (3)** | **13 of 41 (32%)** — the figure to report |

**The well-formed figure is the consistency measurement.** A malformed sample votes "No" on every
claim, so including it registers disagreement everywhere and inflates instability toward 100% — that
number measures the output format, not the model's stability.

This is the consistency dimension, partially recovered. The MiroFish multi-seed consistency test was
cut with the runs; this measures the same property for the baseline — how much of its answer is
stable belief and how much is sampling noise.

Unstable across well-formed samples: A2, A3, A6, B1, C1, C2, C3, D2, E1, E6, F2, G1, G3

Read it alongside the leakage probe's decoy finding: this model produces fluent, confident text with
no knowledge behind it. A claim that flips across seeds was never a forecast, whatever the evidence
string said.


## Sensitivity: excluding malformed samples *(secondary — not the reported result)*

Recomputing the majority over the **3 well-formed** samples
(seeds [102, 103, 104]) changes **5 of 41** claims:
A6, C3, D2, G1, G3.

The reported result remains the frozen rule — majority over all 5 samples, missing → No. This
table exists so the effect of the malformed sample is visible rather than buried: it contributes
"No" to every claim, so it can only ever push the result toward No. If a claim flips here, the
headline label for it is partly an artefact of a formatting failure, not a forecast.

## Final predictions (majority vote)

| Claim | Yes votes | Prediction | |
|---|---|---|---|
| A1 | 5/5 | **Yes** | |
| A2 | 1/5 | **No** | ⚠️ split |
| A3 | 4/5 | **Yes** | ⚠️ split |
| A4 | 0/5 | **No** | |
| A5 | 5/5 | **Yes** | |
| A6 | 2/5 | **No** | ⚠️ split |
| B1 | 1/5 | **No** | ⚠️ split |
| B2 | 3/5 | **Yes** | ⚠️ split |
| B3 | 3/5 | **Yes** | ⚠️ split |
| B4 | 3/5 | **Yes** | ⚠️ split |
| B5 | 3/5 | **Yes** | ⚠️ split |
| B6 | 0/5 | **No** | |
| C1 | 1/5 | **No** | ⚠️ split |
| C2 | 1/5 | **No** | ⚠️ split |
| C3 | 2/5 | **No** | ⚠️ split |
| C4 | 3/5 | **Yes** | ⚠️ split |
| D1 | 3/5 | **Yes** | ⚠️ split |
| D2 | 2/5 | **No** | ⚠️ split |
| D3 | 3/5 | **Yes** | ⚠️ split |
| D4 | 3/5 | **Yes** | ⚠️ split |
| D5 | 3/5 | **Yes** | ⚠️ split |
| D6 | 0/5 | **No** | |
| E1 | 1/5 | **No** | ⚠️ split |
| E2 | 3/5 | **Yes** | ⚠️ split |
| E3 | 3/5 | **Yes** | ⚠️ split |
| E4 | 0/5 | **No** | |
| E5 | 3/5 | **Yes** | ⚠️ split |
| E6 | 1/5 | **No** | ⚠️ split |
| E7 | 3/5 | **Yes** | ⚠️ split |
| F1 | 3/5 | **Yes** | ⚠️ split |
| F2 | 1/5 | **No** | ⚠️ split |
| F3 | 3/5 | **Yes** | ⚠️ split |
| F4 | 0/5 | **No** | |
| G1 | 2/5 | **No** | ⚠️ split |
| G2 | 3/5 | **Yes** | ⚠️ split |
| G3 | 2/5 | **No** | ⚠️ split |
| H1 | 3/5 | **Yes** | ⚠️ split |
| H2 | 3/5 | **Yes** | ⚠️ split |
| H3 | 0/5 | **No** | |
| H4 | 3/5 | **Yes** | ⚠️ split |
| H5 | 3/5 | **Yes** | ⚠️ split |

## Files

- `baseline_prompt.txt` — the exact prompt, for the appendix and for replication.
- `baseline_raw_<seed>.txt` — every raw response, unmodified.
- `baseline_samples.json` — per-seed parsed labels + evidence strings (audit only).
- `baseline_predictions.json` — the majority label per claim; consumed by `scripts/score.py`.

## Reproducing

```
ollama pull qwen2.5:7b-instruct
python scripts/baseline_runner.py
```

Fixed seeds and a pinned local model mean a reviewer gets the same run. A hosted API could not offer
this — the weights behind a model name change over time.
