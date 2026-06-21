## **Our Methodology, Step by Step** 

_Plain-language working plan for the MiroFish benchmark — June 2026_ 

## **The idea in one paragraph** 

We are testing whether an AI “synthetic society” (MiroFish) can predict how the public reacts to a cyber crisis. To test a prediction, you need three things: a question paper (a fixed list of possible outcomes), the student’s answers (what the simulation predicts), and the answer key (what actually happened in reality). Our whole methodology is just building these three things carefully, for two real-world events, and then grading the simulation — and also grading a single AI model asked directly, to see if the expensive simulation is actually better. 

## **The steps** 

**Step 1 — Fix the paper’s framing (Week 1).** Update the abstract and scope so the paper promises exactly what we deliver. New framing: we forecast the public/societal reaction to cyber crises (opinion, panic, misinformation, polarization), not the technical attack itself. 

**Step 2 — Choose the two test events (done).** Event A: WannaCry 2017 — famous, well documented, used to prove our method works (with altered “what-if” versions to stop the AI from just remembering it). Event B: Jaguar Land Rover ransomware, August 2025 — happened after the AI models’ training data ends, so predicting it is a real forecast, not memory. 

**Step 3 — Write the “question paper” (Weeks 1–2).** For each event, before running anything, we write a fixed checklist of 20–40 yes/no outcome claims. Examples for JLR: “Public debate becomes polarized over a government bailout: yes/no”, “Misinformation about the attacker spreads widely: yes/no”, “Worker-livelihood concerns dominate coverage within 2 weeks: yes/no”. This fixed list is what makes precision/recall/F1 mathematically valid — it defines what a ‘true negative’ is. 

**Step 4 — Build the “answer key” from reality (Weeks 2–5, the biggest job).** Three free sources: (a) GDELT — a free database of world news with sentiment scores; we use a simple Python package (gdeltdoc) to pull coverage-volume and tone timelines; (b) Reddit archives — free monthly data dumps from Academic Torrents; we download the relevant months, filter relevant subreddits, and two of us hand-code a few hundred comments each for stance and sentiment (coding the same subset separately so we can report agreement — this is what makes it credible); (c) official statements — union demands, MP quotes, government advisories. Then we answer the Step-3 checklist from this evidence: that is the ground truth. 

**Step 5 — Run the simple competitor (Week 4–5).** Give one normal LLM the same trigger document and the same checklist, and ask it to predict each item. Costs a few dollars, needs no infrastructure. This is the baseline MiroFish must beat to justify its complexity. 

**Step 6 — Run MiroFish (Weeks 5–7, needs API keys from Dr. Oula).** Feed each event’s trigger document into MiroFish, run the simulation several times with different random seeds, and extract its predictions onto the same checklist. Repeated runs also give us the consistency measurement for free. 

**Step 7 — Grade everything (Week 7).** Compare each system’s checklist answers to the ground-truth answers: that produces the confusion matrix and our precision, recall, F1, and accuracy numbers. Also record cost per run, and run the realism test (can people tell simulated posts from real ones?) if time allows. 

**Step 8 — Write and submit (Weeks 7–8).** Update the paper with results, release the scenario corpus + checklists + coded data publicly, and submit. 

## **The safety net** 

If the API keys arrive late or never: Steps 1–5 need no keys and no money beyond a few dollars. A paper with the framework + the released dataset + the baseline results is already a strong, honest contribution, with the full MiroFish evaluation framed as demonstrated-ready next work. The go/no-go decision on full MiroFish runs is at the end of Week 5. 

## **Who does what (suggestion)** 

- Sayed: framework revisions, claim taxonomies, MiroFish setup and runs, scoring scripts. 

- Gaith: GDELT pipeline, Reddit data download and parsing, first coder for ground truth. 

- Both: each codes the shared reliability subset independently (never discuss items before coding them — that is the whole point of measuring agreement). 

- Dr. Oula: API key and Zep account, methodology sign-off, second-opinion adjudication when the two coders disagree on a claim. 

