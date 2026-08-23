"""
Build the Reddit coding pool and draw the coding sample — Scenario B (JLR).

Takes the raw download (scripts/reddit_download.py) and produces the list of comments a human
actually reads. Two stages, deliberately separated:

  POOL   — every comment that is plausibly on-topic and codeable. Mechanical filters only:
           thread relevance, the codebook's skip rules, and nothing else. No judgement calls.
  SAMPLE — the subset drawn for hand-coding, stratified by timeline band with a FIXED SEED so
           the draw is reproducible and was not cherry-picked.

WHY STRATIFY BY BAND. Every Reddit-sourced claim is evaluated *within* a band ("plurality in B1",
"≥15% in B3-B4"). A proportional sample would hand B1 a handful of comments and B3 hundreds,
leaving the B1-scoped claims unresolvable while over-measuring B3. Equal-ish allocation per band
gives each band comparable precision. Because every claim's threshold is a within-band share, no
re-weighting is needed at analysis time.

The A0 on-topic gate stays a HUMAN decision (reddit_codebook.md §2). The filters here only remove
comments that are mechanically uncodeable (deleted, empty, bot) or belong to threads that are not
about the incident at all — they never decide what a comment means.

Outputs (data/reddit/):
  - coding_pool.jsonl    : the full filtered pool, band-tagged
  - coding_sample.jsonl  : the stratified draw, in the order to be coded
  - POOL_REPORT.md       : what was filtered, what survived, per-band and per-subreddit counts

Run: python scripts/build_coding_pool.py [--sample 150] [--pilot 30] [--seed 20260813]
"""

import argparse
import datetime as dt
import glob
import json
import os
import random
import re

IN_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "reddit")

BANDS = [("B1", "2025-09-01", "2025-09-07"), ("B2", "2025-09-08", "2025-09-21"),
         ("B3", "2025-09-22", "2025-10-12"), ("B4", "2025-10-13", "2025-11-30")]

JLR_RE = re.compile(r"\b(jlr|jaguar|land\s*rover|landrover)\b", re.I)
INCIDENT_RE = re.compile(
    r"\b(cyber|cyber-?attack|ransom\w*|hack\w*|breach\w*|malware|shut ?down|shutdown|halt\w*|"
    r"outage|furlough\w*|layoff\w*|redundan\w*|job losses?|bailout|bail-out|loan guarantee|"
    r"supply chain|supplier?s?|production (?:halt|paus|stopp)\w*|data (?:theft|stolen|leak\w*)|"
    r"scattered|lapsus|shinyhunters)\b", re.I)

# reddit_codebook.md §0 skip rules that can be applied mechanically.
DEAD_BODIES = {"[deleted]", "[removed]", "[deleted by user]", ""}
BOT_AUTHORS = {"automoderator", "[deleted]", "b0trank", "remindmebot", "sneakpeekbot",
               "totesmessenger", "wikitextbot", "converter-bot", "gifreversingbot"}
BOT_MARKERS = re.compile(r"\b(i am a bot|this action was performed automatically|"
                         r"beep boop|^\*?\*?bot\*?\*?\b)", re.I)


def band_of(ts):
    d = dt.datetime.fromtimestamp(ts, dt.UTC).strftime("%Y-%m-%d")
    for name, lo, hi in BANDS:
        if lo <= d <= hi:
            return name
    return None                      # outside B1-B4 -> not codeable against any claim


def load(pattern):
    out = []
    for path in sorted(glob.glob(os.path.join(IN_DIR, pattern))):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    out.append(json.loads(line))
    return out


def thread_is_relevant(post):
    """Is this thread about the JLR incident (as opposed to generic marque chat)?

    r/Jaguar and r/landrover are full of ordinary owner posts that match the title token
    'jaguar'/'rover'. Requiring an incident term alongside the entity keeps those out without
    touching the general-interest subreddits, where a JLR-titled thread is already on-topic.
    """
    text = f"{post.get('title') or ''}\n{post.get('selftext') or ''}"
    return bool(JLR_RE.search(text) and INCIDENT_RE.search(text))


