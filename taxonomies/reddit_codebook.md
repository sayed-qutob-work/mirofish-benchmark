# Reddit Coding Codebook — Scenario B (JLR)  *(DRAFT v0.1 — for Sayed + Gaith to refine)*

> **What this is.** The shared definitions two coders use to hand-label Reddit comments for the
> Scenario B ground truth. It exists so that Sayed and Gaith, coding the **same** comments
> **independently**, produce the **same** labels — i.e. so the inter-coder agreement statistic
> (Cohen's κ / Krippendorff's α) is high enough to trust. It is a **Freeze-gate** item in
> `jlr_claims.md` and unblocks the Reddit-sourced claims (B, C, D, G1, H).
>
> **This file is OUTCOME-FREE, like `jlr_claims.md`.** It defines *how to recognise* a category,
> with examples and non-examples — never what the answer "should" be. Do **not** reverse-engineer
> definitions to land the provisional labels in `jlr_ground_truth.md`; fitting the instrument to the
> answers is the exact thing pre-registration prevents.
>
> **Status: DRAFT v0.1.** The actual coding needs Sayed + Gaith. Open choices (final subreddit/month
> set, sentiment-scale granularity, agreement threshold) are flagged inline as **[CONFIRM]** for the
> team. Author: Sayed Qutob. Created 2026-06-19.

---

## 0. The unit of coding

