# **From Single Models to Synthetic Societies: A Benchmark Framework for Multi-Agent Social Simulation in National Cyber Crisis Forecasting** 

## _A Case Study of MiroFish_ 

Oula Mardawi · Sayed Qutob · Gaith Salameh 

Department of Computer Engineering, An-Najah National University _Correspondence: oula.mardawi@najah.edu_ 

## **Abstract** 

National cyber crises do not end at the technical perimeter. Incidents such as the WannaCry outbreak (2017) and the Jaguar Land Rover ransomware shutdown (2025) show that public panic, misinformation cascades, and polarized debates over blame and government response shape the real cost and trajectory of an incident as much as the malware itself. A new class of AI systems — LLM-based multi-agent social simulations such as MiroFish — promises to forecast this societal dimension: given a trigger document describing an unfolding crisis, hundreds of AI agents with distinct personas interact on a simulated social network and produce emergent predictions of opinion shift, polarization, and information spread. However, no standardized benchmark exists for evaluating whether such predictions can be trusted, and MiroFish itself has no published quantitative evaluation. 

This paper presents, to our knowledge, the first formal benchmark framework for LLM-based multi-agent social simulation systems, using MiroFish as the reference case. The framework is organized around five evaluation dimensions — prediction accuracy, agent behavior realism, emergent behavior quality, consistency, and efficiency/scalability — and is anchored by a closed claim taxonomy: a finite, pre-registered list of candidate outcomes defined per scenario before any simulation is run, so that simulation outputs and real-world ground truth can both be scored against the same set of testable claims using standard classification metrics (precision, recall, F1-score, and accuracy from confusion matrices). 

We further specify a leakage-aware, two-scenario evaluation design that separates genuine forecasting ability from training-data recall: a counterfactually perturbed historical scenario (WannaCry 2017) serves as a methodology-validation baseline, while a post-training-cutoff scenario (the Jaguar Land Rover attack, August 2025) provides a true forecasting test for the open-weight models the system runs on. Ground truth is built entirely from open data — GDELT media coverage and tone records, archived Reddit public discussion, and documented stakeholder statements — with human coding and inter-coder reliability reporting. A direct-prompting single-model baseline is scored against the identical claim taxonomy, making the multi-agent versus single-model comparison concrete and fair. The framework is designed around MiroFish but is system-agnostic: any LLM-based social simulation system can be scored with the same instruments. The curated scenario corpus, claim taxonomies, and coded ground truth are released as a reusable community artifact. 

**Keywords:** Multi-Agent Systems, LLM-Based Social Simulation, AI Benchmarking, Cyber Crisis Forecasting, Synthetic Societies, Evaluation Methodology, National Cybersecurity 

## **Research Objective** 

This study addresses two questions. First, how can the predictive outputs of an LLM-based multi-agent social simulation system be rigorously and reproducibly evaluated, given that such systems produce emergent, distributional outcomes rather than single answers? Second, does multi-agent social simulation provide more accurate and more useful forecasts of public 

reaction to national cyber crises than a single model prompted directly — when both are scored against the same closed set of testable claims? 

As a secondary objective, the study examines how system configuration choices — agent count, persona generation strategy, and underlying model selection — affect benchmark scores, identifying the conditions under which simulation-based forecasting performs best. 

## **Scope and Positioning** 

A note on scope is essential. MiroFish does not model attackers, defenders, or the technical evolution of an intrusion. It models how a population reacts to information about a crisis. Our framework therefore targets the societal and informational dimension of cyber crises: public sentiment trajectories, panic and trust erosion, misinformation spread, faction formation, and polarized policy debate following an incident. This dimension is operationally critical — crisis communication, government response, and economic confidence all depend on it — and it is precisely the dimension that simulation systems of this class are built to predict. Framing the contribution this way aligns the evaluation instrument with what the system under test actually produces. 

## **Methodology** 

The methodology is structured in four phases. Each phase builds on the one before it: we cannot propose a benchmark without first understanding the system, we cannot claim a gap without systematically surveying what exists, and we cannot claim the benchmark is computable without executing it. 

## **Phase 1 — Technical Analysis of MiroFish** 

MiroFish is an open-source multi-agent social simulation engine. It takes a document as input (a news article, a policy draft, an official statement) and produces an emergent prediction of how a population would react, expressed as patterns of opinion shift, polarization, and information spread across a simulated social network [2, 3, 4]. 

The system runs a five-stage pipeline: document ingestion and entity extraction via a two-pass LLM process [3]; knowledge graph construction using GraphRAG, with extracted entities and relationships stored as typed nodes and edges in a persistent graph database [4]; agent persona generation, in which each agent receives a personality profile, opinion bias, influence level, and persistent memory via Zep Cloud; social simulation through the OASIS engine by CAMEL-AI, which supports Twitter-like and Reddit-like environments with up to one million agents across 23 social action types [1]; and report generation via a ReportAgent implementing the ReACT reasoning pattern, which synthesizes simulation logs into a structured prediction report [4]. 

