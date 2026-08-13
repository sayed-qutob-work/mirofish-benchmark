# The MiroFish Benchmark — Complete Handbook

> **Who this is for:** the project team, and any new collaborator who joins and knows *nothing*
> about this project or about AI. It assumes **zero** AI background. Every technical term is
> explained in plain words the first time it appears, with the technical name in **bold** so you
> can connect the two.
>
> **How to read it:** Parts 1–2 are background (read once, slowly). Part 3–5 is what our paper
> actually is. Part 6 is the map of every file. **Part 7 is the big new decision (no API keys).**
> Parts 8–9 are what's left to do. Part 10 is the glossary. Part 11 is "your first hour" for a
> new teammate.
>
> **If you only have 10 minutes:** read Part 1, then Part 7, then `TIMELINE.md`.
>
> Last updated: **2026-08-10**. Author: Sayed Qutob (written with Claude Code).

---

## Table of contents

- [Part 1 — The whole project in 60 seconds](#part-1--the-whole-project-in-60-seconds)
- [Part 2 — Background: everything you need to know about AI first](#part-2--background-everything-you-need-to-know-about-ai-first)
- [Part 3 — What our paper actually claims](#part-3--what-our-paper-actually-claims)
- [Part 4 — The design, piece by piece](#part-4--the-design-piece-by-piece)
- [Part 5 — The findings we already have](#part-5--the-findings-we-already-have)
- [Part 6 — Every file in this repo, and what it is](#part-6--every-file-in-this-repo-and-what-it-is)
- [Part 7 — THE BIG DECISION: no API keys (what changes)](#part-7--the-big-decision-no-api-keys-what-changes)
- [Part 8 — What the paper must now say (edit list)](#part-8--what-the-paper-must-now-say-edit-list)
- [Part 9 — What is left to do](#part-9--what-is-left-to-do)
- [Part 10 — Glossary](#part-10--glossary)
- [Part 11 — New teammate: your first hour](#part-11--new-teammate-your-first-hour)

---

# Part 1 — The whole project in 60 seconds

There is a new kind of AI system that tries to **predict how the public will react to a crisis**.
You give it a news document about, say, a cyberattack on a big company. It builds hundreds of
artificial "people" (each with a personality and opinions), puts them on a fake social network, lets
them post and argue with each other for a while, and then reports what happened: *the public got
angry at the company, a fight broke out about whether the government should pay, panic about job
losses spread, and so on.*

**MiroFish** is one such system. It is free and open-source.

**The problem:** nobody has ever checked whether these predictions are any good. There is no test.
No scorecard. And yet companies and governments are already starting to use this kind of output to
make real decisions.

**Our paper builds the missing test.** That's it. That's the whole contribution.

To test any forecaster you need exactly three things, and this entire project is just building those
three things carefully:

| # | Plain words | Technical name | Our file |
|---|---|---|---|
| 1 | A list of specific yes/no predictions, written down **in advance** | the **closed claim taxonomy** | `taxonomies/jlr_claims.md` |
| 2 | A record of what **actually happened** in the real world | the **ground truth** | `taxonomies/jlr_ground_truth.md` |
| 3 | A fair, fixed way to count hits and misses | the **scoring / confusion-matrix metrics** | `taxonomies/extraction_rule.md` |

Our test case is the **Jaguar Land Rover (JLR) ransomware attack of August–November 2025**. It was
chosen for one specific reason: it happened *after* the AI models finished learning, so the AI cannot
have read the ending. Predicting it is a genuine forecast, not memory.

The paper was **already accepted at PCSAI 2026**. What we are doing now is strengthening it into a
journal-quality paper with real data and real numbers behind it.

---

# Part 2 — Background: everything you need to know about AI first

You do not need any of this to *use* the project, but you need it to *defend* the paper. Read it
once.

## 2.1 What a Large Language Model (LLM) actually is

An **LLM** — like ChatGPT, Claude, Llama, or Qwen — is a program that has read an enormous amount of
text (a large fraction of the public internet, books, code) and learned one skill extremely well:
**given some text, predict what text comes next.**

That's genuinely all it does at the bottom. But because "what comes next" requires understanding
grammar, facts, reasoning patterns, and social conventions, doing that prediction well produces
something that looks a lot like thinking. When you ask a question, the model is producing the text
that most plausibly follows your question.

Three consequences matter for us:

1. **It only knows what it read.** If something is not in its training text, it does not know it.
2. **It is random.** The model picks among likely next words with some randomness (controlled by a
   setting called **temperature**). Ask the same question twice, get two different answers. This is
   why our whole design involves running things multiple times.
3. **It will confidently make things up.** Producing plausible text and producing true text are not
   the same job. This is called **hallucination**.

## 2.2 The training cutoff — the hinge of our entire paper

Every LLM was trained on text collected up to a certain date and then frozen. That date is its
**training cutoff** (also called the **knowledge cutoff**).

- Llama 4 → cutoff **August 2024** ✅ *(official Meta model card)*
- DeepSeek-V3 → cutoff **July 2024** ⚠️ *(reported, weakly sourced)*
- Llama 3.1 → cutoff around **December 2023**
- Qwen2.5 → **no official cutoff date exists** ⚠️ — see below

> **⚠️ Verified 2026-08-13 — read this before citing any cutoff date.**
> There is **no officially published knowledge cutoff for Qwen2.5**, the model we actually run. The
> "late 2023" figure everyone repeats traces back to a GitHub issue that says nothing of the kind.
> Neither the official model card nor the technical report states a date.
>
> **So we use the release date instead:** Qwen2.5 was **released September 2024**. Weights published
> in September 2024 cannot contain news from **31 August 2025** — about **eleven months** of
> clearance. That is officially documented, and it proves the same point.
>
> Full evidence chain, the exact wording to use in the paper, and the empirical probe that makes this
> even stronger: **`docs/model_cutoff_verification.md`**.

**Why this is load-bearing.** Imagine we tested MiroFish on WannaCry (the famous 2017 NHS cyberattack).
Every model on earth has read thousands of articles about WannaCry. If the simulation "predicts" that
the NHS was disrupted and the public blamed under-investment — it did not predict anything. It
**remembered**. That is called **data leakage** or **benchmark contamination**, and it invalidates
the result.

So we deliberately chose an event — **JLR, August 2025** — that happened *after* the model existed.
The model genuinely cannot know how it ended. Anything it says about it is a real forecast.

This single choice is one of the paper's main claims to novelty: *we are not aware of prior
social-simulation evaluations that control for training contamination this way.*

## 2.3 What "an agent" means

An **agent** is an LLM wrapped in three extra things:

1. **A persona** — a description that gets prepended to every prompt: *"You are a 34-year-old
   factory worker in Solihull. You are worried about your job. You distrust management."*
2. **A memory** — a store of what this agent has said and seen before, fed back into its prompts.
3. **Actions it can take** — not just "reply with text", but structured choices like *post*,
   *repost*, *like*, *follow*, *do nothing*.

So an agent is not a new kind of AI. It is the same LLM, given an identity, a memory, and a menu of
moves.

## 2.4 What a multi-agent social simulation is

Now make **hundreds** of those agents, each with a different persona. Put them in a program that
imitates a social network — there is a feed, agents can see other agents' posts, they can react.
Then run it in **rounds**: round 1, some agents post; round 2, some agents read what was posted and
react; round 3, and so on.

Nobody scripts what happens. The interesting behaviour comes out of the interaction. That is called
**emergent behaviour** — patterns nobody programmed, like an argument splitting into two camps
(**polarization**), a rumour spreading fast (**a cascade**), or people only hearing from those who
already agree with them (**an echo chamber**).

**The core bet of this whole research area:** if you simulate a crowd instead of asking one AI, you
get better predictions about crowds, because crowd behaviour *is* interaction. Nobody has tested
that bet. Our paper builds the test for it.

## 2.5 What MiroFish is, concretely

MiroFish is a specific open-source implementation of the above. It runs a **five-stage pipeline**.
(We read the actual source code to write this — see `docs/phase1_mirofish_analysis.md`.)

| Stage | What it does | In plain words |
|---|---|---|
| **1. Ingestion + ontology design** | Reads your document, and asks an LLM once to design a *schema* of entity types and relationship types relevant to it. | "What *kinds* of things and relationships exist in this story?" e.g. Company, Worker, Government, *employs*, *attacks*. |
| **2. Knowledge graph construction** | Sends the text in chunks to **Zep Cloud**, a paid hosted service, which extracts the actual entities and relationships and stores them as a graph. | "Find every actual company, person, and place in this text and how they connect." The output is a network diagram of the story. |
| **3. Persona generation** | For each entity in the graph, makes one LLM call to write a personality profile: opinions, influence level, how active they are, what hours they post. | "Turn every named thing into a believable social-media user." |
| **4. Social simulation (OASIS engine)** | Runs the agents on a simulated Reddit and/or Twitter for many rounds. **This is where nearly all the cost is.** | The actual crowd. Each active agent, each round, makes one LLM call to decide what to do. |
| **5. Report generation (ReportAgent)** | A separate agent reads the simulation and writes a tidy prediction report. | "Summarise what the crowd did." |

Two things about MiroFish you must remember:

- **It needs two paid services, not one.** An **LLM API key** (for stages 1, 3, 4, 5) *and* a
  **Zep Cloud** account (stage 2 + agent memory). Zep runs its own AI on its own servers and bills
  separately. This is the reason we cannot just "run it for free". (See Part 7.)
- **It has no random seed.** A **seed** is a number that makes a random process repeatable. MiroFish
  never sets one, and its temperatures are non-zero. So **the same input does not give the same
  output twice**. This is the single biggest reproducibility problem we found — and it is also
  exactly why our design measures **consistency** by running it several times.

## 2.6 What a benchmark is

A **benchmark** is a standard test that different systems can take, so their scores are comparable.
"This model gets 71% on MMLU" only means something because MMLU is a fixed set of questions with
fixed answers and a fixed scoring rule.

For social simulation, no such thing existed. Building it is our paper.

A benchmark needs four parts. Ours are:

| Part | Ours |
|---|---|
| A fixed set of tasks | 2 scenarios (JLR 2025, perturbed WannaCry 2017) |
| A fixed question set | 41 pre-registered yes/no claims |
| A fixed correct answer | ground truth coded from GDELT + Reddit + official statements |
| A fixed scoring rule | the extraction rule + confusion-matrix metrics |

## 2.7 Ground truth

**Ground truth** = what actually happened, established independently of the system being tested.

Ours comes from three free, public sources:

- **GDELT** — a free global database that monitors world news, records how many articles mention a
  topic each day and what the average emotional **tone** of those articles is. This gives us the
  media side. (Package: `gdeltdoc`; our script: `scripts/gdelt_pipeline.py`.)
- **Reddit archives** — bulk downloads of Reddit comments (free, from Academic Torrents / Arctic
  Shift). This gives us public discussion. We hand-read and label a sample.
- **Documented statements** — dated official press releases, union statements, MP quotes,
  government announcements, each backed by ≥2 reputable sources.

**Explicitly not included:** opinion polls (none exist for this) and Twitter/X (its API has had no
free research tier since Feb 2026). We state both as limitations rather than pretending otherwise.

## 2.8 Confusion matrix, precision, recall, F1, accuracy — with a worked example

This is the mathematical heart of the scoring. It is much simpler than it sounds.

For every claim, two labels exist: what the **system predicted** (Yes/No) and what **actually
happened** (Yes/No). Every claim therefore falls into one of four boxes — the **confusion matrix**:

|  | **Reality: Yes** | **Reality: No** |
|---|---|---|
| **System said Yes** | **TP** — true positive (correctly predicted) | **FP** — false positive (false alarm) |
| **System said No** | **FN** — false negative (missed it) | **TN** — true negative (correctly ruled out) |

From these four counts:

- **Precision** = TP ÷ (TP + FP) — *"When it said something would happen, how often was it right?"*
- **Recall** = TP ÷ (TP + FN) — *"Of the things that actually happened, how many did it catch?"*
- **F1** = the harmonic mean of the two = 2·P·R ÷ (P+R) — *one number balancing both.*
- **Accuracy** = (TP + TN) ÷ all — *"Overall, how many of the 41 did it get right?"*

**Worked example.** Suppose of our 41 claims, 21 are actually TRUE and 20 actually FALSE. A system
predicts "Yes" on 15 claims, of which 12 are genuinely TRUE.

- TP = 12, FP = 3, FN = 21 − 12 = 9, TN = 20 − 3 = 17
- Precision = 12/15 = **0.80**
- Recall = 12/21 = **0.571**
- F1 = 2(0.80)(0.571)/(0.80+0.571) = **0.667**
- Accuracy = (12+17)/41 = **0.707**

**Why precision and recall are both needed.** A system that predicts "Yes" to everything gets recall
1.0 and looks perfect on recall alone — but its precision collapses. A system that predicts "Yes"
only once, safely, gets precision 1.0 but terrible recall. F1 stops both games.

## 2.9 Why the list must be CLOSED (the true-negative problem)

This is the single cleverest part of our framework and the part a reviewer will check hardest.

Notice that the table above has a **TN** box. To count true negatives, you must know **what the
system could have predicted but correctly didn't**. If the system can say anything at all, the space
of "things it correctly didn't say" is infinite. TN is undefined. Accuracy is undefined. And
precision becomes gameable: *predict less, look better.*

**Solution:** fix the list of candidate outcomes **before** anything runs. Our 41 claims are the
entire universe of possible predictions. Every system must answer all 41. Now TN is a real,
countable number, and all four metrics become mathematically valid.

**A crucial design consequence:** the list must deliberately contain claims we expect to be **FALSE**,
not only claims we expect to be true. Otherwise there is no true-negative space to populate. In our
taxonomy, claims like **A6, B6, E4, E5, E6, F4** exist specifically for this. We call them
**true-negative fillers**. A system earns credit for correctly *rejecting* them.

**The other necessary rule — silence → "No".** If a system never mentions a claim, we label it
**No**. This is applied identically to every system. Without this rule, systems would have
"missing" answers and the matrix math breaks.

## 2.10 Pre-registration

**Pre-registration** means writing down your questions and your analysis method *before* you look at
the answers, so you cannot (even unconsciously) shape the questions to flatter your result.

We do this literally, at the file level:

- `taxonomies/jlr_claims.md` holds the **questions only** — it is deliberately **outcome-free**.
- `taxonomies/jlr_ground_truth.md` holds the **answers**, in a separate file.

Do not paste answers into the questions file. That separation *is* the pre-registration claim.

`jlr_claims.md` also carries a **Freeze gate**: a checklist that must be fully ticked before we are
allowed to call the taxonomy "frozen/pre-registered". Until then it is a draft.

## 2.11 Inter-coder reliability (kappa / alpha)

When humans read Reddit comments and label them ("is this person blaming JLR?"), the labels are
judgement calls. A reviewer will ask: *is this just your opinion?*

The standard answer: two people label the **same** subset **independently** (without discussing the
items first), and you report a statistic measuring how much they agree beyond what chance alone would
produce.

- **Cohen's kappa (κ)** — for single-value categories (e.g. sentiment = one of five values).
- **Krippendorff's alpha (α)** — more general; we use it for our multi-flag axes.

Rules of thumb: κ ≥ 0.61 is "substantial", ≥ 0.81 is "almost perfect". Our codebook proposes a
target of **≥ 0.67**.

If agreement is low, the fix is not to argue — it is to **improve the definitions in the codebook**
and re-code. That is why we run a **30-comment pilot first**.

## 2.12 The baseline — and why it decides whether the paper is interesting

A **baseline** is the cheap, boring alternative you compare against. Ours: **take one ordinary LLM,
give it the exact same starting document and the exact same 41 questions, and ask it to answer them
directly.** No agents, no simulation, no graph, no Zep, seconds instead of hours, pennies instead of
dollars.

If the giant multi-agent simulation cannot beat that, then the multi-agent approach does not earn
its cost — **and that is a genuinely valuable, publishable finding.** We committed in advance to
reporting either outcome. That commitment is what makes the comparison honest.

## 2.13 Discriminating power — can the test even tell the systems apart?

One more subtlety, and it produced our most important finding so far.

Suppose all 41 questions were guessable from the starting briefing by simple common sense
("*a company was hacked → will the media cover it a lot?* Obviously yes"). Then a cheap LLM and a
perfect simulation would score identically, and the benchmark would measure **nothing**.

So a benchmark needs claims that are:

1. **Hard to guess** from the trigger document alone, **AND**
2. **Actually answerable** by the system under test.

Only the **intersection** counts. We checked all 41 claims on both axes — that's
`taxonomies/discrimination_check.md`, and Part 5 reports what it found.

---

# Part 3 — What our paper actually claims

Paper file: `MiroFish_Benchmark_Paper_Revised.md`.
Title: *From Single Models to Synthetic Societies: A Benchmark Framework for Multi-Agent Social
Simulation in National Cyber Crisis Forecasting — A Case Study of MiroFish.*
Authors: Oula Mardawi · Sayed Qutob · Gaith Salameh (An-Najah National University).

## 3.1 The two research questions

1. **How can you rigorously evaluate** an LLM multi-agent social simulation, given that it produces
   emergent distributions rather than a single answer?
2. **Does multi-agent simulation actually forecast public reaction better** than one directly-prompted
   model, when both are scored on the identical closed claim set?

Plus a secondary question: how do configuration choices (agent count, persona strategy, model choice)
affect the scores?

## 3.2 The five evaluation dimensions

| Dimension                      | Plain words                                                           | How measured                                                                                           |
| ------------------------------ | --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| **Prediction accuracy**        | Did it get the outcomes right?                                        | Confusion matrix on the 41 claims → P/R/F1/accuracy                                                    |
| **Agent behaviour realism**    | Do the simulated posts look human?                                    | Blinded judges try to tell simulated posts from real ones; the judges' confusion matrix *is* the score |
| **Emergent behaviour quality** | Did the right *phenomena* appear (echo chambers, cascades, factions)? | Checklist coded present/absent in both simulation and reality                                          |
| **Consistency**                | Does it say the same thing if you run it again?                       | Multiple seeds; each run scored against the cross-run majority; agreement coefficients                 |
| **Efficiency / scalability**   | What does a forecast cost?                                            | LLM calls, tokens, money, wall-clock, as a function of agent count → cost-quality curves               |

**Important (and this is the honest state of things as of Aug 2026):** dimensions 2, 3, and 4 all
require actually running MiroFish. Without API keys we cannot run it. See Part 7 for exactly what
survives and what becomes "specified but not executed".

## 3.3 The scope boundary — say this out loud in every talk

**MiroFish does not model attackers, defenders, or how a hack technically unfolds.** It models how a
*population reacts to information* about a crisis.

So our benchmark targets the **societal / informational dimension** of cyber crises: sentiment,
panic, trust erosion, misinformation, faction formation, polarised policy debate.

We are not claiming to forecast intrusions. Getting this boundary wrong in a presentation is the
fastest way to lose a reviewer's trust.

## 3.4 The four contributions

1. The **first formal five-dimension benchmark framework** for this system class.
2. A **leakage-aware two-scenario design** that separates forecasting from memorisation.
3. A **released, reusable artifact**: trigger documents + claim taxonomies + human-coded ground truth
   with reliability statistics, built entirely from open data.
4. **An executed comparison** between simulation-based forecasting and single-model prompting.

⚠️ **Contribution 4 must be rewritten** under the no-keys route. See Part 8.

---

# Part 4 — The design, piece by piece

For each piece: what it is, why it exists, which file, current status.

## 4.1 The two-scenario, leakage-aware design

|               | **Scenario A**                                                                                                                   | **Scenario B**                             |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| Event         | WannaCry, 2017                                                                                                                   | **Jaguar Land Rover ransomware, Aug 2025** |
| Purpose       | Validate that the *method* works                                                                                                 | A **genuine forecasting test**             |
| Contamination | Fully memorised by every model                                                                                                   | Post-cutoff → cannot be memorised          |
| Trick used    | Run **counterfactually perturbed** versions (change victim, country, sector, dates) to see if the system reasons or regurgitates | none needed                                |
| Status        | **Not built.** Deliberately deprioritised.                                                                                       | **The real work.** ~90% of the project.    |

> **Practical note:** if time runs short, Scenario A is the first thing to cut. The paper can specify
> it as designed-and-ready without executing it. That is already the plan (Part 9).

## 4.2 The claim taxonomy — 41 yes/no claims

**File:** `taxonomies/jlr_claims.md` (DRAFT v0.2/v0.3, **not yet frozen**).

Timeline bands (T0 = incident onset, 31 Aug / 1 Sep 2025):

| Band     | Days  | Calendar        |
| -------- | ----- | --------------- |
| **B1**   | 0–7   | Sep 1–7         |
| **B2**   | 8–21  | Sep 8–21        |
| **B3**   | 22–42 | Sep 22 – Oct 12 |
| **B4**   | 43–90 | Oct 13 – Nov 30 |
| **Ball** | 0–90  | Sep 1 – Nov 30  |

The eight categories:

| Cat   | Count | What it asks                                                                                   | Source             |
| ----- | ----- | ---------------------------------------------------------------------------------------------- | ------------------ |
| **A** | 6     | Media cascade — how much coverage, how negative, when it peaked                                | GDELT              |
| **B** | 6     | Public opinion direction — who did people blame, sympathise with                               | Reddit             |
| **C** | 4     | Polarization — did a pro/anti-bailout split form, on which frames                              | Reddit             |
| **D** | 6     | Cascade / panic / misinformation — rumours, ransom speculation, job-loss fear, viral falsehood | Reddit             |
| **E** | 7     | Stakeholder responses — government money, Unite, MPs, JLR statements                           | Statements         |
| **F** | 4     | Magnitude — billion-pound damage, shutdown length, policy debate                               | GDELT + statements |
| **G** | 3     | Timing — when discussion peaked, when intervention came, when production restarted             | Both               |
| **H** | 5     | **Emergent / dynamic** — how opinion *changed over time*                                       | Reddit             |

**Category H is the most important category in the paper.** These are the claims a single-shot LLM
cannot easily guess, because they require modelling *evolution*, not just plausibility:

- **H1** — the dominant frame **shifts** from "IT failure" (B1) to "economy/jobs" (B3)
- **H2** — discussion **persists** into B4 instead of collapsing
- **H3** — a **second-order backlash** to the bailout forms (anti-support share *rises* B3→B4)
- **H4** — sentiment toward the **government** is more favourable than toward **JLR**
- **H5** — **worker-sympathy overtakes JLR-blame** over time (a crossover)

Each claim has: an ID, exact text, a band, and a **coding rule** — a numeric threshold so that two
people resolve it identically. Examples of thresholds used throughout:

- **"dominant / majority"** = the named category is the plurality **and** ≥ 35% of on-topic comments
- **"a significant strand"** = ≥ 15% of on-topic comments
- **"polarized"** = both opposing camps each ≥ 15%
- **shift claims** = a stated percentage-point change between bands

## 4.3 The trigger corpus — the input every system gets

**File:** `taxonomies/jlr_trigger_corpus.md` (v0.1.1, drafted + self-verified; needs URL pinning).

This is the **only** information any system is allowed to have before forecasting. It has two hard,
opposing requirements:

1. **Outcome-free** — confined to the first week (31 Aug – 7 Sep 2025). If it contained the ending,
   "forecasting" would be copying.
2. **Entity-rich** — MiroFish builds its agents from entities *in this document*. A one-line summary
   would produce a degenerate simulation with three agents.

Resolving that tension took a session of work. The result: a short briefing built only from
first-week facts, which nonetheless names **all 9 stakeholder classes** the taxonomy reasons about
(JLR, Tata, attackers, workers, suppliers, West Midlands, government, unions, public/media).

**The verified boundary** — what is inside vs outside:

| ✅ Allowed (≤ 7 Sep)                                                      | ⛔ Excluded (it's an answer, not an input)                   |
| ------------------------------------------------------------------------ | ----------------------------------------------------------- |
| 31 Aug attack detected; 1 Sep production paused                          | 17 Sep — Unite advises Universal Credit; MP "digital siege" |
| 2 Sep — Solihull, Halewood, Slovakia, India, Brazil hit; staff sent home | 19 Sep — DBT + SMMT joint statement                         |
| 3 Sep — "Scattered Lapsus$ Hunters" / "Rey" claim responsibility         | 22–23 Sep — £50m/week figure; restart slips                 |
| JLR's holding line; scope/ransom/restart all unknown                     | late Sep — ~£1.5bn government loan guarantee                |
|                                                                          | 22 Oct — ~£1.9bn CMC damage estimate                        |
|                                                                          | 7 Nov — Bank of England cites it as a GDP drag              |

> **A verification story worth remembering.** The draft included the attacker's identity. A review
> caught that two sources disagreed on the date (3 Sep vs 22 Sep). If it was 22 Sep, including it
> would have been leakage. We found a **dated BBC article from 3 Sep 2025** naming the group — so it
> is genuinely first-week information. Wikipedia's 22 Sep entry is a *later escalation*, a different
> event. **Lesson: verify the date before trusting a fact.**

**Side effect:** because the attacker's name is in the trigger, claim **D5** ("attacker identity
widely discussed") became easy for *both* systems — it lost its discriminating power. We recorded
that honestly rather than hiding it.

## <mark> 4.4 Ground truth — three sources </mark>

### (a) GDELT — the media side ✅ mostly done

`scripts/gdelt_pipeline.py` pulls two series over 122 days:

- **`broad`** = query `"Jaguar Land Rover"`
- **`cyber`** = `"Jaguar Land Rover"` + cyber terms

For each: daily article volume and daily mean **tone** (negative = adverse). URLs deduplicated.

**Baseline definition (important methodological choice):** "a normal day" = the **median** daily
volume over 1–28 Aug 2025 — *not the mean*. See Part 5, finding 3.

### (b) Reddit — the public-discussion side 🟡 the biggest remaining job

**Codebook:** `taxonomies/reddit_codebook.md` (v0.1). The shared definitions Sayed and Gaith use so
their labels match.

It is **multi-axis** — one comment gets labels on several independent axes at once, because a
comment can simultaneously be *critical of JLR*, *about supply-chain impact*, and *blaming the
attackers*:

| Axis | What it captures | Feeds claims |
|---|---|---|
| **A0** | On-topic gate (yes / skip) | the denominator for everything |
| **A1** | Primary topic / frame — one of `cyber-failure`, `economic-jobs-supplychain`, `national-cyber-resilience`, `political-bailout`, `other` | D1, H1, B5 |
| **A2** | Sentiment toward JLR (5-point −2…+2) | B1, B6, H4, H5 |
| **A3** | Sentiment toward the UK government (5-point) | H4 |
| **A4** | Blame targets (multi-flag) | B3, B4, C4, H5 |
| **A5** | Sympathy targets (multi-flag) | B2, H5 |
| **A6** | Bailout stance (pro / anti / none) + sub-frames | C1, C2, C3, H3 |
| **A7** | Content flags — speculation, misinformation, job-loss fear, etc. | D2–D6, B5 |

Plus standing edge-case rules every coder applies: **sarcasm** → code the intended meaning;
**quoting someone else's view** → code the commenter's own stance, not the quoted one; **mixed
sentiment** → code the dominant direction; **when unsure between a label and "none", choose "none"**.

**Reliability protocol:** 30-comment pilot → revise the codebook to v0.2 → split the full coding →
15–20% double-coded overlap → compute κ/α → Dr. Oula adjudicates disagreements.

### (c) Documented statements — the institutional side ⬜ not started

For categories E, F, G2, G3: dated official press releases, union statements, parliamentary records,
government announcements. Rule: TRUE only if a documented instance exists inside the claim's band,
backed by an official release + ≥2 reputable news sources.

This is straightforward web research with careful citation. ~13 claims.

## 4.5 The extraction rule — turning outputs into labels

**File:** `taxonomies/extraction_rule.md` (v0.1.1).

The fixed recipe that converts each *system's* output into a Yes/No per claim, applied **identically**
to every system, and frozen **before** any run so labels cannot be nudged after seeing results.

Core principles:

1. **One binary per claim.** No "maybe", no partial credit — the matrix math requires it.
2. **Silence or hedging → No**, symmetrically for every system. "Possibly" = No.
3. **Same input to every system**, verbatim, no extra information in either wrapper.
4. **Deterministic** — two people extracting from the same output must get the same label.
5. **For MiroFish, read the simulation database, not the prose report.** The report is a *second
   LLM's summary*; scoring it would measure the summariser's framing, not the crowd's behaviour.
6. **Extractors are blind across the wall** — whoever labels system output never looks at the ground
   truth, and vice versa.
7. **Multi-seed aggregation** — run m seeds, majority vote per claim, ties → No; keep the per-seed
   labels because their spread *is* the consistency measurement.

**A hard constraint this document uncovered** (and it turned out to matter enormously — see Part 5):
MiroFish's default horizon is `R = total_simulation_hours × 60 ÷ minutes_per_round` = 72h/60min =
**72 rounds = 72 simulated hours ≈ 3 days**. But our claims span **90 days**. A default run
physically cannot populate B2–B4; every one of those claims would come back "No by silence."

## 4.6 The discrimination check

**File:** `taxonomies/discrimination_check.md` (v0.1). All 41 claims rated on two axes:

- **G = guessability** from the trigger alone — with a strict **hindsight-bias guardrail**: we
  already know what really happened, and none of that was allowed to enter the rating. The question
  is *"how predictable was this at the time?"*, not *"what turned out to be true?"*
- **M = MiroFish addressability** — can MiroFish actually resolve it, given the extraction rule?

A claim discriminates **only at the intersection**: hard-to-guess **AND** in-scope. See Part 5,
finding 1, for the result.

## 4.7 Putting it all together — the scoring pipeline

```
                  trigger corpus (§3, identical to all)
                            │
            ┌───────────────┴───────────────┐
            ▼                               ▼
      MiroFish run(s)              single-model baseline
            │                               │
   simulation DB (posts)            structured Yes/No output
            │                               │
            └────── extraction_rule.md ─────┘
                            │
                   41 predicted labels each
                            │
      GDELT + Reddit + statements ──► 41 ground-truth labels
                            │
                            ▼
              confusion matrix per system
                            ▼
          precision · recall · F1 · accuracy
```

---

# Part 5 — The findings we already have

These are real results. They belong in the paper, and some of them are the most interesting things
we have.

### Finding 1 — The benchmark's power to separate systems hinges on one configuration setting

The discrimination check found ~**8 strong + 6 moderate** discriminating claims — real headroom for
the benchmark to tell a simulation apart from a cheap LLM. **But only under a band-covering run.**

| Run configuration | Discriminating claims in scope |
|---|---|
| **Default** (72 rounds ≈ 3 days, B1 only) | ~**0 strong**, 0–1 moderate → the benchmark is near-degenerate |
| **Coarse** (~1 round = 1 day, R≈90, covers all bands) | **8 strong + 6 moderate = 14** → clear headroom |

Seven of the eight strong discriminators live in bands B2–B4. Under the default horizon they simply
do not exist.

**So the horizon setting is not a budget tweak — it decides whether the test works at all.** This is
a genuine methodological contribution: *evaluating a simulation requires configuring its time
horizon to match the claim horizon, or the evaluation measures nothing.* Any future group
benchmarking a simulation hits this. Write it up.

Two honest caveats we recorded rather than glossing over:
- Coarsening is **not automatically cheaper**. Cost scales with `P·R·a` where `a` = *active* agents
  per round. Stretching each round to a full day removes the day/night throttle, so `a` rises toward
  `N`. Net cost is **unknown until measured**.
- Coarsening is also a **validity** trade: removing the daily rhythm may blur the very
  opinion-evolution signal the H-claims exist to reward.

### Finding 2 — The strong discriminators are H1–H5, G1, D2, D6 — and C was overclaimed

The original taxonomy assumed the bailout-polarization claims (**category C**) were among our
cleverest. Rating them honestly showed they're **fairly predictable**: "a big foreign-owned employer
gets hit → expect a bailout-vs-corporate-welfare argument" is a standard storyline, and we *name*
Tata in the trigger, handing C2 to the baseline.

**Corrected set:**
- **Strong (8):** H1, H2, H3, H4, H5, G1, D2, D6
- **Moderate (6):** B2, B3, B5, C4, D1, D3
- **Out:** D5 (attacker identity is in the trigger)
- **Downgraded:** C1–C3 — **H3 carries the polarization load**, not C
- **Promoted:** G1 (peak-discussion timing) was not originally flagged but is genuinely strong

Reporting a correction against our own earlier assumption is what gives the check credibility.

### Finding 3 — Use the median, not the mean, for the media baseline

Our first calculation of "a normal news day" used the **mean** of August daily article counts. But
August contained routine automotive-news spikes (Aug 1 = 49, Aug 5 = 65 — model launches, sales
figures) that dragged the mean up to 15.2/day. That inflated baseline pushed claim A1
("coverage spikes ≥ 5×") to **4.94× — a false negative right at the boundary**.

The **median** (10/day) ignores those outliers and gives a clean **7.5×** spike.

Small fix, real consequence: it flipped a claim's label. A reviewer would have found it.

### Finding 4 — The media-side ground truth is resolved: 5 TRUE / 1 FALSE

| Claim | Label | Evidence |
|---|---|---|
| A1 — coverage spikes ≥5× in week 1 | **TRUE** | peak 75 on 2 Sep = 7.5× the median baseline of 10 |
| A2 — the overall peak comes *after* week 1 | **TRUE** | peak 161 on 6 Oct |
| A3 — cyber-series tone is net-adverse (< −1.0) | **TRUE** | mean tone −2.04 |
| A4 — worst cyber-series tone falls in B4 | **TRUE** | −7.97 on 21 Oct (the economic-impact trough) |
| A5 — worst broad-series tone falls in B1 | **TRUE** | −4.78 on 3 Sep |
| A6 — coverage returns to near-baseline within 4 weeks | **FALSE** | stayed above 2× baseline all through 8–28 Sep |

A6 is a designed true-negative filler, and it correctly resolved FALSE. The instrument works.

### Finding 5 — Two errors in our own paper, found by reading MiroFish's source code

1. **Attribution bug.** The paper says ingestion uses "a two-pass LLM process [3]", citing
   `amadad/mirofish`. That is a *different repository*. In the system we actually benchmark
   (`666ghj/MiroFish`), MiroFish's own LLM makes **one** call — to design the ontology — and the
   actual entity extraction is **delegated to Zep Cloud**, server-side. **Fix required.**
2. **Capability inflation.** The paper says "23 social action types". That is an *OASIS engine*
   capability. MiroFish enables a **subset: 13 Reddit actions / 6 Twitter actions**. **Fix required.**

Also confirmed correct: the ReACT ReportAgent claim, verified in `report_agent.py`.

### Finding 6 — The cost model

```
L_total ≈ 1                    (ontology design)
        + [2 + ⌈N/15⌉]         (simulation config)
        + N                    (persona generation, 1 call each)
        + P · R · a            (the simulation)   ← dominant term
        + [1 + S·k]            (report; k ≈ 4–6 calls per section)
        + interviews
```

where N = agents, P = platforms, R = rounds, a = **active** agents per round, S = report sections.

**The key insight:** cost scales with `P·R·a`, **not** `N·R`. OASIS activates only a subset of
agents each round via a time-of-day model, so `a` stays well below `N`. Anyone budgeting
"agents × rounds" will be badly wrong.

Worked examples (default config, both platforms, R=72):
- **N = 30** → ≈ **555 LLM calls** ≈ 1.1–1.7M tokens per run
- **N = 100** → ≈ **1,725 LLM calls** ≈ 3.5–5M tokens per run

...**per run**, before multiplying by seeds and scenarios. Plus a separate, opaque Zep bill.

### Finding 7 — MiroFish is not reproducible as shipped

No random seed is set anywhere, and temperatures are non-zero throughout (ontology 0.3, persona 0.7,
report 0.3/0.5). **Identical inputs do not reproduce identical runs.**

This is a legitimate criticism of the system under test, it *forces* our multi-seed design, and it
is itself the signal our consistency dimension measures. Other reproducibility risks recorded:
Zep is a proprietary hosted black box that can silently drift; inputs are truncated at 50,000
characters; and the ReACT report is a narrative synthesis, not raw behaviour.

---

# Part 6 — Every file in this repo, and what it is

### Read-me-first / tracking

| File | What it is |
|---|---|
| **`HANDBOOK.md`** | **This file.** The complete explainer. |
| **`TIMELINE.md`** | How much time is left and the day-by-day plan to submission. |
| `CLAUDE.md` | Project guide loaded automatically at the start of every Claude Code session. Stable *what/why* + a short current-status block. Keep it tight. |
| `PLAN.md` | The forward plan — checkboxes of tasks to execute. |
| `STATUS_LOG.md` | Full technical history, one dated entry per working session, newest first. Not auto-loaded, so it can grow without bound. |
| `JOURNEY.md` | The plain-language story for the team, session by session. |
| `README.md` | The GitHub landing page. |

### The paper and its inputs

| File | What it is |
|---|---|
| `MiroFish_Benchmark_Paper_Revised.md` | **The current paper draft.** |
| `Methodology_Step_by_Step.md` | The plain-language 8-step working plan. |
| `Briefing_for_Dr_Oula.md` | The briefing/ask sent to the supervisor. |
| `Claude-Rigorous_review_...md` | The Fable 5 methodology review transcript that produced the current design. |
| `compass_artifact_*.md` | The feasibility assessment that confirmed JLR + the data sources. |

### The benchmark instruments (`taxonomies/`)

| File | What it is | Status |
|---|---|---|
| `jlr_claims.md` | **The 41 pre-registered claims.** Outcome-free by design. | DRAFT — Freeze gate not fully cleared |
| `jlr_ground_truth.md` | The **answers**, kept in a separate file. | A1–A6 resolved; the rest pending |
| `jlr_trigger_corpus.md` | The input document fed to every system. | Drafted + verified; needs URL pinning |
| `reddit_codebook.md` | The shared labelling rules for Reddit coding. | v0.1; needs a 30-comment pilot → v0.2 |
| `extraction_rule.md` | Output → Yes/No label, identically for every system. | v0.1.1; open decisions |
| `discrimination_check.md` | Can the instrument separate systems at all? | ✅ done |

### Analysis and data

| Path | What it is |
|---|---|
| `docs/phase1_mirofish_analysis.md` | Source-code trace of MiroFish: 5-stage anatomy, cost model, reproducibility risks. |
| `scripts/gdelt_pipeline.py` | The GDELT puller (`gdeltdoc`, request spacing, 429 backoff, CSV caching). |
| `data/gdelt/*.csv` | Pulled volume + tone timelines, deduplicated article samples. |
| `data/gdelt/FINDINGS_gdeltdoc.md` | The JLR media-cascade result. |
| `vendor/mirofish/` | The MiroFish source, shallow-cloned and **pinned** to commit `96096ea0` (2026-05-24), AGPL-3.0. |
| `_archive/gdelt_probe_legacy/` | The superseded session-1 stdlib-only probe. Kept for provenance. |

---

# Part 7 — THE BIG DECISION: no API keys (what changes)

**Decision, 2026-08-10: we proceed with no paid API keys and no MiroFish execution.**

The keys never arrived. The deadline is now ~10 days away. Waiting is no longer a strategy, and the
project was deliberately architected so that this exact situation is survivable.

## 7.1 What each option would have cost, and why we're not taking it

| Option | Verdict |
|---|---|
| Keep waiting for the API keys | ⛔ No time. The request has been outstanding since mid-June. |
| Pay ourselves | ⛔ Not viable, and Zep's billing is opaque — you cannot bound the spend in advance. |
| Free frontier API tiers (Gemini, Groq, etc.) | ⛔ **Fatal design flaw:** every current free-tier frontier model has a training cutoff *after* Aug 2025. It has read about the JLR attack. Using one destroys the leakage-safe design, which is the paper's second contribution. Free is not free if it invalidates your method. |
| **Run a small open-weight model locally** | ✅ **This is the route.** |

## 7.2 The chosen route: a local model for the single-model baseline

**Install [Ollama](https://ollama.com) and run `qwen2.5:7b-instruct` on the project machine.**

Why this specific choice is not a compromise but arguably *better*:

| Requirement | How local Qwen2.5 satisfies it |
|---|---|
| Zero cost, no API key | Runs entirely offline. |
| **Leakage-safe** | Qwen2.5 was **released September 2024** — ~11 months before the incident (31 Aug 2025), so it **cannot** know how JLR ended. ⚠️ Cite the *release date*, not a cutoff: no official Qwen2.5 cutoff date exists (verified 2026-08-13 — `docs/model_cutoff_verification.md`). |
| Consistent with the paper | Qwen2.5 is **already named in the paper** as one of the open-weight models this class of system runs on. |
| Reproducible for other researchers | Anyone can download the same model weights and reproduce our baseline exactly. A hosted API can silently change under you; a downloaded model cannot. |
| Runs on consumer hardware | Target machine: quad-core i7, 16 GB RAM, 4 GB VRAM. A 7B model at 4-bit quantisation (~4.7 GB) runs, partly on CPU. Expect a few tokens/second. |

**Is that fast enough?** Yes, easily — the workload is tiny. 41 claims × 5 samples = 205 short
generations, each ~60 output tokens. Estimated **1.5–2 hours total**, and it can run unattended.
If it feels slow, fall back to `qwen2.5:3b-instruct` and say so in the paper.

**Turn the constraint into a stated design choice, not an apology.** In the paper:

> *The baseline uses an open-weight model executed locally, chosen so that (i) its training cutoff
> provably predates the scenario, eliminating contamination, and (ii) the baseline is exactly
> reproducible by any group without API access or budget — consistent with this work's aim of
> demonstrating that meaningful AI-systems research is possible without high-compute infrastructure.*

That last clause is **already in the paper's Impact section**. We are now living it. That is a
strength to lean on, not a weakness to hide.

## 7.3 What we lose, stated plainly

MiroFish itself cannot run. It needs an LLM endpoint **and** Zep Cloud (a hosted proprietary
service — there is no offline substitute in this codebase). Even if we pointed its LLM calls at
local Ollama, a single N=30 run is ~555 calls with large prompts; on this hardware that is many
hours per run, times multiple seeds, times two platforms — while a paper is being written in 10 days.

**Consequence for the five dimensions:**

| Dimension | Status under the no-keys route |
|---|---|
| **Prediction accuracy** | ✅ **Executed** — on the local single-model baseline, against fully coded ground truth. A real empirical result. |
| **Efficiency / scalability** | ✅ **Reported analytically** — the Phase-1 cost model with worked examples. No run required. |
| **Agent behaviour realism** | ⬜ Specified, not executed (needs simulated posts). |
| **Emergent behaviour quality** | ⬜ Specified, not executed. |
| **Consistency** | 🟡 Specified for MiroFish; we *can* report run-to-run variance of the **baseline** across its 5 samples, which is a partial demonstration of the instrument. |

**The paper remains a strong contribution.** Three of its four contributions — the framework, the
leakage-aware design, and the released artifact — never needed a MiroFish run. The fourth must be
honestly rewritten (Part 8).

## 7.4 Optional stretch goal — only if everything else is finished

If the paper is done and time remains: sign up for Zep Cloud's free tier, point MiroFish's LLM
config at local Ollama, and attempt one **minimal smoke run** (small N, single platform, few rounds)
purely to demonstrate the pipeline executes end-to-end.

**Label it honestly as a feasibility demonstration, not a benchmark result.** A run at N=5 for
3 rounds produces no valid scores. Do not let it creep into the results table.

---

# Part 8 — What the paper must now say (edit list)

These edits are required. Work through them in order.

### Must-fix — factual corrections (from Finding 5)

1. **§Phase 1, ingestion sentence.** Replace *"document ingestion and entity extraction via a
   two-pass LLM process [3]"* with *"ontology-guided extraction, with entity and relationship
   instance extraction delegated to Zep Cloud"*. Re-attribute or drop reference [3] there.
2. **§Phase 1, action types.** "23 social action types" is an OASIS capability. State that MiroFish
   enables a subset: **13 Reddit / 6 Twitter** actions.

### Must-fix — scope honesty (from Part 7)

3. **Abstract.** Remove the implication that the multi-agent-vs-single-model comparison was executed
   on both arms. New wording: the framework is specified in full; the **single-model arm is executed**;
   the multi-agent arm is fully specified, cost-modelled, and left as demonstrated-ready execution.
4. **Contribution 4.** Rewrite from *"an executed comparison between simulation-based forecasting and
   direct single-model prompting"* to something like: *"an executed single-model baseline on the
   full instrument, establishing the reference point against which multi-agent systems must be
   compared, together with a complete cost model of the multi-agent arm."*
5. **§Phase 4, Prioritization.** Update to state that MiroFish execution was **blocked on resource
   access**, and that the framework was deliberately staged so that the corpus, taxonomy, ground
   truth, and baseline complete without it. Cite the cost model as the reason (LLM key + separate
   opaque Zep billing).
6. **Add an explicit Limitations section** if there isn't one. It must list: (a) MiroFish not
   executed; (b) Twitter/X excluded — no free research tier since Feb 2026; (c) Reddit sample size
   and subreddit selection; (d) baseline uses a small open-weight model, so it is a *floor*, not a
   ceiling, on single-model performance; (e) Scenario A specified but not executed; (f) GDELT tone
   is an automated measure, spot-checked but not fully hand-validated.

### Should-add — the new results (from Part 5)

7. **A results section** with: the confusion matrix and P/R/F1/accuracy for the baseline; a
   per-category breakdown (especially: how the baseline performs on the 8 strong discriminators
   versus the guessable claims — this is the interesting number); the inter-coder reliability
   statistic; and the final TRUE/FALSE balance of the 41 claims.
8. **Promote Finding 1 into a named methodological contribution.** *"Horizon–claim alignment: a
   simulation's time horizon must cover the claim bands, or the evaluation is degenerate."* We
   quantified it (8+6 discriminators → ~0). This is novel, generalisable, and costs nothing to
   include. It may be the most reusable thing in the paper.
9. **Report the discrimination check as a validation of the instrument**, including the honest
   self-correction on category C. Reviewers reward visible self-criticism.
10. **Report Findings 3, 6, 7** — the median-vs-mean fix, the `P·R·a` cost model, and the missing
    random seed — as concrete methodological results.

### Verification backlog (do not submit without these)

11. ✅ **DONE 2026-08-13** — model cutoff dates checked against the official model cards.
    **Result: no official Qwen2.5 cutoff date exists**; the leakage claim now rests on the
    **September 2024 release date** (~11 months' clearance) instead. Llama 4 (Aug 2024) is officially
    sourced and fine; DeepSeek-V3 (Jul 2024) is weakly sourced — soften or drop the figure.
    Evidence chain + paper wording: `docs/model_cutoff_verification.md`.
    **Still to do:** run the empirical leakage probe (§4 of that file) once Ollama is installed.
12. Verify every reference, especially **[16]** (the Cyber Monitoring Centre £1.9bn report) and the
    other references added during the review.

---

# Part 9 — What is left to do

The detailed day-by-day schedule with hour estimates is in **`TIMELINE.md`**. This is the checklist
view; `PLAN.md` holds the live checkboxes.

### Stage 1 — Freeze the instrument (no data needed)
- [ ] Reconcile the 3 codebook naming flags into `jlr_claims.md` (topic bucket D1/H1; H4 referents; blame-name B3/C4/H5)
- [ ] Pin the trigger corpus source URLs S1–S4 + archive them on web.archive.org
- [ ] Settle the open **[DECISION]s**: 1 (baseline strength) and 2 (sampling/model) are live; 3 and 3b (simulation horizon, institutional agents) become **specified-not-executed** under the no-keys route
- [ ] Pin the model = local `qwen2.5:7b-instruct`; verify its cutoff on the official model card
- [ ] Flip `jlr_claims.md` header to **FROZEN v1.0**, dated. Nothing may change after this.

### Stage 2 — Finish the ground truth
- [ ] GDELT tone spot-check (read a sample of articles, confirm the automated tone is trustworthy) → finalises A3–A5
- [ ] Statement archive → resolve **E1–E7, F1–F4, G2, G3** (13 claims) with dated citations
- [ ] Reddit: download dumps → filter to a coding pool → 30-comment pilot → codebook v0.2 → code ~300 comments → double-code the overlap → κ/α → resolve **B, C, D, G1, H** (22 claims)

### Stage 3 — Run and score the baseline
- [ ] Install Ollama, pull the model, verify it runs
- [ ] Write the baseline runner (trigger §3 + the 41 claims → strict JSON Yes/No, n=5, majority vote, ties → No)
- [ ] Run it; keep all raw outputs for the artifact
- [ ] Write the scoring script → confusion matrix, P/R/F1/accuracy, per-category breakdown

### Stage 4 — Paper and release
- [ ] Apply every edit in Part 8
- [ ] Verify references and model cutoffs
- [ ] Clean the repo for release (README, license, data dictionary); optionally mint a Zenodo DOI
- [ ] Final read-through, then submit

### Explicitly cut (say so in the paper, don't pretend)
- ✂️ MiroFish execution → future work
- ✂️ Scenario A (perturbed WannaCry) → specified, not executed
- ✂️ The realism test (blinded human judges) → needs simulated posts
- ✂️ The emergent-quality checklist → needs simulated posts

---

# Part 10 — Glossary

| Term | Plain meaning |
|---|---|
| **Agent** | An LLM given a persona, a memory, and a set of possible actions. |
| **Baseline** | The cheap, simple alternative you must beat to justify complexity. Ours: one LLM answering directly. |
| **Band (B1–B4)** | Our four time windows after the incident: week 1, weeks 2–3, weeks 4–6, weeks 7–13. |
| **Benchmark** | A standard test with fixed tasks, fixed questions, fixed answers, and a fixed scoring rule. |
| **Cascade** | Information spreading rapidly through a population. |
| **Claim taxonomy** | Our fixed list of 41 yes/no questions. |
| **Closed / open prediction space** | Closed = the system may only predict from a fixed list. Required for true negatives to exist. |
| **Coding / codebook** | Reading text and assigning labels / the rulebook that says how. |
| **Confusion matrix** | The 2×2 table of TP/FP/FN/TN. |
| **Discrimination** | The instrument's ability to tell two systems apart. |
| **Emergent behaviour** | Patterns that arise from interaction, that nobody programmed. |
| **F1 score** | The balanced combination of precision and recall. |
| **Freeze gate** | The checklist that must be cleared before the taxonomy counts as pre-registered. |
| **GDELT** | A free global news database recording coverage volume and tone. |
| **GraphRAG / knowledge graph** | Storing a document's facts as a network of entities and relationships instead of flat text. |
| **Ground truth** | What actually happened, established independently. |
| **Hallucination** | An LLM confidently stating something false. |
| **Hindsight bias** | Judging something "obvious" only because you already know the outcome. Our discrimination check guards against it explicitly. |
| **Horizon** | How much simulated time a run covers. Ours must match the 90-day claim bands. |
| **Inter-coder reliability (κ, α)** | The statistic proving two human coders agree beyond chance. |
| **Leakage / contamination** | The model already knows the answer from training. The thing our scenario choice prevents. |
| **LLM** | Large Language Model — a next-word predictor trained on vast text. |
| **Median vs mean** | Median = the typical middle value (ignores outliers); mean = the average (distorted by them). We use the median for the news baseline. |
| **Ollama** | Free software that runs open-weight LLMs on your own computer. |
| **Ontology** | A schema of entity types and relationship types — the *kinds* of things in a domain. |
| **OASIS** | The CAMEL-AI social-simulation engine that MiroFish runs its agents on. |
| **Precision** | Of what it predicted would happen, how much actually did. |
| **Pre-registration** | Writing the questions and method before seeing the answers. |
| **Recall** | Of what actually happened, how much it predicted. |
| **Round** | One time-step of the simulation. |
| **Seed** | A number that makes a random process repeatable. MiroFish sets none. |
| **Silence → No** | Our binding rule: if a system never raises a claim, its label is No. |
| **Temperature** | The randomness dial on an LLM's output. |
| **Training cutoff** | The date after which the model has read nothing. |
| **Trigger corpus / document** | The starting briefing given identically to every system. |
| **True-negative filler** | A claim included because we expect it to be FALSE, so the matrix has a valid TN space. |
| **Zep Cloud** | The paid hosted memory/graph service MiroFish depends on. The reason it cannot run free. |

---

# Part 11 — New teammate: your first hour

Welcome. Here is the fastest honest path into this project.

**Minutes 0–15.** Read Part 1 of this handbook, then `JOURNEY.md`. You now know what we are building
and roughly why.

**Minutes 15–35.** Read `taxonomies/jlr_claims.md` — the actual 41 questions. This is the centre of
the project; everything else exists to serve it. Notice that it contains no answers. That is
deliberate.

**Minutes 35–45.** Read `taxonomies/jlr_trigger_corpus.md` §3 — the briefing every system gets. Ask
yourself: *given only this, which of the 41 could I confidently answer?* That instinct is exactly
what `discrimination_check.md` formalises.

**Minutes 45–60.** Read Part 7 of this handbook (the no-keys decision) and then `TIMELINE.md`, so
you know what is actually being worked on right now.

**Then pick a job:**

| If you are… | Do this |
|---|---|
| Available for careful reading work | Reddit coding. Read `taxonomies/reddit_codebook.md`, do the 30-comment pilot with Sayed. **This is the critical path.** |
| Comfortable with web research | The statement archive: resolve E1–E7, F1–F4, G2, G3 with dated citations. Self-contained and high-value. |
| Comfortable with Python | The baseline runner and the scoring script (Part 9, Stage 3). |
| Reviewing rather than building | Read Part 8 and check the paper edits are actually applied. |

**Three house rules, and they are not negotiable:**

1. **Never put answers in `jlr_claims.md`.** The instrument stays outcome-free. That separation is
   the pre-registration claim.
2. **Never discuss individual Reddit comments with your co-coder before you both label them.**
   Agreement measured after discussion is meaningless.
3. **When you find a problem with our own work, write it down.** Every one of the findings in Part 5
   came from catching our own mistake. That is the habit that makes this paper survive review.
