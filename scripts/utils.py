import os
import pandas as pd
import re


REQUIRED_COLUMNS = {
    "reddit": ["submission_id", "subreddit", "title", "text", "score", "num_comments", "date", "author"],
    "combined": ["post_id", "platform", "source", "date", "title", "text", "likes", "comments", "author"],
}


def load_data(filepath, required_cols=None):
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    df = pd.read_csv(filepath)
    if required_cols:
        missing = [c for c in required_cols if c not in df.columns]
        if missing:
            raise ValueError(f"Missing columns in {filepath}: {missing}")
    print(f"Loaded {len(df):,} rows from {filepath}")
    return df


def save_data(df, filepath):
    os.makedirs(os.path.dirname(filepath) if os.path.dirname(filepath) else ".", exist_ok=True)
    df.to_csv(filepath, index=False)
    print(f"Saved {len(df):,} rows to {filepath}")


def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = re.sub(r"http\S+|www\.\S+", "", text)       # remove URLs
    text = re.sub(r"[^\w\s.,!?'-]", " ", text)          # keep basic punctuation
    text = re.sub(r"\s+", " ", text).strip()
    return text


def combine_datasets(reddit_csv, twitter_csv=None):
    """Merge Reddit (and optionally Twitter) into a single standardised DataFrame."""
    reddit = load_data(reddit_csv)

    # Standardise Reddit columns
    reddit["post_id"] = "r_" + reddit["submission_id"].astype(str)
    reddit["platform"] = "reddit"
    reddit["source"] = reddit["subreddit"]
    reddit["likes"] = reddit["score"]
    reddit["comments"] = reddit["num_comments"]
    reddit["full_text"] = (reddit["title"].fillna("") + " " + reddit["text"].fillna("")).str.strip()
    reddit["clean_text"] = reddit["full_text"].apply(clean_text)

    keep = ["post_id", "platform", "source", "date", "title", "text",
            "full_text", "clean_text", "likes", "comments", "author"]
    combined = reddit[keep].copy()

    # Append Twitter if provided and non-empty
    if twitter_csv and os.path.exists(twitter_csv) and os.path.getsize(twitter_csv) > 0:
        try:
            twitter = pd.read_csv(twitter_csv)
        except Exception:
            twitter = pd.DataFrame()
        if not twitter.empty and "tweet_id" in twitter.columns:
            twitter["post_id"] = "t_" + twitter["tweet_id"].astype(str)
            twitter["platform"] = "twitter"
            twitter["source"] = twitter["hashtag_searched"]
            twitter["title"] = ""
            twitter["full_text"] = twitter["text"].fillna("")
            twitter["clean_text"] = twitter["full_text"].apply(clean_text)
            twitter["comments"] = twitter.get("replies", 0)
            twitter_keep = ["post_id", "platform", "source", "date", "title", "text",
                            "full_text", "clean_text", "likes", "comments", "author"]
            combined = pd.concat([combined, twitter[twitter_keep]], ignore_index=True)

    combined.drop_duplicates(subset="post_id", inplace=True)
    combined.reset_index(drop=True, inplace=True)
    print(f"Combined dataset: {len(combined):,} posts")
    return combined


def calculate_engagement(likes, comments):
    """Simple additive engagement score."""
    return (likes + comments) / 2


if __name__ == "__main__":
    df = combine_datasets("data/raw_posts_reddit.csv", "data/raw_posts_twitter.csv")
    save_data(df, "data/combined_posts.csv")
    print(df[["platform", "source", "likes", "comments"]].describe())
