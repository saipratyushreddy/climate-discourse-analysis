import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from utils import load_data

sns.set_style("whitegrid")
plt.rcParams.update({"font.family": "DejaVu Sans", "axes.titlesize": 14, "axes.labelsize": 12})

FRAME_LABELS = {
    "URG": "Urgency", "SOL": "Solutions", "ECO": "Economic",
    "SKP": "Skepticism", "SCI": "Science", "BLA": "Blame",
    "PER": "Personal", "UNCLEAR": "Unclear"
}
FRAME_COLORS = {
    "Urgency": "#E63946", "Solutions": "#2A9D8F", "Economic": "#E9C46A",
    "Skepticism": "#F4A261", "Science": "#457B9D", "Blame": "#9B2335",
    "Personal": "#8ECAE6", "Unclear": "#ADB5BD"
}
SENT_COLORS = {"POS": "#2A9D8F", "NEUTRAL": "#E9C46A", "NEG": "#E63946"}


def save(fig, path):
    os.makedirs("visualizations", exist_ok=True)
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {path}")


def chart1_frame_distribution(df):
    counts = df["primary_frame"].value_counts()
    labels = [FRAME_LABELS.get(k, k) for k in counts.index]
    pcts = counts.values / counts.values.sum() * 100
    colors = [FRAME_COLORS.get(l, "#ADB5BD") for l in labels]

    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(labels, pcts, color=colors, edgecolor="white", linewidth=0.8)
    ax.bar_label(bars, fmt="%.1f%%", padding=4, fontsize=10)
    ax.set_xlabel("% of Posts")
    ax.set_title(f"Frame Prevalence in Climate Communication (n={len(df):,})")
    ax.set_xlim(0, pcts.max() * 1.18)
    ax.invert_yaxis()
    save(fig, "visualizations/01_frame_distribution.png")


def chart2_sentiment_by_source(df):
    top_sources = df["source"].value_counts().head(6).index
    sub = df[df["source"].isin(top_sources)]
    pivot = sub.groupby(["source", "sentiment_label"]).size().unstack(fill_value=0)
    pivot = pivot.div(pivot.sum(axis=1), axis=0) * 100
    pivot = pivot.reindex(columns=["POS", "NEUTRAL", "NEG"], fill_value=0)

    fig, ax = plt.subplots(figsize=(11, 6))
    pivot.plot(kind="bar", ax=ax,
               color=[SENT_COLORS.get(c, "#ccc") for c in pivot.columns],
               edgecolor="white", linewidth=0.6, width=0.7)
    ax.set_xlabel("Subreddit")
    ax.set_ylabel("% of Posts")
    ax.set_title("Sentiment Distribution by Subreddit")
    ax.legend(title="Sentiment", loc="upper right")
    ax.set_xticklabels(ax.get_xticklabels(), rotation=30, ha="right")
    save(fig, "visualizations/02_sentiment_by_source.png")


def chart3_engagement_by_frame(df):
    df2 = df[df["primary_frame"] != "UNCLEAR"].copy()
    df2["frame_label"] = df2["primary_frame"].map(FRAME_LABELS)
    summary = df2.groupby("frame_label")["engagement"].agg(["mean", "std"]).reset_index()
    summary = summary.sort_values("mean", ascending=False)
    colors = [FRAME_COLORS.get(f, "#ADB5BD") for f in summary["frame_label"]]

    fig, ax = plt.subplots(figsize=(11, 6))
    bars = ax.bar(summary["frame_label"], summary["mean"], yerr=summary["std"],
                  color=colors, edgecolor="white", linewidth=0.8,
                  error_kw={"elinewidth": 1.2, "capsize": 4, "ecolor": "gray"})
    ax.bar_label(bars, fmt="%.1f", padding=3, fontsize=9)
    ax.set_xlabel("Communication Frame")
    ax.set_ylabel("Mean Engagement Score")
    ax.set_title("Average Engagement Rate by Frame (± 1 SD)")
    ax.set_xticks(range(len(summary)))
    ax.set_xticklabels(summary["frame_label"], rotation=20, ha="right")
    save(fig, "visualizations/03_engagement_by_frame.png")


def chart4_heatmap(df):
    df2 = df[df["primary_frame"] != "UNCLEAR"].copy()
    df2["frame_label"] = df2["primary_frame"].map(FRAME_LABELS)
    pivot = df2.groupby(["frame_label", "sentiment_label"])["engagement"].mean().unstack(fill_value=0)
    pivot = pivot.reindex(columns=["POS", "NEUTRAL", "NEG"], fill_value=0)

    fig, ax = plt.subplots(figsize=(9, 7))
    sns.heatmap(pivot, annot=True, fmt=".1f", cmap="YlOrRd",
                linewidths=0.5, linecolor="white", ax=ax,
                cbar_kws={"label": "Mean Engagement"})
    ax.set_title("Engagement Heatmap: Frame × Sentiment")
    ax.set_xlabel("Sentiment")
    ax.set_ylabel("Frame")
    save(fig, "visualizations/04_frame_sentiment_heatmap.png")


def chart5_engagement_by_subreddit(df):
    summary = df.groupby("source")["engagement"].mean().sort_values(ascending=False).head(8)

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(summary.index, summary.values, color="#457B9D",
                  edgecolor="white", linewidth=0.8)
    ax.bar_label(bars, fmt="%.1f", padding=3, fontsize=9)
    ax.set_xlabel("Subreddit")
    ax.set_ylabel("Mean Engagement Score")
    ax.set_title("Average Engagement by Subreddit")
    ax.set_xticks(range(len(summary)))
    ax.set_xticklabels(summary.index, rotation=25, ha="right")
    save(fig, "visualizations/05_engagement_by_subreddit.png")


def main():
    df = load_data("data/analyzed_frames.csv")
    df["engagement"] = (df["likes"] + df["comments"]) / 2

    chart1_frame_distribution(df)
    chart2_sentiment_by_source(df)
    chart3_engagement_by_frame(df)
    chart4_heatmap(df)
    chart5_engagement_by_subreddit(df)

    print("\nAll 5 charts saved to visualizations/")


if __name__ == "__main__":
    main()
