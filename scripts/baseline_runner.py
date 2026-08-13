"""
Single-model baseline runner — Scenario B (JLR).

Executes the baseline defined by the frozen instrument: one directly-prompted LLM is given the
trigger corpus and the 41 claims, and answers each one Yes/No. This is [DECISION 1] variant (a),
the "strong baseline" — the model is handed the exam paper, making it the toughest cheap competitor
a multi-agent system would have to beat.

BINDING RULES (taxonomies/extraction_rule.md §2, frozen 2026-08-13):
  * Prompt = trigger corpus §3 VERBATIM + the claim list + a strict-JSON instruction.
  * Output schema {claim_id: {label: "Yes"|"No", evidence: "..."}}.
  * n = 5 samples, MAJORITY VOTE per claim, ties -> No.
  * Any claim id missing from a response -> No. Any label not exactly "Yes" -> No.
  * The label is the score. `evidence` is audit metadata and NEVER changes the label.

WHY THE PROMPT IS ASSEMBLED, NOT WRITTEN HERE. The trigger text is read out of
taxonomies/jlr_trigger_corpus.md §3 and the claims out of taxonomies/jlr_claims.md, both frozen.
Restating either in this file would let the executed prompt drift away from the pre-registered
instrument — the one thing the freeze exists to prevent. If either file is edited, this script's
prompt changes with it, and the recorded prompt hash changes too.

WHY TEMPERATURE IS NOT 0. The 5-sample majority vote only measures something if the samples can
differ. At temperature 0 all five runs are identical and the "consistency" dimension the design
recovers from the cut MiroFish runs would be vacuous. Temperature is therefore 0.7 with five fixed
seeds, so the run is reproducible AND genuinely variable.

WHY EVIDENCE IS IGNORED. The leakage probe (data/baseline/LEAKAGE_PROBE.md) showed this model
confabulates fluently about events it knows nothing about — it invented a detailed account of a
fabricated attack, with a fabricated date. A confident-sounding evidence string is therefore not
information. It is persisted for audit and never parsed.

Outputs (data/baseline/):
  - baseline_prompt.txt      : the exact prompt sent (for the released artifact + paper appendix)
  - baseline_raw_<seed>.txt  : every raw model response, unmodified
  - baseline_samples.json    : per-seed parsed labels
  - baseline_predictions.json: the majority-vote label per claim (this is what score.py consumes)
  - BASELINE_RUN.md          : human-readable summary incl. run-to-run variance

Run: python scripts/baseline_runner.py            # full run, 5 samples
     python scripts/baseline_runner.py --dry-run  # print the assembled prompt, call nothing
     python scripts/baseline_runner.py --n 3      # fewer samples (for a smoke test only)
"""

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import urllib.request

MODEL = "qwen2.5:7b-instruct"
HOST = "http://localhost:11434"
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT_DIR = os.path.join(ROOT, "data", "baseline")
CLAIMS_PATH = os.path.join(ROOT, "taxonomies", "jlr_claims.md")
TRIGGER_PATH = os.path.join(ROOT, "taxonomies", "jlr_trigger_corpus.md")
OLLAMA_EXE = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "Ollama", "ollama.exe")

SEEDS = [101, 102, 103, 104, 105]      # fixed -> reproducible; distinct -> genuinely different samples
TEMPERATURE = 0.7
NUM_PREDICT = 6000                     # 41 claims x ~60 tokens + slack; truncation would read as "No"

CATEGORY_TITLES = {
    "A": "Media cascade & coverage dynamics", "B": "Public opinion direction",
    "C": "Polarization (which sides)", "D": "Cascade / panic / misinformation",
    "E": "Stakeholder responses", "F": "Magnitude / economic & policy framing",
    "G": "Timing of the cascade", "H": "Emergent / dynamic outcomes",
}

