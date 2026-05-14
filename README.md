# Climate Change Communication Analysis
### A Computational Discourse Study of Reddit Climate Communities

A social media discourse analysis of 1,200 Reddit posts across 8 climate-related subreddits.  
Identifies dominant communication frames, sentiment patterns, and engagement drivers using Python-based content analysis.

---

## Key Findings

| Finding | Result |
|---------|--------|
| Most common frame | Solutions (18.3%) & Science (17.9%) |
| Highest engagement frame | Skepticism — controversy drives interaction |
| Highest engagement community | r/science (mean score: 1,275) |
| Sentiment split | 40% positive · 38% negative · 23% neutral |
| ANOVA significance | F=9.7, p<0.00001 — frames differ significantly |
| Posts analysed | 1,200 across 8 subreddits |

---

## Visualizations

### 01 — Frame Distribution
![Frame Distribution](visualizations/01_frame_distribution.png)

Horizontal bar chart showing the percentage of posts assigned to each of the 7 communication frames plus Unclear. Solutions (18.3%) and Science (17.9%) dominate, while Skepticism (0.6%) is rare but high-impact.

---

### 02 — Sentiment by Subreddit
![Sentiment by Subreddit](visualizations/02_sentiment_by_source.png)

Grouped bar chart comparing the proportion of positive, neutral, and negative posts across the top 6 subreddits. r/climateskeptics skews strongly negative; r/sustainability and r/RenewableEnergy lean positive.

---

### 03 — Engagement by Frame
![Engagement by Frame](visualizations/03_engagement_by_frame.png)

Bar chart with ±1 SD error bars showing mean engagement (upvotes + comments / 2) per frame. Skepticism posts generate the highest average engagement despite being rare, consistent with controversy-driven interaction effects.

---

### 04 — Frame × Sentiment Heatmap
![Heatmap](visualizations/04_frame_sentiment_heatmap.png)

Heatmap of mean engagement scores at the intersection of each frame and sentiment label. Negative Skepticism posts are the highest-engagement cell, while Positive Personal posts are the lowest.

---

### 05 — Engagement by Subreddit
![Engagement by Subreddit](visualizations/05_engagement_by_subreddit.png)

Bar chart of mean engagement per subreddit. r/science dominates with a mean score of ~1,275, reflecting its large subscriber base and upvote culture. r/collapse and r/climateskeptics also outperform topic-specific communities.

---

## Project Structure

```
climate-discourse-analysis/
├── data/
│   ├── raw_posts_reddit.csv       # 1,200 collected posts
│   ├── combined_posts.csv         # Standardised combined dataset
│   ├── analyzed_sentiment.csv     # + VADER sentiment scores
│   └── analyzed_frames.csv        # + frame labels + engagement
├── scripts/
│   ├── utils.py                   # Shared helper functions
│   ├── 1_collect_reddit.py        # Reddit data collection (public JSON API)
│   ├── 2_collect_twitter.py       # Twitter placeholder (see note below)
│   ├── 3_sentiment_analysis.py    # VADER sentiment analysis
│   ├── 4_frame_detection.py       # Keyword-based frame detection
│   ├── 5_engagement_analysis.py   # Engagement metrics + ANOVA
│   ├── 6_visualizations.py        # 5 publication-quality charts
│   └── 7_generate_report.py       # Auto-generated markdown report
├── codebook/
│   └── CODEBOOK.md                # Frame definitions + coding instructions
├── analysis/
│   ├── engagement_results.txt     # Full statistical summary
│   └── heatmap_data.csv           # Frame × sentiment engagement matrix
├── visualizations/
│   ├── 01_frame_distribution.png
│   ├── 02_sentiment_by_source.png
│   ├── 03_engagement_by_frame.png
│   ├── 04_frame_sentiment_heatmap.png
│   └── 05_engagement_by_subreddit.png
├── report/
│   └── Climate_Communication_Analysis.md
├── requirements.txt
└── README.md
```

---

## Data Sources

**Platform:** Reddit (public JSON API — no credentials required)

| Subreddit | Focus | Posts |
|-----------|-------|-------|
| r/climate | Core climate discourse | 150 |
| r/environment | Broader environmental discussion | 150 |
| r/science | Science-focused posts | 150 |
| r/sustainability | Solutions-oriented | 150 |
| r/ClimateChange | General climate change | 150 |
| r/RenewableEnergy | Energy solutions | 150 |
| r/collapse | Urgency / systemic risk | 150 |
| r/climateskeptics | Scepticism frame | 150 |

**Note on Twitter:** Twitter/X now restricts API access to paid tiers. snscrape is incompatible with Python 3.13. This study uses Reddit-only data, which provides broader frame coverage than a single-platform Twitter sample.

---

## Methods

### Frame Detection (7 frames)
Keyword-density matching against a custom dictionary (see `codebook/CODEBOOK.md`):

| Code | Frame | Description |
|------|-------|-------------|
| URG | Urgency | Immediate threat, catastrophic consequences |
| SOL | Solutions | Technology, policy, and behavioural solutions |
| ECO | Economic | Costs, jobs, and financial impacts |
| SKP | Skepticism | Questions science or urgency |
| SCI | Science | Research findings and data |
| BLA | Blame | Assigns responsibility to specific actors |
| PER | Personal | Individual lifestyle and actions |

### Sentiment Analysis
VADER (Valence Aware Dictionary and sEntiment Reasoner) — compound score −1 to +1.  
Classified as POS (≥ 0.05), NEG (≤ −0.05), or NEUTRAL.

### Engagement Metric
`engagement = (upvotes + comments) / 2`

### Statistical Testing
One-way ANOVA to test whether frames differ significantly in engagement.

---

## Installation

```bash
# Clone the repository
git clone https://github.com/saipratyushreddy/climate-discourse-analysis.git
cd climate-discourse-analysis

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate        # Mac/Linux
# venv\Scripts\activate         # Windows

# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('vader_lexicon')"
```

---

## Usage

Run scripts in order:

```bash
# 1. Collect Reddit data (~3 min, no credentials needed)
python scripts/1_collect_reddit.py

# 2. Sentiment analysis
python scripts/3_sentiment_analysis.py

# 3. Frame detection
python scripts/4_frame_detection.py

# 4. Engagement analysis + statistics
python scripts/5_engagement_analysis.py

# 5. Generate visualisations
python scripts/6_visualizations.py

# 6. Generate report
python scripts/7_generate_report.py
```

Or run the full pipeline in one command:

```bash
python scripts/3_sentiment_analysis.py && \
python scripts/4_frame_detection.py && \
python scripts/5_engagement_analysis.py && \
python scripts/6_visualizations.py && \
python scripts/7_generate_report.py
```

---

## Outputs

After running the full pipeline:

- **5 charts** in `visualizations/` (PNG, 300 DPI, publication-ready)
- **Statistical summary** in `analysis/engagement_results.txt`
- **Full report** in `report/Climate_Communication_Analysis.md`
- **Annotated dataset** in `data/analyzed_frames.csv`

---

## Requirements

- Python 3.8+
- See `requirements.txt` for full package list

---

## License

MIT License — free to use and adapt with attribution.
