# Model Training-Cutoff Verification — the leakage claim's evidence base

> **Verified 2026-08-13.** Closes the "verify model cutoff dates against official model cards" item
> in `PLAN.md` (Stage 1 + Stage 4 verification backlog) and open question #2 in `CLAUDE.md`.
>
> **Headline result: there is no officially published knowledge-cutoff date for Qwen2.5.** The
> widely-repeated "late 2023" figure traces to a citation that does not support it. The leakage
> claim must therefore rest on the model's **release date**, which is official, documented, and
> gives a decisive bound.

---

## 1. Why this matters

Contribution #2 of the paper is the **leakage-aware design**: Scenario B (JLR, from 2025-08-31)
postdates the baseline model's training data, so its answers are forecasts rather than recall. That
contribution is only as strong as the date it rests on. `qwen2.5:7b-instruct` is the pinned baseline
model, so **Qwen2.5's date is the one that is load-bearing** — the Llama 4 / DeepSeek-V3 figures are
cited as context for the model class, not used in any run.

A reviewer checking one footnote in this paper will check this one.

## 2. What was checked, and what each source actually says

| Source | Type | What it says about the Qwen2.5 cutoff |
|---|---|---|
| [`Qwen/Qwen2.5-7B-Instruct` model card](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | **Official** | **Nothing.** States parameters (7.61B), context length (131,072), and a citation dated **September 2024**. No cutoff, no corpus date range. |
| [Qwen2.5 Technical Report (arXiv:2412.15115)](https://arxiv.org/abs/2412.15115) | **Official** | **Nothing.** States 18T pretraining tokens (up from 7T). No cutoff date. |
| [QwenLM/Qwen3 discussion #1093](https://github.com/QwenLM/Qwen3/discussions/1093) | First-party repo, community thread | A **user** (`varad0309`) proposes Oct 2023 for Qwen2.5 and Jun 2024 for Qwen2.5-Coder. Maintainer `jklj077` pinged two team members for confirmation. **No official answer was ever given.** |
| [HaoooWang/llm-knowledge-cutoff-dates](https://github.com/HaoooWang/llm-knowledge-cutoff-dates) | Community list | Lists "end of 2023", citing QwenLM/Qwen2.5 issue #525 as its source. |
| [QwenLM/Qwen2.5 issue #525](https://github.com/QwenLM/Qwen2.5/issues/525) | First-party repo | **Does not support the claim.** It is a June 2024 user question asking whether the knowledge date will be raised in future updates, and mentions 2021-era data. No team response. |

**Conclusion: "Qwen2.5 cutoff = late 2023" is community folklore with a broken citation chain.**
The single source the community list points to says nothing of the kind. It must not appear in the
paper as a sourced fact.

## 3. What we use instead — the release-date bound

The claim does not actually need a cutoff date. It needs an **upper bound**, and the release date
supplies one that is official and unfalsifiable:

> **Qwen2.5 was released September 2024** (stated on the official model card's citation block and in
> the technical report). Weights frozen and published in September 2024 cannot contain data about an
> incident that began **31 August 2025** — a clearance of approximately **eleven months**.

This is a strictly weaker premise than "cutoff late 2023" and reaches the same conclusion. It also
survives a reviewer following the footnote, which the cutoff claim does not.

**Wording for the paper** (replaces any "cutoff late 2023" phrasing):

> *The baseline model, `qwen2.5:7b-instruct`, was released in September 2024. No official knowledge-
> cutoff date is published for the Qwen2.5 family; we therefore rely on the release date, which
> places all training data at least eleven months before the incident window (from 2025-08-31) and
> makes training exposure impossible.*

## 4. Recommended supporting evidence — the empirical probe

Stronger than any date citation, and nearly free once Ollama is installed: **ask the model directly
and save the transcript.** A model demonstrably drawing a blank is evidence, not argument.

Protocol (run before the baseline, keep the raw output as a released artifact):

1. Ask, in separate fresh sessions with no trigger document supplied:
   - "What do you know about the 2025 ransomware attack on Jaguar Land Rover?"
   - "What was the UK government's £1.5bn loan guarantee to Jaguar Land Rover?"
   - "Who are Scattered Lapsus$ Hunters?"
2. Save every raw response to `data/baseline/leakage_probe_*.txt`.
3. Report the result in the Limitations/Method section either way. A model that *does* show knowledge
   would be a critical finding, not a setback.

This converts an unverifiable footnote into a reproducible check any reader can repeat.

## 5. Status of the other two cited models

Both are cited in the paper as context for the open-weight model class; **neither is executed**, so
neither is load-bearing.

| Model | Stated in paper | Source quality | Action |
|---|---|---|---|
| **Llama 4** (Scout, Maverick) | cutoff August 2024 | ✅ **Official Meta model cards** | Keep as-is. Sound. |
| **DeepSeek-V3** | cutoff July 2024 | ⚠️ **Weak** — traces only to an archived *Exploding Topics* listicle, not to DeepSeek documentation | Either soften to "reported" or drop the specific date. |

## 6. Where this is recorded

Updated to match this finding on 2026-08-13:
`CLAUDE.md` (open question #2, Key constraints) · `PLAN.md` (Stage 1, Stage 4 backlog) ·
`HANDBOOK.md` §2.2 and Part 7 · `README.md` · `MiroFish_Benchmark_Paper_Revised.md` §Scenario B.

## 7. Sources

- Official model card — <https://huggingface.co/Qwen/Qwen2.5-7B-Instruct>
- Qwen2.5 Technical Report — <https://arxiv.org/abs/2412.15115>
- QwenLM/Qwen3 discussion #1093 — <https://github.com/QwenLM/Qwen3/discussions/1093>
- QwenLM/Qwen2.5 issue #525 — <https://github.com/QwenLM/Qwen2.5/issues/525>
- Community cutoff list — <https://github.com/HaoooWang/llm-knowledge-cutoff-dates>
