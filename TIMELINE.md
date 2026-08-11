# How Much Time Do I Need? — The Plan to Finish

> **Written in plain words. Read this after Part 1 and Part 7 of `HANDBOOK.md`.**
>
> Written **2026-08-10**. Target: **paper finished by 2026-08-20** (10 working days).
> Situation: no API keys, so no MiroFish runs. The schedule below assumes part-time availability —
> roughly 4 hours on weekdays and ~9 hours on each of the two weekend days.

---

## The short answer

**You need about 55 hours of focused work.**

You have **10 days**. At ~4 hours on weekdays and ~9 hours on the two weekend days, that is about
**50 hours available**.

**So: it fits — but only just, and only if two things are true:**

1. **Gaith takes the Reddit coding split and the statement archive.** Alone, the work is ~58 hours
   and you will not make it without cutting scope.
2. **You cut MiroFish, Scenario A, and the realism test now — not on day 8.** They are already cut
   in the plan below. Do not try to rescue them.

If Gaith is not available, jump to **"Plan B — solo"** at the bottom. It still works. It just
produces a slightly smaller paper with one extra stated limitation.

---

## Where the 55 hours go

| # | Job | Hours | Who | Needs anything? |
|---|---|---|---|---|
| 1 | **Freeze the questions** — reconcile 3 wording flags, pin the news-article links, pick the model, mark the file FROZEN | 5 | Sayed | nothing |
| 2 | **Check the news tone by eye** — read a sample of articles, confirm the automatic tone score is trustworthy (finishes questions A3–A5) | 2 | either | nothing |
| 3 | **The official-statements answer key** — resolve 13 questions (E1–E7, F1–F4, G2, G3) from dated press releases, union statements, parliament records | 7 | **Gaith** | web only |
| 4 | **Get the Reddit data** — download the dumps, filter to JLR-related comments, build the pool to read | 5 | Sayed | download time |
| 5 | **Practice round** — you and Gaith each label the same 30 comments, compare, fix fuzzy definitions → codebook v0.2 | 2 | both | needs #4 |
| 6 | **Label ~300 comments** — split between you, with ~60 double-labelled so we can report agreement | 10 | **split** | needs #5 |
| 7 | **Compute agreement + resolve 22 questions** from the labels (B, C, D, G1, H) | 4 | Sayed | needs #6 |
| 8 | **Set up the local AI** — install Ollama, download Qwen2.5, check it runs | 1 | Sayed | nothing (offline) |
| 9 | **Write + run the yardstick test** — feed it the briefing + the 38 questions, 5 times, take the majority answer | 4 | Sayed | needs #1, #8 |
| 10 | **Score everything** — write the script that produces the hits-and-misses table and the final numbers | 4 | Sayed | needs #3, #7, #9 |
| 11 | **Rewrite the paper** — the corrections + the new results + the honest limitations (full list in `HANDBOOK.md` Part 8) | 14 | Sayed | needs #10 |
| 12 | **Check every reference + model cutoff date** | 2 | Gaith | web only |
| 13 | **Clean the repo for public release** (README, data files, licence) | 2 | Sayed | nothing |
| | **Total** | **~55** | | |

**The critical path — the chain that decides whether you finish** is:
**#4 → #5 → #6 → #7 → #10 → #11.**

Everything on that chain is Reddit work. **Start the download today.** If the Reddit data is late,
everything is late. Jobs #1, #2, #3, #8, #9, #12 can happen in parallel and are not blocking.

---

## Day by day

### Mon 10 Aug — *Get unblocked* (4 h)
- **Start the Reddit download immediately** and leave it running. This is the one thing that cannot
  be rushed later. *(Free routes, no API key: the Arctic Shift download tool, or the Watchful1
  Academic Torrents dumps. Pick per-subreddit files for Sep–Nov 2025 rather than whole-site months —
  much smaller.)*
