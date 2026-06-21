# MiroFish Benchmark — Execution Plan

> **The forward plan.** Read `CLAUDE.md` first for project context, then work against this
> file. Tick boxes (`[x]`) as tasks complete; when a task is done, also add a one-line entry
> to the **Status Log** in `CLAUDE.md`. Keep this file's task detail here, not in CLAUDE.md.
>
> Legend: `[ ]` todo · `[~]` in progress · `[x]` done · 🔑 = needs Dr. Oula's API keys.

---

## NOW — no keys, no money (the critical path)

### Phase 1 — Analyze MiroFish (the system under test)
*Goal: a documented anatomy of the pipeline + a cost model. Feeds paper Phase 1 and the efficiency dimension.*
- [x] **Resolve the canonical repo.** → `666ghj/MiroFish`, pinned commit
      `96096ea0ff42b1a30cbc41a1560b8c91090f9968` (2026-05-24), cloned to `vendor/mirofish/`.
      Decisive discriminator = Zep Cloud (graph + memory). `amadad/mirofish` is a separate Python-only
      reimplementation (local JSON graph, no Zep) — not the system the paper describes.
- [x] Clone it → `vendor/mirofish/` (shallow, pinned).
- [x] Trace the 5 stages — done in `docs/phase1_mirofish_analysis.md` §2. **Correction found:** extraction
      is ontology-design (1 MiroFish LLM call) + **Zep-delegated** instance extraction — NOT the local
      "two-pass LLM process" the paper attributes to [3] (`amadad`). ReACT ReportAgent ([4]) verified in code.
- [x] **Build the cost model** → §3: `L_total ≈ 1 + (2+⌈N/15⌉) + N + P·R·a + (1+S·k)` ; dominant term is
      `P·R·a` (active-agents-per-round × rounds × platforms, NOT N×R). Worked examples for N=30 (~555 calls)
      and N=100 (~1725 calls), dual-platform, R=72.
- [x] Note reproducibility risks → §4 (no random seed anywhere = biggest one; Zep proprietary dependency;
      truncation; model pinning; OASIS herd bias; report≠raw-sim).
- [x] Write it up → `docs/phase1_mirofish_analysis.md`. ✅
      *Still open:* measure per-call token sizes by instrumenting one real OASIS run (needs keys).

### JLR claim taxonomy (Scenario B) — Methodology Step 3
*Goal: 20–40 pre-registered yes/no outcome claims, written BEFORE any simulation. The artifact everything is scored against.*
- [x] Draft claims spanning all required categories → `taxonomies/jlr_claims.md` (**DRAFT v0.2, 38 claims**:
      A media cascade · B opinion · C polarization · D cascade/panic/misinfo · E stakeholders (Unite/MPs/gov) ·
      F magnitude · G timeline bands · **H emergent/dynamic** — the discriminating claims).
- [x] Each claim has id · text · category · band · coding rule. Instrument kept **outcome-free**; provisional
      labels split out to `taxonomies/jlr_ground_truth.md`. Added a binding silence→"No" scoring convention.
- [~] **NOT yet frozen.** Freeze gate progress (`jlr_claims.md`): `gdeltdoc` re-pull ✔ · **Reddit codebook ✔**
      (`taxonomies/reddit_codebook.md` v0.1) · **trigger corpus drafted+verified** (`taxonomies/jlr_trigger_corpus.md`
      v0.1; awaits URL-pin/sign-off) · **extraction rule drafted** (`taxonomies/extraction_rule.md` v0.1; 3
      team [DECISION]s: baseline strength · sampling/model · sim horizon) · **discrimination check ✔**
      (`taxonomies/discrimination_check.md` v0.1 — headroom to separate exists but **contingent on [DECISION 3]
      horizon**; strong discriminators = H1–H5 + G1 + D2/D6; C overclaimed; D5 out; E contingent on [3b]).
      Still open: **pin model** · 3 codebook instrument-naming flags · team URL-pin/sign-off · settle [DECISION 1/2/3/3b].
