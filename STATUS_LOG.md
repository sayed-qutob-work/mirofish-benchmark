# MiroFish Benchmark — Status Log (full history)

> Detailed, dated technical record of every working session. **Append a new entry per
> session, newest at the top.** This file is the project's append-only archive — it is
> *not* loaded automatically into Claude Code sessions, so it can grow without bound.
>
> The short "Current status" summary lives in **`CLAUDE.md`** (overwrite it each session
> with the latest); the plain-language story lives in **`JOURNEY.md`**. This file is the
> deep technical detail behind those.

---

### 2026-08-10 (session 7) — ROUTE CHANGE: no API keys · onboarding docs · replanned to a 20 Aug deadline

- **Context.** The API keys requested in mid-June never arrived. New hard deadline: **2026-08-20**
  (10 days, part-time availability).
- **DECISION — proceed with no paid API access.** Recorded in `PLAN.md` §Decisions and `CLAUDE.md`
  §Key constraints; full rationale in `HANDBOOK.md` Part 7.
  - **MiroFish execution CUT.** It requires an LLM key **and** Zep Cloud (proprietary hosted graph +
    memory; no offline substitute in this codebase). Even pointing its LLM calls at local Ollama,
    ~555 calls/run at N=30 with ~2–3k-token prompts on a 16 GB / 4 GB-VRAM machine is many hours per
    run × seeds × 2 platforms — not viable alongside writing a paper in 10 days. Reframed as
    fully-specified, cost-modelled, demonstrated-ready future work.
  - **Single-model baseline moves LOCAL** — Ollama + **`qwen2.5:7b-instruct`** (fallback `:3b`).
    Chosen because it is (a) free/offline, (b) **leakage-safe** — cutoff ~late 2023 « Aug 2025,
    (c) already named in the paper as an open-weight model of this class, (d) exactly reproducible
    by other groups (downloaded weights can't silently drift the way a hosted API can).
    Workload is small: 38 claims × n=5 ≈ 190 short generations ≈ 1.5–2 h unattended.
  - **Free frontier API tiers explicitly REJECTED.** Every current free-tier frontier model has a
    training cutoff *after* Aug 2025 → it has read about the JLR attack → using one would destroy the
    leakage-safe design, which is the paper's contribution #2. Free is not free if it invalidates
    the method.
  - **[DECISION 3] (sim horizon) / [3b] (institutional agents)** are no longer live forks — they
    become *specified-not-executed*, and the horizon finding is promoted to a **reported
    methodological contribution** ("horizon–claim alignment") rather than a blocked budget decision.
- **Wrote `HANDBOOK.md`** — the complete from-scratch explainer, assuming **zero** AI background, for
  the team and any new collaborator. 11 parts: the 60-second version · AI
  fundamentals (LLMs, training cutoffs, agents, multi-agent simulation, MiroFish's 5 stages,
  benchmarks, ground truth, **confusion matrix / precision / recall / F1 worked numerically**, why
  the claim space must be closed, pre-registration, κ/α, leakage, baselines, discrimination) · what
  the paper claims · the design piece-by-piece · **the 7 findings we already have** · a map of every
  file · the no-API decision · **a concrete paper edit list (12 items)** · what's left · a 40-term
  glossary · a "new teammate, first hour" onboarding path with three house rules.
- **Wrote `TIMELINE.md`** — plain-words schedule: **≈55 h of work remaining vs ≈50 h available**;
  13 jobs with hour estimates and owners; the critical path identified (**Reddit dumps → pool →
  pilot → coding → κ → scoring → paper**); a day-by-day 10-day plan; a **pre-decided cut order**
  (5 levels) so scope-cutting isn't improvised on day 8; three things that may never be cut
  (pre-registration timestamp, double-coding + reliability, the limitations section); and a **Plan B
  — solo** using **test–retest (intra-coder) reliability** if Gaith is unavailable.
- **Rewrote `PLAN.md`** around the no-API route: 4 stages (freeze → ground truth → local baseline +
  scoring → paper/release), an explicit ✂️ CUT section (MiroFish runs, Scenario A, realism test,
  emergent-quality checklist), and completed work moved to a "Done" section.
- **Dimension status under the new route** (must be stated plainly in the paper): prediction accuracy
  ✅ executed (baseline) · efficiency ✅ reported analytically (Phase-1 cost model) · consistency 🟡
  partial (baseline sample-to-sample variance) · realism ⬜ and emergent-quality ⬜ specified-not-executed.
  Three of the paper's four contributions never needed a MiroFish run; the fourth is rewritten.
- **Next:** start the Reddit dump download **today** (nothing else on the critical path can begin
  without it); in parallel freeze the instrument (3 naming flags · URL-pin · pin model · flip to
  FROZEN v1.0), hand the statement archive (E/F/G2/G3) to Gaith, and install Ollama.

### 2026-06-21 (session 6) — Discrimination check done (Freeze-gate item cleared)
- **Wrote `taxonomies/discrimination_check.md` (v0.1)** — the last open analytic Freeze-gate item. Rated all
  **38 claims on two axes**: **G** = guessability from the §3 trigger *alone* (with a strict hindsight-bias
  guardrail — known outcomes bracketed; rating is about *predictability*, not correctness), and **M** =
  whether MiroFish can actually resolve it per `extraction_rule.md`. **Discrimination = the intersection**
  (hard-to-guess **AND** in-scope), not low guessability alone.
- **Headline finding — the separating power is contingent on [DECISION 3] (horizon).** With a band-covering
  coarse run there are **~8 strong + ~6 moderate** discriminating claims → real headroom. Under the
  **default 3-day run the discriminating set collapses to ~0** (surviving B1 claims are mostly G-High). So
  the horizon fork is **not** just cost/coverage — it decides whether the benchmark can discriminate **at
  all**. Strongest reason yet to fund the coarse run; record against the Week-5 go/no-go.
- **Corrected the pre-flag (treated it as a hypothesis, not a conclusion):** strong discriminators are
  **H1–H5 + G1 + D2/D6**; **C is overclaimed** (bailout-vs-corporate-welfare is a predictable frame, and
  Tata's foreign ownership is *in the trigger* → C2 guessable) — **H3** carries the polarisation load, not C;
  **D5 is out** (attacker identity is in-trigger); **D3** is only moderate. Category **E** discrimination is
  contingent on **[DECISION 3b]** (do institutions instantiate as posting agents?).
- **Honesty bound:** this establishes **potential** separation only; **actual** separation is empirical
  (needs the Step-5 baseline run + Step-6 MiroFish runs). Optional cheap corroboration: one single-shot
  forecast with the *pinned* model over §3 (a robustness nicety, not a freeze blocker, not the baseline).
- **Freeze gate now:** ✔ gdeltdoc · ✔ Reddit codebook · ~ trigger corpus (awaits URL-pin/sign-off) ·
  ~ extraction rule (3 [DECISION]s) · **✔ discrimination check**. **Still open:** pin model · settle
  [DECISION 1/2/3/3b] · reconcile 3 codebook instrument-naming flags · team URL-pin + sign-off.
- **Next (no keys):** reconcile the 3 codebook instrument-naming flags into `jlr_claims.md`, and/or do the
  manual GDELT tone-sample spot-check (finalises A3–A5). Model-pinning + the [DECISION]s wait on Dr. Oula.

### 2026-06-19 (session 5c) — Extraction rule drafted (Freeze-gate item) + horizon constraint found
- **Wrote `taxonomies/extraction_rule.md` (v0.1)** — the fixed recipe turning each system's output into a
  Yes/No per claim, identical for both, pre-registered before runs. Core: binary label · **symmetric
  silence→No** made concrete per system · MiroFish scored from the **SQLite social-trace DB, not the ReACT
  prose report** (§4 risk #6) · **reuse `reddit_codebook.md`** over simulated posts for B/C/D/G1/H (clean
  mapping) · analogs flagged for A (sim discussion = "media"), E (entity→agent action), F/G2/G3 (content-
  mention) · **multi-seed majority** aggregation (ties→No), per-seed spread = the consistency measurement.
- **Found a hard constraint:** MiroFish's default horizon is **72 rounds = 72 sim-hours ≈ 3 days**, but the
  claims span **90 days (B1–B4)** → a default run **can't populate B2–B4** (those claims would all be
  No-by-silence). Proposed fix: coarsen round granularity to ~1 round/day → R≈90. **Caveat (review):**
  this is **not** cost-neutral — active agents `a→N` once the sub-hourly diurnal throttle lifts, so net
  cost is unknown until an instrumented run; it's also a **validity** trade (coarsening weakens the
  emergent H-signal MiroFish should win on). A fine-grained hourly 90-day run (R≈2160) is budget-infeasible.
