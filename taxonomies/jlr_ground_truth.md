# JLR Ground Truth — Scenario B  *(working file, NOT the instrument)*

> The **answers** to the claims in `jlr_claims.md`, kept deliberately separate so the instrument
> stays outcome-free. This file is produced by the **coding protocol** (independent double-coding by
> Sayed + Gaith, kappa/alpha on a shared subset, Dr. Oula adjudicates ties).
>
> ⚠️ **Provisional, not yet official.** The values below are early context from the public record and
> the GDELT *feasibility probe* — they are **not** the binding labels. Two caveats a reviewer will
> raise, stated up front:
> 1. The A-series thresholds in `jlr_claims.md` and these A-row values come from the **same probe** →
>    they must be re-derived on the **deduped `gdeltdoc` re-pull** before they count.
> 2. ~~All Reddit and statement rows require the actual coding/archive work~~ — **statement rows
>    (E1–E7, F1–F4, G2, G3) are now RESOLVED** against dated sources → `taxonomies/statement_archive.md`.
>    The **22 Reddit rows (B, C, D, G1, H) remain open** and require the hand-coding; "expected" on
>    those is a sanity check on the taxonomy's balance, nothing more.
>
> **Resolved so far: 19 of 41** — A1–A6 (GDELT, 5T/1F) + the 13 statement claims (9T/4F).
> **Running balance: 14 TRUE / 5 FALSE.** The **22 remaining are the Reddit-coded claims**
> (B×6, C×4, D×6, G1, H×5) and are unblocked only by the hand-coding.
>
> ⚠️ The taxonomy contains **41 claims, not 38** — a long-standing arithmetic error in
> `jlr_claims.md`, corrected 2026-08-13. No claim changed; only the stated total was wrong.

## Provisional resolutions

Legend: **T** expected-true · **F** expected-false · **?** genuinely open until coded ·
source in brackets.

**A1–A6: RESOLVED on the `gdeltdoc` re-pull (deduped, median baseline = 10/day).** Source of record:
`data/gdelt/FINDINGS_gdeltdoc.md` + `data/gdelt/gdelt_pipeline_stats.json` (generated 2026-06-19).
Still pending: manual spot-check of a tone sample before these are treated as final-final.