- [ ] (Later) repeat for the perturbed WannaCry scenario (Scenario A).

### GDELT pipeline — upgrade the probe — Methodology Step 4a
- [x] `pip install gdeltdoc`; re-pull JLR volume + tone (broad + cyber) with request spacing/backoff →
      `scripts/gdelt_pipeline.py`. Cyber volume series now captured (no 429 loss). Data + stats +
      `FINDINGS_gdeltdoc.md` saved under `data/gdelt/`.
- [x] URLs deduped on the article samples. **A1–A6 resolved** (5 TRUE / 1 FALSE) →
      `taxonomies/jlr_ground_truth.md`. Key fix: baseline = **median** (not mean) — August counts are
      right-skewed; mean (15.2) pushed A1 to a false-negative, median (10) gives a clean 7.5× spike.
- [ ] Still TODO: manually validate a **tone sample** before tone labels (A3–A5) are final-final.

### Reddit ground truth — Methodology Step 4b
- [ ] Pick relevant subreddits + months (Sept–Oct 2025: r/unitedkingdom, r/cars, r/cybersecurity, etc.).
- [ ] Get the Academic Torrents dumps; parse with Watchful1/PushshiftDumps scripts.
- [x] Written codebook → `taxonomies/reddit_codebook.md` (v0.1): multi-axis A0–A7, definitions + anchors +
      non-examples + edge-case rules (sarcasm/quoting/mixed), full claim-token coverage, reliability protocol.
- [ ] Hand-code a sample (stance / sentiment / opinion-shift) per the codebook;
      Sayed + Gaith each code a shared reliability subset **independently** (don't discuss items first).
      *Done when:* ~300–500 coded comments + an inter-coder reliability statistic (kappa/alpha).
      *First:* run the codebook's ~30-comment **pilot** to revise to v0.2 before full coding.

---

## SOON — a few dollars of LLM budget

### Single-model baseline — Methodology Step 5
- [ ] Give one directly-prompted LLM the JLR trigger document + the same claim taxonomy; score identically.
      *This is the baseline MiroFish must beat to justify its cost. Either result is publishable.*

---

## BLOCKED — 🔑 needs Dr. Oula's keys (expected ~2026-06-26)

### MiroFish runs — Methodology Step 6
- [ ] 🔑 Set up Zep Cloud + LLM API key (pin the model; confirm its cutoff predates Aug 2025).
- [ ] 🔑 Run JLR (and perturbed WannaCry) across multiple seeds; extract claims onto the taxonomy
      per `taxonomies/extraction_rule.md`. **Budget-critical:** settle [DECISION 3] (sim horizon) first —
      default 72-round ≈ 3-day run can't populate B2–B4; the ~1 round/day → R≈90 fix is **not** cost-neutral
      (active agents `a→N` once the diurnal throttle lifts → cost unknown until an instrumented run) and is
      also a validity trade (coarsening weakens the emergent H-signal). [DECISION 3b]: verify institutions
      even post before trusting category E.
- [ ] 🔑 Score all systems; repeated seeds also give the consistency measurement.
      *Go/no-go decision on including MiroFish numbers: ~Week 5.*

---

## VERIFICATION BACKLOG — before any submission
- [ ] Verify model cutoff dates against official model cards (Llama 4, DeepSeek-V3, Qwen2.5).
- [ ] Verify all references, especially the new ones Fable added (esp. [16], the CMC £1.9bn report).

---

## Decisions & blockers log
*Record choices and what's waiting on what, so a fresh session understands the state.*
- 2026-06-19 — Confirmed Scenario B (JLR) feasible via GDELT probe. Proceeding with the two-scenario design.
- 2026-06-19 — Waiting on Dr. Oula for API keys (emailed; reply ~Jun 26). Critical path deliberately avoids this dependency until Week 5.
