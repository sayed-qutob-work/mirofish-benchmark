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

| Stage | Plain words | Status |
|---|---|---|
| Is this even possible? | Checked the JLR attack left real, measurable traces in the news | ✅ done |
| Understand the tool | Read how MiroFish works and what it costs to run | ✅ done |
| Write the predictions | Drafted 38 yes/no questions; finishing the "lock-in" checklist | 🟡 draft (4 of 6 checklist items done) |
| Build the test materials | Reddit reading-rulebook ✅; starting briefing ✅; scoring rule still to write | 🟡 mostly done |
| Collect what really happened | News-coverage answers done (6 questions); Reddit + official-statement answers still to do | 🟡 started |
| Run MiroFish & grade it | Needs Dr. Oula's keys/budget | ⬜ waiting |

**You are roughly 3 of 5 steps in, and nothing is broken.** The "lock-in" checklist *(Freeze gate)* for
the questions is now **mostly cleared** — all the **no-cost** items are done. What remains needs the team
and Dr. Oula (pin the AI model; settle the flagged choices), exactly as planned.


---

## Timeline (the story, session by session)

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

---

## What's next (the short version)

The news data ✅, the Reddit rulebook ✅, the starting briefing ✅, the scoring rule ✅, and the
"can-it-be-guessed?" check ✅ are now all done. **The no-cost foundation is complete.** What's left to
**lock the questions** now needs the team or Dr. Oula:

1. **Pin the AI model** — confirm the model Dr. Oula provides "didn't read the ending" (its knowledge
   cutoff is before Aug 2025). *(Waiting on her keys.)*
2. **A few small team sign-offs** baked into the files above: pin the exact news-article links for the
   briefing, and settle the flagged choices in the scoring rule — the biggest being the **"each round =
   a day"** setting, which we now know is **make-or-break** for whether the test works (session 6), not
   just a budget tweak.
3. **Reconcile 3 wording flags** in the question sheet (the same idea named slightly differently in a
   few places) — a tidy-up, no keys needed.

Then later (small budget): run the **simple-AI yardstick**; and (waiting on Dr. Oula): run **MiroFish**.

**Suggested immediate step (no keys):** reconcile the 3 wording flags, or eyeball a sample of news
articles to finalise the "tone" readings — both small, both need nothing from you.
