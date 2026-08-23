"""
Reddit ground-truth downloader for the MiroFish benchmark (Scenario B: Jaguar Land Rover).

Pulls the raw Reddit material that the B/C/D/G1/H claims in taxonomies/jlr_claims.md are
coded from, using the **Arctic Shift** public API (free, no key, no torrent client):
    https://arctic-shift.photon-reddit.com/

Why this route rather than the Academic Torrents dumps: Arctic Shift serves the same archive
over HTTP with per-subreddit/per-thread selection, so we fetch ~10 MB instead of torrenting
whole-site months. Coverage was verified to run past the Nov 2025 window (see FINDINGS).

RETRIEVAL DESIGN — two routes, because keyword-matching comments alone is not enough.
  1. THREAD EXPANSION (primary, reliable). Find posts whose *title* matches a JLR token, then
     pull **every** comment in those threads. This is the route that matters: in a sampled JLR
     thread only 9 of 100 comments contained the string "JLR" at all, so a comment-keyword pull
     would have missed ~91% of the on-topic discussion.
  2. BODY SWEEP (secondary, best-effort). Comment full-text search, to catch JLR mentions inside
     threads that are not about JLR (megathreads, "how is the job market" threads). The upstream
     body index times out often (HTTP 422); every failed window is recorded in the manifest so
     the gaps stay visible rather than silently shrinking the pool.

This script only DOWNLOADS. Filtering to the coding pool and attaching timeline bands is the
next step (PLAN.md Stage 2) — nothing here is dropped on relevance grounds. Posts do carry
advisory match flags (`_retrieval.jlr_title_match` / `.incident_title_match`) for that step.

Outputs (data/reddit/):
  - posts_<sub>.jsonl / comments_<sub>.jsonl : raw records, one JSON object per line
  - manifest.json                            : per-subreddit counts, provenance, sweep failures
  - download_state.json                      : resume state (safe to delete to force a re-pull)
  - FINDINGS_reddit_download.md              : human-readable summary + band histogram

Run:  python scripts/reddit_download.py            # full pull (~25-40 min, rate-limited)
      python scripts/reddit_download.py --probe    # candidate-subreddit scan only, no download
      python scripts/reddit_download.py --subs unitedkingdom,cars
      python scripts/reddit_download.py --no-body-sweep
"""

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://arctic-shift.photon-reddit.com/api/"
UA = "mirofish-benchmark/0.1 (academic research; An-Najah National University)"
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "reddit")

# Window = the B1-B4 bands (Sep 1 - Nov 30) + a 4-day pre-T0 margin so the B1 boundary is not
# clipped by timezone/T0 ambiguity (T0 = 2025-08-31/09-01). Aug 28-31 is OUTSIDE all bands.
AFTER, BEFORE = "2025-08-28", "2025-12-01"

# Threads found in that window are expanded over a WIDER range, so replies still arriving on a
# late-November thread are not clipped at the B4 boundary. Band assignment happens downstream.
THREAD_AFTER, THREAD_BEFORE = "2025-08-01", "2026-01-01"

# r/JaguarLandRover, named in PLAN.md/jlr_claims.md, DOES NOT EXIST (verified via
# /api/subreddits/search). r/Jaguar + r/landrover are the marque-community substitutes.
PINNED_SUBS = ["unitedkingdom", "cars", "cybersecurity", "UKJobs", "CasualUK"]
MARQUE_SUBS = ["Jaguar", "landrover"]
TARGET_SUBS = PINNED_SUBS + MARQUE_SUBS

# Probe-only: reported for the team to decide on BEFORE the instrument freeze. Not downloaded.
CANDIDATE_SUBS = ["AskUK", "britishproblems", "CoventryUK", "birmingham", "UKPersonalFinance",
                  "technology", "sysadmin", "msp", "europe", "unitedkingdom_ukpolitics"]

# Multi-word title queries reliably time out upstream, so we query single tokens and let the
# local relevance flags do the phrase work.
TITLE_TOKENS = ["jlr", "jaguar", "rover", "landrover"]

JLR_RE = re.compile(r"\b(jlr|jaguar|land\s*rover|landrover)\b", re.I)
INCIDENT_RE = re.compile(
    r"\b(cyber|cyber-?attack|ransom\w*|hack\w*|breach\w*|malware|attack\w*|shut ?down|"
    r"shutdown|halt\w*|outage|production|supplier?s?|supply chain|furlough\w*|layoff\w*|"
    r"redundan\w*|job losses?|bailout|bail-out|loan guarantee|government|tata|"
    r"data (?:theft|stolen|leak\w*)|scattered|lapsus)\b", re.I)