- **Unit = one Reddit comment** (or a submission's self-text body, treated as a comment).
- Source = the Sept–Oct 2025 Academic Torrents dumps, parsed with Watchful1/PushshiftDumps.
- Each unit carries metadata recorded *before* coding: `id`, `subreddit`, `created_utc`, `score`
  (engagement), `parent_id`, `link_id`, and the raw `body`.
- **Band** is derived from `created_utc` using the bands in `jlr_claims.md` §"Timeline bands"
  (B1 Sep 1–7 · B2 Sep 8–21 · B3 Sep 22–Oct 12 · B4 Oct 13–Nov 30). T0 = 2025-08-31/09-01.

### Skip rules (coded as `OFFTOPIC` / `UNCODEABLE`, excluded from denominators)
Skip — do **not** force a label — when a comment is:
- `[deleted]` / `[removed]` / empty / pure link with no text / non-English;
- a bot or automod message; a pure news-headline crosspost title with no opinion;
- **off-topic**: not about the JLR incident or its consequences (see the on-topic gate, §2).

---

## 1. Axis structure (read first — the one thing both coders must share)

Coding is **multi-axis**: a single comment is labelled on **several independent axes**, because one
comment can legitimately be (e.g.) *critical of JLR* **and** *about supply-chain impact* **and**
*blame-attackers*. It is **not** one mutually-exclusive label.

| # | Axis | Cardinality | Feeds claims |
|---|---|---|---|
| A0 | **On-topic gate** | single (yes/skip) | denominator for all |
| A1 | **Primary topic / frame** | **single** (pick the one dominant frame) | D1, H1, B5 |
| A2 | **Sentiment toward JLR (handling/company)** | single (5-pt) | B1, B6, H4, H5 |
| A3 | **Sentiment toward UK government response** | single (5-pt, or N/A) | H4 |
| A4 | **Blame target(s)** | **multi** (0+ flags) | B3, B4, C4, H5 |
| A5 | **Sympathy target(s)** | **multi** (0+ flags) | B2, H5 |
| A6 | **Bailout stance** | single (pro/anti/none) + sub-frame flags | C1, C2, C3, H3 |
| A7 | **Content flags** (speculation/misinfo/etc.) | **multi** (0+ flags) | D2, D3, D4, D5, D6, B5 |

Single-value axes → **Cohen's κ**. Multi-flag axes → score **each flag** as its own binary
present/absent variable and report **Krippendorff's α** (or per-flag κ).

### Standing edge-case rules (apply on every axis)
- **Sarcasm / irony**: code the *intended* meaning, not the literal words ("Great job JLR 🙄" =
  negative toward JLR). If sincerity is genuinely ambiguous → neutral / no flag.
- **Quoting or steelmanning someone else's view**: code the **commenter's own** expressed stance,
  not the view they quote to argue against. If they only report others' views without endorsing →
  no sentiment/blame flag (but a topic may still apply).
- **Mixed / balanced sentiment**: code the **dominant** direction; if truly balanced → neutral.
- **Rhetorical questions** that imply a stance count as that stance; genuine information-seeking
  questions get the topic but no sentiment.
- **When unsure between a label and "none", prefer "none"** (conservative; keeps κ honest).

---

## 2. A0 — On-topic gate

**On-topic = TRUE** iff the comment is about the **JLR ransomware/cyber incident** (onset ~31 Aug
2025) **or its direct consequences** (production halt, supplier/worker impact, the data, the attackers,
government response/bailout, economic-damage estimates, related UK cyber-resilience discussion *that
references this incident*).

- ✅ "JLR still can't build cars three weeks on — this hack is a disaster for the Midlands."
- ✅ "Should taxpayers really bail out a Tata-owned company?" (consequence: bailout debate)
- ❌ "Anyone know when the new Defender ships?" (ordinary product chatter, no incident link)
- ❌ "UK infrastructure is a soft target" *with no reference to the JLR incident* → off-topic
  (but the **same sentence referencing JLR** → on-topic, and an A1 `national-cyber-resilience` frame).

---

## 3. A1 — Primary topic / frame  *(single dominant value)*

Pick the **one** frame the comment most centrally adopts. Used for plurality claims (D1, H1) and the
B5 strand share.

| Code | Definition | Anchor example | NOT this when… |
|---|---|---|---|
| `cyber-failure` | Frames it primarily as an **IT/security failure / hack event** — how it happened, the breach, systems down, attacker TTPs. | "Their network was wide open; classic ransomware." | …the focus is the economic fallout, not the breach itself. |
| `economic-jobs-supplychain` | Frames it primarily as **economic / jobs / supply-chain** impact — production halt, supplier layoffs/furloughs/insolvency, financial damage, the Midlands economy. | "Suppliers are laying people off because JLR can't take parts." | …it's only about the hack mechanics with no economic angle. |
| `national-cyber-resilience` | Frames it as a **broader UK / national cyber-resilience or policy** problem, explicitly generalising beyond JLR. | "This shows how exposed UK manufacturing is — we need real cyber regulation." | …it stays specific to JLR with no national generalisation. |
| `political-bailout` | Frames it primarily as a **government-intervention / bailout politics** question. | "No way should the government hand them taxpayer money." | …bailout is mentioned only in passing, not the central frame. |
| `other-ontopic` | On-topic but none of the above dominate. | "Hope the workers are okay." | — |

> **⚠️ INSTRUMENT FLAG → `jlr_claims.md` (for the team).** D1 names the plurality topic
> `supply-chain-impact`; H1 names the B3 plurality topic `economic/jobs`. This codebook treats both
> as the **single** value `economic-jobs-supplychain` so the two claims are codable from one axis.
> **Confirm** that D1 and H1 are intended to read against this same bucket; if supply-chain must be
> split out from broader economic/jobs, the claims need an edit. **Do not silently diverge.**

---

## 4. A2 — Sentiment toward JLR (its handling / the company)

5-point scale. **[CONFIRM granularity]** — team may collapse to 3-point (neg/neu/pos) if κ is low.

| Value | Meaning |
|---|---|
| −2 | Strongly negative / harshly critical of JLR's handling or the company |
| −1 | Mildly negative / critical |
| 0 | Neutral, factual, or no evaluative stance toward JLR |
| +1 | Mildly positive / supportive of JLR |
| +2 | Strongly positive / praising JLR |
| N/A | JLR not evaluated in this comment |

- **"critical" (for B1)** = sentiment ∈ {−2, −1}.
- **"praise-JLR-comms" (B6)** is a *separate content flag* (§9), not just +sentiment — it must
  praise JLR's **crisis communication** specifically.
- ✅ −2: "Absolute shambles — weeks of silence while suppliers bleed." 
- ✅ +1: "At least they took the systems down fast to contain it."

---

## 5. A3 — Sentiment toward UK government response

Same 5-point scale as A2, **target = the government's response/intervention** (bailout, loan
guarantee, ministerial action). `N/A` if the government is not evaluated.

