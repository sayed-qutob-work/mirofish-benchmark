# MiroFish Benchmark — Project Guide & Living Tracker

> **Read me first.** This file is loaded automatically at the start of every Claude Code
> session in this folder. It is the project's memory — the stable *what / why* plus a short
> current-status pointer. The detailed *forward plan* (tasks to execute) lives in **`PLAN.md`** —
> read that next. The full session-by-session technical history lives in **`STATUS_LOG.md`**.
>
> **End-of-session rule (do this every session, not optional):** whenever a session produces
> meaningful work, update before wrapping up — (1) tick the relevant box in **`PLAN.md`**;
> (2) append a new dated entry to the top of **`STATUS_LOG.md`** (full technical history, newest
> first) **and** overwrite the short **"Current status"** block at the bottom of *this* file with
> the latest; and (3) add a matching plain-language entry to the top of **`JOURNEY.md`**'s timeline
> (newest first) and refresh its "Where we are" + "What's next" sections. `JOURNEY.md` is the
> human-readable story for the team — it must not fall behind the technical files.
>
> **Why the split:** this file is loaded into context at the *start of every session*, so keep it
> tight — stable *what / why* + a short status pointer. The unbounded session detail belongs in
> **`STATUS_LOG.md`**, which is *not* auto-loaded. Between these files, a new conversation (or a new
> teammate) can pick up cleanly.

## What this project is

A research paper proposing the **first formal benchmark framework for evaluating LLM-based
multi-agent social simulation systems**, using **MiroFish** as the reference case. It
forecasts the **societal / informational dimension** of cyber crises — public opinion shift,
panic, misinformation spread, polarization — **NOT** attacker/defender or technical dynamics.

Accepted at **PCSAI 2026**; now being strengthened for a journal + more conferences.

## Team & roles

- **Sayed Qutob** (lead, owner of this repo): framework, claim taxonomies, MiroFish setup/runs, scoring scripts.
- **Gaith Salameh**: GDELT pipeline, Reddit download/parsing, first ground-truth coder.
- **Dr. Oula Mardawi** (supervisor): API key + Zep account, methodology sign-off, adjudicates coder disagreements.
- Institution: An-Najah National University, Palestine.

## Core design (settled after the Fable 5 methodology review)

- **Closed claim taxonomy**: for each scenario, a fixed list of 20–40 pre-registered yes/no
  outcome claims, written *before* any simulation runs. This makes confusion-matrix metrics
  (precision/recall/F1/accuracy) valid by defining the true-negative space.
- **Two-scenario, leakage-aware design**:
  - **Scenario A — WannaCry 2017** (counterfactually *perturbed*): validation baseline; has
    partial published ground truth. Used to prove the *method*, not forecasting.
  - **Scenario B — Jaguar Land Rover ransomware, Aug 2025**: post-training-cutoff → a genuine
    forecasting test, not memory. ✅ Feasibility confirmed on real data (see Status Log).
- **Ground truth = GDELT (media tone/volume) + Reddit (Academic Torrents dumps) + documented
  stakeholder statements.** Twitter/X is **excluded** (no free tier since Feb 2026) — state as a limitation.
- **Single-model baseline**: one directly-prompted LLM gets the same trigger document + same
  taxonomy, scored identically. Whatever the result, it's a publishable finding.
- **Metrics honesty**: classification metrics for accuracy/realism/emergent-quality;
  cost–quality curves for scalability; agreement coefficients (kappa/alpha) for consistency.

## Key constraints

- **No API keys yet.** Dr. Oula was emailed ~2026-06-19; reply expected ~2026-06-26.
  Keys needed: an **LLM API key** (~$50–300 budget) and a **Zep Cloud account**. MiroFish
  code itself is open-source/free; the cost is the LLM calls + memory ops it makes at runtime.
- **Deadline:** ~8 weeks from June 2026 (≈ **mid-August 2026**).
- **The critical path is designed to NOT need keys:** taxonomy + ground truth + single-model
  baseline can all be built first. The go/no-go on full MiroFish runs is ~Week 5.

## Files in this project

- `JOURNEY.md` — **plain-language story of the project** (what we did, in simple words, with the
  technical term next to each). Start here if the technical files feel heavy. Update it each session.