PAUSE = 3          # seconds between requests; upstream throttles hard
MAX_RETRIES = 6
# Title search is the PRIMARY retrieval route: a token that fails here silently removes whole
# threads (and all their comments) from the corpus, unlike a failed body-sweep window which only
# costs a best-effort supplement. It therefore gets a much larger budget and a longer ceiling.
TITLE_RETRIES = 12
PAGE = 100         # API hard cap

# Timeline bands from taxonomies/jlr_claims.md (for the coverage histogram only — bands are
# attached to records in the next pipeline step, not here).
BANDS = [("B1", "2025-09-01", "2025-09-07"), ("B2", "2025-09-08", "2025-09-21"),
         ("B3", "2025-09-22", "2025-10-12"), ("B4", "2025-10-13", "2025-11-30")]


def band_of(ts):
    d = dt.datetime.fromtimestamp(ts, dt.UTC).strftime("%Y-%m-%d")
    for name, lo, hi in BANDS:
        if lo <= d <= hi:
            return name
    return "pre-T0" if d < "2025-09-01" else "post-window"


class ApiError(Exception):
    pass


def api(path, retries=MAX_RETRIES, **params):
    """One API call, backing off on 422 ('slow down') / 429 / 5xx. Raises ApiError if exhausted.

    `retries` is lowered by the body sweep: that index times out constantly and it is a
    best-effort supplement, so a failing window should cost seconds, not minutes of backoff.
    """
    url = API + path + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    delay = 5
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.load(r).get("data") or []
        except urllib.error.HTTPError as e:
            body = ""
            try:
                body = e.read().decode("utf-8", "replace")[:200]
            except Exception:
                pass
            if e.code == 400:                       # malformed query — retrying cannot help
                raise ApiError(f"400 {body}") from e
            if attempt == retries - 1:
                raise ApiError(f"{e.code} {body}") from e
            print(f"      ({e.code}; backing off {delay}s)")
        except Exception as e:                      # timeout / connection reset
            if attempt == retries - 1:
                raise ApiError(f"{type(e).__name__} {e}") from e
            print(f"      ({type(e).__name__}; backing off {delay}s)")
        time.sleep(delay)
        delay = min(delay * 2, 240)
    raise ApiError("unreachable")


def paginate(path, after=AFTER, before=BEFORE, retries=MAX_RETRIES, **params):
    """Page through a search endpoint in ascending time order, deduped by record id.

    Pagination is by `after` = last seen created_utc. Records sharing one timestamp would stall
    the cursor, so when a page yields nothing new we step the cursor forward by one second.
    """
    seen = {}
    cursor = after
    while True:
        rows = api(path, retries=retries, after=cursor, before=before,
                   limit=PAGE, sort="asc", **params)
        new = [r for r in rows if r.get("id") not in seen]
        for r in new:
            seen[r["id"]] = r
        if len(rows) < PAGE:
            break
        last = rows[-1]["created_utc"]
        cursor = last if new else last + 1
        time.sleep(PAUSE)
    return list(seen.values())


def stamp(record, route, token=None):
    """Attach retrieval provenance. This is the ONLY field we add to the raw record."""
    record["_retrieval"] = {"route": route, "query_token": token,
                            "retrieved_at": dt.datetime.now(dt.UTC).isoformat(timespec="seconds"),
                            "source": "arctic-shift"}
    return record


def flag_post(post):
    text = f"{post.get('title') or ''}\n{post.get('selftext') or ''}"
    post["_retrieval"]["jlr_title_match"] = bool(JLR_RE.search(post.get("title") or ""))
    post["_retrieval"]["incident_title_match"] = bool(
        JLR_RE.search(text) and INCIDENT_RE.search(text))
    return post


def search_posts(sub):
    """All posts in `sub` whose title matches any JLR token, deduped across tokens.

    Returns (posts, failed_tokens). A failed token is NOT swallowed: it silently removes whole
    threads and every comment in them, so the caller records it in the manifest and refuses to
    mark the subreddit complete. (Discovered 2026-08-19: title='jaguar' failed on r/Jaguar, which
    would have dropped most of that subreddit's threads with no trace in any output file.)
    """
    found, failed = {}, []
    for token in TITLE_TOKENS:
        try:
            rows = paginate("posts/search", subreddit=sub, title=token,
                            retries=TITLE_RETRIES)
        except ApiError as e:
            print(f"    title={token!r}: FAILED ({e})  <-- PRIMARY ROUTE, subreddit incomplete")
            failed.append({"token": token, "error": str(e)})
            continue
        fresh = 0
        for r in rows:
            if r["id"] not in found:
                found[r["id"]] = flag_post(stamp(r, "thread", token))
                fresh += 1
        print(f"    title={token!r}: {len(rows)} hits, {fresh} new")
        time.sleep(PAUSE)
    return found, failed


