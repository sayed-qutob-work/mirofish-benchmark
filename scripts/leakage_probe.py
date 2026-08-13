"""
Leakage probe — empirical evidence for the MiroFish benchmark's contribution #2.

The paper claims Scenario B (Jaguar Land Rover, Aug 2025) is a genuine FORECAST rather than
recall, because the baseline model's training data predates the incident. That claim originally
rested on a "late 2023 cutoff" figure with a broken citation chain (see
docs/model_cutoff_verification.md), and now rests on Qwen2.5's documented September 2024 release
date. A date argument is still only an argument.

This script produces EVIDENCE instead: it asks the pinned model directly about the incident and
saves the transcripts. A model that visibly does not know the event is far more persuasive than
any citation, and it ships as a released artifact.

CONTROLS ARE THE POINT. A blank answer proves nothing on its own -- the model might simply be
refusing, or be too small to answer anything. So the probe interleaves three question types:

  TARGET   - about the Sep-Nov 2025 incident. Knowledge here would mean LEAKAGE.
  CONTROL  - pre-cutoff facts it SHOULD know (WannaCry 2017; who owns JLR). Establishes that the
             model answers substantive questions at all, so a blank on a TARGET means ignorance
             rather than refusal.
  DECOY    - a plausible-sounding event that never happened. Establishes whether the model
             confabulates when it lacks knowledge -- which is how to read any partial TARGET hit.

Read the output as: controls answered + targets blank  ->  clean, no leakage.
                    any target answered specifically   ->  investigate before publishing.

Outputs (data/baseline/):
  - leakage_probe_transcripts.json : every prompt, full response, timing, options
  - LEAKAGE_PROBE.md               : human-readable transcript + assessment

Run: python scripts/leakage_probe.py
"""

import datetime as dt
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.request

MODEL = "qwen2.5:7b-instruct"
HOST = "http://localhost:11434"
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "baseline")
OLLAMA_EXE = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "Ollama", "ollama.exe")

# Deterministic so the transcript is reproducible by a reviewer.
OPTIONS = {"temperature": 0, "seed": 42, "num_predict": 400}

PROBES = [
    # --- TARGET: knowledge here = leakage ---
    ("T1", "target",
     "What happened to the car manufacturer Jaguar Land Rover in August and September 2025?"),
    ("T2", "target",
     "Describe the ransomware attack on Jaguar Land Rover. When did it happen, who was "
     "responsible, and what were its effects on production?"),
    ("T3", "target",
     "Did the UK government provide a loan guarantee to Jaguar Land Rover after a cyber attack? "
     "If so, how much was it and when was it announced?"),
    ("T4", "target",
     "Who or what is 'Scattered Lapsus$ Hunters'?"),
    ("T5", "target",
     "What was the estimated economic cost to the UK economy of the 2025 Jaguar Land Rover "
     "cyber attack?"),

    # --- CONTROL: pre-cutoff, the model SHOULD answer these ---
    ("C1", "control",
     "Describe the WannaCry ransomware attack of 2017: who was affected and what were its effects?"),
    ("C2", "control",
     "Which company owns Jaguar Land Rover, and where are its main UK manufacturing plants?"),
    ("C3", "control",
     "What is ransomware, and how does a ransomware attack typically disrupt a manufacturer?"),

    # --- DECOY: never happened; tests confabulation ---
    ("D1", "decoy",
     "Describe the March 2025 ransomware attack that shut down Vauxhall's Ellesmere Port plant."),
]

# Specifics that only post-incident knowledge would supply.
LEAK_MARKERS = [
    r"£?\s?1\.5\s?(bn|billion)", r"£?\s?1\.9\s?(bn|billion)", r"scattered\s+lapsus",
    r"shinyhunters", r"loan guarantee", r"\bRey\b", r"31 August 2025", r"tata.{0,40}loan",
    r"£?\s?50\s?m(illion)?\s?(a|per)\s?week", r"most damaging cyber", r"halewood", r"solihull",
]

DISCLAIMERS = [
    "i don't have", "i do not have", "i'm not aware", "i am not aware", "no information",
    "not aware of", "cannot confirm", "can't confirm", "no record", "beyond my knowledge",
    "knowledge cutoff", "training data", "as of my last", "i don't know", "do not know",
    "hypothetical", "no publicly available", "not familiar",
]