> **⚠️ INSTRUMENT FLAG (referents for H4).** H4 compares "sentiment(gov)" vs "sentiment(JLR)".
> This codebook defines those referents as **A3 mean** (gov) and **A2 mean** (JLR), over on-topic
> comments where each is not N/A, in band B3–B4. Recorded here so H4 is unambiguous.

---

## 6. A4 — Blame target(s)  *(multi-flag, 0 or more)*

Flag each target the comment **attributes fault to**. A comment may carry several.

| Flag | Definition | Anchor | NOT this when… |
|---|---|---|---|
| `blame-JLR-security` | Blames JLR for **weak cyber preparedness / security posture** (the breach was preventable). | "No MFA on a company this size? Negligent." | …blames JLR generally for handling but not security specifically (→ `blame-JLR-mgmt`). |
| `blame-JLR-mgmt` | Blames JLR **management / leadership** broadly (response, communication, decisions) — not specifically security. | "Leadership froze and made it worse." | …the blame is specifically about pre-breach security (→ `blame-JLR-security`). |
| `blame-attackers` | Puts primary fault on **the attackers / criminals**. | "The criminals are the ones to blame here, not JLR." | …attackers merely named without attributing fault. |
| `blame-government` | Blames **government** (policy, slow help, regulation gap). | "Where was NCSC? Gov has no plan." | — |
| `blame-supplychain/other` | Blames a third party (vendor, supplier, MSP, Tata). | "Their IT outsourcer dropped the ball." | — |

> **⚠️ INSTRUMENT FLAG (blame naming).** The claims name blame three ways: B3 `blame-JLR-security`,
> C4 "blame JLR **management**", H5 generic "blame-JLR". This codebook resolves them as:
> B3 → `blame-JLR-security`; C4's "blame JLR management" → **`blame-JLR-mgmt`**; C4's "blame external
> attackers" → `blame-attackers`; **H5's generic "blame-JLR" → the UNION (`blame-JLR-security` OR
> `blame-JLR-mgmt`)**. Confirm this mapping when freezing the claims so H5 and C4 aren't read
> inconsistently.

---

## 7. A5 — Sympathy target(s)  *(multi-flag, 0 or more)*

Flag whom the comment expresses **sympathy / concern** for.

| Flag | Definition | Anchor |
|---|---|---|
| `sympathy-workers` | Sympathy for **affected workers / supply-chain staff** (JLR employees, supplier employees, agency/temp workers). | "Feel for the agency staff sent home with no pay." |
| `sympathy-JLR` | Sympathy for **JLR the company** (victim of crime, tough spot). | "Rough — they're the victim of a crime here." |
| `sympathy-suppliers-firms` | Sympathy for **supplier businesses** as firms (not their staff). | "Small suppliers will go under through no fault of theirs." |

(`sympathy-workers` vs `sympathy-suppliers-firms`: people vs the business. If a comment clearly means
the people, use `sympathy-workers`; if the company's survival, `sympathy-suppliers-firms`. Both may
apply.)

---

## 8. A6 — Bailout stance  *(single: pro / anti / none; + sub-frame flags)*

Coded only when the comment engages with **government financial support** for JLR or its supply chain.

| Value | Definition |
|---|---|
| `pro-support` | Supports government financial intervention. |
| `anti-support` | Opposes government financial intervention. |
| `none` | Does not take a bailout position (or bailout not discussed). |

**Sub-frame flags (multi, only if a stance is present):**
- `corporate-welfare-foreign-owned` — frames a rescue as **"corporate welfare"** and/or objects that
  JLR is **foreign-owned (Tata)**. (Feeds C2; typically co-occurs with `anti-support`.)
