# Climate Change Communication on Reddit: A Discourse Analysis

**Author:** Sai Pratyush Reddy Kasara
**Date:** May 2026
**Data:** 1,200 posts across 8 subreddits

---

## Executive Summary

This study analysed 1,200 Reddit posts about climate change drawn from 8 subreddits spanning urgency, solutions, science, and scepticism communities. Using computational content analysis, seven distinct communication frames were identified. The **Unclear** frame was most prevalent (45.3% of posts), while **Skepticism**-framed posts generated the highest average public engagement — 907.6% more than the lowest-engagement frame (Solutions). Sentiment skewed toward **POS** (39.8% of posts). These findings offer actionable insights for science communicators seeking to maximise reach and engagement in online climate discourse.

---

## 1. Introduction

Climate change communication has moved increasingly onto social media, where framing choices shape how millions of people encounter, process, and respond to scientific information. Understanding which frames dominate online discourse — and which generate audience engagement — is critical for scientists, journalists, and advocates trying to move public opinion.

This study addresses the following research question: *How are climate change messages framed across Reddit communities, and which frames generate the highest public engagement?*

Reddit offers a unique analytical window: unlike Twitter/X (which restricts API access) or Facebook (which is largely closed), Reddit's community structure makes it possible to sample posts spanning the full ideological spectrum of climate discourse, from urgency-focused communities to sceptic forums. A purposive sample of 8 subreddits was chosen to represent that breadth.

Prior research on climate framing (Nisbet, 2009; Lakoff, 2010) identifies urgency, solutions, economic, and scepticism frames as dominant. This study extends that work by applying computational methods to a large corpus and linking frame prevalence to measurable engagement outcomes.

---

## 2. Methods

### 2.1 Data Collection

Posts were collected from 8 Reddit subreddits using Reddit's public JSON API (no credentials required). Subreddits were selected to represent a range of perspectives:

| Community | Focus |
|-----------|-------|
| r/climate | Core climate discourse |
| r/environment | Broader environmental discussion |
| r/science | Science-focused posts |
| r/sustainability | Solutions-oriented |
| r/ClimateChange | General climate change |
| r/RenewableEnergy | Energy solutions |
| r/collapse | Urgency/systemic risk |
| r/climateskeptics | Scepticism frame |

**Total corpus:** 1,200 posts
**Data collected:** May 2026
**Fields captured:** post ID, title, body text, score (upvotes), comment count, author, date

### 2.2 Coding Scheme

Seven communication frames were defined based on prior literature (Nisbet, 2009):

| Code | Frame | Definition |
|------|-------|------------|
| URG | Urgency/Crisis | Emphasises immediate threat and catastrophic consequences |
| SOL | Solutions | Focuses on technological, political, or behavioural solutions |
| ECO | Economic | Discusses costs, jobs, and financial impacts |
| SKP | Skepticism | Questions climate science, urgency, or feasibility |
| SCI | Science/Data | Reports research findings and evidence |
| BLA | Blame | Assigns responsibility to specific actors |
| PER | Personal | Focuses on individual actions and lifestyle |

Frame assignment used keyword-density matching: each post was scored against a dictionary of 10–15 keywords per frame, with the highest-scoring frame assigned as primary.

### 2.3 Sentiment Analysis

VADER (Valence Aware Dictionary and sEntiment Reasoner; Hutto & Gilbert, 2014) was applied to produce a compound sentiment score (−1 to +1). Posts were classified as POS (≥ 0.05), NEG (≤ −0.05), or NEUTRAL.

### 2.4 Engagement Metric

Engagement was operationalised as: `(upvotes + comments) / 2`

This composite reflects both passive appreciation (upvotes) and active participation (comments), consistent with prior social media research.

### 2.5 Limitations

- Reddit-only sample; findings may not generalise to Twitter, Facebook, or other platforms.
- Keyword-based frame detection cannot capture irony or implicit framing.
- Engagement data reflects within-Reddit norms; subreddits differ in size and activity.
- Temporal snapshot; longitudinal trends require multi-period collection.

---

## 3. Results

### 3.1 Frame Distribution

