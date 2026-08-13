# Extraction Rule — Scenario B (JLR)  *(DRAFT v0.1 — Freeze-gate artifact)*

> **What this is.** The fixed, written recipe for turning each *system's* output into a **Yes/No
> predicted label** for every claim in `jlr_claims.md` — applied **identically** to MiroFish and the
> single-model baseline. It must be pre-registered (frozen) **before** any run, so labels can't be
> nudged after seeing results. It is a **Freeze-gate** item in `jlr_claims.md`.
>
> **Scope.** This governs the two *prediction* sources only:
> - **MiroFish** — labels read from its **simulation DB** (not its prose report).
> - **Single-model baseline** — labels read from a directly-prompted LLM's structured answer.
>
> **Ground truth is NOT covered here** — it comes from the coding protocol (`reddit_codebook.md` +
> GDELT + the statement archive) and lands in `jlr_ground_truth.md`. The three label columns are then
> compared → one confusion matrix per system.
>
> **Status: DRAFT v0.1.** Three research-design forks are marked **[DECISION]** for the team /
> Dr. Oula — they change the comparison and must be settled at freeze, not guessed. Author: Sayed
> Qutob. Created 2026-06-19.

---

## 1. Core principles (apply to every claim, both systems)

1. **One Yes/No per claim per system.** No "maybe", no partial credit. The confusion-matrix math
   (`jlr_claims.md` §"How each system is scored") requires a binary.
2. **Silence / non-commitment → No (negative), symmetric.** If a system does not surface a claim — or
   hedges without committing — its label is **No**. Applied **identically** to both systems; this is
   the binding convention from `jlr_claims.md` §"Silence → No". A hedge ("possibly", "unclear") = No.
3. **Same input to both** (`jlr_trigger_corpus.md` §3, verbatim). MiroFish ingests it as its document;
   the baseline receives it as context. No extra information enters either wrapper.
4. **Deterministic extraction.** The rule must be specific enough that two people extracting
   independently from the *same* system output assign the *same* label. Where judgement enters
   (reading simulated posts), it uses the **same `reddit_codebook.md` instrument** as ground-truth
   coding, with the same inter-coder agreement check.
