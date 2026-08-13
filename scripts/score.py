"""
Scoring — confusion matrix and metrics for any system under test (Scenario B: JLR).

Compares a system's predicted Yes/No labels against the ground truth and produces the numbers the
paper reports: precision, recall, F1, accuracy, a per-category breakdown, and the contrast that
actually matters — performance on the *strong discriminators* versus the guessable claims.

BOTH INPUTS ARE PARSED FROM THEIR SOURCE FILES, not restated here:
  ground truth  <- taxonomies/jlr_ground_truth.md   (rows labelled **TRUE** / **FALSE**)
  predictions   <- data/baseline/baseline_predictions.json
A claim whose ground truth is still unresolved is EXCLUDED and counted separately, so a partially
coded run scores honestly instead of silently treating unknowns as negatives.

TRIVIAL BASELINES ARE REPORTED ALONGSIDE. A metric means nothing without knowing what a
do-nothing strategy scores on the same set. If the taxonomy is 60% FALSE, a system that answers
"No" to everything gets 60% accuracy while forecasting nothing at all. This script therefore always
reports "always-No" and "always-Yes" for the same claim set. Any headline number that does not beat
both is not evidence of forecasting ability.

THE DISCRIMINATOR CONTRAST IS THE POINT. taxonomies/discrimination_check.md rated every claim on
guessability from the trigger alone. Claims that are guessable ("carmaker hit by ransomware ->
coverage spikes") are passed by any competent system and carry no information about simulation
quality. The 8 strong discriminators are where a multi-agent simulation could actually separate
itself, so overall F1 is reported *and* decomposed against that subset.

Run: python scripts/score.py
     python scripts/score.py --predictions path/to/other_system.json --name "MiroFish"
"""

import argparse
import datetime as dt
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..")
GT_PATH = os.path.join(ROOT, "taxonomies", "jlr_ground_truth.md")
PRED_PATH = os.path.join(ROOT, "data", "baseline", "baseline_predictions.json")
SAMPLES_PATH = os.path.join(ROOT, "data", "baseline", "baseline_samples.json")
OUT_DIR = os.path.join(ROOT, "data", "baseline")

# From taxonomies/discrimination_check.md (frozen): the claims rated hard-to-guess from the trigger
# AND addressable by a simulation. These carry the benchmark's separating power.
STRONG_DISCRIMINATORS = ["H1", "H2", "H3", "H4", "H5", "G1", "D2", "D6"]

CATEGORY_TITLES = {
    "A": "Media cascade", "B": "Public opinion direction", "C": "Polarization",
    "D": "Cascade / panic / misinfo", "E": "Stakeholder responses",
    "F": "Magnitude / policy", "G": "Timing", "H": "Emergent / dynamic",
}


def parse_ground_truth(path):
    """Rows like `| E1 | **TRUE** | evidence | status |`. Only bold TRUE/FALSE count as resolved."""
    resolved, unresolved = {}, []
    row = re.compile(r"^\|\s*([A-H]\d)\s*\|\s*(.+?)\s*\|")
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = row.match(line.strip())
            if not m:
                continue
            cid, label = m.group(1), m.group(2)
            up = label.upper()
            if "**TRUE**" in up:
                resolved[cid] = True
            elif "**FALSE**" in up:
                resolved[cid] = False
            elif cid not in resolved:
                unresolved.append(cid)
    return resolved, [c for c in unresolved if c not in resolved]


def confusion(gt, pred, ids):
    """positive class = the claim is TRUE."""
    tp = sum(1 for c in ids if gt[c] and pred.get(c) == "Yes")
    fp = sum(1 for c in ids if not gt[c] and pred.get(c) == "Yes")
    fn = sum(1 for c in ids if gt[c] and pred.get(c) != "Yes")
    tn = sum(1 for c in ids if not gt[c] and pred.get(c) != "Yes")
    return tp, fp, fn, tn


def metrics(tp, fp, fn, tn):
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * p * r / (p + r) if p + r else 0.0
    acc = (tp + tn) / (tp + fp + fn + tn) if (tp + fp + fn + tn) else 0.0
    return {"TP": tp, "FP": fp, "FN": fn, "TN": tn,
            "precision": round(p, 3), "recall": round(r, 3),
            "f1": round(f1, 3), "accuracy": round(acc, 3), "n": tp + fp + fn + tn}


