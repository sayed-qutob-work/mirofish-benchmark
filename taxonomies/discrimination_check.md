# Discrimination Check — Scenario B (JLR)  *(DRAFT v0.1 — Freeze-gate artifact)*

> **What this is.** The last open analytic Freeze-gate item in `jlr_claims.md`. It asks one question:
> **does the frozen claim set have the capacity to *separate* a multi-agent simulation (MiroFish) from a
> single-shot LLM baseline?** If every claim is trivially guessable from the trigger, then a perfect
> MiroFish and a cheap baseline score identically and the benchmark measures nothing. So we need a
> meaningful share of claims that are (a) **hard to guess ex-ante from the trigger alone**, and
> (b) **in-scope for MiroFish to actually resolve** under the run configuration we choose.
>
> **What this is NOT.** It is **not** a forecast and does **not** assign outcome labels (those live in
> `jlr_ground_truth.md`). It is **not** the baseline run — that is an empirical step (Methodology Step 5,
> needs a few dollars of budget). This check can only establish *potential* separation (the instrument is
> capable of separating systems). **Whether the systems actually diverge is empirical** and is decided by
> the baseline run + MiroFish runs, not here.
>
> **Status: DRAFT v0.1.** Author: Sayed Qutob. Created 2026-06-21. Inputs: `jlr_claims.md` v0.2/0.3,
> `jlr_trigger_corpus.md` v0.1.1, `extraction_rule.md` v0.1.1.

---

## 1. Method

### 1.1 Two axes, and why both are required

A claim discriminates only at the **intersection** of two independent properties. Rating one without the
other is the classic mistake.

- **G — Guessability** *(ex-ante predictability from the §3 trigger ALONE).* How confidently could a
  forecaster, given **only** the trigger corpus, commit to the correct Yes/No? If single-shot reasoning
  lands the right label with high confidence, the baseline gets it too → **no separation**, no matter how
  good MiroFish is.
- **M — MiroFish addressability** *(can MiroFish actually resolve it, per `extraction_rule.md`?)*. A claim
  that is unguessable but where MiroFish is **No-by-silence** (out of horizon, or an institution that never
  posts, or a weak analog) doesn't separate anything either — **both** systems fail it. Discriminating power
  lives only where a hard-to-guess claim is also one MiroFish can genuinely answer differently.

> **The intersection is the whole point.** A claim discriminates ⇔ **G is low/moderate AND M is in-scope.**
> Low guessability is *necessary but not sufficient*. This is why §3 below has a second column, not one.

### 1.2 Hindsight-bias guardrail (the biggest integrity risk here)

We already know the real outcomes — they are written out in `jlr_trigger_corpus.md`'s ⛔ table and in
`CLAUDE.md` (the £1.5bn loan, £1.9bn CMC figure, Unite's Universal-Credit advice, the restart slips, BoE
GDP comment). **None of that may enter a guessability rating.** "It happened and looks obvious in
retrospect" is *not* the same as "predictable from the trigger." Guessability is therefore operationalised
strictly as:

> *Given ONLY the §3 trigger (ransomware at a Tata-owned UK carmaker; global production paused; named
> plants; supply-chain uncertainty; attacker identity already public; no ransom/scope/restart known) —
> and deliberately bracketing what I know actually happened — what label would a forecaster commit to,
> and with what calibrated confidence?*

"I'd be guessing / it could genuinely go either way" = **high discriminating power**, **regardless of the
actual outcome**. The rating is about *predictability*, not *correctness*.

### 1.3 Scales

**Guessability (G):**
- **G-High** — a forecaster commits to the correct label with high confidence from the trigger + base
  rates, or the answer is literally in the trigger. → little/no separating power.
- **G-Med** — a defensible lean, but genuinely uncertain; a careful forecaster could be wrong. → partial
  separating power.
- **G-Low** — could-go-either-way, or requires modelling *dynamics* (evolution over time, second-order
  reactions, cross-target comparisons) that a static single-shot answer can't reliably produce. → high
  separating power.

**MiroFish addressability (M)** — per `extraction_rule.md`:
- **M-core** — clean codebook mapping over simulated posts (B/C/D/G1/H). In-scope **iff** its band is
  simulated (see horizon coupling, §1.4).