- Message Gaith: hand him **job #3 (statements)** and **#12 (references)** with the exact claim list.
- Install Ollama, pull `qwen2.5:7b-instruct`, confirm it answers a test question (job #8).

### Tue 11 Aug — *Freeze the instrument* (4 h)
- Job #1 in full. Reconcile the 3 wording flags, pin the article URLs + archive them, pin the model.
- **Flip `taxonomies/jlr_claims.md` to FROZEN v1.0 and date it.** After this moment, no question may
  change. That timestamp is what makes "pre-registered" true.

### Wed 12 Aug — *Build the reading pool* (4 h)
- Job #4: parse the dumps, filter to JLR-related comments across the chosen subreddits, attach the
  band (B1–B4) to each comment from its timestamp, sample the pool to read.
- Job #2 if the parsing is running unattended.

### Thu 13 Aug — *Practice round* (4 h)
- Job #5: you and Gaith each label the **same 30 comments**, separately, **without talking about
  them first**. Then compare, argue about definitions (not about individual comments), and update
  the codebook to v0.2.
- This step feels like a delay. It is not. It is what stops you discovering on day 9 that your 300
  labels disagree and are worthless.

### Fri 14 Aug — *Start labelling + run the yardstick* (4 h)
- Job #9: write and launch the baseline runner. It can run unattended overnight while you label.
- Job #6: begin labelling your half.

### Sat 15 Aug — *The big labelling day* (9 h)
- Job #6: push through the bulk of the ~300 comments. Gaith does his half.
- Take breaks. Tired coding produces inconsistent labels, which shows up directly in the agreement
  statistic.

### Sun 16 Aug — *Finish labelling, get the numbers* (9 h)
- Finish job #6, including the ~60 double-labelled overlap.
- Job #7: compute κ/α, resolve the 22 Reddit-based questions.
- Job #10: run the scoring script. **By tonight you should be looking at the actual final numbers.**

### Mon 17 Aug — *Write* (4 h)
- Job #11 part 1: the two factual corrections, the abstract rewrite, and Contribution 4 rewrite
  (`HANDBOOK.md` Part 8, items 1–5).

### Tue 18 Aug — *Write* (4 h)
- Job #11 part 2: the results section — the confusion matrix, the per-category breakdown, and
  crucially **how the yardstick AI performed on the 8 hard questions versus the easy ones.** That
  contrast is the most interesting number in the paper.

### Wed 19 Aug — *Write + tidy* (4 h)
- Job #11 part 3: the limitations section and the new "horizon–claim alignment" contribution.
- Job #13: clean the repo for release.

### Thu 20 Aug — *Final read + submit* (4 h)
- Read the whole paper start to finish, out loud if you can.
- Check every number in the text matches the scripts' output.
- Submit.

---

## If you fall behind — cut in this exact order

Do not improvise this on day 8. Decide it now.

| Cut # | What to drop | What it costs you |
|---|---|---|
| 1 | The free-generation robustness variant of the baseline (variant b) | Nothing important. One robustness check. |
| 2 | Reddit sample 300 → **200** comments | Slightly wider uncertainty. State the sample size honestly. Still a real result. |
| 3 | The GDELT tone eyeball check (job #2) | Keep A3–A5 but flag them as "automated tone, not hand-validated" in limitations. |
| 4 | The public artifact release polish (job #13) | Release the repo as-is with a plain README. Contribution 3 survives. |
| 5 | Reddit sample 200 → **120**, and drop the D-category misinformation claims | Now you are shrinking the paper. Only do this to save the deadline. |

**Never cut these — they are the paper:**
- Freezing the questions before running anything (job #1)
- The double-coded overlap and the agreement statistic (part of #6/#7) — without it, the
  ground truth is "one person's opinion" and a reviewer will say so
- The honest limitations section

---

## Plan B — solo (if Gaith is not available)

Total becomes ~58 hours against ~50 available. So:

1. **Apply cuts #1 and #2 straight away** — Reddit sample to 200, drop the robustness variant.
   Saves ~5 hours.
2. **Do the statement archive yourself, but timebox it to 5 hours.** Resolve the clearest 10 of the
   13 claims and mark the rest "insufficient documented evidence" — that is itself a valid coding
   outcome, not a failure.
3. **Replace inter-coder reliability with intra-coder reliability.** Label a 50-comment subset,
   wait **at least 48 hours** without looking at your first labels, then label the same 50 again.
   Report the agreement between your two passes. This is a real, accepted measure (test–retest
   reliability). State clearly in the limitations that only single-coder reliability was possible,
   and that double-coding is the intended protocol for the released artifact.

That version is still a publishable paper. It just carries one more honest limitation.

---

## What "finished" actually means on 20 August

You are finished when all of these are true:

- ✅ `taxonomies/jlr_claims.md` says **FROZEN**, with a date earlier than any run
- ✅ All 38 questions have a ground-truth answer with evidence attached (or an explicit
  "insufficient evidence" with a reason)
- ✅ A reliability statistic (κ, α, or test–retest) is reported for the hand-coded part
- ✅ The local yardstick AI has been run and scored → a confusion matrix and P/R/F1/accuracy exist
- ✅ The paper's two factual errors are fixed
- ✅ The abstract and contributions honestly describe what was executed and what was not
- ✅ A limitations section exists and names every gap
- ✅ The repo is public and someone else could reproduce your numbers

**Note what is *not* on that list: MiroFish results.** The paper does not need them. Three of its
four contributions never did. The fourth has been honestly rewritten.

---

## The one thing to remember

The project was designed from day one so that this exact situation — keys never arriving — would
not kill it. That design is now paying off. You are not salvaging a broken project; you are
executing the fallback that was written into the plan in June.

**Start the Reddit download today.** Everything else has slack. That does not.
