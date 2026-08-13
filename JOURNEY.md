# The MiroFish Project — Plain-Language Journey Log

> **What this file is:** your map of the project in everyday words, with the technical term in
> **(brackets)** right next to the plain one — so you can always connect the two. Read this when
> the technical files (`CLAUDE.md`, `PLAN.md`, the `docs/` and `taxonomies/` folders) feel heavy.
> It's the *story*; those are the *details*. Newest entry at the top of the timeline.

---

## The big picture (in one breath)

We're building a **fair report card for an "AI crowd simulator"** called **MiroFish**.
MiroFish tries to predict how the public will react to a crisis — panic, blame, opinion splits.
Nobody has ever checked if it's any good. Our paper invents a fair, repeatable way to grade it.

Think of MiroFish as a **weather forecaster, but for public opinion**. To grade any forecaster you
need three things, and that's literally all we're building:

1. **A list of specific predictions, written down in advance** → *(the claim taxonomy)*
2. **A record of what actually happened** → *(the ground truth)*
3. **A fair way to count hits and misses** → *(the scoring / confusion-matrix metrics)*

Our test case is the **Jaguar Land Rover (JLR) cyberattack of Aug 2025** — recent enough that the
AI never "read the ending," so it's a real test of prediction, not memory *(this is the "post-cutoff,
leakage-safe" design)*.

---

## Where we are right now

**Deadline: 20 August 2026.** No API keys ever arrived, so we are running the **no-keys plan** that was
written into the project back in June as the safety net. It works.

**You are doing this alone now.** Gaith never contributed and hasn't replied; Abdul Karim wanted to
help but has final exams. That costs one thing — see "the one thing being alone costs you" below —
and everything else is absorbed.

| Stage | Plain words | Status |
|---|---|---|
| Is this even possible? | Checked the JLR attack left real, measurable traces in the news | ✅ done |
| Understand the tool | Read how MiroFish works and what it costs to run | ✅ done |
| Write the predictions | **38 yes/no questions LOCKED and dated** — nothing can change now | ✅ **locked 13 Aug** |
| Build the test materials | Reading-rulebook ✅ · starting briefing ✅ (sources pinned + archived) · scoring rule ✅ · "can it tell good from cheap?" check ✅ | ✅ done |
| Get the Reddit conversations | 5,670 comments downloaded → filtered to **1,143 worth reading** → **150 picked** | ✅ done |
| **Read and label 150 comments** | The one job only a human can do | 🟡 **your turn — start here** |
| Collect the rest of what happened | News answers done (6) · official-statement answers (13) — Claude is taking these | 🟡 in hand |
| Run the cheap AI yardstick & grade it | Runs **free, on your own laptop**. Already installed and tested. | ⬜ after labelling |
| Run MiroFish & grade it | ✂️ **cut** — needs paid services we don't have. Written up as ready-to-run future work. | ✂️ cut, honestly |

**You are 4 of 5 steps in.** The foundation is finished and the data is on your disk. What's left for
*you* is about **10 hours total**: label comments, then read and correct a paper draft.

### The one thing being alone costs you

The plan was: you and Gaith label the same comments separately, then we measure how often you agree
*(inter-coder agreement, "kappa")*. That number tells a reader "his labels aren't just one person's
opinion." With no second person, we can't produce it.

The backup — written into this project months ago — is that **you label 50 comments, wait two days,
and label the same 50 again without looking**. If you agree with yourself, your rulebook is
consistent *(test–retest reliability)*. It's weaker than two people, we say so plainly in the paper,
and reviewers accept it. If Abdul Karim ever finds one spare hour, he labels 40 comments and we get
the real number back.


---

## Timeline (the story, session by session)

### 13 Aug 2026 — Session 8: "The questions are locked. The data is in. Now read."

- **The big moment: we locked the 38 questions.** Up to now they were a draft anyone could tweak.
  Now they're **frozen and saved into the project's history with a timestamp** *(pre-registration)*.
  This matters more than it sounds: it's the proof that you wrote the questions **before** you knew
  the answers. Without it, a reviewer can always suspect you shaped the questions to fit results you'd
  already seen. The timestamp makes that suspicion impossible to sustain.

