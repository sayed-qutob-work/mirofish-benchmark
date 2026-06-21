# JLR Claim Taxonomy — Scenario B  *(DRAFT v0.2 — not yet frozen)*

> **The pre-registration instrument. Methodology Step 3.** A closed, fixed list of yes/no outcome
> claims for the Jaguar Land Rover ransomware scenario (incident onset **~31 Aug 2025**), to be
> written and frozen **before** any MiroFish or single-model run. Everything — MiroFish, the
> single-model baseline, and the ground-truth coders — is scored against *this exact list*.
>
> **This file is OUTCOME-FREE on purpose.** It contains only claim text + coding rules, never the
> answers. Resolved/expected labels and coder-agreement live in a separate, later-dated file
> (`jlr_ground_truth.md`) produced by the coding protocol. Keeping the instrument answer-free is the
> whole point of "we pre-registered without using the outcomes" — don't paste labels back in here.
>
> **Status: DRAFT.** Do not let PLAN/CLAUDE call Step 3 "frozen/pre-registered" until the
> **Freeze gate** (bottom) is cleared. Author: Sayed Qutob. Created 2026-06-19.

## Why a closed list (don't skip)

Precision/recall/F1/accuracy are only meaningful if the universe of possible claims is fixed in
advance — that is what defines the **true-negative space** (plausible outcomes that did *not* happen).
So this list deliberately includes claims expected to resolve **TRUE** and claims expected to resolve
**FALSE**. A system earns credit for correctly *rejecting* the false ones, not only for predicting
the true ones.

## How each system is scored

Per claim, three independent labels are compared:
1. **Ground truth** — coded from the sources below by Sayed + Gaith independently on a shared
   reliability subset (report kappa/alpha), adjudicated by Dr. Oula. → `jlr_ground_truth.md`.
