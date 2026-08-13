# Freeze Packet — everything Sayed must approve before `jlr_claims.md` goes FROZEN v1.0

> **What this is.** The Freeze gate in `jlr_claims.md` has seven open items. Every one of them is
> researched and resolved below with a recommendation. **Your job is to read the eight decisions and
> say yes, or change one.** Nothing here requires you to open another file.
>
> **Why it matters.** The moment this file is approved, `jlr_claims.md` gets a FROZEN timestamp and
> *nothing in it may change again*. That timestamp is what makes the word "pre-registered" true in the
> paper — it is the evidence that the questions were written before the answers were known.
>
> Prepared 2026-08-13. Sources for every factual claim are linked inline.

---

## ⚠️ Read this once: what I was allowed to look at

Freezing is only meaningful if the instrument was not tuned to the answers. So, for the record:

- I looked at **how much data exists** (comment counts per subreddit and per band). That is a
  *data-availability* fact.
- I did **not** look at what any comment says, and no claim below is reworded to make it more likely
  to resolve TRUE or FALSE.

Decision 7 changes a claim's denominator on availability grounds. That is legitimate pre-registration
practice, but it must be **disclosed in the paper**, and the disclosure text is written for you below.

---

## Decision 1 — Topic bucket: is `supply-chain-impact` (D1) the same thing as `economic/jobs` (H1)?

**The problem.** D1 asks whether "supply-chain-impact" becomes the dominant topic. H1 asks whether the
dominant topic *shifts* to "economic/jobs" by B3. The codebook has one bucket covering both
(`economic-jobs-supplychain`). If they're meant to be different buckets, both claims need rewriting.

