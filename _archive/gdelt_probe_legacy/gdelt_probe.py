"""
GDELT feasibility probe for the MiroFish benchmark (Scenario B: Jaguar Land Rover).

Purpose: empirically confirm that the JLR cyberattack (31 Aug 2025) produced a
measurable media cascade in GDELT, and capture the first real ground-truth
artifact (coverage volume + tone trajectory) for the prediction-accuracy dimension.

Uses the free GDELT DOC 2.0 API directly via the standard library (no pip install,
read-only). For the full pipeline we'll switch to the `gdeltdoc` package as the
feasibility report recommends; this probe stays dependency-free on purpose.
"""

import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://api.gdeltproject.org/api/v2/doc/doc"

# Event window: month before the attack through the autumn aftermath.
START = "20250801000000"
END = "20251130000000"

# Narrow query = the cyber cascade we care about; broad = baseline JLR news volume.
QUERIES = {
    "jlr_cyber": '"Jaguar Land Rover" (ransomware OR cyberattack OR hack OR cyber)',
    "jlr_all": '"Jaguar Land Rover"',
}

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "gdelt")


def fetch(query, mode, retries=4):
    params = {
        "query": query,
        "mode": mode,
        "startdatetime": START,
        "enddatetime": END,
        "format": "json",
    }
    url = BASE + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(
        url, headers={"User-Agent": "MiroFish-benchmark-feasibility/0.1"}
    )
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                return url, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < retries - 1:
                wait = 5 * (attempt + 1)  # GDELT throttles rapid requests
                print(f"    (429 rate-limited; backing off {wait}s)")
                time.sleep(wait)
                continue
            raise
    raise RuntimeError("unreachable")


def parse_series(raw):
    """Return list of (date_str, value) from a GDELT timeline JSON response."""
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return None, raw  # GDELT sometimes returns a plain-text error
    series = data.get("timeline", [])
    if not series:
        return [], data
    points = series[0].get("data", [])
    return [(p.get("date"), p.get("value")) for p in points], data


def save(name, raw):
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(raw)
    return os.path.abspath(path)


def summarize_volume(points):
    clean = [(d, v) for d, v in points if isinstance(v, (int, float))]
    if not clean:
        return
    total = sum(v for _, v in clean)
    peak_date, peak_val = max(clean, key=lambda x: x[1])
    print(f"    data points : {len(clean)}")
    print(f"    total articles: {total:,.0f}")
    print(f"    peak day    : {peak_date}  ({peak_val:,.0f} articles)")
    # show the incident window (late Aug -> mid Sep), comparing baseline vs spike
    window = [(d, v) for d, v in clean if d and "20250828" <= d[:8] <= "20250914"]
    if window:
        print("    incident-window daily counts:")
        for d, v in window:
            print(f"        {d[:8]:>8} : {v:,.0f}")


def summarize_tone(points):
    clean = [(d, v) for d, v in points if isinstance(v, (int, float))]
    if not clean:
        return
    avg = sum(v for _, v in clean) / len(clean)
    most_neg_date, most_neg = min(clean, key=lambda x: x[1])
    print(f"    avg tone over window : {avg:+.2f}  (GDELT tone: negative = adverse coverage)")
    print(f"    most-negative day    : {most_neg_date}  ({most_neg:+.2f})")


def main():
    for qname, query in QUERIES.items():
        print("=" * 70)
        print(f"QUERY [{qname}]: {query}")
        print("=" * 70)

        # Volume (raw article counts)
        try:
            url, raw = fetch(query, "timelinevolraw")
            points, _ = parse_series(raw)
            path = save(f"{qname}_volume_raw.json", raw)
            print("\n  VOLUME (raw article counts)")
            if points is None:
                print(f"    non-JSON response (first 200 chars): {raw[:200]!r}")
            else:
                summarize_volume(points)
            print(f"    saved -> {path}")
        except Exception as e:  # noqa: BLE001
            print(f"    VOLUME fetch failed: {e}")

        time.sleep(3)  # be polite to GDELT between requests

        # Tone
        try:
            url, raw = fetch(query, "timelinetone")
            points, _ = parse_series(raw)
            path = save(f"{qname}_tone.json", raw)
            print("\n  TONE (average article tone)")
            if points is None:
                print(f"    non-JSON response (first 200 chars): {raw[:200]!r}")
            else:
                summarize_tone(points)
            print(f"    saved -> {path}")
        except Exception as e:  # noqa: BLE001
            print(f"    TONE fetch failed: {e}")
        print()
        time.sleep(3)  # space out queries to avoid 429s


if __name__ == "__main__":
    main()
