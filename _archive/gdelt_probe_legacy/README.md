# Legacy GDELT probe artifacts (archived 2026-06-22)

These are the outputs of the **first** GDELT probe (session 1, `gdelt_probe.py`,
stdlib-only). They were **superseded in session 4** by the `gdeltdoc`-based pipeline
(`scripts/gdelt_pipeline.py`), whose outputs live in `data/gdelt/` (CSVs +
`FINDINGS_gdeltdoc.md` + `gdelt_pipeline_stats.json`).

Kept for provenance only — not part of the active critical path.

| File | Superseded by |
|---|---|
| `gdelt_probe.py` | `scripts/gdelt_pipeline.py` |
| `jlr_all_tone.json` | `data/gdelt/broad_tone.csv` |
| `jlr_all_volume_raw.json` | `data/gdelt/broad_volume.csv` |
| `jlr_cyber_tone.json` | `data/gdelt/cyber_tone.csv` |
| `FINDINGS.md` | `data/gdelt/FINDINGS_gdeltdoc.md` |