Phase 1 documents this pipeline at a pinned repository commit (so the analyzed system is reproducible), identifies design choices with direct evaluation implications — GraphRAGbased agent grounding rather than flat RAG, the documented OASIS herd-bias limitation [1], and the dependency on a proprietary hosted memory service (Zep Cloud) as a reproducibility consideration — and produces a cost model: the number of LLM calls and memory operations per simulation run as a function of agent count and rounds. This cost model feeds directly into the efficiency dimension of the benchmark. 

## **Phase 2 — Systematic Literature Gap Analysis** 

We survey the evaluation landscape across three bodies of literature, using a documented search protocol (databases, query strings, inclusion and exclusion criteria, and a table of near- 

miss frameworks with the reason each does not constitute a reusable benchmark). A claim of absence is only as strong as the search behind it, so the protocol itself is reported. 

Multi-agent AI benchmarking: frameworks such as AgentBench [5], MultiAgentBench [6], and CLEAR [9] provide solid methodology for task-completing agents — success rate, tool-calling accuracy, cost per run, multi-run consistency — but assume a correct answer exists to compare against. Social simulation systems generate distributions of emergent outcomes, not task completions. 

Social simulation validation: OASIS validates its own outputs against real Twitter and Reddit data using information propagation metrics and polarization experiments [1]; opinion dynamics work compares simulated and real population distributions [7, 11]. These are the right ingredients, but they are applied system-by-system and phenomenon-by-phenomenon, never assembled into a reusable benchmark suite. 

Generative agent-based modeling validation: a 2025 systematic review finds validation to be the central unsolved challenge for this system class — most papers test internal consistency, not external validity against reality — and notes that LLMs may make the problem harder due to their opacity and stochasticity [8]. 

**Key finding:** no standardized, reusable benchmark framework exists for LLM-based multiagent social simulation systems, and MiroFish has no published quantitative evaluation. The gap is real, documentable, and now documented with a reproducible search protocol. 

## **Phase 3 — Benchmark Framework Design** 

The framework's central instrument is the closed claim taxonomy. For each evaluation scenario, a finite list of candidate outcome claims (typically 20–40) is defined before any simulation is run, spanning opinion direction, polarization occurrence and sides, cascade and panic phenomena, stakeholder responses, and coarse timeline bands. Both the simulation's report and the real-world record are then coded against this same list. This design solves the problem that otherwise undermines classification metrics for emergent outputs: without a closed prediction space, the set of true negatives is unbounded and undefined, and precision becomes trivially gameable by predicting less. With a closed taxonomy, every cell of the confusion matrix (TP, FP, TN, FN) is well-defined, and precision, recall, F1-score, and accuracy are meaningful. 

The five evaluation dimensions, and how each is measured: 

- **Prediction accuracy.** Claims asserted by the simulation report are matched against ground-truth coding of the real-world record on the closed taxonomy and scored with classification metrics. Claim coding is performed by two independent human coders with inter-coder reliability reported. 

- **Agent behavior realism.** Operationalized as a discrimination test: blinded human judges classify samples of simulated and real social media posts as real or simulated. The judges’ confusion matrix is the realism measurement — a simulation is realistic to the extent that informed judges cannot separate its outputs from reality. This keeps the dimension within the classification-metric family while giving it a concrete, established operationalization. 

- **Emergent behavior quality.** A checklist of emergent phenomena (echo chamber formation, cascade occurrence, faction structure, polarization direction) is coded as present or absent in both the simulation and the real record, and the agreement is scored as binary classification. This deliberately trades magnitude information for interpretability and cross-system comparability. 

- **Consistency.** The same scenario is run under multiple random seeds; claim-level outputs are compared across runs. Each run’s claim set is scored against the cross- 

run majority as a classification task, and standard agreement coefficients are reported alongside as a robustness check, since inter-run agreement is the construct being measured. 

- **Efficiency and scalability.** Cost per forecast (LLM tokens, API spend, memory operations, wall-clock time) as a function of agent count. This dimension is reported as cost–quality curves rather than confusion matrices, because scalability is a measurement of resource behavior, not of classification correctness. Recent survey work identifies cost-efficiency as a near-universally missing requirement in agent benchmarks [10]; treating it as a first-class reported dimension addresses that gap directly. 

The framework is grounded in prior literature (every metric appears in at least one validated prior study), practically computable (requiring only the system under test, the scenario corpus, and open data and tools), and system-agnostic in principle: because scoring operates on claims extracted against the taxonomy, any system that can produce a forecast report — including a single prompted LLM — can be scored with the identical instrument. The singlemodel baseline in Phase 4 demonstrates this agnosticism in practice. 

