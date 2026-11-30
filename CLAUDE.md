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

- **NO API KEYS — final. (Decided 2026-08-10.)** The keys requested in mid-June never arrived.
  The project now runs **entirely without paid API access**:
  - **MiroFish execution is CUT** — it needs an LLM key *and* Zep Cloud (proprietary hosted, no
    offline substitute), and ~555 LLM calls/run is not viable locally in the time left.
    Reframed as fully-specified, cost-modelled, demonstrated-ready future work.
  - **The single-model baseline runs LOCALLY** — Ollama + `qwen2.5:7b-instruct`. Free, offline,
    and **leakage-safe** (**released Sep 2024**, ~11 months before the 31 Aug 2025 incident).
    ⚠️ Cite the **release date, not a cutoff** — no official Qwen2.5 cutoff exists
    (verified 2026-08-13 → `docs/model_cutoff_verification.md`).
  - **Free frontier API tiers were rejected**: their cutoffs postdate Aug 2025, so they have read
    about the JLR attack — using one would destroy the leakage-safe design (contribution #2).
  - Full rationale + consequences per evaluation dimension: **`HANDBOOK.md` Part 7**.
- **Deadline: 2026-08-20**, with part-time availability. Day-by-day plan with hour estimates:
  **`TIMELINE.md`**.
- **Also cut:** Scenario A (perturbed WannaCry), the realism test, the emergent-quality checklist —
  all stated as limitations, not hidden.

## Files in this project

- `HANDBOOK.md` — **the complete explainer.** Assumes zero AI background: every concept, every design
  decision, every file, every finding, plus a glossary and a "new teammate, first hour" guide.
  Point anyone joining the project here first.
- `TIMELINE.md` — how much time the work needs, day-by-day to the 20 Aug deadline, plus the
  cut-in-this-order list and a solo fallback plan.
- `JOURNEY.md` — **plain-language story of the project** (what we did, in simple words, with the
  technical term next to each). Start here if the technical files feel heavy. Update it each session.
- `MiroFish_Benchmark_Paper_Revised.md` — the current paper draft.
- `Methodology_Step_by_Step.md` — plain-language 8-step working plan.
- `Briefing_for_Dr_Oula.md` — the briefing/ask sent to the supervisor.
- `Claude-Rigorous_review_of_MiroFish_multi-agent_research_proposal.md` — the Fable 5 review transcript (kept locally only; removed from the repo history on 2026-12-01).
- `compass_artifact_*.md` — feasibility assessment of post-2025 incidents (confirms JLR + data sources).
- `scripts/gdelt_pipeline.py` — the active GDELT puller (`gdeltdoc`, request spacing/backoff, CSV caching).
  (The original stdlib-only `gdelt_probe.py` is archived under `_archive/gdelt_probe_legacy/`.)
- `data/gdelt/` — pulled GDELT timelines (CSVs) + `FINDINGS_gdeltdoc.md` (the JLR cascade result) +
  `gdelt_pipeline_stats.json`. Superseded session-1 probe outputs live in `_archive/gdelt_probe_legacy/`.

## Environment

- ⚠️ **Machine changed 2026-08-18: the Windows 11 box was lost and rebuilt as Fedora Linux
  (bash).** **Python 3.14.6** (`python` / `python3`), pip, and git are installed. What the OS
  loss cost is recorded in `STATUS_LOG.md` (session 9) — in short: nothing that was committed,
  but the in-progress Reddit labels were never exported and are gone.
- Run scripts with: `python3 scripts/<name>.py`
- **Every script on the remaining critical path is pure stdlib** — `build_coding_pool.py`,
  `make_labeller.py`, `score.py`, `baseline_runner.py`, `reddit_download.py`. No venv, no pip.
- `gdeltdoc` (the only third-party dep) is needed **only** to re-run `gdelt_pipeline.py`. That
  pull is done and committed, so it is not needed again: `pip install gdeltdoc` if it ever is.
- **Ollama is NOT reinstalled and is NOT on the critical path.** The baseline predictions and all
  5 raw generations are committed; `score.py` re-scores those files as more claims resolve. Ollama
  is only required to *re-run* the baseline (`baseline_runner.py`) or the leakage probe.
- GDELT `timelinevolraw` is rate-limited (HTTP 429) — space requests out; the real pipeline
  should use the `gdeltdoc` package.

## Open questions to resolve

1. ~~**Canonical MiroFish repo**~~ ✅ RESOLVED (2026-06-19): it's **`666ghj/MiroFish`** (pinned commit
   `96096ea0`, cloned to `vendor/mirofish/`). Decided by the Zep Cloud dependency. ⚠️ Note for the paper:
   ingestion is ontology-design + Zep-delegated extraction, NOT the local "two-pass LLM process" the draft
   attributes to [3] (`amadad`) — needs an edit. See `docs/phase1_mirofish_analysis.md` §1.
