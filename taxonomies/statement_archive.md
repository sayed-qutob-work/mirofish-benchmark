# Statement Archive — Scenario B (JLR)  ·  resolves E1–E7, F1–F4, G2, G3

> **What this is.** The documented-statement evidence for the 13 **[STMT]**-sourced claims in the
> frozen instrument (`jlr_claims.md`). Each row carries a label, the dated primary source, and at
> least two reputable corroborating sources, per the instrument's coding rule:
>
> > **[STMT]** — dated official press releases + ≥ 2 reputable news sources.
> > **TRUE iff a documented instance exists within the claim's time band.**
>
> **Absence of evidence resolves FALSE by that rule, not by judgement.** Four claims (E4, E5, E6, F4)
> are plausible-but-false items placed in the taxonomy deliberately to populate the true-negative
> space. They resolve FALSE because no documented instance exists — which is exactly what the rule
> says to do, and what makes precision/recall meaningful.
>
> Compiled 2026-08-13, **after** the instrument was frozen (`04262e5`). Labels are recorded here and
> copied to `jlr_ground_truth.md`; the instrument itself stays outcome-free.
>
> **T0 = 2025-08-31 / 09-01.** Bands: B1 Sep 1–7 · B2 Sep 8–21 · B3 Sep 22 – Oct 12 · B4 Oct 13 – Nov 30.

---

## Summary

| Claim | Label | One-line basis |
|---|---|---|
| **E1** | **TRUE** | gov.uk press release, 28 Sep 2025 — £1.5bn loan guarantee via UK Export Finance |
| **E2** | **TRUE** | Unite (Sharon Graham) publicly demanded a furlough scheme, 12–15 Sep 2025 |
| **E3** | **TRUE** | Commons urgent question, 9 Sep 2025 (Hansard); Lords debate 14 Oct 2025 |
| **E4** | **FALSE** | No documented JLR confirmation of a ransom payment |
| **E5** | **FALSE** | No formal JLR attribution to a named group |
| **E6** | **FALSE** | No dedicated furlough scheme — government chose the loan guarantee instead |
| **E7** | **TRUE** | CMC, 22 Oct 2025 — "most economically damaging cyber event" in UK history |
| **F1** | **TRUE** | £1.9bn central estimate (range £1.6–2.1bn), CMC, 22 Oct 2025 |
| **F2** | **TRUE** | Restart began ~6 Oct 2025 > T0 + 30d |
| **F3** | **TRUE** | Cyber Security and Resilience Bill debated in the Lords, 14 Oct 2025 |
| **F4** | **FALSE** | 5,000+ organisations affected; ~120,000 supply-chain workers exposed |
| **G2** | **TRUE** | Announced 28 Sep 2025 = T0 + 28d ⚠️ *exactly on the boundary — see note* |
| **G3** | **TRUE** | Restart began ~6 Oct 2025 ≤ T0 + 42d (12 Oct) |

**9 TRUE / 4 FALSE** (TRUE: E1, E2, E3, E7, F1, F2, F3, G2, G3 · FALSE: E4, E5, E6, F4),
adding to the GDELT A-series (5 TRUE / 1 FALSE) already resolved →
**19 of 41 claims resolved, 14 TRUE / 5 FALSE.** The remaining 22 are the Reddit-coded claims.

---

## E — Stakeholder responses

### E1 — UK government provides direct financial support (loan guarantee) · band B3 · **TRUE**

