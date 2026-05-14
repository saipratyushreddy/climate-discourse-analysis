import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import pandas as pd
from scipy import stats
from utils import load_data, save_data, calculate_engagement

FRAME_LABELS = {
    "URG": "Urgency", "SOL": "Solutions", "ECO": "Economic",
    "SKP": "Skepticism", "SCI": "Science", "BLA": "Blame", "PER": "Personal", "UNCLEAR": "Unclear"
}


def compute_engagement(df):
    df["engagement"] = df.apply(
        lambda r: calculate_engagement(r["likes"], r["comments"]), axis=1
    )
    # Log-normalise to reduce outlier distortion (add 1 to avoid log(0))
    import numpy as np
    df["engagement_log"] = np.log1p(df["engagement"])
    return df


def summarise_by(df, groupby_col, value_col="engagement"):
    summary = df.groupby(groupby_col)[value_col].agg(
        mean="mean", median="median", std="std", count="count"
    ).round(3)
    summary["mean"] = summary["mean"].round(2)
    summary["median"] = summary["median"].round(2)
    return summary.sort_values("mean", ascending=False)


def anova_test(df, group_col, value_col="engagement"):
    groups = [g[value_col].dropna().values for _, g in df.groupby(group_col) if len(g) > 5]
    if len(groups) < 2:
        return None, None
    f, p = stats.f_oneway(*groups)
    return round(f, 3), round(p, 5)


def main():
    df = load_data("data/analyzed_frames.csv")
    df = compute_engagement(df)

    os.makedirs("analysis", exist_ok=True)
    lines = []

    # --- By Frame ---
    frame_summary = summarise_by(df, "primary_frame")
    frame_summary.index = frame_summary.index.map(lambda x: FRAME_LABELS.get(x, x))
    lines.append("=== Engagement by Frame ===")
    lines.append(frame_summary.to_string())

    f, p = anova_test(df, "primary_frame")
    # p rounds to 0.0 when p < 0.000005 — treat that as significant
    sig = "significant" if p is not None and (p < 0.05 or p == 0.0) else "not significant"
    p_display = "< 0.00001" if p == 0.0 else str(p)
    lines.append(f"\nANOVA: F={f}, p={p_display} ({sig} at α=0.05)")

    # --- By Sentiment ---
    sent_summary = summarise_by(df, "sentiment_label")
    lines.append("\n=== Engagement by Sentiment ===")
    lines.append(sent_summary.to_string())

    # --- By Source (subreddit) ---
    src_summary = summarise_by(df, "source")
    lines.append("\n=== Engagement by Source/Subreddit ===")
    lines.append(src_summary.to_string())

    # --- Frame × Sentiment heatmap data ---
    heatmap_data = df.groupby(["primary_frame", "sentiment_label"])["engagement"].mean().unstack(fill_value=0)
    heatmap_data.index = heatmap_data.index.map(lambda x: FRAME_LABELS.get(x, x))
    lines.append("\n=== Mean Engagement: Frame × Sentiment ===")
    lines.append(heatmap_data.round(2).to_string())

    # --- Key findings ---
    top_frame = frame_summary["mean"].idxmax()
    top_sentiment = sent_summary["mean"].idxmax()
    lines.append(f"\n=== Key Findings ===")
    lines.append(f"Highest engagement frame    : {top_frame}")
    lines.append(f"Highest engagement sentiment: {top_sentiment}")
    lines.append(f"Total posts analysed        : {len(df):,}")
    lines.append(f"Mean engagement (all posts) : {df['engagement'].mean():.2f}")

    report = "\n".join(lines)
    with open("analysis/engagement_results.txt", "w") as f:
        f.write(report)
    print(report)
    print("\nSaved to analysis/engagement_results.txt")

    # Save enriched dataset for visualisations
    save_data(df, "data/analyzed_frames.csv")

    # Save heatmap data as CSV for visualisations script
    heatmap_data.to_csv("analysis/heatmap_data.csv")


if __name__ == "__main__":
    main()