- **3 [DECISION] forks left for the team** (not silently chosen): baseline strength (strong/handed-the-
  questions vs symmetric free-gen) · sampling `n`+model · **sim horizon**. Also: write the fixed
  entity→agent lookup for category E; decide scope for weak-analog claims (A/F2/G3).
- **Freeze gate now:** ✔ gdeltdoc · ✔ Reddit codebook · ~ trigger corpus · ~ extraction rule. **Still
  open:** discrimination check · pin model.
- **Next:** the **discrimination check** (confirm enough claims — esp. C, D2/D3/D6, H — aren't guessable
  from the trigger by single-shot reasoning, so the benchmark can separate systems). No keys.

### 2026-06-19 (session 5b) — JLR trigger corpus drafted + verified (Freeze-gate item)
- **Wrote `taxonomies/jlr_trigger_corpus.md` (v0.1)** — the outcome-free, entity-rich **input** fed
  identically to MiroFish and the single-model baseline. Drew the **B1 leakage boundary** from the dated
  public record (web research: BBC 2 Sep; the **3 Sep** "Scattered Lapsus$ Hunters"/"Rey" Telegram claim;
  Wikipedia timeline): an explicit ✅ INSIDE (≤7 Sep) vs ⛔ OUTSIDE table mapping each post-7-Sep outcome
  to the claim it would leak (Unite/MP 17 Sep, DBT+SMMT 19 Sep, £50m/wk + restart 22–23 Sep, ~£1.5bn loan
  late Sep, £1.9bn CMC 22 Oct, BoE 7 Nov).