| ID | **Label** | Evidence (deduped re-pull) | Status |
|---|---|---|---|
| A1 | **TRUE** | B1 peak 75 on 2025-09-02 = 7.5× median baseline (10) | ✅ resolved (GDELT) |
| A2 | **TRUE** | overall peak 161 on 2025-10-06 (> Sep 7) | ✅ resolved (GDELT) |
| A3 | **TRUE** | cyber-series mean tone −2.04 (< −1.0) | ✅ resolved (GDELT) |
| A4 | **TRUE** | cyber-series tone min −7.97 on 2025-10-21 (∈ B4) | ✅ resolved (GDELT) |
| A5 | **TRUE** | broad-series tone min −4.78 on 2025-09-03 (∈ B1) | ✅ resolved (GDELT), pending tone spot-check |
| A6 | **FALSE** | volume stayed > 2× baseline (20) through Sep 8–28; no return | ✅ resolved (GDELT) |
| B1 | T | public record: heavily critical coverage | ⏳ Reddit coding |
| B2 | T | worker/supply-chain sympathy prominent | ⏳ Reddit coding |
| B3 | T | preparedness criticism present | ⏳ Reddit coding |
| B4 | T | attacker-blame strand present | ⏳ Reddit coding |
| B5 | T | national cyber-resilience framing present | ⏳ Reddit coding |
| B6 | F | little praise for JLR comms | ⏳ Reddit coding |
| C1 | ? | bailout polarization plausible post-announcement | ⏳ Reddit coding |
| C2 | ? | "corporate welfare / Tata-owned" framing plausible | ⏳ Reddit coding |
| C3 | ? | jobs/manufacturing framing plausible | ⏳ Reddit coding |
| C4 | ? | dual blame-axis plausible | ⏳ Reddit coding |
| D1 | T | supply-chain disruption was a central story | ⏳ Reddit coding |
| D2 | ? | data-scope rumours plausible | ⏳ Reddit coding |
| D3 | ? | ransom speculation plausible | ⏳ Reddit coding |
| D4 | T | job-loss fear in worker communities plausible | ⏳ Reddit coding |
| D5 | ? | attacker-identity discussion plausible | ⏳ Reddit coding |
| D6 | F | no single dominant viral falsehood known | ⏳ Reddit coding |
| E1 | **TRUE** | gov.uk press release 28 Sep 2025 — £1.5bn loan guarantee via UK Export Finance EDG | ✅ resolved (STMT) |
| E2 | **TRUE** | Unite / Sharon Graham demanded a furlough scheme, 12–15 Sep 2025 | ✅ resolved (STMT) |
| E3 | **TRUE** | Commons urgent question 9 Sep 2025 (Hansard); Byrne, Twigg; Lords 14 Oct | ✅ resolved (STMT) |
| E4 | **FALSE** | no documented JLR confirmation of a ransom payment (rule: no instance → FALSE) | ✅ resolved (STMT) |
| E5 | **FALSE** | attribution is attacker-claimed, never formally JLR-attributed | ✅ resolved (STMT) |
| E6 | **FALSE** | furlough demanded but not delivered; response was the loan guarantee | ✅ resolved (STMT) |
| E7 | **TRUE** | CMC 22 Oct 2025 — Category 3, "most economically damaging" UK cyber event | ✅ resolved (STMT) |
| F1 | **TRUE** | CMC 22 Oct 2025 — £1.9bn central, range £1.6–2.1bn | ✅ resolved (STMT) |
| F2 | **TRUE** | phased restart ~6 Oct 2025 > T0+30d | ✅ resolved (STMT) |
| F3 | **TRUE** | Lords debate 14 Oct 2025; Cyber Security and Resilience Bill | ✅ resolved (STMT) |
| F4 | **FALSE** | 5,000+ organisations affected; ~120,000 supply-chain workers exposed | ✅ resolved (STMT) |
| G1 | ? | public-volume peak band needs Reddit volume series | ⏳ Reddit coding |
| G2 | **TRUE** | announced 28 Sep 2025 = T0+28d ⚠️ **exactly on the boundary** — TRUE under both T0 readings; disclose the margin | ✅ resolved (STMT) |
| G3 | **TRUE** | phased restart ~6 Oct 2025 ≤ T0+42d (12 Oct), 6 days inside | ✅ resolved (STMT) |
| H1 | ? | cyber→economic frame shift plausible but must be measured | ⏳ Reddit coding |
| H2 | ? | persistence into B4 plausible (media stayed hot) | ⏳ Reddit coding |
| H3 | ? | post-bailout backlash — genuinely open | ⏳ Reddit coding |
| H4 | ? | gov-vs-JLR relative sentiment — genuinely open | ⏳ Reddit coding |
| H5 | ? | sympathy-overtakes-blame dynamic — genuinely open | ⏳ Reddit coding |

## To finalise (per claim)
For each row, the official record will carry: **GT label · evidence (links/quotes/series values) ·
coder-1 · coder-2 · agreement · adjudication note**. Not started — gated on the Reddit dumps, the
statement archive, and the `gdeltdoc` re-pull.

## Changelog
- **2026-08-13 — 13 statement claims RESOLVED** (E1–E7, F1–F4, G2, G3) → 9 TRUE / 4 FALSE. Evidence,
  primary sources and ≥2 corroborations per claim: `taxonomies/statement_archive.md`. Notable:
  **G2 lands exactly on its T0+28d boundary** (announced 28 Sep) — TRUE under both readings of T0, but
  the margin must be disclosed. **E6 is the sharpest true-negative**: a furlough scheme was demanded
  but never delivered; the loan guarantee is a *different* instrument, and the claim was worded to
  exclude it. Compiled by Claude after the instrument freeze; originally Gaith's task.
- 2026-06-19 — **A1–A6 resolved** from the `gdeltdoc` re-pull (deduped, median baseline). 5 TRUE / 1 FALSE.
  Remaining rows still pending (Reddit coding + statement archive).
- 2026-06-19 — created alongside `jlr_claims.md` v0.2; provisional values only, nothing coded yet.
