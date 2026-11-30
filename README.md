# MiroFish Benchmark

**A formal benchmark framework for evaluating LLM-based multi-agent social simulation systems** — using
[MiroFish](https://github.com/666ghj/MiroFish) as the reference system under test.

The framework forecasts the **societal / informational dimension** of cyber crises — public-opinion shift,
panic, misinformation spread, and polarization — rather than attacker/defender or technical dynamics. An
earlier version was presented at **PCSAI 2026**, where it passed the first selection round; this
repository contains the work to strengthen it for a journal and further conferences.

> **Status (2026-12-01):** work in progress, shared publicly as it stands. The paper draft is not published yet.
> The critical path was deliberately designed to run **without API keys**, and it is now running that
> way: the taxonomy, ground truth, and single-model baseline complete with **no paid API access** —
> the baseline runs locally on an open-weight model (Ollama + Qwen2.5), chosen partly because its
> training cutoff provably predates the scenario. **Full MiroFish execution is out of scope** for this
> version (it requires an LLM key *and* a Zep Cloud account) and is reported as fully-specified,
> cost-modelled future work. See `HANDBOOK.md` Part 7.
>
> **New here? Read [`HANDBOOK.md`](HANDBOOK.md)** — a complete, from-scratch explanation of the project
> that assumes no AI background.

---

## Core design

- **Closed claim taxonomy** — for each scenario, a fixed list of 20–40 pre-registered yes/no outcome claims,
  written *before* any simulation runs, so confusion-matrix metrics (precision/recall/F1/accuracy) are valid.
- **Two-scenario, leakage-aware design:**
  - **Scenario A — WannaCry 2017** (counterfactually *perturbed*): validation baseline with partial published
    ground truth; proves the *method*, not forecasting.
  - **Scenario B — Jaguar Land Rover ransomware, Aug 2025**: post-training-cutoff → a genuine forecasting
    test, not memory recall. ✅ Feasibility confirmed on real data.
- **Ground truth** = GDELT (media tone/volume) + Reddit (Academic Torrents dumps) + documented stakeholder
  statements. Twitter/X is excluded (no free tier) and stated as a limitation.
- **Single-model baseline** — one directly-prompted LLM gets the same trigger document + same taxonomy,
  scored identically. This is the baseline MiroFish must beat to justify its cost. Executed **locally**
  on an open-weight model (Ollama + `qwen2.5:7b-instruct`) so it is free, offline, exactly reproducible,
  and provably uncontaminated by the scenario.
- **Metrics honesty** — classification metrics for accuracy/realism/emergent-quality; cost–quality curves for
  scalability; agreement coefficients (kappa/alpha) for consistency.

## Repository layout

| Path | What it is |
|---|---|
| `HANDBOOK.md` | **Complete explainer — start here.** Assumes zero AI background: every concept, design decision, file, and finding, plus a glossary and a "new teammate, first hour" guide. |
| `TIMELINE.md` | Remaining effort (~55 h), the day-by-day schedule to submission, the pre-agreed cut order, and a solo fallback plan. |
| `CLAUDE.md` | Living project tracker — stable *what / why* + current-status block. |
| `PLAN.md` | The forward execution plan (checkbox tasks). |
| `STATUS_LOG.md` | Full dated technical history, newest first. |
| `JOURNEY.md` | Plain-language story of the project for the team. |
| `MiroFish_Benchmark_Paper_Revised.md` | Current paper draft. |
| `Methodology_Step_by_Step.md` | Plain-language 8-step working plan. |
| `Briefing_for_Dr_Oula.md` | Briefing/ask sent to the supervisor. |
| `taxonomies/` | The pre-registered instruments: JLR claim taxonomy, trigger corpus, extraction rule, Reddit codebook, discrimination check (+ separated ground-truth labels). |
| `docs/phase1_mirofish_analysis.md` | Anatomy + cost model + reproducibility risks of MiroFish. |
| `scripts/gdelt_pipeline.py` | Active GDELT puller (`gdeltdoc`, request spacing/backoff, CSV caching). |
| `data/gdelt/` | Pulled GDELT timelines (CSVs) + findings + stats. |
| `_archive/` | Superseded artifacts kept for provenance (e.g. the session-1 GDELT probe). |

> The third-party MiroFish system itself (`666ghj/MiroFish`, pinned commit `96096ea0`) is **not** vendored
> into this repo — it's git-ignored under `vendor/`. The pin is documented in `CLAUDE.md` for reproducibility.

## Getting started

```bash
# Python 3.12, Windows 11 / PowerShell (also works cross-platform)
pip install gdeltdoc
python scripts/gdelt_pipeline.py
```

Read `HANDBOOK.md` first for full context, then `PLAN.md` for the current task list and
`TIMELINE.md` for the schedule.

## Team

- **Sayed Qutob** 
- **Gaith Salameh**
- **Dr. Oula Mardawi**

An-Najah National University, Palestine.

## Use of AI tools

Claude Code (Anthropic) is used as a development and research assistant — drafting prose, writing the
GDELT/scoring scripts, and maintaining the project trackers (`CLAUDE.md` reflects this working log).
**Load-bearing scientific decisions remain human-owned:** final claim selection and pre-registration,
ground-truth coding and its inter-coder reliability, and supervisory adjudication/sign-off are made by the
named authors. The model evaluated by this benchmark and the single-model baseline are chosen and reported
separately to avoid circularity.

## Status & limitations

- Classification metrics are valid **only** because the claim taxonomy is pre-registered (defines the
  true-negative space). Provisional ground-truth labels are kept in a separate file from the instrument to
  protect pre-registration integrity.
- Scenario B forecasting validity depends on the baseline model's training data predating Aug 2025.
  **Verified 2026-08-13** (`docs/model_cutoff_verification.md`): no official knowledge-cutoff date is
  published for Qwen2.5, so the claim rests on its **September 2024 release date** — ~11 months before the
  incident — rather than a cutoff figure. This is why free frontier API tiers were **rejected**: their
  training data postdates the scenario, which would invalidate the leakage-safe design.
- Twitter/X data is unavailable and excluded; reported as a limitation.
- **MiroFish is not executed in this version** (no LLM key / Zep Cloud account). Consequently the
  *realism*, *emergent-quality*, and *multi-seed consistency* dimensions are specified but not executed;
  *prediction accuracy* is executed on the single-model baseline, and *efficiency* is reported
  analytically from the Phase-1 cost model. Stated explicitly rather than implied.
- Scenario A (perturbed WannaCry) is specified but not executed in this version.