- **We caught a mistake that would have embarrassed you.** The paper argued the AI can't have "read
  about" the JLR attack because its knowledge stopped in *late 2023*. We went to check that fact —
  and **it isn't true anywhere official**. The company never published a cutoff date; everyone repeats
  a number that traces back to a web page which doesn't actually say it. A reviewer who followed that
  footnote would have found nothing, and that footnote holds up one of your main contributions.
  - **The fix is stronger than what we had.** We don't need the cutoff date at all. The AI's files
    were **released in September 2024**, and the attack happened in **August 2025**. Something
    published in September 2024 cannot contain news from eleven months later. That fact *is* official.
  - **Then we did better than arguing — we tested it.** We asked the AI directly about the attack.
    It has never heard of it. Asked who "Scattered Lapsus$ Hunters" are — the hackers who were in
    every British newspaper — it guessed they might be *"a fan community, a fictional universe, or
    perhaps a gaming group."* Asked whether the government gave JLR a rescue loan, it said no.
    (It did.) We saved the whole conversation as evidence.
  - **A control check makes it count.** A machine that answers nothing proves nothing — so we also
    asked things it *should* know. It explained the 2017 WannaCry attack fine and correctly named
    Tata as JLR's owner. So the blanks are genuine ignorance, not a machine refusing to talk.

- **A warning about this AI, worth knowing before you trust any of its answers.** We asked it to
  describe a ransomware attack we **invented** — one that never happened. It correctly said the event
  didn't exist… and then wrote two pages of confident detail about it anyway, complete with a made-up
  date. It also invented two JLR factories that don't exist. **This machine sounds equally certain
  whether it knows something or not.** That's why we only score its yes/no answers and ignore its
  explanations, and why we ask it everything five times.

- **We got the Reddit conversations.** 5,670 comments from seven communities across September to
  November 2025. Two useful discoveries:
  - **r/JaguarLandRover doesn't exist.** It was in the plan for months. We swapped in the real
    Jaguar and Land Rover owner communities, which you approved.
  - **Searching for the word "JLR" would have been a disaster.** In a typical discussion thread about
    the attack, only **9 comments in 100** actually contain the letters "JLR" — everyone else is
    replying to the conversation. So we grabbed **whole conversations**, not matching comments, and
    kept ~91% of the discussion that keyword searching would have thrown away.

- **We narrowed 5,670 comments down to 150 for you to read.** Most of the cut is ordinary car-owner
  chatter from the Jaguar and Land Rover communities that mentions the brand but not the attack.
  The 150 are spread evenly across the four time periods, picked by a fixed random rule so nobody can
  say they were hand-picked, and shuffled so you don't read them in date order (which would let the
  story drift your judgement as you go).

- **You now have a purpose-built tool for the reading job.** `labelling/label.html` — open it in your
  browser, offline. One comment at a time, buttons for each judgement, saves as you go. Everything
  starts at "none", so you only click what actually applies — which is both faster and matches the
  rulebook's "if unsure, choose none". It also hides the date until *after* you've decided whether a
  comment is on-topic, so knowing "this is bailout season" can't nudge you.

- **Where this leaves you:** the questions are locked, the AI is installed and proven ignorant of the
  attack, and the reading list is sitting on your disk. **Your next hour: open the tool and label the
  first 30 comments** — that's the practice round.

### 10 Aug 2026 — Session 7: "No keys are coming. Here's how we finish anyway."
- **In plain words:** Coming back to the project, the situation was unchanged: **the API keys
  requested back in June never arrived.** So we stopped waiting and committed to the backup plan
  that was written into this project from the start — **finish the whole paper without paying for
  anything.**
