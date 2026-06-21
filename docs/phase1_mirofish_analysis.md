# Phase 1 — Technical Analysis of MiroFish (the System Under Test)

> Deliverable for PLAN.md → "Phase 1 — Analyze MiroFish".
> Method: direct source-code trace of the canonical repository at a pinned commit.
> Author: Sayed Qutob. Date: 2026-06-19.

## 1. Canonical repository resolution

The paper cites two repositories for "MiroFish" ([2] `666ghj/MiroFish`, [3] `amadad/mirofish`).
These are **different codebases**, and only one matches the architecture the paper describes.

| Discriminator (from paper §Phase 1) | `666ghj/MiroFish` | `amadad/mirofish` |
|---|---|---|
| Zep Cloud for memory / graph | **Yes** (`zep-cloud` SDK, core dependency) | No (local JSON graph store) |
| GraphRAG knowledge graph | Yes (built **inside Zep**) | Yes (local `graph_builder.py`) |
| OASIS engine by CAMEL-AI | Yes (`oasis-ai`, `camel-ai`) | Yes (via `scripts/`) |
| ReportAgent w/ ReACT | **Yes** (`report_agent.py`, verified) | "single-pass" report |
| Vue frontend + Python backend | Yes | No (Python-only CLI) |
| LLM access | OpenAI-format API (configurable) | Claude/Codex CLI only |
| DeepWiki architecture ref [4] | Points here | — |

**Decision: `666ghj/MiroFish` is the system under test.** The decisive factor is **Zep Cloud** —
it is the throughline of the whole pipeline (graph construction *and* agent memory) and is exactly
the hosted account Dr. Oula is being asked to provision. `amadad/mirofish` is a separate, smaller
Python-only reimplementation that does local extraction and does not use Zep; it does not match the
paper's described stack.

- **Repo:** https://github.com/666ghj/MiroFish
- **Pinned commit (HEAD of `main` at analysis time, re-derived from the clone via `git rev-parse HEAD`):**
  `96096ea0ff42b1a30cbc41a1560b8c91090f9968` (2026-05-24)
- **Local clone:** `vendor/mirofish/` (shallow, depth 1, pinned to the commit above)
- License: AGPL-3.0. Backend: `backend/app/` (Python, Flask). Frontend (Vue) is irrelevant to the
  pipeline and the cost model and is excluded from this analysis.

### ⚠️ Correction the paper needs (attribution bug)

The paper currently says ingestion uses *"a two-pass LLM process [3]"* (citing `amadad`). In the
**actual system under test (`666ghj`)** that is **not** how extraction works:

- MiroFish's own LLM makes **one** call — to design the **ontology** (the entity/edge *type schema*),
  in `ontology_generator.py`.
- The actual extraction of entity/relationship **instances** from the document is **delegated to Zep
  Cloud**: text is chunked and pushed as "episodes" (`client.graph.add_batch`), and Zep performs the
  entity/edge extraction server-side (`graph_builder.py:294–345`).

So "two-pass LLM extraction" describes `amadad/mirofish`'s local `entity_extractor.py`, **not** the
system the paper benchmarks. **Recommendation:** rewrite the ingestion sentence to "ontology-guided
extraction delegated to Zep Cloud," and either drop "two-pass" or re-attribute it. The ReACT
ReportAgent claim ([4]) **is** correct for `666ghj` (verified in `report_agent.py`).

Also note: "up to one million agents / 23 action types" is an **OASIS capability** [1], not what
MiroFish exercises. MiroFish enables a subset: **13 Reddit actions / 6 Twitter actions**
(`config.py:52–59`).

---

## 2. Pipeline anatomy (5 stages)

For each stage: inputs → outputs, and **where LLM calls vs. Zep operations occur**. The distinction
matters because there are **two separate cost centres**: the configured LLM API key, and the Zep
Cloud account (which runs its own LLMs/embeddings server-side and bills separately and opaquely).

Notation used below: `N` = number of agents (= ontology-typed graph nodes), `C` = number of text
chunks, `R` = number of simulation rounds, `a` = average active agents per round, `P` = number of
platforms run (1 or 2), `S` = number of report sections.

### Stage 1 — Document ingestion + ontology design
`text_processor.py`, `file_parser.py`, `ontology_generator.py`
- **In:** uploaded docs (pdf/md/txt, ≤50 MB). **Out:** cleaned text + an ontology of ≤10 entity types
  (last two forced to `Person`/`Organization` fallbacks) and ≤10 edge types.
- **LLM (MiroFish):** **1 call** (`chat_json`, temp 0.3, input truncated to **50 000 chars**).
- **Zep:** none yet.

### Stage 2 — GraphRAG knowledge-graph construction (delegated to Zep)
`graph_builder.py`
- **In:** cleaned text + ontology. **Out:** a Zep "standalone graph" of typed nodes + edges (facts).
- Text split into chunks (`chunk_size=500`, `overlap=50` → `C ≈ len/450`); ontology pushed via
  `graph.set_ontology`; chunks sent as episodes in batches of 3 (`graph.add_batch`), then polled to
  completion (`episode.get` every 3 s, 600 s timeout).
