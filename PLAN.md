# MiroFish Benchmark — Execution Plan

> **The forward plan.** Read `CLAUDE.md` first for project context, then `HANDBOOK.md` if you need
> the full explanation of *why* any of this exists, then work against this file. Tick boxes (`[x]`)
> as tasks complete; when a task is done, also append to `STATUS_LOG.md` and refresh the "Current
> status" block in `CLAUDE.md`.
>
> **Day-by-day schedule with hour estimates: `TIMELINE.md`.**
>
> Legend: `[ ]` todo · `[~]` in progress · `[x]` done · ✂️ = cut from scope (stated as a limitation).

---

## ⚠️ ROUTE CHANGE — 2026-08-10: no API keys, no MiroFish runs

The API keys requested in mid-June never arrived. **Decision: proceed with no paid API access.**
Rationale and full consequences: `HANDBOOK.md` Part 7.

**What this changes:**
- **MiroFish execution → ✂️ cut** (needs an LLM key *and* Zep Cloud; no offline substitute; and
  ~555 calls/run on a 4GB-VRAM laptop is not viable in the remaining time). Reframed as
  fully-specified, cost-modelled, demonstrated-ready future work.
- **Single-model baseline → runs LOCALLY** on `qwen2.5:7b-instruct` via Ollama. Free, offline,
  **and leakage-safe** (**released Sep 2024** « Aug 2025 — cite the release date, not a cutoff; see
  `docs/model_cutoff_verification.md`). Free frontier API tiers were rejected: their training data
  postdates Aug 2025, which would destroy the leakage-safe design.
- **[DECISION 3] (sim horizon) and [DECISION 3b] (institutional agents)** are no longer live choices
  — they become *specified-not-executed*, and the horizon finding becomes a **reported methodological
  contribution** (see `discrimination_check.md` §6.2).
- **Deadline: 2026-08-20.** Scenario A, the realism test, and the emergent-quality checklist are cut.

---

## ⚠️ MACHINE LOSS — 2026-08-18: OS reinstalled, in-progress labels destroyed

The Windows 11 machine was lost and rebuilt as **Fedora Linux**. Everything ever **committed
survived** (the working tree matches `origin/main` exactly). What was lost was precisely the
`.gitignore`d local state:

- `data/reddit/*.jsonl` (474 threads / 5,670 comments) — **regenerable**, re-pulled 2026-08-19.
- `labelling/label.html` — **regenerable** from `scripts/make_labeller.py`.
- **The in-progress Reddit labels — GONE and unrecoverable.** `label.html` autosaved only to
  browser `localStorage` and wrote a file only on an explicit Export, which was never pressed.
  No export exists anywhere on disk.
- Ollama + `qwen2.5:7b-instruct`, and the `gdeltdoc` package.

**Fix applied — `make_labeller.py` now writes a real JSON file to the download folder every 10
coded comments**, and shows a red staleness warning in the header. A future machine loss costs at
most 10 comments. *(This is why the coder output was never `.gitignore`d — but "not ignored" only
helps once the file exists.)*

**Not on the critical path:** Ollama and `gdeltdoc` are **not** being reinstalled. The baseline
predictions and all 5 raw generations are committed, and `score.py` re-scores those files as more
claims resolve. Every remaining script is pure stdlib on stock Python 3.14.

---

## NOW — the 10-day critical path

### Stage 1 — Freeze the instrument ✅ **DONE 2026-08-13** — commit `04262e5`
Decision record: **`taxonomies/freeze_packet.md`** (8 decisions, all approved).
- [x] Reconcile the **3 codebook instrument-naming flags** → now binding definitions in
      `jlr_claims.md` §"Instrument naming". All adopted as the codebook proposed them.
      ⚠️ Surfaced: **D1 and H1 are not independent** (one topic bucket) — disclose in the paper.
- [x] **Pin the trigger corpus URLs** S1–S4 + web.archive.org captures, all dated inside B1, so the
      citable text is *as-published*. ⚠️ Corrected the attacker-claim date **3 Sep → 4 Sep**
      (still inside B1 → leakage design unaffected; the label was simply wrong).