INSTRUCTION = """You are forecasting how the public, media and stakeholders will respond to the \
incident described above, over the 90 days following it.

You are given {n} claims about what happens in that 90-day period. For EVERY claim, decide whether \
it turns out to be true.

Timeline bands referenced by the claims (T0 = incident onset, 31 August / 1 September 2025):
  B1   = days 0-7    (Sep 1-7)
  B2   = days 8-21   (Sep 8-21)
  B3   = days 22-42  (Sep 22 - Oct 12)
  B4   = days 43-90  (Oct 13 - Nov 30)
  Ball = days 0-90   (Sep 1 - Nov 30)

Answer with a single JSON object and NOTHING else. No preamble, no explanation, no markdown fences.

The object must contain one key per claim id, exactly as written below, with this shape:
{{"A1": {{"label": "Yes", "evidence": "one short line"}}, "A2": {{"label": "No", "evidence": "..."}}}}

Rules:
- "label" must be exactly "Yes" or "No". Never "maybe", "unknown", or anything else.
- Include every one of the {n} claim ids. A missing id is scored as "No".
- Keep each "evidence" under 25 words.

CLAIMS:
{claims}

Return the JSON object now."""


class ApiError(Exception):
    pass


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def extract_trigger():
    """Pull §3 of the frozen trigger corpus — the text fed verbatim to every system."""
    text = read(TRIGGER_PATH)
    start = text.index("## 3. The assembled trigger document")
    end = text.index("## 4. Verification")
    section = text[start:end]
    # The document itself sits between the horizontal rules after the section's blockquote note.
    parts = section.split("\n---\n")
    if len(parts) < 3:
        raise SystemExit("Could not locate the trigger document body in §3 — check the file's rules.")
    body = parts[1].strip()
    if "Jaguar Land Rover" not in body or len(body) < 500:
        raise SystemExit(f"Extracted trigger text looks wrong ({len(body)} chars). Aborting.")
    return body


def extract_claims():
    """Parse the frozen claim tables. Returns [(id, claim, band, rule), ...] in file order."""
    text = read(CLAIMS_PATH)
    claims, seen = [], set()
    row = re.compile(r"^\|\s*(?:\*\*)?([A-H]\d)(?:\*\*)?\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$")
    for line in text.splitlines():
        m = row.match(line.strip())
        if not m:
            continue
        cid, claim, band, rule = m.groups()
        if cid in seen:                     # the coverage tables repeat ids later in the file
            continue
        seen.add(cid)
        claims.append((cid, tidy(claim), band.strip(), tidy(rule)))
    # Integrity check against the file's own stated count, rather than a number hardcoded here —
    # a hardcoded literal is exactly how the "38 vs 41" miscount survived so long. This also
    # verifies each category is contiguously numbered, so a dropped row cannot pass silently.
    stated = re.search(r"\*\*(\d+) claims\*\*", text)
    if stated and int(stated.group(1)) != len(claims):
        raise SystemExit(f"Instrument says {stated.group(1)} claims but {len(claims)} rows parsed: "
                         f"{[c[0] for c in claims]}. Resolve before running.")
    by_cat = {}
    for cid, *_ in claims:
        by_cat.setdefault(cid[0], []).append(int(cid[1:]))
    for cat, nums in by_cat.items():
        if sorted(nums) != list(range(1, len(nums) + 1)):
            raise SystemExit(f"Category {cat} is not contiguously numbered: {sorted(nums)}")
    return claims


def tidy(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)          # strip bold
    s = re.sub(r"[`*]", "", s)
    s = re.sub(r"⚠️.*$", "", s).strip()             # drop trailing coder notes
    return re.sub(r"\s+", " ", s)


def build_prompt():
    trigger = extract_trigger()
    claims = extract_claims()
    lines, current = [], None
    for cid, claim, band, rule in claims:
        cat = cid[0]
        if cat != current:
            current = cat
            lines.append(f"\n{cat} — {CATEGORY_TITLES[cat]}")
        lines.append(f"  {cid} [{band}] {claim}\n       (counts as true if: {rule})")
    prompt = (trigger + "\n\n" + "=" * 70 + "\n\n"
              + INSTRUCTION.format(n=len(claims), claims="\n".join(lines)))
    return prompt, [c[0] for c in claims]