2. ~~**Model cutoff dates**~~ ✅ RESOLVED (2026-08-13) → `docs/model_cutoff_verification.md`.
   **There is no official Qwen2.5 cutoff date** — the "late 2023" figure has a broken citation chain
   (the GitHub issue the community list cites does not state it). The leakage claim now rests on the
   **September 2024 release date** (~11 months before the incident), which *is* officially documented.
   Llama 4 (Aug 2024) is officially sourced; DeepSeek-V3 (Jul 2024) is weakly sourced — soften or drop.
   ⚠️ Remaining: run the **empirical leakage probe** (ask the local model about JLR, save the
   transcript) once Ollama is installed — stronger evidence than any date citation.
3. **References to verify** before submission, especially new ones ([16] CMC report) Fable added.

## Next steps

The detailed, checkbox execution plan lives in **`PLAN.md`**; the schedule lives in **`TIMELINE.md`**;
the *why* behind everything lives in **`HANDBOOK.md`**. In brief, the remaining critical path is:
**(1)** freeze the instrument → **(2)** finish the ground truth (Reddit dumps + coding is the long
pole; statement archive in parallel) → **(3)** run + score the **local** single-model baseline →
**(4)** rewrite the paper honestly for what was and wasn't executed. MiroFish runs are cut.


---

## Current status

> One short summary of where we are, **overwritten each session** (do not append here —
> the full dated history lives in **`STATUS_LOG.md`**).

**As of 2026-08-13 (session 8) — 🔒 INSTRUMENT FROZEN · Reddit data in · ready to code.**

**The project is now SOLO.** Gaith never contributed and is unresponsive; Abdul Karim is in final
exams. → No inter-coder κ: use the pre-planned **test–retest** fallback (recode ~50 comments ≥48 h
later, report intra-coder agreement, state as a limitation). A **40-comment double-coding packet** is
held ready if Abdul Karim frees up an hour — that alone restores a real κ. Sample cut **300 → 150**.

**🔒 FROZEN v1.0** — `taxonomies/jlr_claims.md` + `jlr_trigger_corpus.md`, commit **`04262e5`**.
That commit timestamp *is* the pre-registration evidence. Decision record:
**`taxonomies/freeze_packet.md`**. All 8 freeze decisions applied; notable ones: D1/H1 share one topic
bucket (**not independent** — say so in the paper) · r/JaguarLandRover doesn't exist → r/Jaguar +
r/landrover · D4's denominator restated (r/UKJobs = 1 pool comment) as a disclosed deviation ·
baseline = strong variant (a), n=5 majority, ties→No · trigger sources pinned to B1-dated archives.

**⚠️ Leakage claim rebuilt.** "Qwen2.5 cutoff late 2023" has a **broken citation chain** — no official
cutoff exists (`docs/model_cutoff_verification.md`). Now rests on the **Sep 2024 release date**, and is
corroborated empirically: **`data/baseline/LEAKAGE_PROBE.md`** — 0/5 target probes showed incident
knowledge, 3/3 controls answered. ⚠️ The decoy probe showed the model **confabulates fluently** when it
lacks knowledge → score the Yes/No label only, never the `evidence` string.

**Data ready.** 474 threads / **5,670 comments** pulled via the Arctic Shift API →
**1,143 codeable pool** → **150 sampled**, band-stratified (37–39 each), seed `20260813`.
Ollama 0.32.9 + `qwen2.5:7b-instruct` installed and working.

**Critical path — Sayed's next action:** open **`labelling/label.html`** and code the **30-comment
pilot** (~1 h), then export. Everything after that is mine: codebook → v0.2, the remaining 120,
κ/test–retest, the statement archive (13 claims), the baseline run, scoring, and the paper draft.

**Full session-by-session history:** see **`STATUS_LOG.md`**.