- **Assembled the actual trigger briefing (§3)** and **verified it (§4):** every sentence traces to a
  ≤7-Sep fact, and **9/9 stakeholder classes** the taxonomy reasons about are named → non-degenerate graph.
- **Reconciled the richness-vs-leakage tension** (Phase-1 finding): the attacker identity was *public on
  3 Sep* (in B1) so it can be included without leaking — but government/Unite/MP **actions** are all post-B1,
  so E1/E2/E3/G2/C1–C3 stay **genuine forecasts**. Flagged for the discrimination check: **D5** (attacker
  identity) is now low-power for both systems; discriminating load stays with **H** + D2/D3/D6.
- **Freeze gate now:** ✔ gdeltdoc · ✔ Reddit codebook · **~ trigger corpus** (drafted+verified; awaits team
  URL-pin + sign-off). **Still open:** extraction rule · discrimination check · pin model.
- **Next:** the **extraction rule** (MiroFish DB/logs → claim label, + baseline output → label, silence→No
  for both) — no keys; it also formalises the §5 "same input to both" requirement. Then the discrimination check.

### 2026-06-19 (session 5) — Reddit coding codebook drafted (Freeze-gate item cleared)
- **Wrote `taxonomies/reddit_codebook.md` (v0.1)** — the shared definitions Sayed + Gaith use to hand-code
  Reddit comments. Built for **inter-coder reliability**, not just coverage: a **multi-axis** scheme (A0–A7:
  on-topic gate · topic/frame · sentiment-JLR · sentiment-gov · blame targets · sympathy targets · bailout
  stance · content flags), each category with a decision rule + anchor example + non-example, plus standing
  edge-case rules (sarcasm, quoting others, mixed sentiment) and a coding order.
- **Full claim-token coverage table** (§10): every Reddit-sourced token in B/C/D/G1/H maps to a field.
- **Raised 3 instrument-naming flags** to reconcile back into `jlr_claims.md` at freeze (didn't silently
  resolve): topic bucket `supply-chain-impact`(D1) vs `economic/jobs`(H1); H4 sentiment referents gov/JLR;
  blame-name unification `blame-JLR-security`(B3) vs `blame JLR management`(C4) vs generic `blame-JLR`(H5).
- **Kept outcome-free** (definitions on principle, not fitted to `jlr_ground_truth.md`). Reliability protocol
  written: ~30-comment pilot → revise to v0.2 → split full coding with ~15–20% double-coded overlap → κ/α
  (proposed ≥0.67) → Dr. Oula adjudicates. **Freeze-gate "Reddit codebook" item ✔.**
- **Freeze gate now:** ✔ gdeltdoc re-pull · ✔ Reddit codebook. **Still open:** extraction rule · trigger
  corpus (outcome-free + entity-rich) · discrimination check · pin model.
- **Next:** assemble/verify the **early-September trigger corpus** (outcome-free + entity-rich, ties to Phase 1)
  — or write the **MiroFish→label extraction rule**. Both no-keys.

### 2026-06-19 (session 4) — GDELT re-pull (gdeltdoc); media claims A1–A6 resolved
- Built `scripts/gdelt_pipeline.py` (uses `gdeltdoc`, request spacing + 429 backoff, CSV caching).
  Pulled broad + cyber volume/tone (122 days each) + deduped article samples. Captured the
  **cyber volume series** the probe lost to 429. Outputs in `data/gdelt/` (+ `FINDINGS_gdeltdoc.md`,
  `gdelt_pipeline_stats.json`).