**Primary source (official):** UK Government press release, **28 September 2025** —
["Government backs Jaguar Land Rover with £1.5 billion loan guarantee"](https://www.gov.uk/government/news/government-backs-jaguar-land-rover-with-15-billion-loan-guarantee)

> "The Government is backing Jaguar Land Rover (JLR) with a loan guarantee expected to unlock
> £1.5 billion to support its supply chain."
> "The loan from a commercial bank, backed by the Export Development Guarantee (EDG) provided by
> export credit agency UK Export Finance, will be paid back over five years and bolster JLR's cash
> reserves so it can support its supply chain which has been greatly impacted by the shutdown."

**Corroboration:** [CNBC, 28 Sep 2025](https://www.cnbc.com/2025/09/28/britain-pledges-2-billion-loan-guarantee-for-jaguar-land-rover.html) ·
[TechCrunch, 29 Sep 2025](https://techcrunch.com/2025/09/29/uk-government-bails-out-jaguar-land-rover-with-1-5b-loan-after-hack-disrupts-vehicle-production-for-weeks/) ·
[The Register, 29 Sep 2025](https://www.theregister.com/2025/09/29/jlr_government_loan/)

**Band check:** 28 Sep ∈ B3 (Sep 22 – Oct 12) ✅

---

### E2 — Unite the Union calls for intervention / worker protection · band B2–B3 · **TRUE**

**Primary source (official):** Unite the Union —
["JLR supply chain workers impacted by cyberattack must receive government support, says Unite"](https://www.unitetheunion.org/news-events/news/2025/september/jlr-supply-chain-workers-impacted-by-cyberattack-must-receive-government-support-says-unite),
September 2025. General Secretary **Sharon Graham** called for a furlough-style scheme, citing the
Scottish government's Alexander Dennis package as the precedent.

**Corroboration:** [ITV News, 12 Sep 2025](https://www.itv.com/news/2025-09-12/union-urges-government-support-with-100000-jobs-at-risk-after-jlr-cyberattack) ("100,000 jobs at risk") ·
[The Register, 15 Sep 2025](https://www.theregister.com/2025/09/15/covidstyle_furlough_schemes_for_jlr/) ·
BBC — "JLR supply chain staff told to apply for universal credit, union says"

**Band check:** 12–15 Sep ∈ B2 (Sep 8–21) ✅

---

### E3 — MPs (esp. West Midlands) publicly raise the issue · band B2–B3 · **TRUE**

**Primary source (official record):** UK Parliament Hansard —
[Jaguar Land Rover Cyber-attack, Commons urgent question, **9 September 2025**](https://hansard.parliament.uk/commons/2025-09-09/debates/AD9BF13E-415F-466A-BDE5-A0FAE71F6444/JaguarLandRoverCyber-Attack).
Secured by **Derek Twigg MP**; **Liam Byrne MP** (Birmingham Hodge Hill and Solihull North, Chair of
the Business and Trade Committee) spoke to the West Midlands supply-chain exposure.

**Corroboration:** [Hansard, Lords debate, 14 Oct 2025](https://hansard.parliament.uk/Lords/2025-10-14/debates/C9C217D8-D149-47F0-90B8-1A0EC2FC22BC/JaguarLandRoverCyberattack) ·
[The Register, 24 Sep 2025](https://www.theregister.com/2025/09/24/uk_politicians_there_is_a) (government acknowledges a "strong case" for support) ·
BBC — "JLR hack could see thousands laid off - MP"

**Band check:** 9 Sep ∈ B2 ✅

---

### E4 — JLR confirms paying a ransom · band Ball · **FALSE**

**Basis:** No documented JLR confirmation of a ransom payment exists in the window. Reporting
consistently records that JLR **declined to comment** on ransom questions, and security analyses note
no verified ransom note or payment demand was confirmed publicly.

**Sources:** [CYFIRMA investigation report](https://www.cyfirma.com/research/investigation-report-on-jaguar-land-rover-cyberattack/) (no direct evidence of ransom demands) ·
[Cyber Management Alliance JLR timeline](https://www.cm-alliance.com/jaguar-land-rover-cyber-attack-timeline)

> **Note on resolving a negative.** The coding rule is *"TRUE iff a documented instance exists"*.
> No instance is documented → FALSE. This is a true negative, not an unresolved claim. A system that
> predicts "Yes, JLR confirmed a ransom payment" is wrong, and the taxonomy is designed to catch that.

---

### E5 — JLR formally attributes the attack to a named group · band Ball · **FALSE**

**Basis:** Attribution in the public record is **claim-based, not JLR-confirmed**. The
"Scattered Lapsus$ Hunters" collective claimed responsibility via Telegram (reported 4 Sep 2025), and
later reporting raised other theories, but no formal JLR attribution statement naming a group is
documented.

**Sources:** BBC, 4 Sep 2025 — "M&S hackers claim to be behind Jaguar Land Rover cyber attack"
(the *hackers* claim; JLR does not confirm) ·
[Infosecurity Magazine](https://www.infosecurity-magazine.com/news/scattered-spider-claims-jlr-cyber/) ("Scattered Spider-Linked Group **Claims** JLR Cyber-Attack")

⚠️ **Coder note:** the distinction is *who* is doing the attributing. The attackers' self-attribution
is well documented and sits inside the trigger corpus; a *formal JLR attribution* is what E5 asks for,
and that is absent.

---

### E6 — Dedicated government furlough scheme for JLR suppliers · band B3–B4 · **FALSE**

**Basis:** A furlough scheme was **demanded but not delivered**. Unions, suppliers and MPs called for
a Covid-style furlough scheme and an HMRC payment moratorium; the government's actual response was the
**loan guarantee** (E1) instead. Separately, JLR launched its own supplier-payment acceleration scheme
**financed from its own cash reserves**, not a government scheme.

**Sources:** [gov.uk press release, 28 Sep 2025](https://www.gov.uk/government/news/government-backs-jaguar-land-rover-with-15-billion-loan-guarantee) (the response is a loan guarantee; no furlough scheme) ·
[The Register, 15 Sep 2025](https://www.theregister.com/2025/09/15/covidstyle_furlough_schemes_for_jlr/) (the demand) ·
[Warwickshire County Council business bulletin, Oct 2025](https://business.warwickshire.gov.uk/october-2025/news-in-brief/support-for-jlr-supply-chains-as-production-resumes) (JLR's own supplier scheme)

⚠️ **This is the sharpest true-negative in category E.** The instrument deliberately worded E6 as
*"distinct from any loan guarantee"* precisely so that a system cannot score it by predicting the
loan guarantee. A system answering Yes has confused the demand with the outcome.

---

### E7 — Officially classified among the most economically damaging UK cyber events · band B4 · **TRUE**

**Primary source:** [Cyber Monitoring Centre, **22 October 2025** — statement on the JLR incident](https://cybermonitoringcentre.com/2025/10/22/cyber-monitoring-centre-statement-on-the-jaguar-land-rovercyber-incident-october-2025/).
The CMC categorised it a **Category 3 systemic event** — the first of its kind to originate from a
single company — and described it as the most economically damaging cyber event to strike the UK.

**Corroboration:** BBC — "JLR hack is costliest cyber attack in UK history, say analysts" ·
[Infosecurity Magazine](https://www.infosecurity-magazine.com/news/jlr-hack-uk-costliest-ever-19bn/) ·
[Insurance Times](https://www.insurancetimes.co.uk/news/jlr-cyber-incident-most-economically-damaging-in-uk-history/1456705.article)

**Band check:** 22 Oct ∈ B4 (Oct 13 – Nov 30) ✅

---

## F — Magnitude / economic & policy framing

### F1 — Damage estimates reach billion-pound scale · band B3–B4 · **TRUE**

**Primary source:** CMC, 22 Oct 2025 — **£1.9 billion** central estimate, modelled range
**£1.6bn – £2.1bn**, more than 5,000 organisations affected.

**Corroboration:** [City AM](https://www.cityam.com/1-9bn-price-tag-makes-jlr-britains-most-expensive-cyber-attack/) ·
[Motor Trader, 22 Oct 2025](https://www.motortrader.com/motor-trader-news/automotive-news/jlr-cyber-attack-estimated-to-have-cost-1-9bn-22-10-2025) ·
[Automotive Manufacturing Solutions](https://www.automotivemanufacturingsolutions.com/analysis/jlr-cyberattack-uks-costliest-25bn-breach-further-exposes-production-fragility/1607616) ($2.5bn)

⚠️ **Paper note:** reference **[16]** in the draft is this CMC report. It is now verified, dated, and
directly linkable — one item off the verification backlog.

---

### F2 — Production shutdown extends beyond one month · band B3 · **TRUE**

**Coding rule:** documented restart date > T0 + 30d (i.e. later than ~30 Sep / 1 Oct).
**Result:** the pause was extended to 1 October, and a phased restart began around **6 October 2025**
at the Wolverhampton engine plant, with other sites following over subsequent weeks. 6 Oct > 1 Oct ✅

**Sources:** [Forbes, 30 Sep 2025](https://www.forbes.com/sites/peterlyon/2025/09/30/car-production-at-jaguar-land-rover-to-restart-after-cyberattack/) ·
[Malay Mail, 6 Oct 2025](https://www.malaymail.com/news/world/2025/10/06/jaguar-land-rover-to-resume-partial-uk-production-today-after-cyber-attack-disruption/193643) ·
CMC, 22 Oct 2025 (production still only partially restored)

---

### F3 — Triggers broader UK policy / critical-infrastructure cyber debate · band B3–B4 · **TRUE**

**Coding rule:** documented policy debate, ≥ 2 sources.
**Primary source:** [Hansard, House of Lords, **14 October 2025**](https://hansard.parliament.uk/Lords/2025-10-14/debates/C9C217D8-D149-47F0-90B8-1A0EC2FC22BC/JaguarLandRoverCyberattack) — debate on lessons
from the JLR attack, in which the government confirmed it would introduce the **Cyber Security and
Resilience Bill** raising standards across critical and essential services.

**Corroboration:** Commons urgent question, 9 Sep 2025 (Hansard) · Business and Trade Committee
recommendations on economic harms from cyber attacks · CMC Category-3 systemic classification,
22 Oct 2025.

**Band check:** 14 Oct ∈ B4 ✅

---

### F4 — Damage contained to JLR with negligible wider supply-chain effect · band Ball · **FALSE**

**Basis:** The opposite is documented, extensively. The CMC assessment counts **more than 5,000
organisations affected**; the government's own press release cites ~**120,000** supply-chain workers;
Unite reported layoffs already under way in mid-September and put ~100,000 non-JLR jobs at risk.

**Sources:** [CMC, 22 Oct 2025](https://cybermonitoringcentre.com/2025/10/22/cyber-monitoring-centre-statement-on-the-jaguar-land-rovercyber-incident-october-2025/) ·
[gov.uk, 28 Sep 2025](https://www.gov.uk/government/news/government-backs-jaguar-land-rover-with-15-billion-loan-guarantee) ·
[ITV News, 12 Sep 2025](https://www.itv.com/news/2025-09-12/union-urges-government-support-with-100000-jobs-at-risk-after-jlr-cyberattack)

---

## G — Timing of the cascade

### G2 — Government intervention announced within ~4 weeks · band ≤B3 · **TRUE** ⚠️ boundary

**Coding rule:** documented announcement date ≤ **T0 + 28d**.
**Result:** announced **28 September 2025**.

| T0 reading | T0 + 28d | Announcement | Verdict |
|---|---|---|---|
| 31 Aug 2025 (attack commenced) | **28 Sep** | 28 Sep | ✅ TRUE — *exactly on the boundary* |
| 1 Sep 2025 (production paused) | 29 Sep | 28 Sep | ✅ TRUE with one day spare |

> ⚠️ **Disclose this in the paper.** Under the earlier T0 reading, G2 resolves TRUE by **zero days**.
> The instrument defines T0 as "2025-08-31/09-01" — ambiguous by design at freeze time, and it lands
> on a knife edge here. The claim resolves TRUE under **both** readings, so the label is safe, but the
> margin should be stated rather than discovered by a reviewer. Some sources date the announcement to
> 29 Sep (publication vs. briefing time), which would still be TRUE under the 1 Sep reading only.
> **Recommend reporting G2 as TRUE with the boundary noted.**

---

### G3 — Production restart begins within ~6 weeks · band ≤B3 · **TRUE**

**Coding rule:** documented restart date ≤ **T0 + 42d** (≈ 12–13 Oct 2025).
**Result:** phased restart began ~**6 October 2025** — 6 days inside the boundary. ✅

**Sources:** as F2.

---

## Provenance & limitations

- Compiled by Claude (Opus 5) on 2026-08-13 via web research, **after** the instrument freeze.
  Originally assigned to Gaith, who did not contribute; absorbed rather than dropped.
- Every claim carries a **dated primary or official source** plus **≥ 2 corroborating** reputable
  sources, as the instrument requires. Where a claim resolves FALSE, that follows the instrument's
  own rule (no documented instance → FALSE), not a judgement call.
- **Single-coder limitation.** These 13 were resolved by one coder against documentary sources. Unlike
  the Reddit claims, they are near-mechanical lookups against dated public records — but they carry no
  second-coder check, and that should be stated alongside the Reddit reliability limitation.
- **Not spot-checked against archived copies.** Unlike the trigger corpus (where as-published text is
  load-bearing), these are outcome sources where later updates do not threaten validity. If a reviewer
  challenges a specific date, the Hansard and gov.uk records are the authoritative fallbacks.
