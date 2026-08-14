## **MiroFish Benchmark — Project Update and Plan** 

_Briefing for Dr. Oula Mardawi · Prepared by Sayed Qutob · June 2026_ 

## **Purpose of this document** 

After PCSAI, we did a deep methodology review of our paper to prepare it for journal submission and additional conferences. This document summarizes, in plain terms, what the review found, how we are fixing it, the new execution plan, and what we need from you to proceed. Nothing here changes the core idea of the paper — it strengthens how we defend it. 

## **What the review found** 

1. The abstract promises more than the paper delivers. Our current abstract reads like an experimental study (“scenarios will be tested, results will be compared”), but the methodology only designs a framework without running it. A journal reviewer would catch this immediately. The fix: actually execute part of the benchmark, so the paper contains real numbers. 

2. The cybersecurity framing does not exactly match what MiroFish does. MiroFish does not simulate attackers and defenders — it simulates how the public reacts to news about a crisis (opinion, panic, misinformation, polarization). We are repositioning the paper as forecasting the societal and informational dimension of cyber crises. This is honest, defensible, and arguably a more interesting problem. 

3. Our classification metrics had a hidden logical hole. Precision, recall, and F1 require knowing what counts as a “true negative” — something the system could have predicted but correctly did not. With open-ended predictions, that set is infinite. The fix is simple and elegant: before running any simulation, we write a fixed list of 20–40 candidate outcomes per scenario (a “closed claim taxonomy”), and score both the simulation and reality against that same list. This makes every confusion-matrix cell well-defined and keeps our classification-metrics approach fully intact. 

4. Training-data contamination. If we test the system on WannaCry, we are partly testing the AI models’ memory, because they have read everything about WannaCry. The solution is a two-scenario design, explained below. 

5. The single-model baseline we keep mentioning was never defined. We now define it precisely: the same trigger document and the same outcome checklist are given to one directly-prompted LLM, scored identically. Whatever the result, it is a publishable finding. 

## **The new execution plan (two scenarios)** 

**Scenario A — WannaCry 2017 (validation baseline).** Well documented, with published academic analysis of the public impact we can use as ground truth. Because models have memorized it, we use it to validate the methodology, and we additionally run “perturbed” versions (changing the country, sector, and dates in the input document) to test whether the system reasons rather than recalls — a technique with precedent in recent benchmark literature. 

**Scenario B — Jaguar Land Rover ransomware attack, August 2025 (genuine forecasting test).** This was the most financially damaging cyber incident in UK history (~£1.9 billion impact, five-week factory shutdown, a polarized national debate over a £1.5 billion government rescue loan). Critically, it happened after the training cutoff of the open models MiroFish runs on, so predictions about it are real forecasts, not memory. It has exactly the ingredients MiroFish claims to predict: a media cascade, a two-sided public debate, and public anxiety about jobs. 

**Ground truth from free, open data.** We verified feasibility: GDELT (a free global news database with sentiment scores, accessible through a simple Python package) gives us the media reaction; freely archived Reddit data dumps give us genuine public discussion to handcode; official statements (unions, MPs, advisories) complete the record. Twitter/X is no longer realistically accessible to academic researchers — we will state this openly as a scope limitation, which is standard practice now. The hand-coded dataset we produce becomes a released research artifact in its own right — possibly the most cited part of the paper longterm. 

## **What we need from you** 

1. An LLM API key with a small budget. MiroFish itself is open source and free, but every agent decision inside it is an LLM call. For our planned scale (a few hundred agents, several runs per scenario, plus the baseline), we estimate roughly $50–300 USD total depending on model choice — we will confirm with a precise cost model after Phase 1 and stay within whatever budget you approve. The baseline experiments alone cost only a few dollars. 

2. A Zep Cloud account (the memory service MiroFish uses for agents). It has a free tier we will try first; a small paid tier may be needed for full runs. 

3. Your feedback on the repositioning in point 2 above (“societal dimension of cyber crises”), since it slightly adjusts how we frame the title and abstract for the next submission. 

## **Timeline (about 8 weeks to the deadline)** 

|||
|---|---|
|**Weeks**|**Work**|
|||
|1–2|Revise paper framing (abstract, scope, taxonomy definition); build the<br>closed outcome checklists for both scenarios; collect trigger<br>documents.|
|2–5|Ground-truth construction: GDELT media timelines, Reddit coding with<br>a second coder for reliability; run the single-model baseline (cheap, no<br>infrastructure).|
|5–7|Full MiroFish runs (depends on API keys); score all systems on the<br>taxonomies.|
|7–8|Analysis, writing, and submission buffer.|



Important: the plan is designed so that even if API access is delayed, the corpus, ground truth, and baseline results alone already upgrade the paper substantially. The decision point on including full MiroFish numbers is around week 5, not now. 

