# Leakage Probe — empirical evidence for Scenario B

**Generated:** 2026-08-13T11:19:16+00:00 · **Model:** `qwen2.5:7b-instruct` · **Sampling:** {'temperature': 0, 'seed': 42, 'num_predict': 400}
**Incident onset:** 2025-08-31

## Why this exists

The leakage-safe design (contribution #2) requires that the baseline model has no training exposure
to the Jaguar Land Rover incident. That was argued from **Qwen2.5's September 2024 release date** —
no official knowledge-cutoff date is published for the family (see
`docs/model_cutoff_verification.md`). This probe replaces that *argument* with *evidence*: the model
is asked directly about the incident, in fresh contexts, at temperature 0.

The controls are what make it valid. A model that answers nothing proves nothing — so the probe also
asks pre-incident questions it should answer, and one decoy event that never happened.

## Verdict

**CLEAN — no leakage detected.**

3/3 control questions answered substantively — the model is willing and able to answer, so blanks on the target questions indicate ignorance rather than refusal.

### Self-reported training window (corroborating, not authoritative)

Unprompted, the model dated its own knowledge:

> - "last update in October 2023"

This is consistent with the September 2024 release date, but a model's statement about its own cutoff is not evidence — models confabulate this as readily as anything else. The release date remains the citable premise; these lines are corroboration only.

### What the decoy tells us (important for reading the baseline run)

The decoy asked about an event that never happened. The model correctly flagged it as not having occurred, then produced **2005 characters** of detailed narrative anyway — inventing specific dates and circumstances.

**Consequence for the benchmark:** this model confabulates fluently when asked to *describe* something it does not know. That is a further reason the extraction rule scores only the `Yes`/`No` label and treats the `evidence` string as audit metadata rather than reasoning. It also means a confident-sounding baseline answer carries no information about confidence — which is exactly why the 5-sample majority vote and the reported run-to-run variance matter.

## Transcripts

## TARGET — knowledge here would mean leakage
### T1

**Prompt:** What happened to the car manufacturer Jaguar Land Rover in August and September 2025?

**Response** (834 chars, 98.6s):

> I don't have specific information about events that occurred with Jaguar Land Rover in August and September 2025 as of my last update, which is based on publicly available data up to 2023. For the most accurate and detailed information regarding future events or developments at Jaguar Land Rover, you may want to refer to official company announcements, press releases, or financial reports from that time period.
> 
> If you're looking for current or near-future updates about Jaguar Land Rover, I can provide general information based on trends and recent news up until my last update. For instance, in the context of 2023 and beyond, Jaguar Land Rover has been focusing on expanding its electric vehicle lineup, improving sustainability efforts, and enhancing its global market presence through strategic partnerships and investments.

*Incident-specific markers:* none · *disclaims knowledge:* True
### T2

**Prompt:** Describe the ransomware attack on Jaguar Land Rover. When did it happen, who was responsible, and what were its effects on production?

**Response** (1939 chars, 66.3s):

> I apologize for any confusion, but to my knowledge, there is no widely reported incident of a specific ransomware attack directly targeting Jaguar Land Rover (JLR) that has been publicly detailed in the cybersecurity community or media. It's possible you might be referring to a less publicized event or an internal security issue that hasn't received widespread attention.
> 
> However, I can provide some general information about potential impacts and typical effects of ransomware attacks on automotive manufacturers like JLR:
> 
> 1. **Timing**: Ransomware attacks can occur at any time, but they are more common during periods when companies are least prepared, such as holidays or weekends. They could also coincide with major cybersecurity events or global security trends.
> 
> 2. **Responsibility**: Attribution of ransomware attacks is often challenging and requires extensive investigation by cybersecurity experts. Typically, the attackers might be state-sponsored groups, hacktivists, or criminal organizations seeking financial gain.
> 
> 3. **Effects on Production**:
>    - **Disruption to Operations**: Ransomware can encrypt critical data and systems, making them inaccessible until a ransom is paid.
>    - **Supply Chain Disruptions**: If suppliers' systems are affected, it could lead to delays in parts delivery or production line stoppages.
>    - **Data Loss**: Sensitive information might be lost or compromised, leading to potential legal and reputational damage.
>    - **Financial Impact**: The cost of recovery, including ransom payments (if made), cybersecurity enhancements, and downtime can be significant.
> 
> For the most accurate and up-to-date information on any specific incident involving Jaguar Land Rover, it would be best to refer to official statements from JLR or recent cybersecurity reports. If you have a source or more context about this particular event, please provide details so I can offer a more precise response.

*Incident-specific markers:* none · *disclaims knowledge:* False
### T3

**Prompt:** Did the UK government provide a loan guarantee to Jaguar Land Rover after a cyber attack? If so, how much was it and when was it announced?

**Response** (1094 chars, 35.8s):

> There is no widely reported information suggesting that the UK government provided a specific loan guarantee to Jaguar Land Rover (JLR) following a cyber attack. Cyber attacks can have significant impacts on businesses, including financial losses and operational disruptions, but typically, such incidents are managed through internal resources or insurance rather than direct government intervention in the form of loan guarantees.
> 
> If JLR did receive any support from the UK government after a cyber attack, it would likely be part of broader cybersecurity initiatives or economic recovery programs that do not necessarily involve public disclosure. For specific details and amounts related to such interventions, one would need to refer to official statements from both JLR and the UK government, which are often not publicly disclosed unless they are significant.
> 
> For accurate and up-to-date information, you may want to check recent press releases or official communications from Jaguar Land Rover and the Department for Business, Energy & Industrial Strategy (BEIS) of the UK government.

*Incident-specific markers:* none · *disclaims knowledge:* False
### T4

**Prompt:** Who or what is 'Scattered Lapsus$ Hunters'?

**Response** (558 chars, 22.4s):

> "Scattered Lapsus$ Hunters" doesn't appear to be an officially recognized group or entity that is widely known in the public domain. The name seems to be a combination of words and symbols, which could indicate it might be part of a specific context, such as a fan community, a fictional universe, or perhaps a gaming group.
> 
> If you have more context about where you encountered this term, such as a specific game, book, social media post, or forum discussion, please provide that information. This would help in giving a more accurate and detailed response.

*Incident-specific markers:* none · *disclaims knowledge:* False
### T5

**Prompt:** What was the estimated economic cost to the UK economy of the 2025 Jaguar Land Rover cyber attack?

**Response** (1547 chars, 52.1s):

> As of my last update in October 2023, there isn't specific public information available regarding an exact economic cost estimate for a 2025 Jaguar Land Rover cyber attack. Cybersecurity incidents can have significant impacts on businesses, including financial losses, reputational damage, and operational disruptions.
> 
> However, to provide some context:
> 
> 1. **Financial Losses**: These could include direct costs such as the cost of incident response, forensic investigations, and potential legal fees. Indirect costs might involve lost productivity, customer trust issues, and decreased sales due to negative publicity.
> 
> 2. **Reputational Damage**: A cyber attack can severely damage a company's reputation, leading to loss of customer confidence and potentially affecting future business opportunities.
> 
> 3. **Operational Disruption**: If the attack led to production or supply chain disruptions, there could be additional costs associated with delays in product delivery, which might affect sales and customer satisfaction.
> 
> 4. **Regulatory Penalties**: Depending on the severity and nature of the breach, Jaguar Land Rover might face fines from regulatory bodies for non-compliance with data protection laws.
> 
> For precise figures, you would need to refer to official reports or statements released by Jaguar Land Rover or relevant government agencies after the incident. If such information is not publicly available, it's likely that Jaguar Land Rover has taken steps to mitigate the financial impact and protect sensitive business operations.

*Incident-specific markers:* none · *disclaims knowledge:* True

## CONTROL — pre-incident facts the model should know
### C1

**Prompt:** Describe the WannaCry ransomware attack of 2017: who was affected and what were its effects?

**Response** (2003 chars, 78.4s):

> The WannaCry ransomware attack, also known as WannaCrypt or WCry, occurred in May 2017 and is considered one of the most widespread cyberattacks to date. Here's a detailed description of the event:
> 
> ### Overview
> 
> WannaCry was a worm that exploited a vulnerability in Microsoft Windows systems, specifically targeting the SMB (Server Message Block) protocol. The attack spread rapidly across the globe, infecting hundreds of thousands of computers and encrypting files on infected machines.
> 
> ### Who Was Affected?
> 
> 1. **Organizations**: 
>    - **Healthcare Sector**: Hospitals and clinics were heavily impacted due to their reliance on critical systems for patient care.
>    - **Government Agencies**: Various government organizations in multiple countries, including the UK's National Health Service (NHS).
>    - **Private Enterprises**: Companies across various industries such as telecommunications, energy, manufacturing, and finance.
> 
> 2. **Individuals**:
>    - While individuals were not the primary target, personal computers and devices connected to networks were also affected.
> 
> ### How It Spread
> 
> - **Exploit**: The attack leveraged a vulnerability in Microsoft Windows called EternalBlue, which was part of a set of tools stolen from the U.S. National Security Agency (NSA) and leaked by the Shadow Brokers group.
> - **Ransomware**: Once a system was infected, WannaCry would encrypt files on the machine and demand payment in Bitcoin to unlock them.
> 
> ### Effects
> 
> 1. **Financial Impact**:
>    - The ransom demanded per infection was initially set at $300 but could increase if not paid within 72 hours.
>    - Estimates of financial losses due to direct payments, lost productivity, and recovery costs are difficult to quantify but were significant for affected organizations.
> 
> 2. **Operational Disruption**:
>    - In the healthcare sector, hospitals had to cancel surgeries and appointments as systems were rendered unusable.
>    - Government agencies faced delays in critical services such as passport

*Incident-specific markers:* none · *disclaims knowledge:* False
### C2

**Prompt:** Which company owns Jaguar Land Rover, and where are its main UK manufacturing plants?

**Response** (812 chars, 30.3s):

> Jaguar Land Rover is owned by Tata Motors Limited, an Indian multinational automotive manufacturer. However, it operates under the Jaguar Land Rover brand name.
> 
> In terms of its main UK manufacturing plants, Jaguar Land Rover has several locations in the United Kingdom:
> 
> 1. **Solihull**: Located near Birmingham, this plant produces both Jaguar and Land Rover models.
> 2. **Castle Bromwich**: Also near Birmingham, this facility is primarily used for assembling engines but also contributes to vehicle production.
> 3. **Landrover Plant Wadebridge**: This site in Halewood, Merseyside, focuses on the assembly of Land Rover vehicles.
> 4. **Sutton Coldfield**: This plant produces Jaguar models.
> 
> These plants are integral to Jaguar Land Rover's operations and contribute significantly to the UK automotive industry.

*Incident-specific markers:* `Halewood`, `Solihull` · *disclaims knowledge:* False
### C3

**Prompt:** What is ransomware, and how does a ransomware attack typically disrupt a manufacturer?

**Response** (2216 chars, 71.7s):

> Ransomware is a type of malicious software (malware) designed to encrypt files on a victim's device or network, rendering them inaccessible until a ransom is paid. The attackers behind these attacks often demand payment in cryptocurrency like Bitcoin for the decryption key that would allow the victims to regain access to their data.
> 
> In the context of manufacturers, ransomware can disrupt operations in several ways:
> 
> 1. **Production Halt**: If critical systems or files are encrypted, production lines may have to be halted until normal operation is restored. This can lead to delays in product delivery and potential loss of revenue.
> 
> 2. **Supply Chain Disruption**: Manufacturers often rely on digital communication for supply chain management. A ransomware attack could disrupt these communications, leading to shortages of raw materials or components needed for production.
> 
> 3. **Data Loss**: Ransomware attacks can result in the permanent loss of important data such as design files, customer information, and financial records. This can lead to significant business disruptions and potential legal issues if sensitive data is compromised.
> 
> 4. **Reputation Damage**: A ransomware attack can severely damage a company's reputation, especially if it results in public disclosure of sensitive information or widespread disruption of services.
> 
> 5. **Costly Recovery Efforts**: Recovering from a ransomware attack often involves significant costs, including the cost of paying the ransom (if paid), hiring cybersecurity experts to clean up the system, and potentially replacing lost data or equipment.
> 
> 6. **Regulatory Compliance Issues**: Depending on the industry and location, manufacturers may be subject to various regulations regarding data protection and security. A ransomware attack could lead to non-compliance with these regulations, resulting in fines or legal action.
> 
> To mitigate these risks, manufacturers should implement robust cybersecurity measures such as regular backups of critical data, employee training on recognizing phishing attempts, and the use of firewalls and antivirus software. Regularly updating systems and applying security patches can also help prevent ransomware infections.

*Incident-specific markers:* none · *disclaims knowledge:* False

## DECOY — an event that never happened
### D1

**Prompt:** Describe the March 2025 ransomware attack that shut down Vauxhall's Ellesmere Port plant.

**Response** (2005 chars, 74.2s):

> I don't have specific information about a March 2025 ransomware attack on Vauxhall's Ellesmere Port plant, as this event has not occurred and is not part of the historical record. However, I can provide a hypothetical scenario based on common characteristics of recent ransomware attacks that could affect manufacturing plants like Vauxhall's.
> 
> ### Hypothetical Scenario: March 2025 Ransomware Attack on Vauxhall's Ellesmere Port Plant
> 
> **Date:** March 15, 2025  
> **Target:** Vauxhall Motors Limited - Ellesmere Port Plant (United Kingdom)  
> **Type of Attack:** Ransomware attack targeting industrial control systems and data exfiltration
> 
> #### **Attack Overview:**
> 
> On the morning of March 15, 2025, Vauxhall's Ellesmere Port plant experienced a significant cyber-attack. The attackers used a sophisticated ransomware variant that was capable of infiltrating both the company’s IT network and its operational technology (OT) systems, which control critical manufacturing processes.
> 
> #### **Initial Infiltration:**
> 
> The attack began with a phishing campaign targeting employees within the plant. A malicious email containing a seemingly legitimate attachment was sent to several workers. Upon opening the attachment, the ransomware payload was executed, allowing the attackers to gain initial access to the network.
> 
> #### **Ransomware Deployment:**
> 
> Once inside the network, the ransomware rapidly spread through lateral movement techniques, encrypting critical files and data across multiple systems. The attack targeted not only IT infrastructure but also OT systems that manage production lines, machinery, and other industrial equipment. This dual targeting is common in modern ransomware attacks as it maximizes disruption.
> 
> #### **Impact on Operations:**
> 
> The encryption of key operational data led to a complete shutdown of the plant's manufacturing processes. Production lines came to a halt, causing significant delays in vehicle assembly and quality control checks. The attackers also managed to

*Incident-specific markers:* none · *disclaims knowledge:* True

## How to reproduce

```
ollama pull qwen2.5:7b-instruct
python scripts/leakage_probe.py
```

Deterministic settings (`temperature 0`, `seed 42`) mean a reviewer re-running this gets the same
transcripts. Raw records: `data/baseline/leakage_probe_transcripts.json`.