- **Resolved claims A1–A6**: 5 TRUE / 1 FALSE → recorded in `taxonomies/jlr_ground_truth.md`.
- **Methodology fix (important):** the broad baseline must be the **median**, not the mean. August
  daily counts are right-skewed by routine automotive-news days (Aug 1=49, Aug 5=65…); the mean
  (15.2) inflated the baseline and pushed **A1 to a false-negative boundary (4.94× < 5)**. Median
  (10) gives a clean **7.5×** spike. Cascade conclusion is robust either way. Updated the GDELT
  baseline definition in `jlr_claims.md` (v0.3) accordingly; `gdeltdoc` Freeze-gate item cleared.
- **Still open:** manual spot-check of a tone sample before A3–A5 tone labels are final.
- **Next:** Reddit codebook (unblocks ~24 claims; needs Sayed + Gaith) or the trigger corpus.

### 2026-06-19 (session 3) — JLR claim taxonomy drafted
- **Drafted the Scenario B claim taxonomy** → `taxonomies/jlr_claims.md` (**DRAFT v0.2, 38 yes/no claims**)
  across 8 categories: media cascade, opinion, polarization, cascade/panic/misinfo, stakeholders, magnitude,
  timeline, and an **emergent/dynamic** category (H) — the claims a single-shot LLM can't easily guess, which
  give the benchmark power to *separate* MiroFish from the baseline.
- **Kept the instrument outcome-free** (pre-registration integrity): provisional labels live in a separate
  `taxonomies/jlr_ground_truth.md`. Added a binding **silence→"No"** scoring convention (symmetric across
  both systems) and pinned one GDELT series per tone claim.
- **Reconciled a real tension** the Phase-1 finding exposed: MiroFish builds agents from entities in the
  *trigger doc*, but the leakage rule wants a thin early trigger → the trigger must be a *small early-Sep
  corpus* that is both outcome-free AND entity-rich. Captured as a Freeze-gate item.
- **NOT frozen yet** — `jlr_claims.md` has a Freeze gate (extraction rule · trigger corpus · discrimination
  check · Reddit codebook · `gdeltdoc` re-pull · pin model) to clear before Step 3 counts as pre-registered.
- **Next:** either write the Reddit codebook + run the `gdeltdoc` re-pull (both no-keys), or assemble/verify
  the early-September trigger corpus.

### 2026-06-19 (session 2) — Phase 1 complete
- **Resolved the canonical repo:** **`666ghj/MiroFish`**, pinned commit `96096ea0` (2026-05-24), cloned
  to `vendor/mirofish/`. Decided by the Zep Cloud dependency (graph build + agent memory). `amadad/mirofish`
  is a separate Python-only reimplementation (local JSON graph, no Zep) and does NOT match the paper's stack.
- **Traced all 5 stages from source** and wrote `docs/phase1_mirofish_analysis.md` (anatomy + cost model +
  reproducibility risks).
- **Cost model:** dominant term is `P·R·a` (platforms × rounds × *active*-agents-per-round), NOT N×R —
  OASIS throttles activation by a time-of-day model. Worked examples: N=30 → ~555 LLM calls; N=100 → ~1725
  (dual-platform, R=72). Two separate cost centres: the LLM API key AND Zep (opaque, server-side extraction).
- **Two findings the paper must absorb:** (1) extraction is ontology-design (1 call) + **Zep-delegated**
  instance extraction — the "two-pass LLM process [3]" attribution to `amadad` is wrong for the system under
  test; (2) MiroFish uses a *subset* of OASIS actions (13 Reddit / 6 Twitter), not the headline "23".
  ReACT ReportAgent ([4]) is verified correct in code.
- **Biggest reproducibility risk found:** no random seed is set anywhere (+ non-zero temps) → single runs
  are not reproducible; this justifies the multi-seed design and is the consistency-dimension signal.
- **Next session:** JLR claim taxonomy (`taxonomies/jlr_claims.md`) — no keys needed; or upgrade the GDELT
  probe with `gdeltdoc`. Still open: measure per-call token sizes by instrumenting a real OASIS run (needs keys).

### 2026-06-19 — Project setup + GDELT feasibility probe
- **Set up the project in Claude Code.** Read all source docs + the Fable 5 review + feasibility report.
- **GDELT feasibility probe (Scenario B) — PASSED.** Ran `scripts/gdelt_probe.py`. JLR shows a
  real media cascade: coverage ~6–8/day baseline → **75 on Sep 2** (~10×), peak 161 on Oct 6,
  3,399 articles total; tone troughs at the incident (Sep 3, −4.78) and the £1.9bn CMC report
  (Oct 21, −7.97). Scenario B is feasible on real data. Details: `data/gdelt/FINDINGS.md`.
- **Dr. Oula emailed** for API keys (~2026-06-19); reply expected ~2026-06-26.
- **Created CLAUDE.md** as the living tracker.
- **Next session should start with:** Phase 1 — identify the canonical MiroFish repo and analyze it.
