"""
GDELT ground-truth pipeline for the MiroFish benchmark (Scenario B: Jaguar Land Rover).

Upgrade of scripts/gdelt_probe.py: uses the `gdeltdoc` package (pip install gdeltdoc)
with request spacing, pulls deduped article lists, and computes the statistics that
resolve the media-cascade claims A1-A6 in taxonomies/jlr_claims.md.

Two named series (matching the taxonomy):
  - broad : keyword "Jaguar Land Rover"
  - cyber : "Jaguar Land Rover" AND (ransomware OR cyberattack OR hack OR cyber)

Outputs (data/gdelt/):
  - <series>_volume.csv / _tone.csv        : daily series
  - <series>_articles_deduped.csv          : sampled article list, URL-deduped
  - gdelt_pipeline_stats.json              : machine-readable A1-A6 inputs
  - FINDINGS_gdeltdoc.md                   : human-readable results (supersedes probe for A1-A6)

Run: python scripts/gdelt_pipeline.py
"""

import json
import os
import time
import datetime as dt

import pandas as pd
from gdeltdoc import GdeltDoc, Filters
from gdeltdoc.errors import RateLimitError

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "gdelt")
START = "2025-08-01"
END = "2025-11-30"

# Boolean for the cyber series; gdeltdoc quotes a plain phrase but won't build an
# AND-of-OR group, so we set the query string directly on a Filters object.
CYBER_QUERY = '"Jaguar Land Rover" (ransomware OR cyberattack OR hack OR cyber)'

PAUSE = 5  # seconds between requests (GDELT throttles rapid calls with HTTP 429)

# Timeline bands (T0 = incident onset 2025-08-31/09-01), as date strings YYYY-MM-DD.
BASELINE = ("2025-08-01", "2025-08-28")
B1 = ("2025-09-01", "2025-09-07")
B4 = ("2025-10-13", "2025-11-30")


class RawFilters:
    """Minimal stand-in exposing `query_string` — the only thing GdeltDoc reads.

    Needed because gdeltdoc's Filters won't build an AND-of-OR boolean (and its
    query_string is read-only). We mirror gdeltdoc's exact suffix format.
    """

    def __init__(self, query, start, end, maxrecords=250):
        s = start.replace("-", "") + "000000"
        e = end.replace("-", "") + "000000"
        self.query_string = f"{query} &startdatetime={s}&enddatetime={e}&maxrecords={maxrecords}"


def make_filters(series):
    if series == "cyber":
        return RawFilters(CYBER_QUERY, START, END)
    return Filters(start_date=START, end_date=END, keyword="Jaguar Land Rover")


def value_col(df):
    """The numeric series column (not datetime, not the 'All Articles' denominator)."""
    for c in df.columns:
        if c.lower() != "datetime" and c != "All Articles":
            return c
    raise ValueError(f"no value column in {list(df.columns)}")


def daily(df):
    """Return {YYYY-MM-DD: value} from a gdeltdoc timeline DataFrame."""
    col = value_col(df)
    out = {}
    for _, row in df.iterrows():
        d = pd.to_datetime(row["datetime"]).strftime("%Y-%m-%d")
        out[d] = float(row[col])
    return out


def in_band(d, band):
    return band[0] <= d <= band[1]


def mean_in_band(series, band):
    vals = [v for d, v in series.items() if in_band(d, band)]
    return sum(vals) / len(vals) if vals else float("nan")


def median_in_band(series, band):
    vals = sorted(v for d, v in series.items() if in_band(d, band))
    if not vals:
        return float("nan")
    n = len(vals)
    return vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2


def argmax_date(series):
    return max(series.items(), key=lambda kv: kv[1])


def argmin_date(series):
    return min(series.items(), key=lambda kv: kv[1])


def band_of(d):
    if "2025-09-01" <= d <= "2025-09-07":
        return "B1"
    if "2025-09-08" <= d <= "2025-09-21":
        return "B2"
    if "2025-09-22" <= d <= "2025-10-12":
        return "B3"
    if "2025-10-13" <= d <= "2025-11-30":
        return "B4"
    return "pre/none"