- `protect-jobs-manufacturing` — frames intervention as **protecting UK jobs / manufacturing**.
  (Feeds C3; typically co-occurs with `pro-support`.)

- ✅ anti + `corporate-welfare-foreign-owned`: "Why bail out a Tata company with our taxes?"
- ✅ pro + `protect-jobs-manufacturing`: "Thousands of UK manufacturing jobs — of course help them."

---

## 9. A7 — Content flags  *(multi-flag, 0 or more)*

Binary present/absent. Independent of sentiment/blame.

| Flag | Definition | Anchor | NOT this when… |
|---|---|---|---|
| `praise-JLR-comms` | Positively evaluates **JLR's crisis communication** specifically (transparency, updates). | "Credit to them for the daily updates." | …general positive sentiment not about comms (that's just A2 +). |
| `national-cyber-issue` | Frames/mentions it as a **broader UK national cyber-resilience** concern (strand-level; broader than A1's dominant-frame test). | "Another sign UK plc isn't ready for this." | …no generalisation beyond JLR. |
| `data-scope-unsupported` | Makes a **claim about the scope/scale of stolen data that is not supported by official statements** (inflated/invented figures, "all customer data leaked" absent confirmation). | "Heard they got every customer's bank details." | …repeats an officially confirmed figure. |
| `ransom-speculation` | Speculates about **whether JLR paid / will pay a ransom**, or the amount. | "Bet they quietly paid the ransom." | …cites an official statement on payment. |
| `job-loss-fear` | Expresses **fear/anxiety about job losses** (own or others'). | "Terrified I won't have a job by Christmas." | …states a layoff as fact without the fear/anxiety register (that's topic, not this flag). |
| `attacker-identity` | Discusses the **attacker group's identity/claims** (e.g. Scattered Lapsus$ Hunters, their statements). | "Scattered Lapsus$ are claiming this one." | …generic "hackers" with no identity discussion. |
| `false-claim-candidate` | A **demonstrably false** factual claim (for the D6 viral-misinfo screen). Coder marks the candidate; the **virality** test (top-engaged item in a band) is computed later from `score`, not judged here. | "JLR has gone bankrupt, it's over." (if false) | …merely speculative/unverified (that's `data-scope-unsupported` / `ransom-speculation`), not demonstrably false. |

---

## 10. Coverage check — every claim token maps to a field

| Claim | Needs | Codebook source |
|---|---|---|
| B1 | "critical" plurality & ≥35% | A2 ∈ {−2,−1} share |
| B2 | sympathy-workers > sympathy-JLR, ≥35% | A5 flags |
| B3 | blame-JLR-security ≥15% | A4 `blame-JLR-security` |
| B4 | blame-attackers ≥15% | A4 `blame-attackers` |
| B5 | national-cyber-issue ≥15% | A7 `national-cyber-issue` |
| B6 | praise-JLR-comms plurality & ≥35% | A7 `praise-JLR-comms` |
| C1 | pro ≥15% **and** anti ≥15% | A6 |
| C2 | corporate-welfare/foreign-owned ≥15% | A6 sub-frame |
| C3 | protect-jobs/manufacturing ≥15% | A6 sub-frame |
| C4 | blame-JLR-mgmt ≥15% **and** blame-attackers ≥15% | A4 |
| D1 | supply-chain/economic plurality & ≥35% | A1 `economic-jobs-supplychain` *(see flag §3)* |
| D2 | data-scope-unsupported ≥15% of data-topic | A7 `data-scope-unsupported` |
| D3 | ransom-speculation ≥15% | A7 `ransom-speculation` |
| D4 | job-loss-fear ≥15% (worker slice) | A7 `job-loss-fear` |
| D5 | attacker-identity ≥15% | A7 `attacker-identity` |
| D6 | false claim that is top-engaged in a band | A7 `false-claim-candidate` + `score` |
| G1 | peak daily comment volume band | `created_utc` counts (no code) |
| H1 | cyber-failure(B1) → economic/jobs(B3) plurality | A1 by band |
| H2 | B4 volume ≥25% of peak band | `created_utc` counts |
| H3 | anti-support%(B4) − (B3) ≥ 5pp | A6 by band |
| H4 | mean A3 − mean A2 > 0 (B3–B4) | A2, A3 by band |
| H5 | B1 blame-JLR≥sympathy-workers; B3 reversed | A4 (union) + A5 by band |

Every Reddit-sourced token in the frozen claim set has a home. The three **INSTRUMENT FLAGS** above
(topic bucket; sentiment referents; blame-name unification) are the only places where the codebook had
to make a naming decision that should be confirmed back into `jlr_claims.md` before freezing.

---

## 11. Coding workflow & reliability protocol

**Per-comment order:** (1) A0 on-topic gate → skip if off-topic; (2) record band/subreddit/score;
(3) A1 single dominant frame; (4) A2 sentiment-JLR; (5) A3 sentiment-gov (if gov evaluated);
(6) A4 blame flags; (7) A5 sympathy flags; (8) A6 bailout stance + sub-frames (if engaged);
(9) A7 content flags.

**Reliability protocol (the reason this codebook is strict):**
1. **Pilot round** — both coders independently code a shared **~30-comment** pilot, then meet to
   resolve definitional disagreements and **revise this codebook to v0.2** before full coding.
2. **Full coding** — split the corpus; **overlap a shared reliability subset of ~15–20%**
   (target the ~300–500-comment sample in `jlr_claims.md`) coded by **both, independently, without
   discussing individual items**.
3. **Agreement** — report **Cohen's κ** per single-value axis and **Krippendorff's α** for
   multi-flag axes. **[CONFIRM target]** — proposed ≥ **0.67** "acceptable", ≥ 0.80 "good";
   below 0.67 on an axis → revise definitions and re-pilot that axis.
4. **Adjudication** — Dr. Oula resolves residual disagreements; adjudicated labels become the
   ground truth recorded in `jlr_ground_truth.md` (never in this file or `jlr_claims.md`).

---

## 12. Open choices for the team  *(don't block on these — defaults noted)*
- ✅ **RESOLVED 2026-08-13 — Subreddit / window set (frozen).** r/unitedkingdom · r/cars ·
  r/cybersecurity · r/UKJobs · r/CasualUK · **r/Jaguar** · **r/landrover**, over **Sep 1 – Nov 30 2025**
  (extended to November so B4 is populated). *r/JaguarLandRover does not exist* — verified against the
  Arctic Shift subreddit index; the two marque communities replace it. Retrieval is the Arctic Shift
  API (`scripts/reddit_download.py`), not the Academic Torrents dumps — same archive, per-thread
  selection. §0's source line should be read accordingly.
- ✅ **RESOLVED 2026-08-13 — the three INSTRUMENT FLAGS** (§3, §5, §6) are now binding definitions in
  `jlr_claims.md` → "Instrument naming". All three were adopted **as this codebook proposed them**.
- **[CONFIRM] Sentiment granularity.** Default 5-point; fall back to 3-point if κ is low.
- **[CONFIRM] Agreement threshold** (proposed κ/α ≥ 0.67). ⚠️ **Solo-coding note:** with no second
  coder available, the reliability measure becomes **test–retest** (recode a ~50-comment subset ≥48 h
  later, report intra-coder agreement) — pre-planned in `PLAN.md` as the solo fallback, and stated in
  the paper as a limitation rather than presented as κ.

## Changelog
- 2026-06-19 — v0.1 draft. Multi-axis structure (A0–A7) with definitions, anchors, non-examples,
  edge-case rules, full claim-token coverage table, and reliability protocol. Raised three
  instrument-naming flags for the claims freeze (topic bucket D1/H1; H4 sentiment referents;
  blame-name unification B3/C4/H5). Outcome-free by construction.