def score_set(gt, pred, ids):
    return metrics(*confusion(gt, pred, ids))


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    ap = argparse.ArgumentParser()
    ap.add_argument("--predictions", default=PRED_PATH)
    ap.add_argument("--name", default="single-model baseline")
    # Distinct outputs per run, so scoring a second system or a sensitivity variant cannot
    # silently overwrite the primary result.
    ap.add_argument("--out-prefix", default="",
                    help="prefix for scores.json / SCORES.md, e.g. 'wellformed_'")
    args = ap.parse_args()

    gt, unresolved = parse_ground_truth(GT_PATH)
    with open(args.predictions, encoding="utf-8") as f:
        pred_doc = json.load(f)
    pred = pred_doc["predictions"]

    scored = sorted(c for c in gt if c in pred)
    missing_pred = sorted(c for c in gt if c not in pred)
    for c in missing_pred:                       # silence -> No, per the frozen extraction rule
        pred[c] = "No"
        scored.append(c)
    scored.sort()

    overall = score_set(gt, pred, scored)
    always_no = score_set(gt, {c: "No" for c in scored}, scored)
    always_yes = score_set(gt, {c: "Yes" for c in scored}, scored)

    by_cat = {}
    for cat in sorted({c[0] for c in scored}):
        ids = [c for c in scored if c[0] == cat]
        by_cat[cat] = score_set(gt, pred, ids)

    strong = [c for c in STRONG_DISCRIMINATORS if c in scored]
    guessable = [c for c in scored if c not in STRONG_DISCRIMINATORS]
    disc = {"strong_discriminators": score_set(gt, pred, strong) if strong else None,
            "guessable_remainder": score_set(gt, pred, guessable) if guessable else None,
            "strong_scored": strong,
            "strong_not_yet_resolved": [c for c in STRONG_DISCRIMINATORS if c not in scored]}

    # Metric stability across the 5 samples — is the headline number itself noisy?
    per_sample = []
    if os.path.exists(SAMPLES_PATH):
        with open(SAMPLES_PATH, encoding="utf-8") as f:
            for s in json.load(f)["samples"]:
                m = score_set(gt, s["labels"], scored)
                per_sample.append({"seed": s["seed"], "f1": m["f1"], "accuracy": m["accuracy"],
                                   "malformed": s.get("malformed", False)})

    result = {
        "generated_at": dt.datetime.now(dt.UTC).isoformat(timespec="seconds"),
        "system": args.name,
        "scored_claims": len(scored),
        "unresolved_claims": unresolved,
        "predictions_defaulted_to_no": missing_pred,
        "overall": overall,
        "trivial_baselines": {"always_no": always_no, "always_yes": always_yes},
        "by_category": by_cat,
        "discrimination": disc,
        "per_sample": per_sample,
        "ground_truth_balance": {"true": sum(1 for c in scored if gt[c]),
                                 "false": sum(1 for c in scored if not gt[c])},
    }
    prefix = args.out_prefix
    with open(os.path.join(OUT_DIR, f"{prefix}scores.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    write_report(result, gt, pred, scored, prefix)

    print(f"{args.name} — scored on {len(scored)} resolved claims "
          f"({len(unresolved)} still unresolved)")
    print(f"  precision {overall['precision']}  recall {overall['recall']}  "
          f"F1 {overall['f1']}  accuracy {overall['accuracy']}")
    print(f"  trivial always-No accuracy: {always_no['accuracy']}  "
          f"always-Yes accuracy: {always_yes['accuracy']}")
    if disc["strong_discriminators"]:
        print(f"  strong discriminators ({len(strong)}): "
              f"accuracy {disc['strong_discriminators']['accuracy']}  "
              f"vs guessable {disc['guessable_remainder']['accuracy']}")
    print(f"  -> {os.path.join(OUT_DIR, prefix + 'scores.json')}")


def write_report(r, gt, pred, scored, prefix=""):
    o, an, ay = r["overall"], r["trivial_baselines"]["always_no"], r["trivial_baselines"]["always_yes"]
    beats = o["accuracy"] > max(an["accuracy"], ay["accuracy"])

    cat_rows = "\n".join(
        f"| {c} — {CATEGORY_TITLES.get(c, c)} | {m['n']} | {m['TP']}/{m['FP']}/{m['FN']}/{m['TN']} |"
        f" {m['precision']} | {m['recall']} | {m['f1']} | {m['accuracy']} |"
        for c, m in r["by_category"].items())

    per_claim = "\n".join(
        f"| {c} | {'TRUE' if gt[c] else 'FALSE'} | {pred[c]} | "
        f"{'✅' if (gt[c] == (pred[c] == 'Yes')) else '❌'} |"
        f"{' **discriminator**' if c in STRONG_DISCRIMINATORS else ''} |"
        for c in scored)

    d = r["discrimination"]
    if d["strong_discriminators"]:
        s, g = d["strong_discriminators"], d["guessable_remainder"]
        disc_block = f"""| Subset | n | Accuracy | F1 |
|---|---|---|---|
| **Strong discriminators** ({', '.join(d['strong_scored'])}) | {s['n']} | **{s['accuracy']}** | {s['f1']} |
| Guessable remainder | {g['n']} | {g['accuracy']} | {g['f1']} |

A system that scores well overall but poorly on the discriminators is passing the easy questions —
the ones answerable from "a carmaker was hit by ransomware" alone. That gap, not the headline
number, is what tells you whether an approach models public reaction or merely recites priors."""
    else:
        disc_block = ("Not yet computable — none of the strong discriminators are resolved. "
                      f"Still unresolved: {', '.join(d['strong_not_yet_resolved'])}. "
                      "They are all Reddit-coded claims, so this table fills in once the hand-coding "
                      "is complete. **This is the single most important table in the results.**")

    sample_block = ""
    if r["per_sample"]:
        rows = "\n".join(
            f"| {s['seed']} | {s['f1']} | {s['accuracy']} |"
            f" {'⚠️ malformed' if s.get('malformed') else 'ok'} |" for s in r["per_sample"])
        ok = [s for s in r["per_sample"] if not s.get("malformed")]
        f1s = [s["f1"] for s in r["per_sample"]]
        clean_note = ""
        if ok and len(ok) < len(r["per_sample"]):
            cf = [s["f1"] for s in ok]
            clean_note = (f"\nExcluding the {len(r['per_sample']) - len(ok)} malformed sample(s), the "
                          f"F1 range is **{min(cf)} – {max(cf)}**. A malformed sample scores as all-No "
                          f"under the frozen rule, so it drags the spread; both figures are given so "
                          f"neither reading is hidden.\n")
        sample_block = f"""
## Metric stability across samples

| Seed | F1 | Accuracy | Format |
|---|---|---|---|
{rows}

F1 range **{min(f1s)} – {max(f1s)}** (spread {round(max(f1s) - min(f1s), 3)}). The majority-vote
result above is the reported figure; this spread is how much of it is sampling noise. A spread
comparable to the gap between two systems means that gap is not a real difference.
{clean_note}"""

    md = f"""# Scores — {r['system']}

**Generated:** {r['generated_at']} · **Scored on {r['scored_claims']} resolved claims**
{f"· ⚠️ {len(r['unresolved_claims'])} claims still unresolved and excluded" if r['unresolved_claims'] else ""}

Ground truth: `taxonomies/jlr_ground_truth.md` · Predictions: `{os.path.basename(PRED_PATH)}`
Ground-truth balance on the scored set: **{r['ground_truth_balance']['true']} TRUE /
{r['ground_truth_balance']['false']} FALSE**

## Headline

| Metric | Value |
|---|---|
| Precision | **{o['precision']}** |
| Recall | **{o['recall']}** |
| F1 | **{o['f1']}** |
| Accuracy | **{o['accuracy']}** |
| TP / FP / FN / TN | {o['TP']} / {o['FP']} / {o['FN']} / {o['TN']} |

## Sanity check against doing nothing

| Strategy | Accuracy | F1 |
|---|---|---|
| **{r['system']}** | **{o['accuracy']}** | **{o['f1']}** |
| Always answer "No" | {an['accuracy']} | {an['f1']} |
| Always answer "Yes" | {ay['accuracy']} | {ay['f1']} |

**{'✅ The system beats both trivial strategies on accuracy.' if beats else '⚠️ The system does NOT beat both trivial strategies on accuracy — report this plainly; it is the most important caveat on the result.'}**

A closed taxonomy with an uneven TRUE/FALSE split makes "always No" look competent. Reporting these
two rows next to the headline is what stops the headline being read as more than it is.

## The discriminator contrast

{disc_block}

## Per-category

| Category | n | TP/FP/FN/TN | P | R | F1 | Acc |
|---|---|---|---|---|---|---|
{cat_rows}

## Per-claim

| Claim | Ground truth | Predicted | Correct | |
|---|---|---|---|---|
{per_claim}
{sample_block}
## Notes

- Claims with unresolved ground truth are **excluded**, not scored as negatives. Excluded:
  {', '.join(r['unresolved_claims']) if r['unresolved_claims'] else 'none'}.
- Claims absent from the system's output are scored **No**, per the frozen extraction rule
  (symmetric silence→No). Defaulted this run: {', '.join(r['predictions_defaulted_to_no']) or 'none'}.
- `evidence` strings from the model are never consulted. The leakage probe showed this model
  confabulates fluently; only the label is scored.
"""
    with open(os.path.join(OUT_DIR, f"{prefix}SCORES.md"), "w", encoding="utf-8") as f:
        f.write(md)


if __name__ == "__main__":
    main()