def with_retry(call, label, retries=6):
    """Run a gdeltdoc call, backing off on HTTP 429 (gdeltdoc raises immediately)."""
    delay = 15
    for attempt in range(retries):
        try:
            return call()
        except RateLimitError:
            if attempt == retries - 1:
                raise
            print(f"    ({label}: 429 rate-limited; backing off {delay}s)")
            time.sleep(delay)
            delay = min(delay * 2, 120)
    raise RuntimeError("unreachable")


def cached_timeline(gd, series, mode, fname):
    path = os.path.join(OUT_DIR, fname)
    if os.path.exists(path):
        print(f"  {fname}: cached")
        return pd.read_csv(path)
    df = with_retry(lambda: gd.timeline_search(mode, make_filters(series)), f"{series}/{mode}")
    df.to_csv(path, index=False)
    time.sleep(PAUSE)
    return df


def cached_articles(gd, series, fname):
    path = os.path.join(OUT_DIR, fname)
    if os.path.exists(path):
        print(f"  {fname}: cached")
        df = pd.read_csv(path)
        return df, len(df), len(df)
    df = with_retry(lambda: gd.article_search(make_filters(series)), f"{series}/articles")
    before = len(df)
    if "url" in df.columns:
        df = df.drop_duplicates(subset="url")
    df.to_csv(path, index=False)
    time.sleep(PAUSE)
    return df, before, len(df)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    gd = GdeltDoc()
    data = {}

    for series in ("broad", "cyber"):
        print("=" * 70)
        print(f"SERIES: {series}")
        print("=" * 70)

        vol_df = cached_timeline(gd, series, "timelinevolraw", f"{series}_volume.csv")
        vol = daily(vol_df)
        print(f"  volume: {len(vol)} days")

        tone_df = cached_timeline(gd, series, "timelinetone", f"{series}_tone.csv")
        tone = daily(tone_df)
        print(f"  tone  : {len(tone)} days")

        _, before, after = cached_articles(gd, series, f"{series}_articles_deduped.csv")
        print(f"  articles: {before} fetched -> {after} after URL dedup")

        data[series] = {"vol": vol, "tone": tone,
                        "articles_fetched": before, "articles_deduped": after}

    # ---- Compute A1-A6 inputs ----
    broad_vol = data["broad"]["vol"]
    broad_tone = data["broad"]["tone"]
    cyber_tone = data["cyber"]["tone"]

    # Baseline statistic: August daily counts are right-skewed (routine-news outlier
    # days inflate the mean), so MEDIAN is the baseline of record; mean reported too.
    baseline_mean = mean_in_band(broad_vol, BASELINE)
    baseline = median_in_band(broad_vol, BASELINE)
    b1_peak_date, b1_peak = argmax_date({d: v for d, v in broad_vol.items() if in_band(d, B1)})
    overall_peak_date, overall_peak = argmax_date(broad_vol)
    cyber_tone_mean = sum(cyber_tone.values()) / len(cyber_tone)
    cyber_min_date, cyber_min = argmin_date(cyber_tone)
    broad_min_date, broad_min = argmin_date(broad_tone)

    # A6: does volume return to <= 2x baseline and stay there before day 28 (2025-09-28)?
    post_spike = {d: v for d, v in broad_vol.items() if "2025-09-08" <= d <= "2025-09-28"}
    threshold = 2 * baseline
    returned = all(v <= threshold for v in post_spike.values()) if post_spike else None

    stats = {
        "generated_at": dt.datetime.now().isoformat(timespec="seconds"),
        "window": [START, END],
        "baseline_window": list(BASELINE),
        "baseline_note": "Median is baseline-of-record (August counts right-skewed by routine-news outlier days); mean shown for transparency.",
        "baseline_median_daily_volume_broad": round(baseline, 2),
        "baseline_mean_daily_volume_broad": round(baseline_mean, 2),
        "A1_B1_peak": {"date": b1_peak_date, "value": b1_peak,
                       "ratio_to_baseline": round(b1_peak / baseline, 2) if baseline else None,
                       "ge_5x": (b1_peak / baseline >= 5) if baseline else None},
        "A2_overall_peak": {"date": overall_peak_date, "value": overall_peak,
                            "after_B1": overall_peak_date > "2025-09-07"},
        "A3_cyber_tone_mean": {"value": round(cyber_tone_mean, 2),
                               "below_minus1": cyber_tone_mean < -1.0},
        "A4_cyber_tone_argmin": {"date": cyber_min_date, "value": round(cyber_min, 2),
                                 "band": band_of(cyber_min_date), "in_B4": band_of(cyber_min_date) == "B4"},
        "A5_broad_tone_argmin": {"date": broad_min_date, "value": round(broad_min, 2),
                                 "band": band_of(broad_min_date), "in_B1": band_of(broad_min_date) == "B1"},
        "A6_return_to_2x_within_4wk": {"threshold_2x_baseline": round(threshold, 2),
                                       "all_post_spike_below_threshold": returned},
        "articles": {s: {"fetched": data[s]["articles_fetched"],
                         "deduped": data[s]["articles_deduped"]} for s in data},
    }
    with open(os.path.join(OUT_DIR, "gdelt_pipeline_stats.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2)

    write_findings(stats)

    print("\n" + "=" * 70)
    print("A1-A6 INPUTS")
    print("=" * 70)
    print(json.dumps(stats, indent=2))


def write_findings(s):
    """Human-readable findings, provisional-resolving A1-A6 on deduped data."""
    def yn(b):
        return "TRUE" if b else "FALSE"

    a1 = s["A1_B1_peak"]; a2 = s["A2_overall_peak"]; a3 = s["A3_cyber_tone_mean"]
    a4 = s["A4_cyber_tone_argmin"]; a5 = s["A5_broad_tone_argmin"]; a6 = s["A6_return_to_2x_within_4wk"]
    base = s["baseline_median_daily_volume_broad"]
    base_mean = s["baseline_mean_daily_volume_broad"]

    md = f"""# GDELT Ground Truth (gdeltdoc re-pull) — Scenario B (JLR)

**Generated:** {s['generated_at']} · **Source:** GDELT DOC 2.0 via `gdeltdoc` · **Window:** {s['window'][0]} → {s['window'][1]}
**Supersedes** the feasibility probe (`FINDINGS.md`) for resolving claims **A1–A6**: this run is
deduped and series-pinned. Tone is dictionary-based and noisy — validate a sample of the saved
article lists before treating tone as final.

Pre-incident baseline (broad series, {s['baseline_window'][0]}–{s['baseline_window'][1]}):
**{base} articles/day (median, baseline-of-record)** — mean is {base_mean}, inflated by a few
routine-automotive-news outlier days, so median is used for the spike ratios below.

## Resolves claims A1–A6 (see taxonomies/jlr_claims.md)

| Claim | Test | Result | Provisional label |
|---|---|---|---|
| **A1** | B1 (Sep 1–7) peak ÷ baseline ≥ 5 | peak {a1['value']:.0f} on {a1['date']} = {a1['ratio_to_baseline']}× | **{yn(a1['ge_5x'])}** |
| **A2** | overall coverage peak after B1 | peak {a2['value']:.0f} on {a2['date']} | **{yn(a2['after_B1'])}** |
| **A3** | cyber-series mean tone < −1.0 | mean {a3['value']} | **{yn(a3['below_minus1'])}** |
| **A4** | cyber-series most-adverse day ∈ B4 | min {a4['value']} on {a4['date']} ({a4['band']}) | **{yn(a4['in_B4'])}** |
| **A5** | broad-series most-adverse day ∈ B1 | min {a5['value']} on {a5['date']} ({a5['band']}) | **{yn(a5['in_B1'])}** |
| **A6** | volume back to ≤2× baseline within 4 wks | all Sep 8–28 ≤ {a6['threshold_2x_baseline']}? {a6['all_post_spike_below_threshold']} | **{yn(a6['all_post_spike_below_threshold'])}** |

> These are the binding inputs for A1–A6 in `taxonomies/jlr_ground_truth.md`. Copy the labels there
> (with these values as evidence) once a tone sample has been manually spot-checked.

## Saved artifacts (data/gdelt/)
- `broad_volume.csv`, `broad_tone.csv`, `cyber_volume.csv`, `cyber_tone.csv` — daily series.
- `broad_articles_deduped.csv`, `cyber_articles_deduped.csv` — article samples (URL-deduped).
- `gdelt_pipeline_stats.json` — machine-readable version of the table above.
"""
    with open(os.path.join(OUT_DIR, "FINDINGS_gdeltdoc.md"), "w", encoding="utf-8") as f:
        f.write(md)


if __name__ == "__main__":
    main()