5. **MiroFish source = the SQLite social-trace DB** (posts/comments/actions across rounds;
   `docs/phase1_mirofish_analysis.md` §2 Stage 4) — **never the ReACT prose report** (§4 risk #6: the
   report is a separate LLM's summary, not the raw simulated behaviour).
6. **Extractors are blind across the wall.** Whoever labels system output does not look at
   `jlr_ground_truth.md`; ground-truth coders do not look at system output. Both label against the
   frozen `jlr_claims.md` only.

---

## 2. Single-model baseline → label

- **Prompt =** trigger corpus (§3) + the **claim list** + an instruction to return, **for each claim
  id**, a strict `Yes` / `No` and a one-line evidence string. Hedge/refusal/omission → **No** (rule 2).
- **Output schema:** `{claim_id: {label: "Yes"|"No", evidence: "..."}}`. Any id missing from the
  response → **No**.
- **Label = the stated `Yes`/`No`.** Evidence is for audit only; it does not change the label.
- **[DECISION 1 — baseline strength & symmetry].** Two defensible variants:
  - **(a) Strong baseline (recommended primary):** baseline is handed the taxonomy and answers each
    claim directly (above). This is the *toughest cheap competitor* — if MiroFish beats a baseline that
    was literally given the questions, the result is strong; if not, also publishable.
  - **(b) Symmetric free-generation (robustness check):** baseline is asked only to "forecast the
    public reaction" as free text; we then run the **same `reddit_codebook.md` extraction** over its
    text as we do over MiroFish's posts. Maximally apples-to-apples.
  - *Recommendation:* run **(a) as primary**, **(b) as a reported robustness check**. Settle at freeze.
- **[DECISION 2 — sampling].** Baseline temperature/sampling: either temp 0 single-shot, or `n` samples
  with **majority vote** per claim (ties → No). Recommend `n=5` majority to mirror MiroFish's multi-seed
  treatment and give a fair central estimate. Pin the model (= the one MiroFish uses; VERIFICATION BACKLOG).

---

## 3. MiroFish → label

**Input:** the simulation DB (all simulated posts/comments/actions, per round, per platform).
**Procedure:** treat the simulated posts as a synthetic discussion corpus and run the **exact same
instrument** used on real Reddit, then apply each claim's coding rule from `jlr_claims.md`.

### 3a. Time mapping (rounds → bands) — and a hard horizon constraint
Claims use 90-day bands (B1–B4). MiroFish's **default horizon is 72 rounds = 72 simulated hours ≈ 3
days** (`R = sim_hours×60/min_per_round`; defaults 72 h / 60 min). **A default run cannot populate
B2–B4 at all.** Resolve before running:
- **[DECISION 3 — simulation horizon].** To make band/time/persistence claims (A2, A6, G1, H1–H3,
  D-dynamics) addressable, set the round granularity so ~90 rounds cover ~90 days — e.g.
  `minutes_per_round ≈ 1440` (1 round ≈ 1 simulated day) with `total_simulation_hours ≈ 2160` → `R ≈ 90`.
  Map rounds to bands proportionally: round-day `d` → B1 (d 0–7), B2 (8–21), B3 (22–42), B4 (43–90).
  - **⚠️ Cost is NOT neutral vs the default — confirm before committing budget.** Cost scales with
    `P·R·a`, and `a` (active agents/round) is *not* constant here: OASIS's time-of-day model throttles
    activation at sub-hourly granularity (`docs/phase1_mirofish_analysis.md` §3 makes `a` a separate
    factor for exactly this reason). At 1 round = 1 day the diurnal throttle stops suppressing
    activation, so **`a` rises toward `N`** and per-round cost rises even though `R`≈90 ≈ the default 72.
    Net cost vs the default is **to be measured on the first instrumented run** (ties to the open
    "measure per-call sizes" item, which needs keys). A *fine*-grained (hourly) 90-day run — `R≈2160` —
    is separately budget-infeasible. **Treat the round-coarsened run's cost as unknown-until-measured.**
  - **⚠️ This is also a VALIDITY fork, not just cost-vs-coverage.** Coarsening to 1 round/day removes the
    **diurnal activation rhythm** that drives the *emergent* second-order behaviour the H-claims exist to
    measure (opinion evolving, backlash forming). So the stretched horizon may trade away some of the
    exact signal MiroFish is supposed to win on. The team must weigh **validity**, not only whether
    B2–B4 get populated.
  - If the team instead runs the **default 3-day horizon**, then **only B1 claims are in-scope** for
    MiroFish; all B2–B4 claims resolve to **No by silence** for MiroFish (rule 2) — record this as a
    stated limitation, not a bug. *This decision interacts with the Week-5 go/no-go and the budget.*

### 3b. Per-category extraction
For every category, "on-topic" and all axes are coded with `reddit_codebook.md` (A0–A7), and **shares
are computed over on-topic simulated posts within the claim's band** — identical to ground truth.

| Claims | What the simulation observable is | Label rule |
|---|---|---|
| **B, C, D, G1, H** (discussion/opinion/polarization/cascade/dynamics) | codebook axes over simulated posts, by band | **identical** to the claim's coding rule in `jlr_claims.md` (same thresholds: plurality & ≥35%, ≥15%, band-over-band shifts, etc.). This is the core, clean mapping. |
| **A** (media cascade/volume/tone) | the simulated **discussion stream** is MiroFish's analog of "media": volume = count of on-topic posts per band-day; tone = mean codebook-A2 sentiment of on-topic posts | A1/A6 volume-ratio and A2 peak-timing → computed on the post-volume series (baseline = day-0/B1 mean, since there is no pre-incident round); A3/A4/A5 tone → on the post-sentiment series. **[flag]** imperfect analog — MiroFish has no pre-incident baseline and no distinct "news outlet" channel; state as a limitation. |
| **E** (stakeholder statements) | does a simulated **agent whose ontology entity = the stakeholder** (government / Unite / MP / JLR) emit a **matching action/post** in-band? | Yes iff such an agent posts content matching the claim (e.g. a `government` agent posting support intent → E1). Entity→agent matching uses the ontology node label from ingestion. No matching agent or no matching post → **No**. **⚠️ structural risk — see [DECISION 3b] below.** |
| **F, G2, G3** (magnitude / policy / operational) | content-mention in simulated posts in-band (e.g. a post asserting ≥£1bn damage → F1; a post announcing a restart → G3) | Yes iff ≥1 on-topic simulated post in-band asserts the claim's content. **[flag]** F2/G3 are real-world *operational* facts MiroFish doesn't physically simulate; they reduce to "did the simulated society *talk about* it happening". Weak analog — flag, and consider scoping out (see D6 note below). |

- **D6 (viral misinfo)** uses simulated **engagement** (likes/reposts/comment counts in the DB) for the
  "top-engaged in a band" test, with `false-claim-candidate` from the codebook — same logic as the
  Reddit `score`-based rule.
- **[DECISION 3b — do institutions even post? (verify before trusting category E)].** OASIS simulates
  individual social-media *users*. The trigger-corpus check proved the 9 stakeholders are *named in the
  document* (non-degenerate graph), but E1/E2/E3 need "UK government / Unite / an MP" to instantiate as
  an **agent that posts an action in-band** — and Phase-1 noted bare `Entity`/`Node` nodes get **dropped**
  (`docs/phase1_mirofish_analysis.md` §2 Stage 3). If MiroFish only spawns individual-person agents and
  institutions don't post, **all 7 E-claims are structurally No-by-silence for MiroFish regardless of
  reality** → a systematic false-negative bias that would unfairly sink its recall. So the task is **not
  just a lookup table**: first **confirm institutional stakeholders instantiate as posting agents at all**
  (inspect a real run's agent roster). If they do → write the fixed `ontology node label → stakeholder`
  lookup. If they don't → **category E is out-of-scope for MiroFish** (state as a limitation; do not let
  the bias masquerade as a forecasting miss). Needs an instrumented run (keys).

### 3c. Multi-seed aggregation
MiroFish has **no fixed random seed** (`docs/phase1_mirofish_analysis.md` §4 risk #1) → runs differ.
Run `m` seeds (the consistency-dimension design).
- **Per-seed:** apply 3a–3b → a Yes/No per claim per seed.
- **MiroFish's reported label per claim = majority across the `m` seeds; ties → No** (conservative,
  consistent with silence→No).
- **Keep the per-seed labels** — their spread *is* the consistency measurement (how often seeds agree
  per claim → an agreement coefficient). Recommend `m` odd (e.g. 5) to avoid ties; align with baseline
  [DECISION 2] `n`.

---

## 4. Silence → No, made concrete (both systems)
| System | "Silence" means | → label |
|---|---|---|
| Baseline (variant a) | claim id absent from JSON, or label not exactly `Yes`, or a hedge | **No** |
| Baseline (variant b) | the codebook never fires the claim's category in the free text | **No** |
| MiroFish | no in-band simulated post (or agent action) satisfies the claim's coding rule | **No** |
| MiroFish (default 3-day horizon) | any B2–B4 claim, since those bands aren't simulated | **No** (stated limitation) |

---

## 5. Worked micro-examples (sanity, not outcomes)
- **B4** ("a strand blames the attackers", ≥15%): baseline-(a) returns `B4: Yes` → Yes. MiroFish: code
  all on-topic posts; if `blame-attackers` ≥15% of on-topic posts in Ball → Yes, else No.
- **E1** ("government provides financial support", B3): baseline-(a) returns its `Yes/No`. MiroFish: Yes
  iff a `government` agent posts support intent during B3-mapped rounds; otherwise No (incl. if no
  government agent exists → the trigger named the entity, so one *should* exist — see `jlr_trigger_corpus.md` §4b).
- **H3** ("anti-bailout backlash rises B3→B4"): baseline-(a) `Yes/No`. MiroFish: `anti-support`% among
  on-topic posts in B4-rounds minus B3-rounds ≥ 5pp → Yes. (Only computable if [DECISION 3] gives a
  ≥B4 horizon; else No by silence.)

---

## 6. Freeze checklist for THIS rule — ✅ settled 2026-08-13 (`taxonomies/freeze_packet.md`)
- [x] **[DECISION 1] → variant (a)**, the strong baseline: the model is handed the frozen claim list
      and answers each id directly. Variant (b) (free-generation + codebook extraction) is **cut** —
      it was cut #1 on the `TIMELINE.md` cut-list, and with MiroFish not executed there is nothing to
      be symmetric with. Recorded as specified-not-executed.
- [x] **[DECISION 2] → n=5 samples, majority vote per claim, ties → No.** Ties→No matches the binding
      silence→No convention. The disagreement rate across the 5 samples **is** the reported consistency
      measurement (the dimension otherwise lost with the MiroFish runs).
      **Model pinned:** `qwen2.5:7b-instruct`, local via Ollama, temperature per sampling above.
- [x] **[DECISION 3]** (simulation horizon) → **specified-not-executed.** Requires a MiroFish run.
      The finding itself — that the default 3-day horizon cannot populate B2–B4, so band/persistence
      claims collapse — is promoted to a **reported methodological contribution**, not a blocked choice.
- [x] **[DECISION 3b]** (do institutions instantiate as posting agents?) → **specified-not-executed.**
      Requires an instrumented run. Category E's MiroFish scope stays conditional and is stated as such.
- [ ] Decide scope for weak-analog claims (A media, F2/G3 operational): score-with-analog vs
      mark-out-of-scope-for-MiroFish (and say so in the paper).
- [ ] Confirm the extractor uses `reddit_codebook.md` and reports cross-extractor agreement on a shared
      subset of system output, same as ground-truth coding.

## Changelog
- 2026-06-19 — v0.1.1 (review fixes). **Corrected the horizon cost claim:** round-coarsening is *not*
  cost-neutral — `a→N` once the diurnal throttle stops suppressing activation, so net cost is
  unknown-until-measured (was wrongly stated as ≈ default). Added that [DECISION 3] is also a **validity**
  fork (coarsening removes the rhythm that drives the H-claims). Reframed category-E from a lookup task to
  **[DECISION 3b]: first verify institutions instantiate as posting agents at all**, else E is out-of-scope
  for MiroFish (systematic false-negative risk).
- 2026-06-19 — v0.1 draft. Defined the binary-label rule, symmetric silence→No, baseline vs MiroFish
  extraction paths, per-category mapping (codebook-reuse for B/C/D/G1/H; analogs flagged for A/E/F), and
  multi-seed majority aggregation. Surfaced a **hard horizon constraint** (default 72-round ≈ 3-day sim
  can't populate B2–B4) and proposed a round-granularity fix (1 round ≈ 1 day → R≈90).
  Three [DECISION] forks left for the team, consistent with keeping design choices explicit at freeze.