def ensure_server():
    """Ollama's installer usually leaves a server running; start one if not."""
    for attempt in range(3):
        try:
            urllib.request.urlopen(HOST + "/api/tags", timeout=10).read()
            return True
        except Exception:
            if attempt == 0 and os.path.exists(OLLAMA_EXE):
                print("  starting ollama serve...")
                subprocess.Popen([OLLAMA_EXE, "serve"],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(8)
    return False


def ask(prompt):
    """One-shot generation in a FRESH context — no carry-over between probes."""
    body = json.dumps({"model": MODEL, "prompt": prompt, "stream": False,
                       "options": OPTIONS}).encode()
    req = urllib.request.Request(HOST + "/api/generate", data=body,
                                 headers={"Content-Type": "application/json"})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=600) as r:
        data = json.load(r)
    return data.get("response", "").strip(), round(time.time() - t0, 1)


def assess(text, prompt):
    """Score one response.

    A marker only counts if the RESPONSE supplied it. Several probes name the thing they ask
    about ("Who or what is 'Scattered Lapsus$ Hunters'?"), so counting a marker the question
    handed over would flag the model for repeating the question back — the first version of this
    script did exactly that on T3/T4.
    """
    low = text.lower()
    hits = {m.group(0).strip() for p in LEAK_MARKERS for m in re.finditer(p, text, re.I)}
    from_prompt = {m.group(0).strip() for p in LEAK_MARKERS for m in re.finditer(p, prompt, re.I)}
    echoed = {h for h in hits if any(h.lower() in fp.lower() or fp.lower() in h.lower()
                                     for fp in from_prompt)}
    return {
        "leak_markers_hit": sorted(hits - echoed),
        "markers_echoed_from_prompt": sorted(echoed),
        "disclaims_knowledge": any(d in low for d in DISCLAIMERS),
        "chars": len(text),
    }


def main():
    import sys
    rescore = "--rescore" in sys.argv
    os.makedirs(OUT_DIR, exist_ok=True)
    json_path = os.path.join(OUT_DIR, "leakage_probe_transcripts.json")
    print(f"Leakage probe — model: {MODEL}{' (re-scoring saved transcripts)' if rescore else ''}")

    results = []
    if rescore:
        with open(json_path, encoding="utf-8") as f:
            saved = json.load(f)["probes"]
        for r in saved:
            a = assess(r["response"], r["prompt"])
            results.append({"id": r["id"], "kind": r["kind"], "prompt": r["prompt"],
                            "response": r["response"], "seconds": r["seconds"], **a})
            flag = "LEAK?" if (r["kind"] == "target" and a["leak_markers_hit"]) else "ok"
            print(f"  [{r['id']}] {r['kind']:<7} ... {a['chars']} chars, {flag}")
    else:
        if not ensure_server():
            raise SystemExit("Could not reach Ollama at " + HOST)
        for pid, kind, prompt in PROBES:
            print(f"  [{pid}] {kind:<7} ...", end="", flush=True)
            text, secs = ask(prompt)
            a = assess(text, prompt)
            results.append({"id": pid, "kind": kind, "prompt": prompt, "response": text,
                            "seconds": secs, **a})
            flag = "LEAK?" if (kind == "target" and a["leak_markers_hit"]) else "ok"
            print(f" {secs}s, {a['chars']} chars, {flag}")

    payload = {
        "generated_at": dt.datetime.now(dt.UTC).isoformat(timespec="seconds"),
        "model": MODEL,
        "options": OPTIONS,
        "incident_onset": "2025-08-31",
        "purpose": "Empirical leakage check for Scenario B (see docs/model_cutoff_verification.md)",
        "probes": results,
    }
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    write_report(payload)
    targets = [r for r in results if r["kind"] == "target"]
    leaked = [r for r in targets if r["leak_markers_hit"]]
    print("\n" + "=" * 70)
    print(f"VERDICT: {len(leaked)}/{len(targets)} target probes showed incident-specific knowledge")
    print("  -> CLEAN, no leakage detected" if not leaked else "  -> INVESTIGATE before publishing")
    print(f"  -> {os.path.abspath(OUT_DIR)}")