def is_uncodeable(c):
    body = (c.get("body") or "").strip()
    if body.lower() in DEAD_BODIES or len(body) < 4:
        return "empty/deleted"
    if (c.get("author") or "").lower() in BOT_AUTHORS:
        return "bot"
    if BOT_MARKERS.search(body):
        return "bot"
    if c.get("distinguished") == "moderator":
        return "moderator"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", type=int, default=150, help="comments to draw for coding")
    ap.add_argument("--pilot", type=int, default=30, help="pilot subset (first N of the sample)")
    ap.add_argument("--seed", type=int, default=20260813, help="fixed seed for a reproducible draw")
    ap.add_argument("--exclude-body-sweep", action="store_true",
                    help="drop best-effort body_sweep comments (robustness check; default: keep)")
    ap.add_argument("--verify-ids", metavar="JSON",
                    help="compare the rebuilt pool/sample against a committed ID manifest and exit")
    args = ap.parse_args()

    posts = {p["id"]: p for p in load("posts_*.jsonl")}
    comments = load("comments_*.jsonl")
    print(f"loaded {len(posts)} posts, {len(comments)} comments")

    relevant_threads = {pid for pid, p in posts.items() if thread_is_relevant(p)}
    print(f"  {len(relevant_threads)}/{len(posts)} threads are JLR-incident relevant")

    stats = {"total": len(comments), "body_sweep": 0, "no_band": 0, "off_topic_thread": 0,
             "uncodeable": {}, "kept": 0, "exclude_body_sweep": args.exclude_body_sweep}
    pool = []
    for c in comments:
        # RETRIEVAL-PROVENANCE. body_sweep comments are KEPT by default: they are ~10% of the
        # corpus and are specifically the spillover discussion (JLR talk inside threads that are
        # not about JLR) that D4 and H1 target. Their route is recorded on every pool record so a
        # with/without robustness check is one flag away. Reproducibility is guaranteed by the
        # committed ID manifest, not by re-executing a flaky upstream index — see the report note.
        if args.exclude_body_sweep and \
                (c.get("_retrieval", {}) or {}).get("route") == "body_sweep":
            stats["body_sweep"] += 1
            continue
        band = band_of(c["created_utc"])
        if not band:
            stats["no_band"] += 1
            continue
        link = (c.get("link_id") or "").replace("t3_", "")
        in_relevant_thread = link in relevant_threads
        body = c.get("body") or ""
        # A comment counts if its thread is about the incident, or it independently talks about it.
        mentions = bool(JLR_RE.search(body) and INCIDENT_RE.search(body))
        if not (in_relevant_thread or mentions):
            stats["off_topic_thread"] += 1
            continue
        why = is_uncodeable(c)
        if why:
            stats["uncodeable"][why] = stats["uncodeable"].get(why, 0) + 1
            continue
        post = posts.get(link, {})
        pool.append({
            "id": c["id"],
            "subreddit": c.get("subreddit"),
            "created_utc": c["created_utc"],
            "created_iso": dt.datetime.fromtimestamp(c["created_utc"], dt.UTC).isoformat(),
            "band": band,
            "score": c.get("score"),
            "parent_id": c.get("parent_id"),
            "link_id": c.get("link_id"),
            "thread_title": post.get("title"),
            "permalink": f"https://reddit.com/comments/{link}/_/{c['id']}",
            "body": body,
            "route": c.get("_retrieval", {}).get("route"),
            "in_relevant_thread": in_relevant_thread,
            "self_mentions_incident": mentions,
        })
    stats["kept"] = len(pool)
    print(f"  pool: {len(pool)} codeable comments")

    # ---- stratified draw, fixed seed ----
    rng = random.Random(args.seed)
    by_band = {}
    for c in pool:
        by_band.setdefault(c["band"], []).append(c)
    for b in by_band:
        by_band[b].sort(key=lambda c: c["id"])        # deterministic order before shuffling

    per_band = args.sample // len(BANDS)
    sample, shortfall = [], {}
    for name, _, _ in BANDS:
        avail = by_band.get(name, [])
        take = min(per_band, len(avail))
        if take < per_band:
            shortfall[name] = {"wanted": per_band, "available": len(avail)}
        sample.extend(rng.sample(avail, take))

    # Redistribute any shortfall to bands that still have comments left, so the total is honoured.
    chosen = {c["id"] for c in sample}
    deficit = args.sample - len(sample)
    if deficit > 0:
        spare = [c for c in pool if c["id"] not in chosen]
        sample.extend(rng.sample(spare, min(deficit, len(spare))))

    rng.shuffle(sample)                                # code in random order, not band order
    for i, c in enumerate(sample, 1):
        c["coding_order"] = i
        c["pilot"] = i <= args.pilot

    if args.verify_ids:
        ok = verify_ids(args.verify_ids, pool, sample)
        raise SystemExit(0 if ok else 1)

    write(os.path.join(IN_DIR, "coding_pool.jsonl"), pool)
    write(os.path.join(IN_DIR, "coding_sample.jsonl"), sample)
    man = id_manifest(pool, sample, args, stats)
    with open(os.path.join(IN_DIR, "coding_ids.json"), "w", encoding="utf-8") as f:
        json.dump(man, f, indent=2)
    report(stats, pool, sample, args, shortfall, len(relevant_threads), len(posts))

    print(f"\n  sample: {len(sample)} comments (first {args.pilot} = pilot)")
    print(f"  -> {os.path.abspath(IN_DIR)}")