def thread_comments(post_id):
    rows = paginate("comments/search", link_id=post_id,
                    after=THREAD_AFTER, before=THREAD_BEFORE)
    return [stamp(c, "thread") for c in rows]


def body_sweep(sub, days=3):
    """Best-effort comment full-text sweep. Returns (comments, failed_windows)."""
    out, failed = {}, []
    start = dt.date.fromisoformat(AFTER)
    end = dt.date.fromisoformat(BEFORE)
    while start < end:
        stop = min(start + dt.timedelta(days=days), end)
        for token in ("JLR", "Jaguar"):
            try:
                rows = api("comments/search", retries=2, subreddit=sub, body=token,
                           after=start.isoformat(), before=stop.isoformat(), limit=PAGE)
            except ApiError as e:
                failed.append({"window": [start.isoformat(), stop.isoformat()],
                               "token": token, "error": str(e)})
                continue
            for r in rows:
                out.setdefault(r["id"], stamp(r, "body_sweep", token))
            time.sleep(PAUSE)
        start = stop
    return list(out.values()), failed


def write_jsonl(path, records):
    with open(path, "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return os.path.getsize(path)


def probe_candidates():
    """Count JLR-titled posts in candidate subreddits. Informs the pre-freeze subreddit decision."""
    print("=" * 72)
    print("CANDIDATE SUBREDDIT PROBE (no download)")
    print("=" * 72)
    results = {}
    for sub in CANDIDATE_SUBS:
        exists = bool(api("subreddits/search", subreddit=sub, limit=1))
        time.sleep(PAUSE)
        if not exists:
            print(f"  r/{sub:<26} DOES NOT EXIST")
            results[sub] = {"exists": False}
            continue
        hits, ncom = {}, 0
        for token in ("jlr", "jaguar"):
            try:
                for r in paginate("posts/search", subreddit=sub, title=token):
                    hits[r["id"]] = r
            except ApiError as e:
                print(f"  r/{sub:<26} probe failed on {token!r}: {e}")
            time.sleep(PAUSE)
        relevant = [p for p in hits.values()
                    if JLR_RE.search(p.get("title") or "")
                    and INCIDENT_RE.search(f"{p.get('title') or ''}\n{p.get('selftext') or ''}")]
        ncom = sum(p.get("num_comments") or 0 for p in relevant)
        results[sub] = {"exists": True, "jlr_titled_posts": len(hits),
                        "incident_relevant_posts": len(relevant), "comments_in_those": ncom}
        print(f"  r/{sub:<26} {len(relevant):>3} incident posts  ~{ncom:>5,} comments")
    path = os.path.join(OUT_DIR, "candidate_subreddit_probe.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"generated_at": dt.datetime.now(dt.UTC).isoformat(timespec="seconds"),
                   "window": [AFTER, BEFORE], "results": results}, f, indent=2)
    print(f"\n  -> {path}")
    return results


def load_state(path):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return {"completed_subs": {}}