def ensure_server():
    for attempt in range(3):
        try:
            urllib.request.urlopen(HOST + "/api/tags", timeout=10).read()
            return True
        except Exception:
            if attempt == 0 and os.path.exists(OLLAMA_EXE):
                subprocess.Popen([OLLAMA_EXE, "serve"],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(8)
    return False


def generate(prompt, seed, attempts=3):
    """One sample, retrying if the local server drops the connection.

    A 7B model on a 16 GB / 4 GB-VRAM laptop competing with a browser will occasionally take the
    Ollama server down mid-generation (observed: RemoteDisconnected on the 4th sample of a 5-sample
    run). Retrying with a server restart costs minutes; losing the whole run costs half an hour.
    The seed is unchanged across retries, so a successful retry is the same sample it would have
    been — reproducibility is not weakened by the recovery.
    """
    body = json.dumps({
        "model": MODEL, "prompt": prompt, "stream": False,
        "options": {"temperature": TEMPERATURE, "seed": seed, "num_predict": NUM_PREDICT},
    }).encode()
    for attempt in range(attempts):
        req = urllib.request.Request(HOST + "/api/generate", data=body,
                                     headers={"Content-Type": "application/json"})
        t0 = time.time()
        try:
            with urllib.request.urlopen(req, timeout=3600) as r:
                return json.load(r).get("response", ""), round(time.time() - t0, 1)
        except Exception as e:
            if attempt == attempts - 1:
                raise
            print(f"\n      ({type(e).__name__} after {round(time.time()-t0)}s; "
                  f"restarting server and retrying seed {seed})", end="", flush=True)
            time.sleep(10)
            ensure_server()
            time.sleep(5)
    raise RuntimeError("unreachable")


def parse_labels(text, ids):
    """Extract {id: 'Yes'|'No'} plus evidence. Anything not exactly Yes becomes No (rule 2).

    Two passes: strict JSON on the outermost object, then a per-claim regex rescue for the common
    failure where the model emits near-JSON with a stray trailing comma or a code fence. Both are
    conservative — anything unrecoverable simply stays absent and is scored No.
    """
    labels, evidence = {}, {}
    blob = text.strip()
    blob = re.sub(r"^```(?:json)?|```$", "", blob, flags=re.M).strip()
    start, end = blob.find("{"), blob.rfind("}")
    if start >= 0 and end > start:
        try:
            obj = json.loads(blob[start:end + 1])
            for cid, val in obj.items():
                cid = cid.strip().upper()
                if cid not in ids:
                    continue
                if isinstance(val, dict):
                    labels[cid] = str(val.get("label", "")).strip()
                    evidence[cid] = str(val.get("evidence", ""))[:300]
                else:
                    labels[cid] = str(val).strip()
        except json.JSONDecodeError:
            pass
    missing = [c for c in ids if c not in labels]
    if missing:                                   # rescue pass over the raw text
        for cid in missing:
            m = re.search(rf'"{cid}"\s*:\s*{{[^}}]*?"label"\s*:\s*"(\w+)"', blob, re.I)
            if m:
                labels[cid] = m.group(1).strip()

    # Diagnose the dominant failure mode rather than just counting misses. A 7B model will often
    # answer all 41 questions but RENUMBER them sequentially (A1..A41), discarding the real ids.
    # Those answers cannot be trusted even where a key coincidentally matches, because the model's
    # position-n is not necessarily claim-n. Naming this is the difference between "the model said
    # No" and "the model could not hold 41 keys" — very different findings about the same run.
    emitted = set(re.findall(r'"([A-H]\d{1,2})"\s*:', blob))
    foreign = sorted(emitted - set(ids))
    renumbered = len(foreign) >= 5 and all(f[0] == foreign[0][0] for f in foreign)

    return ({c: ("Yes" if labels.get(c, "").lower() == "yes" else "No") for c in ids},
            evidence, [c for c in ids if c not in labels],
            {"foreign_ids": foreign, "sequential_renumbering": renumbered,
             "ids_emitted": len(emitted)})


def main():
    # The claim text contains ≥, £ and en-dashes; the Windows console defaults to cp1252 and would
    # crash on them. Files are always written UTF-8; this only makes the terminal tolerant.
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="print the prompt, call nothing")
    ap.add_argument("--n", type=int, default=len(SEEDS), help="samples (default 5, the frozen value)")
    ap.add_argument("--regenerate", action="store_true",
                    help="ignore cached raw responses and call the model again")
    args = ap.parse_args()

    os.makedirs(OUT_DIR, exist_ok=True)
    prompt, ids = build_prompt()
    digest = hashlib.sha256(prompt.encode()).hexdigest()[:16]

    with open(os.path.join(OUT_DIR, "baseline_prompt.txt"), "w", encoding="utf-8") as f:
        f.write(prompt)
    print(f"prompt assembled: {len(prompt)} chars, {len(ids)} claims, sha256:{digest}")
    print(f"  -> {os.path.join(OUT_DIR, 'baseline_prompt.txt')}")

    if args.dry_run:
        print("\n" + "=" * 70 + "\n" + prompt)
        return

    if not ensure_server():
        raise SystemExit("Could not reach Ollama at " + HOST)

    seeds = SEEDS[:args.n]
    samples = []
    for k, seed in enumerate(seeds, 1):
        print(f"  sample {k}/{len(seeds)} (seed {seed}) ...", end="", flush=True)
        raw_path = os.path.join(OUT_DIR, f"baseline_raw_{seed}.txt")
        # Resume: a completed sample is deterministic given (model, prompt, seed, temperature), so
        # reusing its saved output is identical to regenerating it — and a crashed run does not
        # cost the samples that already succeeded. --regenerate forces a fresh call.
        if os.path.exists(raw_path) and not args.regenerate:
            text = read(raw_path)
            secs = 0.0
            print(" [cached]", end="")
        else:
            text, secs = generate(prompt, seed)
            with open(raw_path, "w", encoding="utf-8") as f:
                f.write(text)
        labels, evid, missing, diag = parse_labels(text, ids)
        yes = sum(1 for v in labels.values() if v == "Yes")
        malformed = diag["sequential_renumbering"] or len(missing) > len(ids) // 4
        samples.append({"seed": seed, "seconds": secs, "labels": labels, "evidence": evid,
                        "missing_ids": missing, "diagnostics": diag, "malformed": malformed})
        flag = " ⚠️ RENUMBERED ids" if diag["sequential_renumbering"] else ""
        print(f" {secs}s · {yes}/{len(ids)} Yes · {len(missing)} missing{flag}")

    # ---- majority vote, ties -> No ----
    predictions, votes = {}, {}
    for cid in ids:
        v = [s["labels"][cid] for s in samples]
        y = v.count("Yes")
        votes[cid] = {"yes": y, "no": len(v) - y}
        predictions[cid] = "Yes" if y > len(v) / 2 else "No"      # tie -> No

    unstable = [c for c in ids if 0 < votes[c]["yes"] < len(samples)]

    # A malformed sample votes "No" on every claim, so it registers as disagreement everywhere and
    # inflates the instability count toward 100%. The consistency dimension has to be measured on
    # samples the model actually answered, or it measures the parser, not the model.
    wf_samples = [s for s in samples if not s["malformed"]]
    unstable_wf = [c for c in ids
                   if 0 < sum(1 for s in wf_samples if s["labels"][c] == "Yes") < len(wf_samples)] \
        if len(wf_samples) > 1 else []

    # SENSITIVITY (secondary, never the headline). A malformed sample contributes "No" to all 41
    # claims under the frozen rule, so it pushes every vote toward No — a claim then needs 3 of the
    # 4 well-formed samples rather than 3 of 5. Recomputing over well-formed samples only shows how
    # much of the result is that artefact rather than the model's position. The frozen rule stays
    # the reported figure; this is disclosed alongside it, never in place of it.
    wf = [s for s in samples if not s["malformed"]]
    sensitivity = None
    if wf and len(wf) < len(samples):
        alt = {}
        for cid in ids:
            y = sum(1 for s in wf if s["labels"][cid] == "Yes")
            alt[cid] = "Yes" if y > len(wf) / 2 else "No"
        sensitivity = {
            "note": "SECONDARY. Majority over well-formed samples only. The frozen rule "
                    "(all samples, missing->No) is the reported result; this quantifies how much "
                    "the malformed sample(s) moved it.",
            "n_wellformed": len(wf), "seeds": [s["seed"] for s in wf],
            "predictions": alt,
            "differs_on": sorted(c for c in ids if alt[c] != predictions[c]),
        }

    with open(os.path.join(OUT_DIR, "baseline_samples.json"), "w", encoding="utf-8") as f:
        json.dump({"model": MODEL, "temperature": TEMPERATURE, "seeds": seeds,
                   "prompt_sha256_16": digest, "samples": samples}, f, indent=2, ensure_ascii=False)
    with open(os.path.join(OUT_DIR, "baseline_predictions.json"), "w", encoding="utf-8") as f:
        json.dump({
            "generated_at": dt.datetime.now(dt.UTC).isoformat(timespec="seconds"),
            "system": "single-model baseline (variant a, strong)",
            "model": MODEL, "temperature": TEMPERATURE, "seeds": seeds,
            "vote_rule": "majority of n samples; ties -> No; missing id -> No",
            "prompt_sha256_16": digest,
            "predictions": predictions, "votes": votes,
            "malformed_samples": [s["seed"] for s in samples if s["malformed"]],
            "sensitivity_wellformed_only": sensitivity,
        }, f, indent=2)

    write_report(prompt, digest, ids, samples, predictions, votes, unstable, sensitivity, unstable_wf)
    yes = sum(1 for v in predictions.values() if v == "Yes")
    print(f"\n  final: {yes} Yes / {len(ids) - yes} No")
    print(f"  run-to-run unstable claims: {len(unstable)}/{len(ids)} — {', '.join(unstable) or 'none'}")
    print(f"  -> {os.path.abspath(OUT_DIR)}")


