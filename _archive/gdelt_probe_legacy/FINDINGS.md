# GDELT Feasibility Probe — Jaguar Land Rover (Scenario B)

**Date run:** 2026-06-19 · **Script:** `scripts/gdelt_probe.py` · **Source:** GDELT DOC 2.0 API (free, no key)
**Window:** 2025-08-01 → 2025-11-30 · **Event:** JLR ransomware attack, began 31 Aug 2025

## Verdict
**Scenario B is empirically feasible.** The JLR cyberattack produced a clear, measurable
media cascade with an adverse tone trajectory — the exact phenomena the benchmark claims
to score. This confirms (with real data) the desk-level conclusion of the feasibility
assessment; it is no longer just an assumption.

## Results

**Coverage volume — query `"Jaguar Land Rover"`** (`jlr_all_volume_raw.json`)
- 3,399 articles across 122 days.
- Baseline late Aug: ~6–8 articles/day.
- **Spike to 75 on 2025-09-02** (~10×) — production-halt announcement breaks.
- Sustained elevation (15–50/day) through mid-September.
- Overall peak: **161 on 2025-10-06** (aftermath / economic-impact coverage).

**Tone — average article tone** (negative = adverse coverage)
- `"Jaguar Land Rover"`: avg **−0.84**, most negative **2025-09-03 (−4.78)** — trough at the incident.
- `"Jaguar Land Rover" + cyber terms`: avg **−2.04**, most negative **2025-10-21 (−7.97)** — trough at the CMC £1.9bn report (22 Oct).

## Triangulation
Coverage spike (Sep 2) + tone trough at incident (Sep 3) + secondary tone trough at the
economic-impact report (Oct 21) = a textbook information cascade with adverse sentiment.

## Caveats / notes for the real pipeline
- GDELT `timelinevolraw` is aggressively rate-limited (HTTP 429 on rapid requests). The
  probe retries with backoff; the **real pipeline should use the `gdeltdoc` package** and
  space requests out (the feasibility report's recommendation).
- The cyber-specific *volume* series was not captured (persistent 429); broad-JLR volume
  is sufficient for the feasibility verdict. Re-pull it in the real pipeline.
- GDELT tone is dictionary-based and noisy; **validate a sample manually** and **dedupe
  URLs** before treating tone as ground truth.
- GDELT measures *media coverage/tone*, NOT grassroots public opinion — pair it with
  Reddit (Academic Torrents dumps) for the public-discussion dimension.

## Raw artifacts in this folder
- `jlr_all_volume_raw.json` — broad coverage-volume timeline (the cascade).
- `jlr_all_tone.json` — broad tone timeline.
- `jlr_cyber_tone.json` — cyber-specific tone timeline.
