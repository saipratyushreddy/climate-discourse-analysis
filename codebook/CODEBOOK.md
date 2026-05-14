# Climate Communication Codebook
## Frame Definitions, Sentiment Codes & Coding Instructions

**Project:** Climate Change Discourse Analysis on Reddit
**Version:** 1.0
**Author:** Sai Pratyush Reddy Kasara

---

## Overview

This codebook defines the coding scheme used to classify Reddit posts about climate change into one of seven **communication frames**. A frame is the dominant perspective or angle from which a post approaches the topic of climate change.

Each post receives:
- One **primary frame** (the dominant angle)
- One optional **secondary frame** (if a second frame is clearly present)
- One **sentiment label** (overall tone of the post)

---

## Part 1: Frame Definitions

### URG — Urgency / Crisis

**Definition:** The post emphasises the immediate, catastrophic, or existential nature of climate change. Language conveys alarm, emergency, or that time is running out.

**Keywords:** urgent, crisis, emergency, tipping point, catastrophe, catastrophic, dire, imminent, apocalypse, existential threat, running out of time, code red, point of no return, worse than expected

**Example posts:**
> *"Scientists warn we've crossed 3 tipping points simultaneously. This is a code red emergency."*
> *"We have less than 10 years before irreversible damage. The window is closing."*

**Code when:** The primary message is that climate change is an immediate, severe threat demanding urgent action — regardless of whether a solution is proposed.

**Do NOT code URG when:** The post discusses long-term scientific projections without alarm language, or when urgency is implied but not the main focus.

---

### SOL — Solutions

**Definition:** The post focuses on technological, political, behavioural, or economic solutions to climate change. The tone is typically constructive or optimistic.

**Keywords:** innovation, renewable, green jobs, clean energy, solar, wind power, electric vehicle, battery storage, carbon capture, net zero, energy transition, green new deal, opportunity, invest in, technology

**Example posts:**
> *"Solar energy now cheaper than coal in 90% of the world. The transition is accelerating."*
> *"New battery technology could make EVs cheaper than gas cars by 2026."*

**Code when:** The dominant message is about what can be done, is being done, or should be done to address climate change.

**Do NOT code SOL when:** Solutions are mentioned only in passing and the main frame is urgency, science, or economics.

---

### ECO — Economic

**Definition:** The post centres on the financial, employment, or economic dimensions of climate change or climate policy — whether costs, benefits, job losses, or market opportunities.

**Keywords:** cost, jobs, economy, GDP, profit, expensive, affordable, investment, market forces, financial impact, inflation, energy prices, tax, subsidy, trade, economic growth

**Example posts:**
> *"The green transition will cost 4 million coal jobs. Who pays for that?"*
> *"Carbon pricing is the most cost-effective climate policy available."*

**Code when:** The central argument is about money, jobs, or economic consequences — either supporting or opposing climate action on economic grounds.

---

### SKP — Skepticism / Denial

**Definition:** The post questions the scientific consensus on climate change, disputes the urgency of the problem, or frames climate action as politically motivated or economically harmful without scientific basis.

**Keywords:** hoax, fake, exaggerated, not proven, natural cycles, alarmism, conspiracy, overblown, junk science, political agenda, scam, no evidence, medieval warm period, it's cooling, cyclical, climate models wrong

**Example posts:**
> *"Climate models have been wrong every decade. Why should we trust them now?"*
> *"This is all about control. Follow the money — it's a political agenda."*

**Code when:** The post casts doubt on climate science, dismisses urgency, or frames climate concern as ideologically motivated.

**Note:** Code SKP only for the *frame*, not for the poster's intent. A post reporting on sceptic arguments for journalistic purposes should not be coded SKP.

---

### SCI — Science / Data

**Definition:** The post reports scientific findings, data, or research without a strong advocacy tone. The dominant mode is informational.

**Keywords:** study shows, research, data, findings, peer-reviewed, evidence, scientists say, IPCC, NASA, NOAA, temperature record, CO2, ppm, emissions data, journal, measurement, according to scientists

**Example posts:**
> *"New study: Global average temperature in 2023 was 1.45°C above pre-industrial levels."*
> *"IPCC AR6 report finds a 50% chance of exceeding 1.5°C by the early 2030s."*

**Code when:** The post primarily conveys scientific information, data, or research findings with limited editorialising.

**Do NOT code SCI when:** Scientific evidence is used rhetorically to support an urgency or solutions argument — in that case, use URG or SOL.

---

### BLA — Blame / Responsibility

**Definition:** The post assigns responsibility or blame for climate change or inaction to a specific actor — corporations, governments, fossil fuel companies, billionaires, or individuals.