- **LLM (MiroFish):** **0.**
- **Zep:** `ceil(C/3)` add-batch calls + **server-side entity/edge extraction over `C` episodes**
  (Zep's own LLM/embedding cost — opaque, billed by Zep) + node/edge read-back (paginated).

### Stage 3 — Persona generation + simulation-config generation
`zep_entity_reader.py`, `oasis_profile_generator.py`, `simulation_config_generator.py`
- **Agent selection:** `filter_defined_entities` keeps only nodes whose labels include a custom
  ontology type (bare `Entity`/`Node` nodes are dropped). The survivors are the `N` agents.
- **(a) Persona generation** (`oasis_profile_generator.py`), per agent, parallel (5 workers):
  - **2 Zep `graph.search` calls** (edges + nodes) to enrich the entity context, then
  - **1 LLM call** (`chat.completions`, JSON, temp ~0.7, **no `max_tokens`** → ~2 000-char persona,
    up to 3 retries; falls back to rule-based persona on failure).
  - → **`N` LLM calls + `2N` Zep searches.**
- **(b) Simulation-config generation** (`simulation_config_generator.py`): time config (1) + event
  config (1) + agent-activity configs in **batches of 15** (`ceil(N/15)`); platform config is
  hard-coded (0 LLM).
  - → **`2 + ceil(N/15)` LLM calls.**
- **Out:** OASIS profile files (Reddit JSON / Twitter CSV) + `simulation_config.json` (per-agent
  activity level, active hours, influence weight, stance; time model; initial posts).

### Stage 4 — OASIS social simulation  ← dominant cost
`scripts/run_reddit_simulation.py`, `run_twitter_simulation.py`, `run_parallel_simulation.py`
- **In:** profiles + config. **Out:** a SQLite DB of the simulated social trace (posts, comments,
  likes, follows…), per platform.
- **Rounds are time-derived, not a flat count:**
  `R = total_simulation_hours × 60 / minutes_per_round`. Defaults: `72 h / 60 min` → **`R = 72`**.
  (Note: `config.py` also defines `OASIS_DEFAULT_MAX_ROUNDS=10`, but the runners compute `R` from the
  time model and only truncate if `--max-rounds` is passed; `simulation_manager.py` hands the user a
  command to run rather than auto-applying that cap.)
- **Each round activates a *subset* of agents** (`_get_active_agents_for_round`):
  `target = uniform(agents_per_hour_min, agents_per_hour_max) × time_of_day_multiplier`, further
  gated per-agent by `active_hours` membership and `random() < activity_level`. Each active agent
  performs **one `LLMAction` = 1 LLM call** that round. Concurrency capped at `semaphore=30`.
- Initial posts are `ManualAction`s with pre-written content → **no** LLM generation.
- **Default runs BOTH platforms** (`enable_twitter=True`, `enable_reddit=True`) → `P = 2`, each a full
  simulation over the same agent set.
- → **OASIS LLM calls ≈ `P · R · a`.**

### Stage 5 — Report generation (ReACT)  — verified
`report_agent.py`
- **In:** the Zep graph + the live OASIS env. **Out:** a structured Markdown "future-prediction" report.
- `plan_outline`: **1 LLM call** (+ a Zep context fetch) → 2–5 sections.
- Per section, a **ReACT loop** (`_generate_section_react`): each iteration is 1 LLM call; the agent
  must call retrieval tools **≥3 and ≤5 times** before emitting `Final Answer:` (`max_iterations=5`).
  → ≈ **4–6 LLM calls per section.** Tools: `insight_forge` (auto-decomposes into several Zep
  sub-queries), `panorama_search`, `quick_search` (Zep graph searches), and `interview_agents`
  (drives **live OASIS interviews** = extra LLM calls per interviewed agent × platforms).
- → **Report LLM calls ≈ `1 + S·(4..6) + interviews`**, plus many Zep searches.

---

## 3. Cost model

### 3.1 LLM calls billed to the configured LLM API key

```
L_total ≈   1                       (ontology design)
          + [2 + ceil(N/15)]        (simulation config)
          + N                       (persona generation)
          + P · R · a               (OASIS simulation)   ← dominant term
          + [1 + S·k_sec]           (report; k_sec ≈ 4–6)
          + N_interview             (live agent interviews during reporting)
```

**Key finding:** OASIS cost scales with **active-agents-per-round × rounds × platforms**, *not* with
`N × R`. The time-of-day activation model holds `a` well below `N`. Anyone budgeting "agents ×
rounds" will massively over- or mis-estimate.

### 3.2 Zep Cloud operations (separate, opaque billing)

```
Z_total ≈   ceil(C/3) add-batch + server-side extraction over C episodes
          + 2N  graph.search        (persona enrichment)
          + report-time searches    (insight_forge sub-queries, panorama, quick_search; several per tool call)
          + paginated node/edge reads
```
Zep runs its **own** LLMs/embeddings to do extraction and search; that cost is **not** visible in the
LLM-API-key bill and is the reason a Zep account (not just an LLM key) is required.

### 3.3 Worked examples (default config: H=72, m=60 → R=72, both platforms P=2)

Average time-of-day multiplier in the runner = `(4h×1.5 + 6h×0.05 + 14h×1.0)/24 ≈ 0.85`
(the runner only distinguishes peak/off-peak/other; the finer morning/work multipliers in the config
are **ignored** by the runner — a minor inconsistency worth flagging).

**Small run — N = 30 agents:**
- agents_per_hour (rule default) ≈ min 2, max 6 → mean ~4 → `a ≈ 4 × 0.85 ≈ 3.4` (not candidate-capped).
- OASIS ≈ `2 × 72 × 3.4 ≈ 490`. Personas 30. Config `2 + 2 = 4`. Report `1 + 4×5 ≈ 21`. Interviews ~10.
- **L_total ≈ 1 + 4 + 30 + 490 + 21 + 10 ≈ ~555 LLM calls.**

**Medium run — N = 100 agents:**
- agents_per_hour ≈ min 6, max 20 → mean ~13 → `a ≈ 13 × 0.85 ≈ 11`.
- OASIS ≈ `2 × 72 × 11 ≈ 1 584`. Personas 100. Config `2 + 7 = 9`. Report ~21. Interviews ~10.
- **L_total ≈ ~1 725 LLM calls.**

**Token / dollar estimate (mark as estimate — verify empirically when keys arrive).** Each OASIS
action prompt carries the agent persona (~600 tokens) + feed/timeline context + action schema; ballpark
**~2–3 k input + ~100–300 output tokens per call**. So the small run ≈ **1.1–1.7 M tokens**, the
medium run ≈ **3.5–5 M tokens** — *per simulation run*, before multiplying by seeds. At `gpt-4o-mini`
rates this is dollars, not tens; at a frontier model it is 1–2 orders of magnitude more. This sets the
go/no-go envelope for the $50–300 budget: small/medium runs are affordable on a cheap model; multiple
seeds × both scenarios × a strong model is where budget pressure appears.

> The per-call token figures are **not yet measured** — they depend on OASIS's internal prompt
> construction (in the `oasis-ai` library, not MiroFish). Confirm by instrumenting one real run.

---

## 4. Reproducibility & validity risks (for the benchmark write-up)

1. **No random seed anywhere.** Agent activation uses `random.uniform/sample/random` with no seed set,
   and LLM temperatures are non-zero (ontology 0.3; persona/config ~0.7; OASIS default; report 0.3/0.5).
   → **identical inputs do not reproduce identical runs.** This *forces* the multi-seed design and is
   itself the consistency-dimension signal — but it means single runs are not reproducible. (Highest-
   impact risk for a benchmark.)
2. **Zep Cloud is a proprietary hosted dependency.** Entity extraction *and* agent memory live
   server-side; we cannot pin, audit, or version Zep's internal models → silent drift over time, and a
   hard external dependency for any replication.
3. **Model drift / pinning.** Default model is `gpt-4o-mini` (OpenAI, configurable via `.env`). Pin the
   exact model Dr. Oula provides and confirm its training cutoff predates **Aug 2025** for the JLR
   leakage claim. (`gpt-4o-mini` cutoff ≈ Oct 2023 → clean for JLR, but a weak agent model.)
4. **Input truncation.** Ontology input capped at 50 k chars; config context at 50 k; per-entity
   persona context at 3 k. Long trigger documents are silently truncated → fidelity loss to control for.
5. **OASIS herd-bias limitation** (documented in the OASIS paper [1]) carries into MiroFish.
6. **Report ≠ raw simulation.** The ReACT report is a narrative synthesis over Zep memory + live
   interviews. For scoring our pre-registered claim taxonomy we should extract claims from the
   **simulation DB / structured logs**, not (only) the prose report, to avoid the report agent's own
   LLM framing contaminating the measurement.
7. **Dual-platform default doubles cost** and couples the report stage to a *running* OASIS env (the
   interview tool needs the env alive).

---

## 5. What feeds forward

- **Efficiency dimension of the benchmark:** §3 cost model (LLM calls + Zep ops as functions of
  `N, C, R, a, P, S`), with the worked examples as the budget envelope.
- **Consistency dimension:** risk #1 (no seeds) is the mechanism — repeated seeds quantify run-to-run
  variance directly.
- **Claim extraction (Methodology Step 6):** prefer the simulation DB over the prose report (risk #6).
- **Paper edit required:** §1 correction (ingestion is ontology-design + Zep-delegated extraction, not
  a local "two-pass LLM process"; re-attribute or drop [3] there); note MiroFish uses a *subset* of
  OASIS actions (13 Reddit / 6 Twitter), not the headline "23".

### Open items still to verify
- Per-call token sizes (instrument one real OASIS run once keys arrive).
- Whether `simulation_manager` ever auto-passes `--max-rounds` (it currently emits a command for the
  user; confirm in the UI/runner path actually used).
- Pinned model's official cutoff date (VERIFICATION BACKLOG).