- **What that means, concretely:**
  - **MiroFish itself cannot be run.** It needs two paid services (an AI subscription *and* a hosted
    memory service called Zep), and one run makes roughly 555 AI requests. There's no free version and
    no time. So we **cut it**, and write it up honestly as *"fully designed, costed, and ready to run —
    we just couldn't afford to."* That's a legitimate thing to say in a paper. Pretending otherwise
    isn't.
  - **The cheap-AI yardstick now runs on your own laptop, for free.** We install a small open AI
    model (Qwen2.5) that runs offline. No key, no bill, no internet needed.
- **The clever part — the free option that looked obvious was actually a trap.** There *are* free AI
  services online (Google, Groq and others give you a free allowance). But every one of those runs a
  **new** model — and new models have already read the news about the JLR attack. Our whole paper rests
  on the AI *not* knowing how the story ended. Using a free modern model would have quietly destroyed
  the most novel part of our method. The small offline model is **older** (it stopped learning in late
  2023), which is exactly what we need. **The "worse" model is the scientifically correct one.**
- **Two new files for you (and anyone who joins):**
  - **`HANDBOOK.md`** — the complete explainer, written for someone who knows *nothing* about AI.
    What a language model actually is, what an "agent" is, how the scoring maths works (with real
    numbers worked through), every design decision and why it exists, every file in the project, every
    finding so far, a glossary, and a "your first hour" guide for a new teammate.
  - **`TIMELINE.md`** — how long the rest takes, in plain words: **about 55 hours of work, 10 days**,
    a day-by-day schedule, and — importantly — a **pre-agreed list of what to cut, in order**, if you
    fall behind. Deciding that now stops panic decisions on day 8.
- **The one urgent thing:** the Reddit data download is the bottleneck. Everything else can wait a day;
  that can't. **Start it first.**
- **Status:** replanned, documented, and back on track. The paper is still a strong contribution —
  three of its four main contributions never needed MiroFish to run at all.

### 21 Jun 2026 — Session 6: "Check the test can actually tell good from cheap"
- **In plain words:** Before we lock the questions, I had to confirm the test isn't pointless. The worry:
  if every one of our 38 questions can be **guessed correctly just from the starting briefing**, then a
  cheap simple-AI scores the same as the fancy crowd-simulator, and the whole paper proves nothing. So I
  went through **all 38 questions** and rated each on two things: *(1)* could you guess the answer from the
  briefing alone? and *(2)* can MiroFish actually answer it? A question only "earns its keep" if it's
  **hard to guess AND MiroFish can genuinely answer it** — both, not just one.
- **The honesty trap I had to avoid:** I already *know* what really happened to JLR (it's written all over
  our own files — the bailout, the £1.9bn damage figure, etc.). It would be cheating to rate a question
  "easy to guess" just because I know the ending. So I deliberately judged each question as if I only knew
  the first-week briefing — *how predictable was it at the time*, not *what turned out to be true*.
- **Technical name:** the *discrimination check* → `taxonomies/discrimination_check.md`.
- **The big finding — it all hinges on one setting:** remember the "make each round a day" decision from
  session 5c? It turns out that choice doesn't just affect cost — **it decides whether the test works at
  all.** If MiroFish runs its short 3-day default, almost every "hard" question is out of reach and the
  test can barely tell the two systems apart. Only with the stretched 90-day run do we get a healthy
  batch (~8 strong + ~6 decent) of hard-to-guess questions MiroFish can actually tackle. So that setting
  is now a **make-or-break** call, not just a budget tweak.