- `MiroFish_Benchmark_Paper_Revised.md` — the current paper draft.
- `Methodology_Step_by_Step.md` — plain-language 8-step working plan.
- `Briefing_for_Dr_Oula.md` — the briefing/ask sent to the supervisor.
- `Claude-Rigorous_review_of_MiroFish_multi-agent_research_proposal.md` — the Fable 5 review transcript.
- `compass_artifact_*.md` — feasibility assessment of post-2025 incidents (confirms JLR + data sources).
- `scripts/gdelt_pipeline.py` — the active GDELT puller (`gdeltdoc`, request spacing/backoff, CSV caching).
  (The original stdlib-only `gdelt_probe.py` is archived under `_archive/gdelt_probe_legacy/`.)
- `data/gdelt/` — pulled GDELT timelines (CSVs) + `FINDINGS_gdeltdoc.md` (the JLR cascade result) +
  `gdelt_pipeline_stats.json`. Superseded session-1 probe outputs live in `_archive/gdelt_probe_legacy/`.

## Environment

- Windows 11, PowerShell. **Python 3.12.10** (`python`), pip, and git are installed.
- Run scripts with: `python scripts/<name>.py`
- GDELT `timelinevolraw` is rate-limited (HTTP 429) — space requests out; the real pipeline
  should use the `gdeltdoc` package (`pip install gdeltdoc`).

## Open questions to resolve

1. ~~**Canonical MiroFish repo**~~ ✅ RESOLVED (2026-06-19): it's **`666ghj/MiroFish`** (pinned commit
   `96096ea0`, cloned to `vendor/mirofish/`). Decided by the Zep Cloud dependency. ⚠️ Note for the paper:
   ingestion is ontology-design + Zep-delegated extraction, NOT the local "two-pass LLM process" the draft
   attributes to [3] (`amadad`) — needs an edit. See `docs/phase1_mirofish_analysis.md` §1.
2. **Model cutoff dates** (Llama 4 Aug 2024, DeepSeek-V3 Jul 2024, Qwen2.5 late 2023) are
   load-bearing for the leakage claim and unverified — confirm against official model cards,
   and pin to the model Dr. Oula actually provides.
3. **References to verify** before submission, especially new ones ([16] CMC report) Fable added.

## Next steps

The detailed, checkbox execution plan lives in **`PLAN.md`** — read and work against it.
In brief: the critical path is **Phase 1 (analyze MiroFish)** and the **JLR claim taxonomy**,
both of which need no keys or money; the full GDELT + Reddit ground truth and the single-model
baseline follow; MiroFish runs are last and gated on Dr. Oula's keys (go/no-go ~Week 5).


---

## Current status

> One short summary of where we are, **overwritten each session** (do not append here —
> the full dated history lives in **`STATUS_LOG.md`**).

**As of 2026-06-21 (session 6):** Last analytic Freeze-gate item cleared — wrote
`taxonomies/discrimination_check.md` (v0.1). Key finding: the benchmark's power to *separate*
MiroFish from the single-model baseline is **contingent on [DECISION 3] (sim horizon)** — under a
default 3-day run the discriminating claim set collapses to ~0; a coarse band-covering run yields
~8 strong + ~6 moderate discriminators. Strongest reason yet to fund the coarse run (record against
the Week-5 go/no-go). Strong discriminators: H1–H5 + G1 + D2/D6; C is overclaimed; D5 is out.

**Freeze gate:** ✔ gdeltdoc · ✔ Reddit codebook · ✔ discrimination check ·
~ trigger corpus (awaits URL-pin/sign-off) · ~ extraction rule (3 [DECISION]s open).
**Still open:** pin model · settle [DECISION 1/2/3/3b] · reconcile 3 codebook instrument-naming
flags into `jlr_claims.md` · team URL-pin + sign-off.

**Next (no keys):** reconcile the 3 codebook instrument-naming flags into `jlr_claims.md`, and/or
do the manual GDELT tone-sample spot-check (finalises A3–A5). Model-pinning + the [DECISION]s wait
on Dr. Oula's keys.

**Full session-by-session history:** see **`STATUS_LOG.md`**.