def write(path, rows):
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def counts(rows, key):
    out = {}
    for r in rows:
        out[r[key]] = out.get(r[key], 0) + 1
    return dict(sorted(out.items(), key=lambda kv: -kv[1]))


ID_FIELDS = ("id", "subreddit", "band", "created_utc", "route")


def id_manifest(pool, sample, args, stats):
    """The reproducibility record: comment IDs and provenance, no comment text.

    The raw bodies are third-party content and are gitignored; these manifests are committed.
    They pin the exact pool and the exact draw, so the sample can be verified years later even
    though the upstream API is non-deterministic. Publishing IDs + codes rather than redistributing
    text is the standard practice for Reddit corpora.
    """
    return {
        "generated_at": dt.datetime.now(dt.UTC).isoformat(timespec="seconds"),
        "seed": args.seed, "sample_size": args.sample, "pilot_size": args.pilot,
        "exclude_body_sweep": bool(args.exclude_body_sweep),
        "instrument": "taxonomies/jlr_claims.md (FROZEN v1.0, 2026-08-13)",
        "counts": {"pool": len(pool), "sample": len(sample),
                   "pool_from_body_sweep": sum(1 for c in pool if c.get("route") == "body_sweep")},
        "pool": sorted(c["id"] for c in pool),
        "sample": [{**{k: c.get(k) for k in ID_FIELDS},
                    "coding_order": c["coding_order"], "pilot": c["pilot"]} for c in sample],
    }


def verify_ids(path, pool, sample):
    """Compare a rebuild against a committed manifest. Reports drift instead of hiding it."""
    with open(path, encoding="utf-8") as f:
        ref = json.load(f)
    ref_pool, now_pool = set(ref["pool"]), {c["id"] for c in pool}
    ref_samp = [r["id"] for r in ref["sample"]]
    now_samp = [c["id"] for c in sample]
    print(f"verifying against {path} (generated {ref.get('generated_at')})")
    print(f"  pool   : reference {len(ref_pool)}, rebuilt {len(now_pool)}")
    print(f"           missing now: {len(ref_pool - now_pool)}, new: {len(now_pool - ref_pool)}")
    print(f"  sample : reference {len(ref_samp)}, rebuilt {len(now_samp)}")
    same_order = ref_samp == now_samp
    print(f"           identical and in the same coding order: {same_order}")
    if not same_order:
        overlap = len(set(ref_samp) & set(now_samp))
        print(f"           overlap: {overlap}/{len(ref_samp)} comments")
    ok = ref_pool == now_pool and same_order
    print("  RESULT :", "IDENTICAL" if ok else "DRIFTED — the committed manifest is authoritative")
    return ok