def main():
    global PAUSE
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--probe", action="store_true", help="candidate-subreddit scan only")
    ap.add_argument("--subs", help="comma-separated subreddit override")
    ap.add_argument("--no-body-sweep", action="store_true", help="thread expansion only")
    ap.add_argument("--force", action="store_true", help="ignore resume state, re-pull everything")
    ap.add_argument("--pause", type=float, default=PAUSE,
                    help=f"seconds between requests (default {PAUSE}); raise it when the upstream "
                         "starts answering 422 'Timeout. Maybe slow down a bit'")
    args = ap.parse_args()
    PAUSE = args.pause

    os.makedirs(OUT_DIR, exist_ok=True)
    if args.probe:
        probe_candidates()
        return

    subs = args.subs.split(",") if args.subs else TARGET_SUBS
    state_path = os.path.join(OUT_DIR, "download_state.json")
    state = {"completed_subs": {}} if args.force else load_state(state_path)

    manifest = {
        "generated_at": dt.datetime.now(dt.UTC).isoformat(timespec="seconds"),
        "source": "Arctic Shift API (https://arctic-shift.photon-reddit.com/)",
        "window": {"after": AFTER, "before": BEFORE,
                   "note": "Aug 28-31 is a pre-T0 margin, outside bands B1-B4."},
        "title_tokens": TITLE_TOKENS,
        "notes": [
            "r/JaguarLandRover (named in PLAN.md) does not exist; r/Jaguar + r/landrover substituted.",
            "Nothing is filtered on relevance here - see _retrieval flags on posts.",
        ],
        "subreddits": {},
    }

    for sub in subs:
        print("=" * 72)
        print(f"r/{sub}")
        print("=" * 72)
        if sub in state["completed_subs"] and not args.force:
            print("  already downloaded (resume state) - skipping")
            manifest["subreddits"][sub] = state["completed_subs"][sub]
            continue

        posts, title_failures = search_posts(sub)
        print(f"  {len(posts)} posts")
        if title_failures:
            print(f"  ⚠️  {len(title_failures)} title token(s) failed — r/{sub} is INCOMPLETE and "
                  f"will NOT be marked done; re-run to retry it.")

        comments, failures = {}, []
        for i, (pid, post) in enumerate(sorted(posts.items(), key=lambda kv: kv[1]["created_utc"]), 1):
            try:
                got = thread_comments(pid)
            except ApiError as e:
                failures.append({"post_id": pid, "error": str(e)})
                print(f"    [{i}/{len(posts)}] {pid}: FAILED ({e})")
                continue
            for c in got:
                comments.setdefault(c["id"], c)
            if i % 10 == 0 or i == len(posts):
                print(f"    [{i}/{len(posts)}] threads expanded, {len(comments)} comments so far")
            time.sleep(PAUSE)

        sweep_failures = []
        if not args.no_body_sweep:
            print("  body sweep (best-effort)...")
            swept, sweep_failures = body_sweep(sub)
            added = sum(1 for c in swept if comments.setdefault(c["id"], c) is c)
            print(f"    +{added} comments not already in a JLR thread "
                  f"({len(sweep_failures)} windows failed)")

        p_bytes = write_jsonl(os.path.join(OUT_DIR, f"posts_{sub}.jsonl"),
                              sorted(posts.values(), key=lambda r: r["created_utc"]))
        c_bytes = write_jsonl(os.path.join(OUT_DIR, f"comments_{sub}.jsonl"),
                              sorted(comments.values(), key=lambda r: r["created_utc"]))

        hist = {}
        for c in comments.values():
            hist[band_of(c["created_utc"])] = hist.get(band_of(c["created_utc"]), 0) + 1
        entry = {
            "posts": len(posts),
            "posts_incident_relevant": sum(1 for p in posts.values()
                                           if p["_retrieval"]["incident_title_match"]),
            "comments": len(comments),
            "comments_from_body_sweep": sum(1 for c in comments.values()
                                            if c["_retrieval"]["route"] == "body_sweep"),
            "band_histogram": hist,
            "bytes": {"posts": p_bytes, "comments": c_bytes},
            "thread_failures": failures,
            "title_search_failures": title_failures,
            "incomplete": bool(title_failures),
            "body_sweep_failed_windows": len(sweep_failures),
        }
        manifest["subreddits"][sub] = entry
        # Only a subreddit whose PRIMARY route fully succeeded is checkpointed. Otherwise the
        # files are still written (nothing is thrown away) but the resume state stays clear, so
        # the next run retries it instead of inheriting a silently truncated corpus.
        if title_failures:
            print(f"  saved {len(posts)} posts, {len(comments)} comments — NOT checkpointed "
                  f"(incomplete: {[f['token'] for f in title_failures]})")
        else:
            state["completed_subs"][sub] = entry
            with open(state_path, "w", encoding="utf-8") as f:
                json.dump(state, f, indent=2)
            print(f"  saved: {len(posts)} posts, {len(comments)} comments  {hist}")

    with open(os.path.join(OUT_DIR, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    write_findings(manifest)

    tot_p = sum(v["posts"] for v in manifest["subreddits"].values())
    tot_c = sum(v["comments"] for v in manifest["subreddits"].values())
    print("\n" + "=" * 72)
    print(f"DONE: {tot_p} posts, {tot_c} comments across {len(manifest['subreddits'])} subreddits")
    print(f"  -> {os.path.abspath(OUT_DIR)}")


def write_findings(m):
    subs = m["subreddits"]
    tot_c = sum(v["comments"] for v in subs.values())
    tot_p = sum(v["posts"] for v in subs.values())
    all_bands = {}
    for v in subs.values():
        for b, n in v["band_histogram"].items():
            all_bands[b] = all_bands.get(b, 0) + n

    def band_split(v):
        h = v["band_histogram"]
        return " · ".join("{}:{}".format(b, h.get(b, 0)) for b, _, _ in BANDS)

    rows = "\n".join(
        f"| r/{s} | {v['posts']} | {v['posts_incident_relevant']} | {v['comments']} | "
        f"{v['comments_from_body_sweep']} | {band_split(v)} |"
        for s, v in subs.items())

    band_rows = "\n".join(f"| **{b}** | {lo} → {hi} | {all_bands.get(b, 0)} |" for b, lo, hi in BANDS)

    md = f"""# Reddit Ground-Truth Download — Scenario B (JLR)

**Generated:** {m['generated_at']} · **Source:** {m['source']}
**Window:** {m['window']['after']} → {m['window']['before']} ({m['window']['note']})

Raw material for the Reddit-sourced claims (**B, C, D, G1, H**) in `taxonomies/jlr_claims.md`.
Produced by `scripts/reddit_download.py`. **Nothing is filtered on relevance here** — building the
coding pool and attaching bands is the next step (`PLAN.md` Stage 2).

## What was downloaded

| Subreddit | Posts | of which JLR-incident | Comments | via body sweep | Band split |
|---|---|---|---|---|---|
{rows}
| **Total** | **{tot_p}** | | **{tot_c}** | | |

## Comments by timeline band

| Band | Dates | Comments |
|---|---|---|
{band_rows}

*(Band counts cover every comment in a matched thread, including off-topic replies — they are an
upper bound on the coding pool, not the pool itself.)*

## Method

Two retrieval routes, both recorded per record in `_retrieval.route`:

1. **Thread expansion** (primary) — posts whose *title* matches a JLR token
   (`{'`, `'.join(m['title_tokens'])}`), then **every** comment in those threads.
   This route is load-bearing: in a sampled JLR thread only **9 of 100** comments contained the
   string "JLR", so comment-keyword matching alone would have missed ~91% of on-topic discussion.
2. **Body sweep** (secondary, best-effort) — comment full-text search for JLR mentions inside
   threads that are not themselves about JLR. The upstream body index times out frequently; the
   count of failed windows is in `manifest.json` per subreddit so the gap stays visible.

## Findings that affect the instrument

- **`r/JaguarLandRover` does not exist.** It is named in `PLAN.md`, `jlr_claims.md` and
  `reddit_codebook.md` §0. Verified against `/api/subreddits/search`. Substituted with the actual
  marque communities **r/Jaguar** (26k subscribers) and **r/landrover** (35k). *The subreddit set is
  a frozen-instrument item — confirm this substitution before flipping `jlr_claims.md` to v1.0.*
- **`r/UKJobs` carries almost no JLR-titled posts.** Claim **D4** ("fear about job losses spreads in
  worker-adjacent communities") names the *r/UKJobs / r/unitedkingdom slice* as its denominator. If
  the r/UKJobs slice stays this thin, D4 rests on r/unitedkingdom alone — decide before the freeze
  whether that is acceptable or the claim's denominator needs restating.
- Multi-word title queries (`"Jaguar Land Rover"`) time out upstream; single tokens are queried
  instead and phrase-matching is done locally. No coverage is lost — the token set is broader.

## Files (data/reddit/)

- `posts_<sub>.jsonl` / `comments_<sub>.jsonl` — raw records, one JSON object per line. Fields are
  Reddit's own, untouched, plus a single added `_retrieval` block (route, query token, timestamp)
  and, on posts, advisory `jlr_title_match` / `incident_title_match` flags for the filtering step.
- `manifest.json` — per-subreddit counts, byte sizes, and every failed request.
- `candidate_subreddit_probe.json` — JLR activity in subreddits *not* in the pinned set
  (`--probe`), for the pre-freeze decision on whether to widen the sample.
- `download_state.json` — resume state; delete (or pass `--force`) to re-pull.
"""
    with open(os.path.join(OUT_DIR, "FINDINGS_reddit_download.md"), "w", encoding="utf-8") as f:
        f.write(md)


if __name__ == "__main__":
    sys.exit(main())