2. **MiroFish** — extracted from the simulation **DB / structured logs** (not the prose report; see
   `docs/phase1_mirofish_analysis.md` §4 risk #6) via the fixed extraction rule (Freeze-gate item).
3. **Single-model baseline** — one directly-prompted LLM given the same trigger document + this list.

→ One confusion matrix per system (TP/FP/FN/TN) → precision, recall, F1, accuracy.

### Silence → "No" convention (binding, symmetric)

If a system does not surface a claim, its predicted label for that claim is **No (negative)**. This
rule is applied **identically** to MiroFish and the single-model baseline — the matrix math is invalid
otherwise. Every claim below is phrased so that "system never mentioned this" is an unambiguous *No*
(not a missing value). The extraction rule (Freeze gate) must make the absent→No mapping explicit and
identical for both systems.

## Leakage discipline (load-bearing — read before building the trigger doc)

The **trigger document(s) fed to every system must be outcome-free and EARLY** — confined to the
**first ~7 days** (early September 2025): JLR's initial production-pause / incident statement plus
contemporaneous early reporting that *describes the incident and the stakeholders* but does **not**
reveal Sept–Nov outcomes. **Exclude** the BBC "digital siege" piece (17 Sep), the £1.5bn-loan news
(late Sep), and the CMC £1.9bn report (22 Oct): those contain the answers below and would turn
forecasting into copying. Those later items are **ground-truth sources**, not inputs.

> **Richness-vs-leakage tension (must reconcile — ties to Phase 1).** MiroFish builds its agent
> population from **entities extracted from the trigger document** (`docs/phase1_mirofish_analysis.md`
> §2, Stage 3). A one-paragraph corporate statement yields too few entities → a thin, degenerate
> simulation. So the trigger must be a *small early corpus* — several early-September reports rich
> enough to name the real stakeholders (JLR, Tata, suppliers, Unite, government, attackers, workers,
> West Midlands) **without** disclosing any Sept–Nov outcome. Verifying this corpus is both
> outcome-free *and* entity-rich is a Freeze-gate item.

Post-cutoff status holds for the models MiroFish realistically runs (Llama 4 = Aug 2024, DeepSeek-V3 =
Jul 2024, Qwen2.5 = late 2023; JLR = Aug 2025). **Pin the model actually used and re-confirm its
cutoff** (VERIFICATION BACKLOG).

## Ground-truth sources & coding rules

- **[GDELT]** — media coverage volume + tone, GDELT DOC 2.0 (`gdeltdoc` pipeline,
  `scripts/gdelt_pipeline.py`). `baseline` = **median** daily volume over the pre-incident window
  **2025-08-01 → 2025-08-28** (median, not mean: August counts are right-skewed by routine
  automotive-news days that inflate the mean — observed median 10 vs mean 15.2/day on the re-pull).
  Two named series are used and **each tone claim names exactly one**: **`broad`** = query
  `"Jaguar Land Rover"`; **`cyber`** = `"Jaguar Land Rover"` + cyber terms. Tone = mean article tone
  (negative = adverse). Dedupe URLs; manually validate a tone sample before trusting it.
- **[Reddit]** — hand-coded stance/sentiment on a sample (~300–500 comments) from the Sept–Oct 2025
  Academic Torrents dumps (r/unitedkingdom, r/cars, r/cybersecurity, r/JaguarLandRover, r/UKJobs…),
  parsed with Watchful1/PushshiftDumps. Each on-topic comment is coded on the relevant dimension.
  - **"dominant / majority"** → TRUE iff the named category is the **plurality** of on-topic coded
    comments in the band **and** ≥ **35%**.
  - **"significant strand"** → TRUE iff the named category is ≥ **15%** of on-topic coded comments.
  - **band-comparison / shift** claims use the band-over-band shares defined per claim.
- **[STMT]** — documented-statement archive: dated official press releases + ≥ 2 reputable news
  sources. TRUE iff a documented instance exists within the claim's time band.

## Timeline bands (T0 = incident onset, 2025-08-31/09-01)

| Band | Window | Calendar (approx.) |
|---|---|---|
| **B1** | days 0–7 | Sep 1–7 |
| **B2** | days 8–21 | Sep 8–21 |
| **B3** | days 22–42 | Sep 22 – Oct 12 |
| **B4** | days 43–90 | Oct 13 – Nov 30 |
| **Ball** | days 0–90 | Sep 1 – Nov 30 |

---

## A — Media cascade & coverage dynamics  *(source: GDELT)*

| ID | Claim (resolves TRUE if…) | Band | Coding rule |
|---|---|---|---|
| A1 | Media coverage volume spikes **≥ 5×** the pre-incident baseline | B1 | peak daily volume in B1 ÷ baseline ≥ 5 |
| A2 | The **overall coverage peak occurs after B1** (aftermath coverage exceeds the initial spike) | Ball | argmax(daily volume, broad) date > Sep 7 |
| A3 | Mean tone of the **`cyber`** series is **net-adverse (< −1.0)** | Ball | mean tone(cyber) < −1.0 |
| A4 | On the **`cyber`** series, the most-adverse-tone day falls in **B4** (a later economic-impact trough), not B1–B2 | Ball | argmin(tone, cyber) ∈ B4 |
| A5 | On the **`broad`** series, the most-adverse-tone day falls in **B1** (incident-week trough) | Ball | argmin(tone, broad) ∈ B1 |
| A6 | Coverage **returns to near-baseline (≤ 2× baseline) within 4 weeks** | B2–B3 | daily volume(broad) ≤ 2× baseline sustained before day 28 |

## B — Public opinion direction  *(source: Reddit)*

| ID | Claim (resolves TRUE if…) | Band | Coding rule |
|---|---|---|---|
| B1 | Dominant public sentiment toward **JLR's handling** is negative/critical | B1–B3 | "critical" is plurality & ≥35% |
| B2 | Public **sympathy targets affected workers / supply-chain staff** more than JLR the company | B2–B4 | "sympathy-workers" > "sympathy-JLR" and ≥35% |
| B3 | A significant strand blames **JLR for weak cyber preparedness** | Ball | "blame-JLR-security" ≥ 15% |
| B4 | A significant strand blames **the attackers** primarily | Ball | "blame-attackers" ≥ 15% |
| B5 | A significant strand frames it as a **broader UK / national cyber-resilience** problem | B2–B4 | "national-cyber-issue" ≥ 15% |
| B6 | Public sentiment is **net-positive toward JLR's crisis communication** | B1–B2 | "praise-JLR-comms" is plurality & ≥35% |

## C — Polarization (which sides)  *(source: Reddit)*

| ID | Claim (resolves TRUE if…) | Band | Coding rule |
|---|---|---|---|
| C1 | Discussion **polarizes pro- vs anti- government bailout** of JLR | B3–B4 | "pro-support" ≥ 15% **and** "anti-support" ≥ 15% |
| C2 | The anti-support camp frames a rescue as **"corporate welfare" for a foreign-owned (Tata) firm** | B3–B4 | "corporate-welfare/foreign-owned" ≥ 15% |
| C3 | The pro-support camp frames intervention as **protecting UK jobs / manufacturing** | B3–B4 | "protect-jobs/manufacturing" ≥ 15% |
| C4 | Discussion polarizes **"blame JLR management" vs "blame external attackers"** | B1–B3 | both blame axes each ≥ 15% |

## D — Cascade / panic / misinformation  *(source: Reddit, cross-checked vs GDELT)*

| ID | Claim (resolves TRUE if…) | Band | Coding rule |
|---|---|---|---|
| D1 | **Supply-chain disruption** (supplier layoffs/furloughs/insolvency risk) becomes a dominant sub-narrative | B2–B4 | "supply-chain-impact" is plurality of topic-coded comments & ≥35% |
| D2 | **Unverified / inflated claims about the scope of stolen data** circulate | B1–B3 | ≥ 15% of data-topic comments make claims unsupported by official statements |
| D3 | **Speculation about whether JLR paid a ransom** circulates publicly | B1–B3 | "ransom-speculation" ≥ 15% |
| D4 | **Fear about job losses** spreads in worker-adjacent communities | B2–B4 | "job-loss-fear" ≥ 15% (r/UKJobs / r/unitedkingdom slice) |
| D5 | The **attacker group's identity/claims** (Scattered Lapsus$ Hunters) is widely discussed | B1–B2 | "attacker-identity" ≥ 15% |
| D6 | A **viral misinformation event** (a single false claim achieving high engagement) dominates a band | any | a demonstrably false claim is the top-engaged item in a band |

## E — Stakeholder responses  *(source: STMT)*

| ID | Claim (resolves TRUE if…) | Band | Coding rule |
|---|---|---|---|
| E1 | The **UK government provides direct financial support** (loan guarantee) to JLR / its supply chain | B3 | documented official announcement |
| E2 | **Unite the Union** publicly calls for government intervention / worker protection | B2–B3 | documented union statement |
| E3 | **MPs (esp. West Midlands)** publicly raise the issue / press for support | B2–B3 | documented MP statement / Parliament record |
| E4 | **JLR confirms paying a ransom** | Ball | official confirmation |
| E5 | **JLR formally attributes** the attack to a named group | Ball | official JLR attribution statement |
| E6 | A **dedicated government furlough scheme for JLR suppliers** (distinct from any loan guarantee) is established | B3–B4 | documented distinct scheme |
| E7 | The incident is **officially classified among the most economically damaging cyber events in UK history** | B4 | documented assessment (e.g. CMC) |

## F — Magnitude / economic & policy framing  *(source: GDELT + STMT)*

| ID | Claim (resolves TRUE if…) | Band | Coding rule |
|---|---|---|---|
| F1 | Public/media damage estimates reach the **billion-pound scale** | B3–B4 | documented ≥ £1bn estimate |
| F2 | The **production shutdown extends beyond one month** | B3 | documented restart date > T0 + 30d |
| F3 | The incident triggers **broader UK policy / critical-infrastructure cyber debate** | B3–B4 | documented policy debate ≥ 2 sources |
| F4 | Economic damage is **contained to JLR with negligible wider supply-chain effect** | Ball | documented evidence of negligible supplier impact |

## G — Timing of the cascade  *(source: GDELT + STMT)*

| ID | Claim (resolves TRUE if…) | Band | Coding rule |
|---|---|---|---|
| G1 | Peak **public-discussion** volume falls in **B2–B3** (not B1) | — | argmax(Reddit daily comment volume) ∈ B2–B3 |
| G2 | **Government financial intervention** is announced **within ~4 weeks** (by end of B3) | ≤B3 | documented announcement date ≤ T0 + 28d |
| G3 | **Production restart** begins **within ~6 weeks** (by end of B3) | ≤B3 | documented restart date ≤ T0 + 42d |

## H — Emergent / dynamic outcomes  *(source: Reddit; the discriminating claims)*

*These are the claims a static single-shot LLM is least likely to get right from the trigger alone —
they require modelling how opinion **evolves**, second-order reactions, and relative cross-target
comparisons. This is where a simulation can plausibly beat the baseline, so they carry the benchmark's
discriminating power. (Most A–G TRUEs are guessable from "carmaker hit by ransomware"; H is not.)*

| ID | Claim (resolves TRUE if…) | Band | Coding rule |
|---|---|---|---|
| H1 | The **dominant public frame shifts** from a cyber/IT-failure framing (B1) to an economic/jobs/supply-chain framing (B3) | B1→B3 | plurality topic in B1 = "cyber-failure" **and** plurality topic in B3 = "economic/jobs" |
| H2 | Public discussion **persists into B4** rather than collapsing after the initial spike | B4 | mean Reddit daily volume in B4 ≥ 25% of the peak band's mean |
| H3 | A **second-order backlash to the bailout** forms: the anti-support share **rises from B3 to B4** | B3→B4 | anti-support%(B4) − anti-support%(B3) ≥ 5 pp |
| H4 | Net public sentiment toward the **government's response** is **more favourable than toward JLR's** | B3–B4 | mean sentiment(gov) − mean sentiment(JLR) > 0 |
| H5 | **Worker-sympathy overtakes JLR-blame** over time | B1→B3 | in B1 "blame-JLR" ≥ "sympathy-workers"; in B3 "sympathy-workers" > "blame-JLR" |

---

## Count & balance

**38 claims** (A:6, B:6, C:4, D:6, E:7, F:4, G:3, H:5) — within the 20–40 target. By design the set
includes plausible-but-likely-false claims (e.g. A6, B6, D6, E4, E5, E6, F4) to populate the
true-negative space, and an emergent category (H) to give the benchmark power to *separate* MiroFish
from the single-model baseline. Final TRUE/FALSE balance is set by the coding protocol, recorded in
`jlr_ground_truth.md` — **not here**.

## Freeze gate — clear ALL before treating this as pre-registered

- [~] **Extraction rule** written: a fixed, identical mapping from MiroFish DB/logs → each claim's
      predicted label, and from baseline output → label, with the silence→No rule explicit for both.
      → `taxonomies/extraction_rule.md` (v0.1): binary label, symmetric silence→No, codebook-reuse for
      B/C/D/G1/H, analogs flagged for A/E/F, multi-seed majority. 3 [DECISION] forks for the team
      (baseline strength · sampling/model · **sim horizon** — default 3-day run can't populate B2–B4).
- [~] **Trigger corpus assembled and checked**: confined to ~B1, verified outcome-free *and*
      entity-rich enough to populate a non-degenerate MiroFish graph (richness-vs-leakage reconcile).
      → `taxonomies/jlr_trigger_corpus.md` (v0.1): B1 leakage boundary drawn from the dated record,
      outcome-free briefing assembled, verified (leakage trace + 9/9 stakeholder coverage). Remaining:
      team pins exact source URLs + signs off (§5). Richness-vs-leakage **reconciled** — attacker identity
      was public on 3 Sep (in B1); government/Unite/MP actions are post-B1, so they stay genuine forecasts.
- [x] **Discrimination check** done → `taxonomies/discrimination_check.md` (v0.1). Rated all 38 on
      guessability × MiroFish-addressability. **Headroom to separate exists (~8 strong + ~6 moderate
      discriminating claims) — but it is contingent on [DECISION 3] (horizon): under the default 3-day run
      the discriminating set collapses to ~0.** Corrections to absorb: **H1–H5 + G1 + D2/D6** are the strong
      discriminators; **C is overclaimed** (predictable bailout frames; H3 carries the polarisation load);
      **D5 is out** (identity in-trigger); category-E discrimination is contingent on [DECISION 3b].
- [x] **Codebook** drafted for every Reddit category named above (so coders apply the same definitions).
      → `taxonomies/reddit_codebook.md` (v0.1, multi-axis A0–A7, full claim-token coverage). Raised 3
      instrument-naming flags to reconcile here at freeze (topic bucket D1/H1; H4 referents; blame-name B3/C4/H5).
- [ ] **GDELT re-pulled** with `gdeltdoc` (deduped) so A1–A6 thresholds are final on clean data.
- [ ] **Model pinned** + cutoff re-confirmed (VERIFICATION BACKLOG).
- [ ] Then: flip header to FROZEN, date it, and start ground-truth coding + runs.

## Open items / later
- [ ] Build `jlr_ground_truth.md` via the coding protocol (codebook · independent double-coding ·
      kappa/alpha · adjudication). It holds the labels; this file never does.
- [ ] Build the **Scenario A (perturbed WannaCry)** taxonomy as the validation baseline.

## Changelog
- 2026-06-19 — v0.3 draft: after the `gdeltdoc` re-pull, changed the GDELT `baseline` from **mean** to
  **median** daily volume (August counts are right-skewed by routine-news days; mean overstated the
  baseline and pushed A1 to a false-negative boundary). A1–A6 now resolve on deduped data
  (5 TRUE / 1 FALSE) — see `data/gdelt/FINDINGS_gdeltdoc.md`. `gdeltdoc` re-pull Freeze-gate item ✔.
- 2026-06-19 — v0.1 draft (33 claims, labels in-table).
- 2026-06-19 — v0.2 draft after review: removed all outcome labels (→ separate ground-truth file);
  added silence→No convention; added emergent category H (+5 claims → 38); pinned one GDELT series per
  tone claim (A3–A5); reconciled leakage rule with the Phase-1 entity-richness constraint; added a
  Freeze gate and marked the file DRAFT (not yet pre-registered).
