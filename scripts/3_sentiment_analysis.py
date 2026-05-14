import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import pandas as pd
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from utils import load_data, save_data, combine_datasets

nltk.download("vader_lexicon", quiet=True)


def classify_sentiment(compound):
    if compound >= 0.05:
        return "POS"
    elif compound <= -0.05:
        return "NEG"
    return "NEUTRAL"


def run_vader(df):
    sia = SentimentIntensityAnalyzer()
    print("Running VADER sentiment analysis...")
    scores = df["clean_text"].apply(lambda t: sia.polarity_scores(t) if isinstance(t, str) else {})
    df["sentiment_score"] = scores.apply(lambda s: round(s.get("compound", 0), 3))
    df["sentiment_label"] = df["sentiment_score"].apply(classify_sentiment)
    df["sentiment_confidence"] = df["sentiment_score"].abs()
    return df


def print_summary(df):
    print("\n--- Sentiment Summary ---")
    dist = df["sentiment_label"].value_counts(normalize=True).mul(100).round(1)
    for label, pct in dist.items():
        print(f"  {label:8s}: {pct:.1f}%")

    print("\n--- Mean sentiment score by subreddit (top 8) ---")
    by_source = df.groupby("source")["sentiment_score"].mean().sort_values()
    print(by_source.to_string())


def save_histogram(df, path):
    os.makedirs(os.path.dirname(path) if os.path.dirname(path) else ".", exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(df["sentiment_score"], bins=40, color="#4C72B0", edgecolor="white", linewidth=0.5)
    ax.axvline(0, color="red", linestyle="--", linewidth=1, label="Neutral (0)")
    ax.set_xlabel("VADER Compound Score", fontsize=12)
    ax.set_ylabel("Number of Posts", fontsize=12)
    ax.set_title("Sentiment Score Distribution", fontsize=14)
    ax.legend()
    plt.tight_layout()
    fig.savefig(path, dpi=300)
    plt.close(fig)
    print(f"Histogram saved to {path}")


def main():
    # Build combined dataset if not already done
    if not os.path.exists("data/combined_posts.csv"):
        df = combine_datasets("data/raw_posts_reddit.csv", "data/raw_posts_twitter.csv")
        save_data(df, "data/combined_posts.csv")
    else:
        df = load_data("data/combined_posts.csv")

    df = run_vader(df)
    print_summary(df)
    save_data(df, "data/analyzed_sentiment.csv")
    save_histogram(df, "visualizations/sentiment_distribution.png")


if __name__ == "__main__":
    main()