- **M-weak** — imperfect analog: A (no pre-incident baseline / no distinct "news" channel) and F2/G3
  (real-world *operational* facts MiroFish doesn't physically simulate, only "talks about").
- **M-inst?** — contingent on **[DECISION 3b]**: category E needs an *institution* (gov/Unite/MP/JLR) to
  instantiate as a **posting agent**. If institutions don't post, all of E is structural No-by-silence for
  MiroFish — a recall-sinking bias, not a forecasting miss.

### 1.4 The horizon coupling (the finding that dominates everything)

`extraction_rule.md` §3a: MiroFish's **default 72-round horizon ≈ 3 days = B1 only.** Under the default,
**every B2–B4 claim is No-by-silence for MiroFish.** So *M is itself conditional on* **[DECISION 3]**:

- **Config DEFAULT (72-round / 3-day):** only B1-band claims are addressable. As §4 shows, the B1 claims
  are overwhelmingly **G-High** → the discriminating set nearly **collapses to zero**.
- **Config COARSE (≈1 round/day → R≈90, band-covering):** B2–B4 become addressable → the entire H block
  and the late-band D/G discriminators come into scope.

**Therefore the benchmark's separating power is almost entirely a function of [DECISION 3].** That is the
single most important conclusion of this check — and it is invisible if you rate guessability alone.

> Method note: ratings below are **calibrated analyst judgement** (a design-time proxy for the baseline),
> not the pinned-model run. An optional cheap confirmation — run one single-shot forecast with the *pinned*
> model over §3 and check it lands the G-High claims and waffles on the G-Low ones — is listed in §6; it is
> a robustness nicety, not a freeze blocker.

---

## 2. Separate job: true-negative-space fillers (do NOT count as discrimination failures)

Some claims are *designed* to be guessably-False so the confusion matrix has a valid true-negative space
(`jlr_claims.md` §"Why a closed list"). Their guessability is a **feature for matrix validity**, a
different job from discrimination. They are excluded from the discriminating-set tally rather than counted
against it: **A6, B6, E4, E5, E6, F4** (and arguably E7). Listed here so §4's "guessable" rows aren't
misread as a design flaw.

---

## 3. Per-claim rating (all 38, both axes)

G = guessability from trigger only (bracketing known outcomes). M = MiroFish addressability.
**Disc?** = discriminates ⇔ (G-Low/Med) ∩ (M in-scope) ∩ (band simulated under chosen horizon).

| ID | G | M | Band | Disc? | Note |
|---|---|---|---|---|---|
| A1 | High | weak | B1 | ✗ | Major incident → media spike is obvious. |
| A2 | Med | weak | Ball | ~ | Peak-after-B1 is non-obvious, but A is a weak media analog for MiroFish. |
| A3 | High | weak | Ball | ✗ | Cyberattack coverage is negative — predictable. |
| A4 | **Low** | weak | Ball→B4 | ~ | Worst tone falling *late* (economic trough) is hard to guess — but weak analog + B4 horizon. |
| A5 | Med | weak | B1 | ~ | weak analog. |
| A6 | Med | weak | B2–B3 | — | **TN-filler** (§2). |
| B1 | High | core | B1–B3 | ✗ | Public critical of a breached company — predictable. (Addressable even at default via B1.) |
| B2 | Med | core | B2–B4 | ✔ | Sympathy *workers > company* is a genuine comparative — uncertain ex-ante. Horizon-dep. |
| B3 | Med | core | Ball | ✔ | A ≥15% "blame JLR security" strand is plausible but not certain. |
| B4 | High | core | Ball | ✗ | Some people blame the hackers — obvious. |
| B5 | Med | core | B2–B4 | ✔ | "National cyber-resilience" framing reaching ≥15% is uncertain. Horizon-dep. |
| B6 | Med | core | B1–B2 | — | **TN-filler** (§2). |
| C1 | Med→High | core | B3–B4 | ~ | **Pressure-tested (see §5):** "UK govt faces a bailout debate for a big employer" is a fairly predictable *frame*. Less power than the pre-flag assumed. Horizon-dep. |
| C2 | Med→High | core | B3–B4 | ~ | "Corporate welfare for foreign-owned **Tata**" — Tata's foreign ownership is *in the trigger*, so this frame is guessable. |
| C3 | High | core | B3–B4 | ✗ | "Protect UK jobs/manufacturing" — the default sympathetic frame; very predictable. |
| C4 | Med | core | B1–B3 | ✔ | Both blame axes co-existing is plausible; the ≥15%-each threshold gives some uncertainty. |
| D1 | Med | core | B2–B4 | ✔ | Trigger flags supply-chain *uncertainty*, but "**dominant** (plurality & ≥35%)" is a strong bar. Horizon-dep. |
| D2 | **Low** | core | B1–B3 | ✔✔ | Whether *inflated/unverified* data-scope claims circulate is a misinfo dynamic — hard to guess. |
| D3 | Med | core | B1–B3 | ✔ | Trigger's "no ransom comment" invites *some* ransom speculation (predictable it exists); ≥15% bar adds uncertainty. |
| D4 | Med→High | core | B2–B4 | ~ | Production halt + staff-home in the trigger → job-loss fear is fairly guessable. |
| D5 | **High** | core | B1–B2 | ✗ | **Attacker identity is IN the trigger (3 Sep).** Confirmed low-power in `jlr_trigger_corpus.md` §4c. |
| D6 | **Low** | core(+engagement) | any | ✔✔ | Whether a *specific false claim goes viral* is emergent — the hardest thing for a single shot to call. |
| E1 | Med | inst? | B3 | ~ | Govt bailout is a plausible forecast, but M contingent on [DECISION 3b] + horizon. |
| E2 | Med | inst? | B2–B3 | ~ | A union speaking up is predictable; M contingent on 3b. |
| E3 | Med→High | inst? | B2–B3 | ~ | W.Midlands MPs raising it is predictable; M contingent on 3b. |
| E4 | Med | inst? | Ball | — | **TN-filler** (firms rarely confirm ransom). |
| E5 | Med | inst? | Ball | — | **TN-filler** (firms rarely *formally* attribute). |
| E6 | Med | inst? | B3–B4 | — | **TN-filler** (distinct supplier furlough scheme). |
| E7 | Low | inst?/weak | B4 | ~ | "Record-breaking damage" is hard to guess ex-ante — but M contingent on 3b + B4. |
| F1 | Med→Low | weak | B3–B4 | ~ | Billion-pound *scale* is hard to call from the trigger — but F is content-mention only for MiroFish. |
| F2 | Med | weak | B3 | ~ | Shutdown >1 month uncertain; operational fact MiroFish doesn't simulate. |
| F3 | Med | weak | B3–B4 | ~ | Broader policy debate is plausible; weak analog. |
| F4 | Med | weak | Ball | — | **TN-filler** (trigger already flags supply-chain → "negligible effect" leans False). |
| G1 | **Low** | core | B2–B3 | ✔✔ | Discussion peaking *later* than the incident week is a non-obvious dynamic. Horizon-dep. |
| G2 | Med | inst? | ≤B3 | ~ | Intervention *timing* is hard; M contingent on 3b + horizon. |
| G3 | Med | weak | ≤B3 | ~ | Restart *timing*; operational, weak analog. |
| H1 | **Low** | core | B1→B3 | ✔✔ | Frame **shift** (cyber-failure → economic/jobs). Needs both B1 and B3 simulated. |
| H2 | **Low** | core | B4 | ✔✔ | Persist-vs-collapse into B4 is genuinely uncertain ex-ante. Needs B4. |
| H3 | **Low** | core | B3→B4 | ✔✔ | Second-order **backlash to a bailout that hasn't happened yet** — the single hardest claim to guess. Needs B3+B4. |
| H4 | **Low** | core | B3–B4 | ✔✔ | Cross-target comparison (gov sentiment vs JLR sentiment). Horizon-dep. |
| H5 | **Low** | core | B1→B3 | ✔✔ | Temporal **crossover** (worker-sympathy overtakes JLR-blame). Needs B1+B3. |

Legend: ✔✔ strong discriminator · ✔ moderate · ~ power exists but blunted by weak/contingent M · ✗ guessable
(low power) · — TN-filler (excluded from tally per §2).

---

## 4. Tally

**Excluding the 6–7 TN-fillers (§2), of the remaining ~31 claims:**

- **Strong discriminators (✔✔ — G-Low ∩ M-core):** D2, D6, G1, H1, H2, H3, H4, H5 → **8 claims.** Seven of
  the eight are **B2–B4** and so live *only* under the band-covering horizon ([DECISION 3] = COARSE).
- **Moderate discriminators (✔ — G-Med ∩ M-core):** B2, B3, B5, C4, D1, D3 → **6 claims.** Mostly horizon-dep.
- **Blunted (~ — real uncertainty but weak/contingent M):** A2, A4, A5, C1, C2, E1, E2, E3, E7, F1, F2, F3,
  G2, G3 → ~14 claims. Power is real but depends on resolving the **weak-analog** scope decision and
  **[DECISION 3b]** (do institutions post?).
- **Guessable, low power (✗):** A1, A3, B1, B4, C3, D4, D5 → 7 claims.

### Horizon sensitivity (the headline)
| Run config | Discriminating claims actually in-scope |
|---|---|
| **DEFAULT (72-round, 3-day, B1 only)** | ~**0 strong, 0–1 moderate.** The surviving B1 claims (A1, B1, B4, D5, C4, D2(part), D3(part)) are dominated by **G-High**. **The benchmark essentially cannot separate the systems.** |
| **COARSE (≈1 round/day, R≈90, band-covering)** | **8 strong + 6 moderate = 14** hard-to-guess, in-scope claims → clear **headroom to separate.** |

---

## 5. Pressure-tests (treating the pre-flagged set as a hypothesis, not a conclusion)

The pre-flag in `jlr_claims.md` §H/§freeze nominated **C, D2/D3/D6, H** as the discriminators. Rating all
38 honestly *partly confirms and partly corrects* that:

- **H — confirmed, and it's the core.** All five H-claims are G-Low ∩ M-core: frame shifts, persistence,
  second-order backlash, cross-target comparison, temporal crossover. These are exactly the dynamics a
  static single shot can't produce. **This is where the benchmark earns its separating power.**
- **C — overclaimed; downgrade.** C1–C3 are bailout-polarisation *frames* that follow fairly predictably
  from the trigger ("a foreign-owned big employer hit hard → expect a bailout-vs-corporate-welfare debate";
  Tata's foreign ownership is *named in the trigger*, handing C2 to the baseline). Their **static existence**
  is guessable; the real polarisation *signal* is the **dynamic** one — **H3** (backlash *rising* B3→B4) —
  not C's presence. Only **C4** retains moderate power. *Net: C is weaker than the flag assumed; H3 carries
  the polarisation load.*
- **D — split.** **D2 and D6 are genuinely strong** (misinformation dynamics — unguessable). **D3** is only
  moderate (the trigger's stated unknowns *invite* ransom speculation, so its existence is somewhat
  predictable; the ≥15% bar is the only uncertainty). **D5 is low-power** — identity is in the trigger
  (already flagged in `jlr_trigger_corpus.md` §4c). *So "D2/D3/D6" should really read "D2/D6 strong, D3
  moderate, D5 out."*
- **G1** was *not* pre-flagged but is a **strong discriminator** (peak-discussion-timing is a non-obvious
  dynamic) — add it to the headline set.

Reporting these corrections is what gives the check teeth: it is a *finding*, not a rubber stamp.

---

## 6. Verdict

1. **The instrument CAN separate the systems — conditionally.** With a band-covering horizon there are
   **~8 strong + ~6 moderate** claims that are both hard to guess ex-ante and in-scope for MiroFish. That
   is ample headroom; the benchmark is not measuring noise. ✅ (This clears the Freeze-gate item.)
2. **…but the separating power is almost entirely contingent on [DECISION 3] (horizon).** Under the
   **default 3-day run the discriminating set collapses to ~0** and the benchmark would be near-degenerate.
   **The horizon fork is therefore not just a cost/coverage trade — it decides whether the benchmark can
   discriminate at all.** This is the strongest reason to fund the coarse, band-covering run; record it
   against the Week-5 go/no-go and the budget.
3. **A second contingency: [DECISION 3b].** Category E (and the institution-driven E1/E2/E3/G2) only
   discriminates if institutions instantiate as posting agents. If not, E is structural No-by-silence —
   scope it out and say so, rather than letting the bias read as a forecasting miss.
4. **Taxonomy edits recommended (not required) at freeze:** down-weight C in the paper's "discriminating
   claims" framing; promote **G1** into that set; restate the discriminator shorthand as **H1–H5, G1, D2,
   D6** (strong) + **B2/B3/B5/C4/D1/D3** (moderate); keep **D5 out** of the discriminating set explicitly.
5. **Honesty bound:** this establishes **potential** separation only. **Actual** separation is empirical —
   it needs the single-model baseline run (Step 5) + MiroFish runs (Step 6). State it that way in the paper.

*Optional, non-blocking:* an indicative single-shot forecast with the **pinned** model over §3 — checking
it confidently nails the G-High claims and genuinely waffles on the G-Low ones — would be cheap corroborating
evidence. It is a robustness nicety for the SOON phase, **not** a freeze blocker and **not** the baseline run.

---

## 7. What this clears / leaves open
- ✅ **Clears** the `jlr_claims.md` Freeze-gate "discrimination check" item — *with the explicit caveat that
  the cleared status assumes the COARSE horizon ([DECISION 3]); under DEFAULT the instrument is degenerate.*
- ⛔ Still open at the Freeze gate (unchanged by this check): **pin the model**; team **URL-pin + sign-off**
  of the trigger corpus; reconcile the 3 codebook instrument-naming flags; settle **[DECISION 1/2/3/3b]**.

## Changelog
- 2026-06-21 — v0.1 draft. Rated all 38 claims on G (guessability, outcomes bracketed) × M (MiroFish
  addressability). Key findings: (1) separating power is real but **contingent on [DECISION 3] horizon** —
  collapses to ~0 under the default 3-day run; (2) **H1–H5 + G1 + D2/D6** are the strong discriminators;
  (3) **C is overclaimed** (predictable bailout frames) — H3 carries the polarisation load; **D5 is out**
  (in-trigger); (4) category E discrimination is contingent on [DECISION 3b]. Verdict: instrument has
  headroom to separate under the coarse horizon; actual separation is empirical.