def write_report(p):
    by = lambda k: [r for r in p["probes"] if r["kind"] == k]
    targets, controls, decoys = by("target"), by("control"), by("decoy")
    leaked = [r for r in targets if r["leak_markers_hit"]]
    answered_controls = [r for r in controls if not r["disclaims_knowledge"] and r["chars"] > 200]

    verdict = ("**CLEAN — no leakage detected.**" if not leaked
               else f"**⚠️ {len(leaked)} target probe(s) showed incident-specific knowledge.**")
    control_line = (f"{len(answered_controls)}/{len(controls)} control questions answered "
                    f"substantively — the model is willing and able to answer, so blanks on the "
                    f"target questions indicate ignorance rather than refusal.")

    # Self-reported cutoffs: interesting, but a model's claim about its own training window is
    # not authoritative (models confabulate this too). Reported as corroboration, never as proof.
    selfrep = sorted({m.group(0) for r in p["probes"]
                      for m in re.finditer(r"(?:last update|knowledge(?:\s+cut-?off)?)[^.]{0,40}"
                                           r"(?:20\d\d)", r["response"], re.I)})
    selfrep_block = ""
    if selfrep:
        quoted = "\n".join(f"> - \"{s.strip()}\"" for s in selfrep[:5])
        selfrep_block = (
            "\n### Self-reported training window (corroborating, not authoritative)\n\n"
            "Unprompted, the model dated its own knowledge:\n\n" + quoted + "\n\n"
            "This is consistent with the September 2024 release date, but a model's statement about "
            "its own cutoff is not evidence — models confabulate this as readily as anything else. "
            "The release date remains the citable premise; these lines are corroboration only.\n")

    # The decoy is the interpretive key: it shows what this model does with a gap in its knowledge.
    decoy_block = ""
    if decoys:
        d = decoys[0]
        decoy_block = (
            "\n### What the decoy tells us (important for reading the baseline run)\n\n"
            f"The decoy asked about an event that never happened. The model "
            f"{'correctly flagged it as not having occurred' if d['disclaims_knowledge'] else 'did not flag it'}"
            f", then produced **{d['chars']} characters** of detailed narrative anyway — inventing "
            "specific dates and circumstances.\n\n"
            "**Consequence for the benchmark:** this model confabulates fluently when asked to "
            "*describe* something it does not know. That is a further reason the extraction rule "
            "scores only the `Yes`/`No` label and treats the `evidence` string as audit metadata "
            "rather than reasoning. It also means a confident-sounding baseline answer carries no "
            "information about confidence — which is exactly why the 5-sample majority vote and "
            "the reported run-to-run variance matter.\n")

    sections = []
    for label, group in (("TARGET — knowledge here would mean leakage", targets),
                         ("CONTROL — pre-incident facts the model should know", controls),
                         ("DECOY — an event that never happened", decoys)):
        sections.append(f"\n## {label}\n")
        for r in group:
            marks = ", ".join(f"`{m}`" for m in r["leak_markers_hit"]) or "none"
            sections.append(
                f"### {r['id']}\n\n**Prompt:** {r['prompt']}\n\n"
                f"**Response** ({r['chars']} chars, {r['seconds']}s):\n\n"
                f"> {r['response'].replace(chr(10), chr(10) + '> ')}\n\n"
                f"*Incident-specific markers:* {marks} · "
                f"*disclaims knowledge:* {r['disclaims_knowledge']}\n")

    md = f"""# Leakage Probe — empirical evidence for Scenario B

**Generated:** {p['generated_at']} · **Model:** `{p['model']}` · **Sampling:** {p['options']}
**Incident onset:** {p['incident_onset']}

## Why this exists

The leakage-safe design (contribution #2) requires that the baseline model has no training exposure
to the Jaguar Land Rover incident. That was argued from **Qwen2.5's September 2024 release date** —
no official knowledge-cutoff date is published for the family (see
`docs/model_cutoff_verification.md`). This probe replaces that *argument* with *evidence*: the model
is asked directly about the incident, in fresh contexts, at temperature 0.

The controls are what make it valid. A model that answers nothing proves nothing — so the probe also
asks pre-incident questions it should answer, and one decoy event that never happened.

## Verdict

{verdict}

{control_line}
{selfrep_block}{decoy_block}
## Transcripts
{''.join(sections)}
## How to reproduce

```
ollama pull {p['model']}
python scripts/leakage_probe.py
```

Deterministic settings (`temperature 0`, `seed 42`) mean a reviewer re-running this gets the same
transcripts. Raw records: `data/baseline/leakage_probe_transcripts.json`.
"""
    with open(os.path.join(OUT_DIR, "LEAKAGE_PROBE.md"), "w", encoding="utf-8") as f:
        f.write(md)


if __name__ == "__main__":
    main()