- **A correction I made (rather than rubber-stamping):** the question sheet had assumed the "which side
  are people on?" questions about a bailout *(category C)* were among our cleverest. Looking honestly,
  they're actually **fairly easy to guess** — "a big foreign-owned employer gets hit, people will argue
  about a bailout" is a predictable storyline, and we even *name* the foreign owner (Tata) in the briefing.
  The genuinely clever questions are the ones about **how opinion shifts over time** *(category H)* — those
  stay. I also confirmed one question *(about the hackers' identity)* is now too easy, because we put that
  name in the briefing on purpose. Catching these makes the check honest instead of a self-congratulation.
- **Status:** done. This was the **last no-cost item** on the lock-in checklist. What's left to fully lock
  the questions now waits on the team and Dr. Oula (pin the model; settle the flagged choices).

### 19 Jun 2026 — Session 5c: "Write the scoring rule (and find a size problem)"
- **In plain words:** I wrote the **exact recipe for grading** — how to turn each system's output into a
  yes/no on every one of the 38 questions, using the *same* rule for MiroFish and for the simple-AI
  yardstick so neither gets an unfair edge. Key fairness rule: **if a system never brings something up,
  that counts as "no"** — for both, equally. For MiroFish, we read its answers from the **raw record of
  what its simulated people posted** (a database), *not* from the tidy summary it writes at the end
  (that summary is a second AI's spin, not the real behaviour).
- **Technical name:** the *extraction rule* → `taxonomies/extraction_rule.md`.
- **Why it mattered — a real size problem I caught:** our questions track opinion over **90 days**, but
  MiroFish, out of the box, only simulates about **3 days** before stopping. So a normal run literally
  *can't answer* most of our questions — they'd all wrongly come back "no". The likely fix: tell MiroFish
  to make **each round count as a day** instead of an hour, so ~90 rounds cover the 90 days. (Running it
  at full hourly detail for 90 days would blow the budget many times over.) **Two honest caveats** (a
  second-opinion review caught the first): this trick is *not* automatically cheaper — stretching the
  clock makes *more* simulated people active each round, so the real cost can only be confirmed by one
  measured trial run; and a coarser clock may blur the very "opinion-changing-over-time" behaviour these
  tests are meant to reward. Still far cheaper to discover all this now than after paying for a bad run.
- **Status:** drafted. Three choices are flagged for you + Dr. Oula to settle when we lock the questions
  — most importantly that "make each round a day" setting, because it drives the run's cost.

### 19 Jun 2026 — Session 5b: "Write the starting document MiroFish will be given"
- **In plain words:** Every system we test (MiroFish *and* the simple-AI yardstick) gets handed the
  **same starting briefing** about the JLR attack — and then has to *predict* the rest. The trick: that
  briefing must only contain what was known in the **first week** (1–7 Sep 2025), so nobody can peek at
  the ending. I built that briefing from real early-September news and double-checked it doesn't smuggle
  in any later answer (no government bailout, no £1.9bn damage figure, no restart date — those are the
  things we're grading, so they can't be in the question paper).
- **Technical name:** the *trigger corpus* → `taxonomies/jlr_trigger_corpus.md`.
- **Why it mattered — the balancing act:** the briefing has to be **thin on the ending but rich on the
  cast** — MiroFish builds its simulated "people" from the names in the document, so a one-line summary
  would give it nothing to work with. I checked all **9 key players** are named (JLR, its Indian owner
  Tata, the workers, suppliers, the West Midlands, the government, the unions, the public, and the
  hackers) while still hiding every later outcome.
- **A real catch (from the second-opinion reviewer):** I'd written that the hacker group's name was
  public in the first week, but two sources disagreed on the date (one said 3 Sep, one said 22 Sep). If
  the name *wasn't* public that early, putting it in the briefing would be cheating. I went back and
  found a **dated BBC article from 3 Sep** that names the group — so it's genuinely first-week info and
  safe to include. (The 22 Sep date was a *later* event, not the first claim.) Lesson: verify the date
  before trusting it.
- **Status:** drafted and self-verified; you + Gaith just need to pin the exact article links and sign off.

### 19 Jun 2026 — Session 5: "Write the rulebook for reading Reddit"
- **In plain words:** Soon you and Gaith will read hundreds of real Reddit comments about the JLR attack
  and label them — *is this person blaming JLR? sympathizing with workers? for or against a bailout?*
  For your labels to be trustworthy, you both have to apply the **same definitions**. I wrote that
  rulebook: every category gets a plain definition, a real example, and a "this does NOT count when…"
  line, plus rules for tricky cases (sarcasm, someone quoting a view they disagree with, mixed feelings).
- **Technical name:** the *Reddit codebook* → `taxonomies/reddit_codebook.md`. The agreement check
  *(inter-coder reliability — Cohen's kappa / Krippendorff's alpha)* is what proves your labels aren't
  just personal opinion.
- **Why it mattered:** this single rulebook **unblocks ~24 of the 38 questions** (everything answered
  from public discussion). I also caught **three places where the question sheet names the same thing in
  different words** (e.g. "blame JLR" vs "blame JLR's security" vs "blame management") and flagged them
  to reconcile when we lock the questions — rather than quietly guessing which was meant.
- **Status:** draft v0.1. The plan: do a small **30-comment practice round** together first, fix any
  fuzzy definitions, *then* code the full sample.

### 19 Jun 2026 — Session 4: "Lock in the news-coverage answers"
- **In plain words:** I downloaded the full JLR news data properly and worked out the real answers to
  the **6 questions about news coverage** — and they hold up: news about JLR **jumped ~7.5× above
  normal** the day after the attack, peaked even higher weeks later, and the tone went sharply
  negative. The coverage *didn't* die down within a month (it stayed in the headlines).
- **Technical name:** the *GDELT re-pull* via the `gdeltdoc` tool → `scripts/gdelt_pipeline.py`;
  results in `data/gdelt/FINDINGS_gdeltdoc.md`; answers recorded in `taxonomies/jlr_ground_truth.md`.
- **Why it mattered — a real catch:** my first calculation of "a normal day" used the **average**,
  but a few unrelated big-news days in August (a model launch, sales figures) dragged that average up
  and made the attack spike look smaller than it was. Switching to the **median** ("the typical day,"
  which ignores those odd outliers) fixed it. This is the kind of small-but-important judgment that
  keeps a fussy reviewer from poking a hole — and it's exactly why we re-check the numbers *before*
  locking the questions. (Glossary: **mean = average; median = the typical/middle value.**)
- **Status:** 6 of the 38 questions now have confirmed answers. One small to-do: eyeball a sample of
  articles to confirm the "tone" reading is trustworthy.

### 19 Jun 2026 — Session 3: "Write down the predictions to grade"
- **In plain words:** I wrote a list of **38 simple yes/no questions** about the JLR attack — e.g.
  *Did the public sympathize with workers or blame the company? Did people split into "bail out JLR"
  vs "don't waste taxpayer money" camps? Did the government step in with money?*
- **Technical name:** the *JLR claim taxonomy* → `taxonomies/jlr_claims.md`.
- **Why it mattered:**
  - We wrote the questions **before looking at the answers**, so we can't cheat *(pre-registration)*.
    The actual answers live in a **separate** file so the question sheet stays "clean"
    *(`taxonomies/jlr_ground_truth.md`)*.
  - We added some **clever questions about how opinion changes over time** *(emergent / dynamic
    claims)* — these are the ones a cheap, simple AI *can't* just guess, so they're what make the
    test actually reveal whether MiroFish is worth its cost.
  - It's still a **draft, not locked** *(not "frozen")*. There's a short checklist *(the "Freeze
    gate")* to finish before we call it final — so we don't trap ourselves with a question we can't
    actually grade.

### 19 Jun 2026 — Session 2: "Open the hood of MiroFish"
- **In plain words:** I downloaded MiroFish's actual code and traced how it works, start to finish,
  and worked out **what it costs to run.**
- **Technical name:** *Phase 1 technical analysis* → `docs/phase1_mirofish_analysis.md`. The code
  lives in `vendor/mirofish/`, pinned to one exact version so our analysis is repeatable
  *(pinned commit)*.
- **Why it mattered:**
  - We confirmed **which** of two same-named tools the paper is actually about *(the canonical repo:
    `666ghj/MiroFish`)* — they were easy to mix up.
  - The cost isn't a simple number — it's driven by **how many simulated "people" are talking each
    round**, and it has **two separate bills**: the AI itself, plus a memory service it leans on
    *(the LLM API + Zep Cloud)*. This matters because your budget is small.
  - I found a **small error in the paper**: it describes MiroFish doing something a *different* tool
    does. Better we catch it than a reviewer. (Noted for an easy fix.)
  - Biggest gotcha: **the same run won't give the same result twice** *(no fixed random seed)* — which
    is actually *why* we'll run it several times and measure how much it wobbles *(consistency)*.

### 19 Jun 2026 — Session 1: "Is there even real data?"
- **In plain words:** Before committing, checked whether the JLR attack left a measurable trail in
  the news. It did — coverage **exploded about 10×** and turned strongly negative.
- **Technical name:** *GDELT feasibility probe* → `data/gdelt/FINDINGS.md`.
- **Why it mattered:** proved the experiment is **possible with free, real data** — the project isn't
  built on an assumption. Also: emailed Dr. Oula for the keys/budget we'll need later.

---

## Mini-glossary (plain ↔ technical)

| When you hear / read… | It just means… |
|---|---|
| **claim taxonomy** | the list of yes/no questions we grade against |
| **pre-registered / frozen** | questions written down *before* peeking at answers (no cheating) |
| **ground truth** | what actually happened in the real world |
| **leakage / post-cutoff** | making sure the AI didn't already "read the ending" |
| **single-model baseline** | a simpler, cheaper AI we test alongside MiroFish as a yardstick |
| **emergent / dynamic claims** | the clever questions about how opinion *changes over time* |
| **confusion matrix / precision / recall** | the math for counting hits and misses fairly |
| **the canonical repo** | the *correct one* of two same-named MiroFish projects |
| **pinned commit** | the exact frozen version of the code we studied |
| **LLM API + Zep Cloud** | the two paid services MiroFish needs to actually run |
| **GDELT** | a free database of world news (our media-coverage data) |
| **Reddit dumps** | downloaded Reddit discussions (our public-opinion data) |
| **no random seed** | why the same run gives slightly different results each time |
| **mean vs median** | mean = average (skewed by odd big days); median = the typical middle day |
| **baseline** | what a "normal, quiet day" of news looks like, to measure the spike against |
| **Ollama** | free software that runs an AI model on your own laptop — no key, no bill, no internet |
| **training cutoff** | the date an AI stopped learning. Ours must be *before* Aug 2025, or it already knows the ending |
| **specified but not executed** | "we designed it fully and showed exactly how to run it — we just couldn't afford to run it." An honest, normal thing to write in a paper |

---

## What's next (the short version)

The foundation is **complete and locked**: news data ✅, Reddit rulebook ✅, starting briefing ✅
(sources pinned and archived), scoring rule ✅, "can-it-be-guessed?" check ✅, **38 questions FROZEN**
✅, Reddit conversations downloaded and narrowed to a 150-comment reading list ✅, laptop AI installed
and proven not to know about the attack ✅.

**What's left splits cleanly into your work and Claude's work.**

### Yours — about 10 hours, spread over the days you have

1. **Label the 30 practice comments** (~1 h). Open `labelling/label.html`. Export when done.
   This is the next thing to do, and nothing else waits on anything else.
2. **Label the remaining 120** (~4 h). Break it up however suits you.
3. **Re-label 50 of them, at least two days later** (~1 h). Don't look at your first answers.
   This is what replaces having a second person.
4. **Read and correct the paper draft** (~3 h). Claude writes it; you make it yours and check
   every claim is one you'd defend.

### Claude's — everything else

- The **official-statements answers** (13 questions) — this was Gaith's job.
- Turning your labels into the **22 Reddit-based answers**, plus the agreement statistics.
- Running the **laptop AI** on the same briefing and same 38 questions, five times, and scoring it.
- Every table, the confusion matrix, the run-to-run variation.
- Checking every reference, cleaning the repo for release, and drafting the rewrite —
  including the honest limitations section about what was and wasn't run.

**Full schedule with hours: `TIMELINE.md`. Full explanation of anything above: `HANDBOOK.md`.**