## **Phase 4 — Empirical Execution** 

Phase 4 executes the framework using a leakage-aware, two-scenario design. 

**Scenario A — validated historical baseline (WannaCry, 2017).** WannaCry offers partly preexisting ground truth: peer-reviewed impact analysis of the NHS disruption [14] and official government reporting. Because every modern LLM has memorized WannaCry, this scenario is used to validate the benchmark methodology rather than to claim forecasting ability, and is additionally run in counterfactually perturbed variants — altering victim, sector, country, and dates in the trigger document — following recent benchmark-decontamination practice [15], to test whether the system produces internally consistent reactions rather than regurgitating memorized facts. 

**Scenario B — post-cutoff forecasting test (Jaguar Land Rover ransomware attack, August 2025).** The JLR incident — reported as the most financially damaging cyber event in UK history, with a five-week production shutdown, an estimated £1.9 billion economic impact, and a politically polarized public debate over a £1.5 billion government loan guarantee [16] — postdates the training data of the open-weight models used in execution (e.g., Llama 4, cutoff August 2024 per Meta's official model card; DeepSeek-V3, reported cutoff July 2024). For the model actually executed in this work, `qwen2.5:7b-instruct`, we rely on the **release date** rather than a stated cutoff: no official knowledge-cutoff date is published for the Qwen2.5 family, and its September 2024 release places all training data at least eleven months before the incident window, making training exposure impossible. Predictions on this scenario are therefore genuine forecasts, not recall. The scenario offers exactly the output variables MiroFish predicts: a measurable media information cascade, a clean two-sided polarization (taxpayer bailout versus supply-chain protection), and a documented panic and livelihood dimension. 

**Ground truth construction.** For each scenario, the real-world record is assembled from open sources: GDELT coverage-volume and tone timelines for the media cascade dimension; archived Reddit submissions and comments (publicly available monthly dumps) hand-coded for stance, sentiment, and opinion shift with a documented codebook and a second-coder reliability subset; and documented stakeholder statements (unions, members of parliament, official advisories). We state explicitly that “public reaction” in this study means media coverage and tone plus archived online public discussion plus documented stakeholder statements — not survey-based opinion polling — and we document the current inaccessibility of the Twitter/X API to academic researchers as a scoping limitation. 

**Baseline.** A direct-prompting single-model baseline receives the identical trigger document and the identical closed claim taxonomy, and is scored identically. This operationalizes the multi-agent versus single-model comparison that motivates the work, and treats either outcome — simulation superiority or parity — as a legitimate, reportable finding. 

**Prioritization.** Execution is staged by resource dependency: the scenario corpus, claim taxonomies, ground-truth coding, and single-model baseline require no simulation infrastructure and are completed first; full MiroFish runs across seeds and configurations follow as API resources permit, with the prediction-accuracy and consistency dimensions prioritized as the most data-rich. 

## **Main Contribution** 

This work makes four contributions. First, a formal, five-dimension benchmark framework for LLM-based multi-agent social simulation systems — to our knowledge the first of its kind — anchored by closed claim taxonomies that make emergent outputs scoreable with standard, interpretable classification metrics. Second, a leakage-aware evaluation design that explicitly separates forecasting from memorization through paired historical-perturbed and post-cutoff scenarios; we are not aware of prior social-simulation evaluations that control for training-data contamination this way. Third, a released, reusable scenario corpus: trigger documents, closed claim taxonomies, and human-coded ground truth with reliability statistics, built entirely from open data — an artifact other research groups can apply to their own systems directly. Fourth, an executed comparison between simulation-based forecasting and direct singlemodel prompting on identical instruments, which both demonstrates the framework’s systemagnosticism and provides the first quantitative evidence on whether the multi-agent approach earns its additional cost. 

## **Impact** 

MiroFish-class systems are already being used to inform real decisions in public relations strategy, policy testing, financial sentiment forecasting, and crisis communication planning. Organizations are acting on simulation outputs without any principled way to know whether those outputs are trustworthy. A benchmark framework is not an academic exercise; it is a prerequisite for responsible deployment. 

On the research side, a 2025 survey of 120 agent evaluation frameworks identified requirements missing across virtually all existing benchmarks, particularly multi-step granular evaluation and cost-efficiency measurement [10]. Our work closes part of this gap for the social-simulation subfield, which has challenges general agent benchmarks were never designed for: emergent outputs with no single correct answer, social-science validation standards, and stochastic LLM behavior across many rounds. By reporting cost per forecast alongside forecast quality, the framework also gives practitioners the comparison that actually drives deployment decisions: is an expensive synthetic society better than one well-prompted model, and by how much, per dollar? 

If adopted, the framework gives researchers a shared vocabulary and a standard experiment suite, and gives practitioners a checklist: Has the system been validated against real propagation data? On scenarios its models could not have memorized? Do its outputs remain consistent across runs? These questions currently have no standard process for answering. 

Finally, this work demonstrates that meaningful AI-systems research is possible without highcompute infrastructure. The framework, the corpus, the ground-truth coding, and the baseline comparison are built from open-source systems, open data, and careful human annotation. That kind of research is accessible, reproducible, and directly useful to the community — including research communities outside well-resourced institutions. 

## **Written Summary** 

Social media shapes how millions of people form opinions, respond to events, and spread information. Researchers and organizations have started using AI systems to simulate this 

process: building artificial societies of AI agents that interact on simulated social platforms and produce predictions about how real populations might behave. MiroFish is one such system. It takes a document, builds a knowledge graph of the key actors, generates hundreds of AI agents with distinct personalities and memories, and runs them through a social media simulation where they post, debate, and influence each other. The result is an emergent pattern: which opinions gained traction, which factions formed, how quickly information spread. 

The problem is that nobody has formally evaluated whether systems like MiroFish actually work. There is no standard test, and no agreed-upon way to say one simulation was accurate and another was not — even though real decisions are already being made on the basis of such simulations. Worse, the obvious way to test them — against famous historical events — is contaminated, because the language models inside these systems have already read everything ever written about those events. 

This paper provides the missing measurement framework. We define five evaluation dimensions with concrete, computable metrics anchored in a simple device: before running any simulation, we write down a fixed list of candidate outcomes for the scenario, and then score both the simulation and reality against that same list. We test on two kinds of scenarios — a well-documented historical event with deliberately altered details, and a recent event that occurred after the AI models’ training data ends — so that genuine forecasting can be distinguished from memory. And we compare the full multi-agent simulation against a single AI model asked the same questions directly, so the added complexity of synthetic societies has to prove its worth. Everything — the scenarios, the outcome lists, the coded ground truth — is released for other researchers to reuse. 

## **References** 

[1] Yang, Z., Zhang, Z., Zheng, Z., et al. (2024). OASIS: Open Agent Social Interaction Simulations with One Million Agents. arXiv:2411.11581. Shanghai AI Laboratory / CAMEL-AI / Oxford. 

[2] MiroFish (2026). 666ghj/MiroFish — A Simple and Universal Swarm Intelligence Engine. GitHub. https://github.com/666ghj/MiroFish 

[3] amadad/mirofish (2026). Multi-agent AI prediction engine — digital sandbox for scenario simulation. GitHub. https://github.com/amadad/mirofish 

[4] DeepWiki (2026). 666ghj/MiroFish — System Architecture and User Guide. https://deepwiki.com/666ghj/MiroFish 

[5] Liu, X., et al. (2023). AgentBench: Evaluating LLMs as Agents. arXiv:2308.03688. ICLR 2024. 

[6] Zhu, K., et al. (2025). MultiAgentBench: Evaluating the Collaboration and Competition of LLM Agents. arXiv:2503.01935. ACL 2025. 

[7] Mi, Q., Yang, M., Yu, X., et al. (2025). MF-LLM: Simulating Population Decision Dynamics via a Mean-Field Large Language Model Framework. arXiv:2504.21582. 

[8] PMC Systematic Review (2025). Validation is the central challenge for generative social simulation: a critical review of LLMs in agent-based modeling. PMC12627210. 

[9] CLEAR Framework (2025). Beyond Accuracy: A Multi-Dimensional Framework for Evaluating Enterprise Agentic AI Systems. arXiv:2511.14136. 

[10] KDD Survey (2025). Evaluation and Benchmarking of LLM Agents: A Survey. KDD 2025 / arXiv:2507.21504. 

[11] Banisch, S. & Olbrich, E. (2024). Validating Argument-Based Opinion Dynamics with Survey Experiments. JASSS 27(1):17. 

[12] Agent-Based Simulation of Online Social Networks and Disinformation (2025). arXiv:2512.22082. 

[13] Bal, B. (2026). MiroFish: Multi-Agent Swarm Intelligence for Predictive Simulation. Medium. 

[14] Ghafur, S., et al. (2019). A retrospective impact analysis of the WannaCry cyberattack on the NHS. npj Digital Medicine 2:98. 

[15] LastingBench (2025). Defend Benchmarks Against Knowledge Leakage. arXiv:2506.21614. EMNLP Findings 2025. 

[16] Cyber Monitoring Centre (2025). Economic impact assessment of the Jaguar Land Rover cyber event. October 2025. (UK economic impact estimated at £1.9 billion across 5,000+ organisations.) 

[17] The GDELT Project. Global Database of Events, Language, and Tone — DOC 2.0 API. https://www.gdeltproject.org 

[18] Watchful1 / arctic_shift (2025–2026). Reddit submissions and comments archive dumps. Academic Torrents. 

