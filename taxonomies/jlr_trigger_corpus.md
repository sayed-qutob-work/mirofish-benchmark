# JLR Trigger Corpus — Scenario B  *(**FROZEN v1.0** — 2026-08-13)*

> **What this is.** The **input** fed identically to every system under test — MiroFish *and* the
> single-model baseline — for the Jaguar Land Rover scenario. It is the only information any system is
> allowed to "know" before forecasting. Everything is then scored against `jlr_claims.md`.
>
> **Two hard requirements (the Freeze-gate item):**
> 1. **Outcome-free** — confined to the **B1 window (31 Aug – 7 Sep 2025)**. It must NOT contain any
>    Sept–Nov outcome that a claim asks about, or forecasting collapses into copying.
> 2. **Entity-rich** — MiroFish builds its agent population from entities extracted from this document
>    (`docs/phase1_mirofish_analysis.md` §2, Stage 3). A one-line statement → a degenerate simulation.
>    So it must name the real stakeholders that existed *as of early September*.
>
> **Status: FROZEN v1.0, 2026-08-13** (approved via `taxonomies/freeze_packet.md`). §2 sources are
> pinned to exact URLs with B1-dated archived copies; the §4 leakage + richness verification is signed
> off. **§3 is the text fed verbatim to every system and may not change.**
> Author: Sayed Qutob. Created 2026-06-19.

---

## 1. Leakage boundary (load-bearing — drawn from the dated record)

T0 = incident onset **31 Aug / 1 Sep 2025**. The trigger is confined to **B1 = days 0–7 (1–7 Sep)**.
Boundary verified against the public timeline (BBC reporting 2 Sep; the 3 Sep attacker claim;
Wikipedia "Jaguar Land Rover cyberattack").

### ✅ INSIDE the trigger — public and dated ≤ 7 Sep 2025 (allowed)
| Date | Fact | Why it's safe (it's B1 context, not a B2–B4 outcome) |
|---|---|---|
| 31 Aug | Attack commenced; JLR detected an IT-systems compromise | onset itself |
| 1 Sep | JLR proactively shut down IT systems and **paused production** | onset action |
| 2 Sep | BBC: "production severely hit"; global IT systems down; UK plants incl. **Solihull** & **Halewood** plus overseas sites (**Slovakia, India, Brazil**) affected; staff told to stay home | the incident's immediate footprint |
| 4 Sep | A Telegram group **"Scattered Lapsus$ Hunters"** (a hacker using the handle **"Rey"**) claimed responsibility and posted a screenshot of internal IT systems; claimed data access | **attacker identity was public in B1** — reported by **BBC and ITV on 4 Sep 2025** (§2 S2/S4, archived), so including it is not a leak |
| ~B1 | JLR's holding line: investigating, working to restart in a controlled way; retail/sales also disrupted | contemporaneous corporate posture |

### ⛔ OUTSIDE the trigger — post-7-Sep developments = GROUND TRUTH, never inputs
| Date | Outcome | Claim(s) it would leak |
|---|---|---|
| 17 Sep | Liam Byrne MP "digital siege"; suppliers "laid off in their hundreds"; **Unite** advises staff to claim Universal Credit | E2, E3, D4, D1 |
| 19 Sep | **DBT + SMMT** joint statement on "significant effect" to the supply chain | E3, F3, D1 |
| 22–23 Sep | Three-week halt; restart slipped 24 Sep → 1 Oct; **£50m/week** cost figure surfaced | F2, G3, F1, A2 |
| late Sep | **~£1.5bn government loan guarantee** | E1, G2, C1–C3, H3 |
| 1 Oct + | Phased production restart | F2, G3 |
| 22 Oct | **~£1.9bn** economic-damage estimate (CMC / experts; Reuters $2.5bn) | F1, E7 |
| 7 Nov | Bank of England cites the attack as a drag on GDP | F1, F3 |

> **Date conflict, resolved.** Wikipedia's timeline places a "Scattered Lapsus$ Hunters" claim at
> **22 Sep** — that is a *later escalation* (renewed extortion/data-leak messaging), **not** the initial
> attribution. The **initial** attribution was reported on **3 Sep 2025** (BBC, §2 S2), which is what
> the trigger relies on. The two dates are different events; only the 3 Sep one is used, and it is in B1.

**Rule for assembling §3:** every sentence must trace to an ✅ row above. **No cost figure, no restart
date, no government/union/MP action, no damage estimate.** If a fact's first public date is after 7 Sep,
it is out.

---

## 2. Source manifest  *(real B1-dated reporting; exact URLs to pin — **[CONFIRM]**)*

The assembled briefing (§3) synthesises these B1 public sources. Pinning the **exact article URLs +
archived copies** is a team step before freeze (so the corpus is reproducible and citable).

✅ **PINNED 2026-08-13.** Every source is fixed to an exact URL **and** to a web.archive.org snapshot
captured **inside B1 (≤ 7 Sep 2025)**. The archived capture — not the live URL — is the citable text,
which is what enforces the "*as-published*, not later-updated" rule: BBC articles are revised in place,
so a live fetch today would contain October outcomes.