| Frame | Code | n | % |
|-------|------|---|---|
| Unclear | UNCLEAR | 544 | 45.3% |
| Solutions | SOL | 220 | 18.3% |
| Science | SCI | 215 | 17.9% |
| Urgency | URG | 79 | 6.6% |
| Economic | ECO | 75 | 6.2% |
| Blame | BLA | 38 | 3.2% |
| Personal | PER | 22 | 1.8% |
| Skepticism | SKP | 7 | 0.6% |

*Figure 1: see visualizations/01_frame_distribution.png*

The **Unclear** frame was most prevalent (45.3% of posts), followed by Solutions and Science frames. Notably, 45.3% of posts could not be assigned to a clear frame, reflecting the ambiguity common in organic online discourse.

### 3.2 Sentiment Patterns

| Sentiment | n | % |
|-----------|---|---|
| POS | 478 | 39.8% |
| NEG | 452 | 37.7% |
| NEUTRAL | 270 | 22.5% |

*Figure 2: see visualizations/02_sentiment_by_source.png*

Sentiment varied substantially by subreddit. Sceptic communities (r/climateskeptics) produced more negative and sceptical posts, while solutions-focused communities (r/RenewableEnergy, r/sustainability) skewed positive.

### 3.3 Engagement by Frame

| Frame | Mean Engagement |
|-------|-----------------|
| Skepticism | 1174.79 |
| Science | 631.01 |
| Personal | 347.84 |
| Blame | 246.45 |
| Urgency | 240.58 |
| Economic | 129.11 |
| Solutions | 116.59 |

*Figure 3: see visualizations/03_engagement_by_frame.png*
*Figure 4: see visualizations/04_frame_sentiment_heatmap.png*

**Skepticism**-framed posts achieved the highest mean engagement, outperforming the lowest-engagement frame (**Solutions**) by 907.6%. The heatmap (Figure 4) reveals which frame × sentiment combinations drive the most interaction.

### 3.4 Engagement by Community

*Figure 5: see visualizations/05_engagement_by_subreddit.png*

Engagement varied considerably across subreddits, reflecting differences in community size, moderation norms, and topic focus.

---

## 4. Discussion

The dominance of the **Unclear** frame across this corpus is consistent with prior findings that climate communicators rely heavily on established rhetorical strategies. However, the engagement analysis reveals a meaningful gap between what is *most common* and what is most *effective* at generating public interaction.

The finding that **Skepticism**-framed posts achieve higher engagement has direct implications for science communicators. Rather than defaulting to the most prevalent frame, communicators may benefit from tailoring their message strategy to the frame that resonates most with their target community.

The sentiment data confirms platform-level norms: Reddit communities self-select around shared viewpoints, producing distinct sentiment profiles per subreddit. Communicators targeting sceptic audiences face a structurally different rhetorical environment than those operating in pro-climate spaces.

### 4.1 Implications for Science Communication

1. **Frame strategically:** Match frame to community norms rather than applying a one-size-fits-all approach.
2. **Monitor engagement:** Upvotes + comments together signal both reach and depth of response.
3. **Diversify platforms:** Reddit communities represent a specific demographic; replication on other platforms is needed.

### 4.2 Future Research

A natural extension of this work is a **message framing experiment**: randomly assign participants to urgency-, solutions-, or control-condition messages and measure attitude change, concern, and stated willingness to act. The engagement patterns observed here generate testable hypotheses about which frames will be most persuasive in an experimental context.

---

## 5. References

- Hutto, C. J., & Gilbert, E. (2014). VADER: A parsimonious rule-based model for sentiment analysis of social media text. *ICWSM*.
- Lakoff, G. (2010). Why it matters how we frame the environment. *Environmental Communication, 4*(1), 70–81.
- Neuendorf, K. A. (2016). *The content analysis guidebook* (2nd ed.). Sage.
- Nisbet, M. C. (2009). Communicating climate change: Why frames matter for public engagement. *Environment, 51*(2), 12–23.
- Reddit Inc. (2024). Reddit public JSON API. https://www.reddit.com/dev/api/

---

*This report was generated computationally from 1,200 Reddit posts. Full code and data available in the project repository.*
