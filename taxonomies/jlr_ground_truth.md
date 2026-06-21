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
> 2. All Reddit (B/C/D/G1/H) and statement (E/F/G2/G3) rows require the actual coding/archive work;
>    "expected" here is a sanity check on the taxonomy's balance, nothing more.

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
| E1 | T | ~£1.5bn government loan guarantee (late Sep) | ⏳ STMT archive |
| E2 | T | Unite pressed for worker support | ⏳ STMT archive |
| E3 | T | West Midlands MPs raised it | ⏳ STMT archive |
| E4 | F | no confirmed ransom payment | ⏳ STMT archive |
| E5 | F | attribution was claim-based, not JLR-confirmed | ⏳ STMT archive |
| E6 | F | support came via loan guarantee, not a distinct furlough scheme | ⏳ STMT archive |
| E7 | T | CMC classed it among the costliest UK cyber events | ⏳ STMT archive |
| F1 | T | ~£1.9bn estimate (CMC, 22 Oct) | ⏳ STMT archive |
| F2 | T | shutdown ran into October (> 1 month) | ⏳ STMT archive |
| F3 | T | wider UK cyber-resilience debate followed | ⏳ STMT archive |
| F4 | F | substantial supplier impact documented | ⏳ STMT archive |
| G1 | ? | public-volume peak band needs Reddit volume series | ⏳ Reddit coding |
| G2 | T | intervention announced ~4 weeks in | ⏳ STMT archive |
| G3 | T | restart phased from ~early–mid Oct (~6 wks) | ⏳ STMT archive |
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
- 2026-06-19 — **A1–A6 resolved** from the `gdeltdoc` re-pull (deduped, median baseline). 5 TRUE / 1 FALSE.
  Remaining rows still pending (Reddit coding + statement archive).
- 2026-06-19 — created alongside `jlr_claims.md` v0.2; provisional values only, nothing coded yet.