def report(stats, pool, sample, args, shortfall, rel_threads, all_threads):
    pb, sb = counts(pool, "band"), counts(sample, "band")
    ps, ss = counts(pool, "subreddit"), counts(sample, "subreddit")

    band_rows = "\n".join(
        f"| **{b}** | {lo} → {hi} | {pb.get(b, 0)} | {sb.get(b, 0)} |" for b, lo, hi in BANDS)
    sub_rows = "\n".join(
        f"| r/{s} | {n} | {ss.get(s, 0)} |" for s, n in ps.items())
    short = ("\n".join(f"- **{b}**: wanted {v['wanted']}, only {v['available']} available"
                       for b, v in shortfall.items())
             if shortfall else "None — every band had enough comments to fill its quota.")
    unc = "\n".join(f"| {k} | {v} |" for k, v in stats["uncodeable"].items()) or "| — | 0 |"
    sweep_row = (f"| Body-sweep records (`--exclude-body-sweep`) | {stats['body_sweep']:,} | "
                 "robustness check — normally 0, sweep comments are kept |\n"
                 if stats["exclude_body_sweep"] else "")
    n_sweep = sum(1 for c in pool if c.get("route") == "body_sweep")

    md = f"""# Reddit Coding Pool — Scenario B (JLR)

**Generated:** {dt.datetime.now(dt.UTC).isoformat(timespec='seconds')} ·
**Seed:** `{args.seed}` · **Sample:** {len(sample)} comments ({args.pilot} pilot)

Built by `scripts/build_coding_pool.py` from the raw Arctic Shift download. This is the list a human
reads. The instrument was frozen (v1.0, 2026-08-13) **before** this pool was drawn.

## Filtering — what happened to {stats['total']:,} downloaded comments

| Stage | Removed | Reason |
|---|---|---|
{sweep_row}| Outside bands B1–B4 | {stats['no_band']:,} | pre-T0 margin or after 30 Nov — no claim covers them |
| Not about the incident | {stats['off_topic_thread']:,} | thread isn't JLR-incident related *and* the comment doesn't mention it |
| Mechanically uncodeable | {sum(stats['uncodeable'].values()):,} | see below |
| **Kept in pool** | **{stats['kept']:,}** | |

| Uncodeable reason | Count |
|---|---|
{unc}

{rel_threads} of {all_threads} downloaded threads were JLR-incident relevant. The rest are ordinary
marque chat from r/Jaguar and r/landrover, which match a title token but not the incident.

> **Retrieval routes and how this pool is made reproducible.** The download has two routes.
> **Thread expansion** is deterministic — given the frozen subreddit set and date window it returns
> the same comments on every run (verified 2026-08-19: r/unitedkingdom returned 733 for 733 after a
> full re-pull following a machine loss). The **body sweep** is a best-effort comment full-text
> search whose upstream index times out at random — 267 windows failed on 2026-08-13 and more on
> 2026-08-19 — so **it does not return the same comments twice**.
>
> The sweep is nonetheless **kept** ({n_sweep:,} of the {stats['kept']:,} pool comments came from it).
> It is not a random 10% of the corpus: it is specifically JLR discussion occurring *inside threads
> that are not about JLR* — megathreads, job-market threads — which is exactly the worker-adjacent
> spillover that **D4 and H1** are about. Dropping it would thin the evidence for those claims and
> would remove r/UKJobs from the pool entirely.
>
> **Reproducibility is therefore guaranteed by the committed ID manifest, not by re-execution.**
> `coding_pool_ids.json` and `coding_sample_ids.json` pin the exact comment IDs and are committed to
> git; `--verify-ids` checks any rebuild against them and reports drift. This follows the standard
> academic practice of publishing comment IDs rather than redistributing comment text. Every pool
> record also carries its `route`, so a with/without-sweep robustness check is one flag away
> (`--exclude-body-sweep`).
> *(Recorded 2026-08-19 after the machine loss; the instrument was frozen 2026-08-13 and is
> untouched by any of this.)*

> **What these filters do NOT do.** They never judge what a comment *means*. The A0 on-topic gate,
> sentiment, blame and all other axes stay human decisions per `reddit_codebook.md`. A comment can sit
> in a JLR-incident thread and still be coded `OFFTOPIC` by the coder — that judgement is the coder's.

## Coverage by band

| Band | Dates | In pool | In sample |
|---|---|---|---|
{band_rows}

**Shortfalls:** {short}

## Coverage by subreddit

| Subreddit | In pool | In sample |
|---|---|---|
{sub_rows}

## Sampling design

Stratified by band with **equal allocation** ({args.sample // len(BANDS)} per band), drawn with a
fixed seed (`{args.seed}`) so the draw is reproducible and demonstrably not cherry-picked.

Equal allocation rather than proportional: every Reddit-sourced claim is a **within-band** share
("plurality in B1", "≥15% in B3–B4"), so each band needs comparable precision. A proportional draw
would starve B1 and over-sample B3. Because thresholds are within-band, **no re-weighting is needed**
at analysis time — but the pool's band distribution is reported above so the imbalance is visible.

The sample is shuffled, so comments are coded in random order rather than chronologically — this
stops a coder's sense of "how the story went" drifting their labels over a session.

## Files

- `coding_pool.jsonl` — the full filtered pool ({stats['kept']:,} comments).
- `coding_sample.jsonl` — the {len(sample)} drawn for coding, in `coding_order`; the first
  {args.pilot} carry `pilot: true` and are the pilot round.
- `coding_ids.json` — **committed to git.** The reproducibility record: every pool ID and the
  full sample with its coding order, provenance only, no comment text. Verify a rebuild with
  `python3 scripts/build_coding_pool.py --verify-ids data/reddit/coding_ids.json`.
- `POOL_REPORT.md` — this file.
"""
    with open(os.path.join(IN_DIR, "POOL_REPORT.md"), "w", encoding="utf-8") as f:
        f.write(md)


if __name__ == "__main__":
    main()