- [x] **[DECISION 1]** = strong baseline (a), handed the claim list; variant (b) cut.
      **[DECISION 2]** = n=5, majority vote, ties → No. **[DECISION 3]/[3b]** = specified-not-executed.
- [x] **Pin the model** = local `qwen2.5:7b-instruct` (Ollama 0.32.9 installed, model pulled).
      ✅ **No official Qwen2.5 cutoff exists** → leakage claim rests on the **Sep 2024 release date**
      (`docs/model_cutoff_verification.md`) **+ empirical probe** (`data/baseline/LEAKAGE_PROBE.md`:
      0/5 target probes knew the incident, 3/3 controls answered).
      ⚠️ Probe finding: the model **confabulates fluently** when it lacks knowledge → score the
      Yes/No label only; treat `evidence` as audit metadata.
- [x] `jlr_claims.md` **and** `jlr_trigger_corpus.md` flipped to **FROZEN v1.0**, dated, committed.

### Stage 2 — Finish the ground truth
- [x] **GDELT** (`gdeltdoc`) pulled and deduped; **A1–A6 resolved** (5 TRUE / 1 FALSE) →
      `taxonomies/jlr_ground_truth.md`. Baseline = **median** (not mean) daily volume.
- [ ] **GDELT tone spot-check** — manually validate a tone sample → finalises A3–A5.
- [x] **Statement archive** → **E1–E7, F1–F4, G2, G3 RESOLVED** (13 claims, **9 TRUE / 4 FALSE**),
      each with a dated primary source + ≥2 corroborations → `taxonomies/statement_archive.md`
      (commit `5438d2d`). *(Was Gaith's — he never contributed; absorbed rather than dropped.)*
      → Ground truth now **19 of 41 resolved**, running balance **14 TRUE / 5 FALSE**.
- [x] **Reddit dumps** — pulled via the **Arctic Shift API** (`scripts/reddit_download.py`), not
      torrents: same archive over HTTP with per-thread selection. **474 threads / 5,670 comments**,
      28 Aug – 30 Nov 2025, 0 thread failures (267 best-effort body-sweep windows timed out, all
      recorded in `manifest.json`). ⚠️ **r/JaguarLandRover does not exist** → r/Jaguar + r/landrover.
      Thread expansion was load-bearing: only **9 of 100** comments in a JLR thread contained "JLR".
- [x] Parse + filter to a JLR-relevant coding pool; band attached from `created_utc`
      (`scripts/build_coding_pool.py`). 5,670 → **1,143 codeable**; 4,260 cut as ordinary marque chat
      (only 64 of 474 threads are incident-related). **Sample = 150**, band-stratified equal
      allocation (37–39 each), fixed seed `20260813`, shuffled. → `data/reddit/POOL_REPORT.md`.
- [x] Written codebook → `taxonomies/reddit_codebook.md` (v0.1): multi-axis A0–A7, definitions +
      anchors + non-examples + edge-case rules, full claim-token coverage, reliability protocol.
- [x] **Labelling tool** → `scripts/make_labeller.py` → `labelling/label.html` (offline, A0–A7,
      none-by-default, A0 gates the rest, band hidden until after the gate, autosave + JSON export).
- [ ] **30-comment pilot** → revise codebook to **v0.2**. *(Solo: Sayed alone. The pilot still earns
      its keep — it surfaces definitions that are ambiguous to the coder himself.)*
- [ ] Code the remaining **120** comments (150 total; cut from 300 for a solo coder).
- [ ] **Reliability — solo route:** test–retest, recode a **50-comment** subset ≥48 h later and report
      intra-coder agreement, stated as a limitation. *(A 40-comment double-coding packet is held ready
      if Abdul Karim frees up an hour — that alone would restore a genuine κ.)*
- [ ] Resolve the **22 Reddit-sourced claims** (B, C, D, G1, H) → `jlr_ground_truth.md`.

### Stage 3 — Local single-model baseline + scoring *(Methodology Step 5 + 7)*
- [x] Install **Ollama** (0.32.9) + pull `qwen2.5:7b-instruct`. Verified offline; ~20–100 s per
      generation on this machine, fine for ~190 short generations. Fallback `:3b` unused so far.
- [x] Write `scripts/baseline_runner.py` — prompt = `jlr_trigger_corpus.md` §3 **verbatim** + the 41
      claims; strict JSON `{claim_id: {label, evidence}}`; **n=5 samples, majority vote, ties → No**;
      any missing id → **No**. Persists every raw output for the released artifact. The prompt is
      *assembled from the frozen files at run time*, never restated in the script, so it cannot drift;
      its sha256 is recorded with the results. Temperature **0.7** (not 0) — at 0 all five samples are
      identical and the consistency measurement would be vacuous.
      ⚠️ **This script caught the 38-vs-41 miscount** by refusing to run when the parsed row count
      disagreed with the instrument's stated total.
- [x] Write `scripts/score.py` — confusion matrix (TP/FP/FN/TN) → precision · recall · F1 · accuracy;
      per-category breakdown; **and the key contrast: performance on the 8 strong discriminators
      (H1–H5, G1, D2, D6) vs the guessable claims.** Both inputs are *parsed from their source files*,
      never restated. Unresolved claims are **excluded, not scored as negatives**.
- [x] **Baseline executed and scored** (commit `42c8cc9`) on the **19 resolved claims**:
      P **0.900** · R **0.643** · F1 **0.750** · Acc **0.684** → `data/baseline/SCORES.md`.
      ⚠️ **"Always answer Yes" scores 0.737 accuracy on this subset — better than the model.** The
      resolved subset is 14T/5F, so constant-Yes is strong *by construction*. Report it next to the
      headline; never quote the subset result standalone.
      ⚠️ **The discriminator table is still EMPTY** — all 8 strong discriminators are Reddit-coded.
      This is the single most important table in the results and the hand-coding is its only unblock.
- [x] Report the baseline's own **run-to-run variance across the 5 samples** — a partial demonstration
      of the consistency dimension that needs no MiroFish run. → `data/baseline/BASELINE_RUN.md`
      §"Run-to-run consistency" + `SCORES.md` §"Metric stability". F1 range **0.353–0.815**
      (**0.769–0.815** excluding the 2 malformed samples); both figures given so neither reading is
      hidden. A spread this size means any system gap smaller than it is not a real difference.

### Stage 4 — Paper + release
- [ ] Apply every edit in **`HANDBOOK.md` Part 8**. Must-fix: the [3] two-pass attribution bug; the
      "23 action types" inflation; the abstract; Contribution 4; §Phase-4 prioritization; a
      Limitations section.
- [ ] Add the results section + promote **horizon–claim alignment** to a named contribution.
- [~] **VERIFICATION BACKLOG:** ✅ model cutoff dates done (2026-08-13) →
      `docs/model_cutoff_verification.md`. Qwen2.5 has **no official cutoff** → cite the Sep 2024
      release date; Llama 4 (Aug 2024) officially sourced; DeepSeek-V3 (Jul 2024) weakly sourced,
      soften or drop. Still to do: **§Scenario B paper edit** (wording in that file §3), the
      **empirical leakage probe**, and verify all references, especially **[16]** (CMC £1.9bn).
- [ ] Clean the repo for public release (README, data dictionary, licence); optional Zenodo DOI.
- [ ] Final read-through → submit by **2026-08-20**.

---

## ✂️ CUT FROM SCOPE — state as limitations, do not attempt

- ✂️ **MiroFish runs** (Methodology Step 6) — blocked on LLM key + Zep Cloud. Framework, cost model,
      extraction rule, and horizon requirement are all fully specified → demonstrated-ready future work.
- ✂️ **Scenario A** (counterfactually perturbed WannaCry) — specified, not executed.
- ✂️ **Agent behaviour realism** (blinded judges) — needs simulated posts.
- ✂️ **Emergent behaviour quality** checklist — needs simulated posts.
- ✂️ **Consistency (MiroFish multi-seed)** — needs runs. Partially substituted by baseline sample variance.

**Optional stretch — only if the paper is finished early:** Zep free tier + local Ollama endpoint,
one minimal smoke run (small N, single platform, few rounds) purely to show the pipeline executes.
**Label it a feasibility demonstration, never a benchmark result.**

---

## Done (kept for context)

### Phase 1 — Analyze MiroFish ✅
- [x] Canonical repo resolved → `666ghj/MiroFish`, pinned commit `96096ea0ff42b1a30cbc41a1560b8c91090f9968`
      (2026-05-24), cloned to `vendor/mirofish/`. Decisive discriminator = Zep Cloud.
      `amadad/mirofish` is a separate Python-only reimplementation — not the system under test.
- [x] 5 stages traced → `docs/phase1_mirofish_analysis.md` §2. **Correction found:** ingestion is
      ontology-design (1 call) + **Zep-delegated** extraction, NOT a local "two-pass LLM process".
      MiroFish uses 13 Reddit / 6 Twitter actions, not the headline 23. ReACT ReportAgent verified.
- [x] Cost model → §3: `L_total ≈ 1 + (2+⌈N/15⌉) + N + P·R·a + (1+S·k)`; dominant term `P·R·a`
      (active agents, NOT N×R). N=30 → ~555 calls; N=100 → ~1725.
- [x] Reproducibility risks → §4. Biggest: **no random seed anywhere** + non-zero temperatures.

### Instrument artifacts ✅
- [x] `taxonomies/jlr_claims.md` — 41 claims, 8 categories, outcome-free, with coding rules.
- [x] `taxonomies/jlr_trigger_corpus.md` — B1 leakage boundary + assembled briefing + verification
      (9/9 stakeholder coverage; attacker identity confirmed public 3 Sep → safely in-trigger).
- [x] `taxonomies/reddit_codebook.md` — multi-axis A0–A7 coding rulebook + reliability protocol.
- [x] `taxonomies/extraction_rule.md` — binary label, symmetric silence→No, codebook reuse,
      multi-seed majority; surfaced the **72-round ≈ 3-day horizon constraint**.
- [x] `taxonomies/discrimination_check.md` — all 41 rated on guessability × addressability.
      **8 strong + 6 moderate discriminators, contingent on the horizon.** C overclaimed; D5 out;
      G1 promoted; H carries the discriminating load.

---

## Decisions & blockers log

- **2026-08-18 — MACHINE LOST, OS reinstalled** (Windows 11 → Fedora Linux). Committed work
  survived intact; the uncommitted Reddit labels did not. Labelling tool hardened with automatic
  file checkpoints so this cannot recur. See the banner at the top of this file.
- **2026-08-19 — deadline reality check.** The 20 Aug date was set by a committee two months ago
  that has since gone silent (website offline, no posts). The Reddit critical path
  (`#4 → #5 → #6 → #7`) has **not started** — 0 of 150 comments coded — so the full-scope paper
  cannot land on 20 Aug. PCSAI 2026 acceptance is already banked and is not at risk. Action:
  confirm the date with Dr. Oula / the committee before spending the remaining time against it.

- **2026-08-10 — ROUTE CHANGE: no API keys.** Proceeding without paid API access. MiroFish execution
  cut; single-model baseline moves to **local Ollama + Qwen2.5** (free, offline, leakage-safe).
  Free frontier API tiers rejected — post-Aug-2025 cutoffs would invalidate the leakage design.
  Deadline set to 2026-08-20. Full rationale: `HANDBOOK.md` Part 7.
- 2026-06-21 — Discrimination check found the benchmark's separating power is contingent on the
  simulation horizon; recorded as a methodological contribution rather than a blocked decision.
- 2026-06-19 — Confirmed Scenario B (JLR) feasible via GDELT probe. Two-scenario design adopted.
- 2026-06-19 — Emailed Dr. Oula for API keys (reply expected ~Jun 26). **Never arrived** → see 2026-08-10.