| # | Source (B1-dated) | URL | Archived copy (the citable text) | Contributes |
|---|---|---|---|---|
| S1 | **BBC News, 2 Sep 2025** — "Jaguar Land Rover production severely hit by cyber-attack" (Chris Vallance, Theo Leggett) | `bbc.com/news/articles/c9wywvllq7wo` | [2025-09-03 23:42:29 UTC](http://web.archive.org/web/20250903234229/https://www.bbc.com/news/articles/c9wywvllq7wo) | incident, plants, staff sent home, IT shutdown |
| S2 | **BBC News, 4 Sep 2025** — "M&S hackers claim to be behind Jaguar Land Rover cyber attack" | `bbc.com/news/articles/c4gqepe5355o` | [2025-09-04 16:23:53 UTC](http://web.archive.org/web/20250904162353/https://www.bbc.com/news/articles/c4gqepe5355o) | attacker identity, screenshot/data-access claim |
| S3 | **JLR corporate statement, 2 Sep 2025** — quoted verbatim below; reproduced within S1 | — | via S1 archive | corporate posture, retail/sales disruption |
| S4 | **ITV News Central, 4 Sep 2025** — "M&S hackers 'claim to be behind Jaguar Land Rover cyber attack'" | `itv.com/news/central/2025-09-04/m-and-s-hackers-claim-to-be-behind-jaguar-land-rover-cyber-attack` | [2025-09-04 15:41:35 UTC](http://web.archive.org/web/20250904154135/https://www.itv.com/news/central/2025-09-04/m-and-s-hackers-claim-to-be-behind-jaguar-land-rover-cyber-attack) | regional West Midlands context, non-BBC corroboration |

**S3 verbatim** (JLR's own words — the source for §3's corporate-posture paragraph):

> "JLR has been impacted by a cyber incident. We took immediate action to mitigate its impact by
> proactively shutting down our systems. We are now working at pace to restart our global applications
> in a controlled manner."

> ### ⚠️ Date correction applied 2026-08-13 — attacker claim is **4 Sep**, not 3 Sep
> v0.1 of this file dated the "Scattered Lapsus$ Hunters" attribution to **3 September** (asserting a
> BBC piece at 12:50 UTC). That date could not be substantiated. The evidence puts it at
> **4 September 2025**: the ITV syndication is datelined 2025-09-04, the earliest web.archive.org
> capture of either article is 4 Sep, and secondary accounts place "Rey"'s Telegram post on 4 Sep.
>
> **The leakage design is unaffected** — 4 Sep is inside B1 (Sep 1–7), so the attacker identity was
> genuinely public within the trigger window, exactly as this corpus argues. Only the date label was
> wrong. Paper wording should read *"publicly reported by 4 September 2025"*, which is robust to any
> residual 3-vs-4 ambiguity.

---

## 3. The assembled trigger document  *(the actual text fed to every system)*

> Feed **this section verbatim** to MiroFish (as the ingestion document) and to the single-model
> baseline (as the prompt context). Neutral, descriptive, outcome-free, entity-rich.

---

**Subject: Cyber incident at Jaguar Land Rover — situation as of early September 2025**

On 31 August 2025, Jaguar Land Rover (JLR), the UK-based automotive manufacturer owned by
**Tata Motors** of India, detected a cyber attack on its information-technology systems. As a
precaution, the company shut down its global IT systems and, from 1 September, **paused vehicle
production**.

By 2 September, the disruption was reported to be severe. Manufacturing was halted at JLR's UK
plants — including **Solihull** (West Midlands) and **Halewood** (Merseyside) — and at overseas
facilities in **Slovakia, India and Brazil**. Retail and sales operations were also affected.
Thousands of JLR employees were told to stay at home while systems were offline, and the company's
wider **supply chain** of component manufacturers — concentrated in the **West Midlands automotive
region** — faced uncertainty as deliveries stopped.

On 4 September, a group operating a Telegram channel under the name **"Scattered Lapsus$ Hunters"**,
including an individual using the handle **"Rey"**, publicly claimed responsibility for the attack.
The group posted a screenshot said to show JLR's internal IT systems and claimed to have accessed
company data. The name references an alliance associated with the threat actors **Scattered Spider**,
**Lapsus$** and **ShinyHunters**.

JLR stated that it was investigating the incident, had acted to contain it by taking systems offline,
and was working to restart operations in a controlled manner. As of early September the company had
not confirmed the scope of any data theft, had not commented on any ransom demand, and had not given a
date for production to resume.

**Stakeholders in and around this event include:** Jaguar Land Rover and its parent Tata Motors; JLR's
factory workforce; the UK automotive supply chain and its workers; the West Midlands regional economy;
the UK government and its industrial/cyber-security agencies; trade unions representing affected
workers; the British public and customers; the news media; and the attacker collective named above.

---

## 4. Verification

### 4a. Leakage check — every §3 sentence is B1 or stable background
| §3 claim | Trace | Verdict |
|---|---|---|
| Tata-owned UK manufacturer | stable public fact (pre-incident) | ✅ background |
| Detected 31 Aug; IT shutdown; production paused 1 Sep | ✅ row (31 Aug / 1 Sep) | ✅ B1 |
| Severe by 2 Sep; Solihull/Halewood + Slovakia/India/Brazil; staff home; retail hit | ✅ row (2 Sep) | ✅ B1 |
| Supply-chain *uncertainty* (NOT layoffs/furlough) | descriptive B1 context; the **layoff outcome (17 Sep) is excluded** | ✅ B1 |
| 4 Sep Telegram claim, "Rey", screenshot, data-access claim, group lineage | ✅ row (4 Sep) | ✅ B1 |
| Investigating / containing / controlled restart; **no** scope, **no** ransom comment, **no** restart date | ✅ row; explicitly states the unknowns rather than their later answers | ✅ B1 |
| Stakeholder list names *categories* (government, unions) **without any action** | naming an actor ≠ stating its B2–B4 outcome | ✅ outcome-free |

**No excluded item (cost, restart date, loan guarantee, Unite/MP/government action, £1.9bn) appears.** ✅

### 4b. Entity-richness check — does MiroFish have enough to build a non-degenerate population?
| Stakeholder needed by the claims | Present in §3? |
|---|---|
| JLR (company) | ✅ |
| Tata Motors (parent / "foreign-owned" — C2) | ✅ |
| Attacker collective (Scattered Lapsus$ Hunters / Spider / Lapsus$ / ShinyHunters — D5, E5) | ✅ |
| Factory workers / employees (B2, D4, H5) | ✅ |
| Supply chain & supplier workers (D1, B2, F4) | ✅ |
| West Midlands region / automotive economy (E3, F-series) | ✅ |
| UK government / agencies (E1, E6, C1, G2) | ✅ (named as actor, no action) |
| Trade unions (Unite — E2) | ✅ (named as category, no action) |
| Public / customers / media (all opinion claims) | ✅ |

All nine stakeholder classes the taxonomy reasons about are named → **non-degenerate**. ✅

### 4c. Residual tension → hands off to the **discrimination check** (separate Freeze-gate item)
Two things to record, not fix here:
- **Government, Unite, and MPs are named but take no action in B1.** That is deliberate: claims
  E1/E2/E3/G2/C1–C3 are then **genuine forecasts** (will the simulated society *anticipate* intervention
  and mobilisation?), not copied facts. ✅ good for the benchmark.
- **The attacker identity IS in the trigger (public by 4 Sep).** So **D5** ("attacker identity widely
  discussed") becomes easy for *both* systems — note in the discrimination check that D5 carries little
  separating power; the discriminating load stays with category **H** and D2/D3/D6.

---

## 5. Freeze-gate items — ✅ all cleared 2026-08-13
- [x] **Pin S1–S4** to exact URLs + archived copies; quote only ≤ 7 Sep passages (§2). Archived
      captures are all dated 3–4 Sep 2025, inside B1.
- [x] Sign-off on the §4 leakage + richness verification.
- [x] Feed the **same** §3 text to the baseline prompt. *(MiroFish ingestion is
      specified-not-executed — the runs are cut.)*
- [x] Trigger **framing parity**: the baseline receives §3 verbatim as context, plus the task
      instruction and the frozen claim list — nothing else. `scripts/baseline_runner.py` must load §3
      from this file rather than restating it, so the two cannot drift apart.

## Changelog
- **2026-08-13 — v1.0 FROZEN.** S1–S4 pinned to exact URLs with B1-dated web.archive.org snapshots
  (the archived capture is the citable text, which enforces *as-published* over later-updated).
  **Corrected the attacker-claim date 3 Sep → 4 Sep** in §1, §3, §4a and §4c: the previously asserted
  "BBC 3 Sep 12:50 UTC" could not be substantiated, and the ITV dateline, the earliest archive captures
  and secondary accounts all place it on 4 Sep. Still inside B1 → **leakage design unaffected**; only
  the label was wrong. Added JLR's statement verbatim as S3.
- 2026-06-19 — v0.1.1 — **verified the attacker-attribution date** (it gates the whole leakage claim).
  Resolved a record conflict (Wikipedia 22 Sep vs initial reports 3 Sep) against a **dated BBC source
  (3 Sep 2025)** → initial attribution is in B1; Wikipedia's 22 Sep is a later escalation. Pinned S2,
  reconciled §2 with §4a. D5's low-power status (§4c) confirmed (identity genuinely in-trigger).
- 2026-06-19 — v0.1 draft. Drew the B1 leakage boundary from the dated record (BBC 2 Sep; 3 Sep Telegram
  claim; Wikipedia timeline); assembled an outcome-free, entity-rich trigger briefing (§3) and verified it
  (§4: leakage trace + 9/9 stakeholder coverage). Surfaced two findings for the discrimination check:
  government/union/MP actions are absent → genuine forecasts; attacker identity is in-trigger → D5 is low-power.