**✅ Recommend: keep them as ONE bucket.** Splitting "supplier furloughs" from "economic damage" is a
distinction two coders will not apply consistently — the same comment ("suppliers are laying people
off") belongs in both. Forcing the split would tank your agreement score on the single axis that feeds
the most claims.

**Consequence, stated honestly in the paper:** D1 and H1 are **not independent** — they read the same
underlying measurement at different bands. Do not present them as two separate confirmations.

- [ ] **Approve**, or say "split them".

---

## Decision 2 — H4's sentiment referents

**The problem.** H4 compares "sentiment toward government" against "sentiment toward JLR" without
saying precisely what's being averaged.

**✅ Recommend: adopt the codebook's definition as binding.** H4 = mean of axis **A3** (government)
minus mean of axis **A2** (JLR), over on-topic comments where each is not N/A, in band **B3–B4**.

This is already written down and unambiguous. It just needs to be *in the frozen instrument* rather
than only in the codebook.

- [ ] **Approve.**

---

## Decision 3 — Blame naming (B3 / C4 / H5 use three different words for "blame JLR")

**The problem.** B3 says `blame-JLR-security`, C4 says "blame JLR **management**", H5 says a generic
"blame-JLR". Left as-is, two coders will read H5 differently and the claim becomes unscoreable.

**✅ Recommend: adopt the codebook's mapping.**

| Claim | Resolves to |
|---|---|
| B3 | `blame-JLR-security` (pre-breach security posture) |
| C4 "blame JLR management" | `blame-JLR-mgmt` (response/leadership, not security) |
| C4 "blame external attackers" | `blame-attackers` |
| **H5** generic "blame-JLR" | **the UNION** — `blame-JLR-security` OR `blame-JLR-mgmt` |

- [ ] **Approve.**

---

## Decision 4 — Baseline strength *(was [DECISION 1] in `extraction_rule.md`)*

**✅ Recommend: variant (a) as primary — hand the model the 38 questions and have it answer each one.**

This is the *toughest cheap competitor*: if a simulation can't beat a model that was literally handed
the exam paper, that's a real finding. If it does beat it, the result is strong.

**Variant (b)** (free-text forecast, then code it with the same codebook) is **cut** — it was already
cut #1 on your own cut-list in `TIMELINE.md`, and with MiroFish not running there is nothing to be
symmetric *with*. State it as specified-not-executed.

- [ ] **Approve.**

---

## Decision 5 — Sampling *(was [DECISION 2])*

**✅ Recommend: n=5 samples, majority vote per claim, ties → No.**

Ties → No matches the silence→No convention already binding on both systems. The five runs are not
waste: their disagreement rate *is* your consistency measurement, which is otherwise a dimension you
lost when MiroFish was cut.

- [ ] **Approve.**

**[DECISION 3] (simulation horizon) and [DECISION 3b] (do institutions post?)** → marked
**specified-not-executed**. Both need a MiroFish run. No action.

---

## Decision 6 — Subreddit set ✅ *(you already approved this)*

`r/JaguarLandRover` **does not exist** — verified against the Arctic Shift subreddit index. Replaced
with the real marque communities **r/Jaguar** (26k subscribers) and **r/landrover** (35k).

**Frozen set:** r/unitedkingdom · r/cars · r/cybersecurity · r/UKJobs · r/CasualUK · r/Jaguar · r/landrover

- [x] Approved in session, 2026-08-13.

---

## Decision 7 — D4's denominator ⚠️ *the one that needs a real judgement call*

**The problem.** D4 reads: *"Fear about job losses spreads in worker-adjacent communities — ≥15%
(**r/UKJobs / r/unitedkingdom slice**)."*

The download is in, and **r/UKJobs contributed 0 JLR threads and 6 comments** in the entire Sep–Nov
window. As written, D4's denominator is essentially r/unitedkingdom alone with a rounding error
attached.

**✅ Recommend: restate the denominator as "worker-adjacent subreddits (r/UKJobs + r/unitedkingdom)"
and report the actual per-subreddit n in the results table.**

The claim's *meaning* doesn't change — it still asks whether job-loss fear reached ≥15% in
worker-adjacent discussion. Only the population is described accurately instead of aspirationally.

**Paper disclosure (use this wording):**

> D4's denominator was specified before coding as the worker-adjacent subreddit slice. On data
> retrieval, r/UKJobs was found to contain 6 in-window comments (0 JLR-titled threads), so the slice is
> in practice r/unitedkingdom. This was identified from comment counts alone, before any comment was
> read or coded, and is reported here rather than silently absorbed.

**Alternative if you'd rather not touch it:** leave D4 exactly as written and report it as
**unresolvable — insufficient data**. That is also a clean, honest outcome, and arguably a *finding*
about what the benchmark needs. Slightly weaker paper, zero methodological exposure.

- [ ] **Approve the restatement**, or choose **leave-and-report-unresolvable**.

---

## Decision 8 — Trigger corpus: sources pinned ✅ + one date correction ⚠️

All four sources are now pinned to exact URLs **with archived copies dated inside B1** (≤ 7 Sep 2025),
so the corpus is reproducible and citable, and the archived text is the *as-published* version rather
than a later-updated one.

| # | Source | URL | Archived copy (B1-dated) |
|---|---|---|---|
| **S1** | BBC News, **2 Sep 2025** — "Jaguar Land Rover production severely hit by cyber-attack" (Chris Vallance, Theo Leggett) | `bbc.com/news/articles/c9wywvllq7wo` | [3 Sep 2025, 23:42 UTC](http://web.archive.org/web/20250903234229/https://www.bbc.com/news/articles/c9wywvllq7wo) |
| **S2** | BBC News, **4 Sep 2025** — "M&S hackers claim to be behind Jaguar Land Rover cyber attack" | `bbc.com/news/articles/c4gqepe5355o` | [4 Sep 2025, 16:23 UTC](http://web.archive.org/web/20250904162353/https://www.bbc.com/news/articles/c4gqepe5355o) |
| **S3** | JLR corporate statement, 2 Sep 2025, as quoted in S1 (verbatim below) | — | via S1 archive |
| **S4** | ITV News Central, **4 Sep 2025** — regional West Midlands coverage | `itv.com/news/central/2025-09-04/m-and-s-hackers-claim-to-be-behind-jaguar-land-rover-cyber-attack` | [4 Sep 2025, 15:41 UTC](http://web.archive.org/web/20250904154135/https://www.itv.com/news/central/2025-09-04/m-and-s-hackers-claim-to-be-behind-jaguar-land-rover-cyber-attack) |

**S3, verbatim** — JLR's own words, the corporate-posture paragraph of the trigger doc:

> "JLR has been impacted by a cyber incident. We took immediate action to mitigate its impact by
> proactively shutting down our systems. We are now working at pace to restart our global applications
> in a controlled manner."

### ⚠️ Date correction: the attacker claim was **4 September**, not 3 September

`jlr_trigger_corpus.md` states the "Scattered Lapsus$ Hunters" attribution was reported on **3 Sep**
(§1 table, §2 S2, §3 body text, §4a, changelog). The evidence says **4 Sep**: the ITV syndication is
datelined 2025-09-04, the earliest Wayback capture is 4 Sep 16:23 UTC, and secondary accounts place
"Rey"'s Telegram post on 4 Sep.

**This does not threaten the leakage design** — 4 Sep is still inside B1 (Sep 1–7), so the attacker
identity was genuinely public within the trigger window, exactly as the corpus argues. Only the date
label is wrong.

**✅ Recommend:** correct the date to **4 September** throughout, and phrase the paper's version as
*"publicly reported by 4 September 2025"* — robust to any residual 3-vs-4 ambiguity, and it concedes
nothing.

- [ ] **Approve** the pinned sources + the date correction.

---

## Already closed — no action needed

- ✅ **Model pinned:** `qwen2.5:7b-instruct`, installed and downloaded 2026-08-13.
- ✅ **Leakage claim verified** and rewritten to rest on the Sep-2024 **release date**
  (`docs/model_cutoff_verification.md`) — no official Qwen2.5 cutoff exists.
- ✅ **GDELT re-pulled** with `gdeltdoc`, deduped, A1–A6 resolved on clean data.
- ✅ **Discrimination check** complete.
- ✅ **Codebook** drafted (v0.1 → v0.2 after your 30-comment pilot).

---

## What happens the moment you approve

1. I apply decisions 1–3 into `jlr_claims.md`, and 7–8 into `jlr_claims.md` + `jlr_trigger_corpus.md`.
2. I flip the header to **FROZEN v1.0** with a dated timestamp and commit it, so the freeze moment is
   recorded in git history — which is much stronger evidence than a date typed into a file.
3. From that point the instrument is untouchable, and every remaining task is execution.

**Then your only remaining job is labelling comments.**