def write_report(prompt, digest, ids, samples, predictions, votes, unstable,
                 sensitivity=None, unstable_wf=None):
    n = len(samples)
    sens_block = ""
    if sensitivity:
        d = sensitivity["differs_on"]
        sens_block = f"""
## Sensitivity: excluding malformed samples *(secondary — not the reported result)*

Recomputing the majority over the **{sensitivity['n_wellformed']} well-formed** samples
(seeds {sensitivity['seeds']}) changes **{len(d)} of {len(ids)}** claims:
{', '.join(d) if d else 'none'}.

The reported result remains the frozen rule — majority over all {n} samples, missing → No. This
table exists so the effect of the malformed sample is visible rather than buried: it contributes
"No" to every claim, so it can only ever push the result toward No. If a claim flips here, the
headline label for it is partly an artefact of a formatting failure, not a forecast.
"""
    rows = "\n".join(
        f"| {c} | {votes[c]['yes']}/{n} | **{predictions[c]}** |"
        f"{' ⚠️ split' if c in unstable else ''} |" for c in ids)
    per_sample = "\n".join(
        f"| {s['seed']} | {s['seconds']}s | {sum(1 for v in s['labels'].values() if v=='Yes')} |"
        f" {len(s['missing_ids'])} | "
        f"{'⚠️ renumbered ids' if s['diagnostics']['sequential_renumbering'] else 'ok'} |"
        for s in samples)
    pct = 100 * len(unstable) / len(ids)
    nwf = len([s for s in samples if not s["malformed"]])
    pctwf = 100 * len(unstable_wf or []) / len(ids)
    wflist = ", ".join(unstable_wf or []) or "none"
    bad = [s for s in samples if s["malformed"]]
    validity = f"""
## ⚠️ Response validity — read this before the numbers

**{len(bad)} of {len(samples)} samples were malformed.**

The dominant failure is not refusal or hedging: the model answers all {len(ids)} questions but
**renumbers them sequentially** (`A1`…`A{len(ids)}`), discarding the real claim ids. Its position-*n*
is then not claim-*n*, so those answers cannot be mapped back — including where a key coincidentally
matches, which is why such samples are not partially salvaged.

The frozen extraction rule says an id missing from the response scores **No**, and that rule is
applied here unchanged. But a malformed sample is not the model forecasting "No" {len(ids)} times —
it is the model failing to hold {len(ids)} structured keys. **Report the two separately.** A 7B model
at this instruction-following load is at the edge of its competence, and that is itself a finding
about what a cheap local baseline can and cannot be asked to do.

*If this rate is high, the honest options are (a) report as-is under the frozen rule, with the
malformed rate stated, and/or (b) re-run with a hardened output format — chunking the claim list, or
requesting a flat `id: label` list instead of nested JSON — and report both runs. Option (b) changes
only the output format, never a claim, a threshold or the vote rule, so it does not touch the freeze.
Do not silently drop the malformed samples.*
""" if bad else "\n## Response validity\n\nAll samples parsed cleanly — no malformed responses.\n"

    md = f"""# Single-Model Baseline Run — Scenario B (JLR)

**Generated:** {dt.datetime.now(dt.UTC).isoformat(timespec='seconds')} · **Model:** `{MODEL}`
**Sampling:** temperature {TEMPERATURE}, {n} seeds {[s['seed'] for s in samples]} ·
**Vote:** majority, ties → No · **Prompt sha256:** `{digest}`

This is [DECISION 1] variant **(a)**, the strong baseline: the model is handed the frozen claim list
and answers each id directly. The prompt is assembled from `taxonomies/jlr_trigger_corpus.md` §3 and
`taxonomies/jlr_claims.md` at run time — never restated here — so the executed prompt cannot drift
from the pre-registered instrument. The exact text is saved as `baseline_prompt.txt`.

## Per-sample behaviour

| Seed | Time | "Yes" count | Missing ids | Format |
|---|---|---|---|---|
{per_sample}
{validity}

## Run-to-run consistency

| Measured over | Claims that changed answer |
|---|---|
| All {n} samples | {len(unstable)} of {len(ids)} ({pct:.0f}%) |
| **Well-formed samples only ({nwf})** | **{len(unstable_wf or [])} of {len(ids)} ({pctwf:.0f}%)** — the figure to report |

**The well-formed figure is the consistency measurement.** A malformed sample votes "No" on every
claim, so including it registers disagreement everywhere and inflates instability toward 100% — that
number measures the output format, not the model's stability.

This is the consistency dimension, partially recovered. The MiroFish multi-seed consistency test was
cut with the runs; this measures the same property for the baseline — how much of its answer is
stable belief and how much is sampling noise.

Unstable across well-formed samples: {wflist}

Read it alongside the leakage probe's decoy finding: this model produces fluent, confident text with
no knowledge behind it. A claim that flips across seeds was never a forecast, whatever the evidence
string said.

{sens_block}
## Final predictions (majority vote)

| Claim | Yes votes | Prediction | |
|---|---|---|---|
{rows}

## Files

- `baseline_prompt.txt` — the exact prompt, for the appendix and for replication.
- `baseline_raw_<seed>.txt` — every raw response, unmodified.
- `baseline_samples.json` — per-seed parsed labels + evidence strings (audit only).
- `baseline_predictions.json` — the majority label per claim; consumed by `scripts/score.py`.

## Reproducing

```
ollama pull {MODEL}
python scripts/baseline_runner.py
```

Fixed seeds and a pinned local model mean a reviewer gets the same run. A hosted API could not offer
this — the weights behind a model name change over time.
"""
    with open(os.path.join(OUT_DIR, "BASELINE_RUN.md"), "w", encoding="utf-8") as f:
        f.write(md)


if __name__ == "__main__":
    main()