**Keywords:** corporate greed, fossil fuel industry, oil company, ExxonMobil, BP, Shell, government failure, politicians, lobbyists, billionaires, accountability, greenwashing, lawsuit, liability, responsibility, knew about it

**Example posts:**
> *"ExxonMobil knew about climate change in 1977 and spent millions suppressing the science."*
> *"Governments keep promising net zero while approving new oil fields. Pure hypocrisy."*

**Code when:** The primary message is about who is to blame or who bears responsibility, rather than what the science says or what solutions exist.

---

### PER — Personal / Lifestyle

**Definition:** The post focuses on individual-level actions, personal responsibility, or lifestyle choices as a response to climate change.

**Keywords:** recycle, vegan, plant-based diet, electric car, carbon footprint, compost, sustainable living, reduce consumption, reuse, fly less, public transport, individual action, personal responsibility

**Example posts:**
> *"I switched to a fully plant-based diet last year. My carbon footprint dropped 40%."*
> *"Small changes add up — here's how I reduced my household emissions by half."*

**Code when:** The post's primary focus is on what individuals can or should do in their personal lives.

---

## Part 2: Sentiment Codes

| Code | Label | Definition |
|------|-------|------------|
| POS | Positive | Post advocates for climate action, expresses hope, or supports scientific consensus. VADER compound ≥ 0.05. |
| NEG | Negative | Post expresses alarm, anger, despair, blame, or opposition. VADER compound ≤ −0.05. |
| NEUTRAL | Neutral | Post is informational or balanced with no clear affective valence. VADER compound between −0.05 and 0.05. |

**Note:** In this study, sentiment was assigned automatically using VADER. Manual coders should apply these thresholds using their own judgement when VADER scores are borderline.

---

## Part 3: Source Type Codes

| Code | Type | Description |
|------|------|-------------|
| SCI | Scientist/Researcher | Post authored by or citing a credentialed researcher |
| ORG | Organisation/NGO | Environmental group, think tank, or advocacy org |
| NEWS | News / Journalist | Mainstream or independent news outlet |
| GOV | Government / Policy | Official government source, regulator, or politician |
| IND | Individual | General public / unknown background |
| BIZ | Business / Industry | Corporate or industry source |

In this Reddit-based study, most posts are coded **IND** by default unless the author's profile or post content clearly indicates otherwise.

---

## Part 4: Coding Instructions

### Step 1 — Read the full post
Read both the title and body text before assigning any codes.

### Step 2 — Assign primary frame
Ask: *What is the main angle or perspective of this post?*
- If multiple frames are present, choose the one that dominates.
- Use the keyword lists as guides, not rigid rules.

### Step 3 — Assign secondary frame (optional)
If a second frame is clearly and substantially present (not just one keyword), assign it as secondary.

### Step 4 — Assign sentiment
Ask: *What is the overall emotional tone?*
- Positive = hopeful, constructive, supportive
- Negative = alarmed, angry, dismissive, despairing
- Neutral = informational, balanced, factual

### Step 5 — Handle edge cases
- **Multi-frame posts:** Assign the frame that dominates the *argument*, not just the word count.
- **Irony/sarcasm:** Override VADER with manual judgement. Note in the `notes` column.
- **Very short posts:** If a post is fewer than 10 words, mark confidence as LOW.
- **UNCLEAR:** Use only when no frame can be identified after careful reading.

---

## Part 5: Automated Detection Notes

The automated pipeline uses keyword-density matching (see `scripts/4_frame_detection.py`). Posts with zero keyword matches are labelled **UNCLEAR** (45.3% of the corpus). This is expected for keyword-based methods and represents a known limitation — manual coding of a random sample is recommended to validate automated assignments.

**Validation target:** Manual coding of 50–100 randomly sampled posts, compared against automated labels. Agreement of ≥ 70% is considered acceptable for keyword-based frame detection.

---

## Part 6: Inter-Rater Reliability

To establish reliability, two coders independently code the same 50-post sample. Agreement is calculated as:

```
% Agreement = (agreed assignments / total assignments) × 100
```

Cohen's Kappa is preferred for chance-corrected agreement:
- κ ≥ 0.80: excellent
- κ 0.60–0.79: acceptable
- κ < 0.60: requires codebook revision

---

## References

- Nisbet, M. C. (2009). Communicating climate change: Why frames matter. *Environment, 51*(2), 12–23.
- Entman, R. M. (1993). Framing: Toward clarification of a fractured paradigm. *Journal of Communication, 43*(4), 51–58.
- Neuendorf, K. A. (2016). *The content analysis guidebook* (2nd ed.). Sage.
