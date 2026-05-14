"""
Twitter collection is skipped — snscrape is incompatible with Python 3.13
and Twitter's API now requires paid access.

The analysis pipeline uses Reddit data only (1,200+ posts across 8 subreddits),
which is sufficient for a single-platform discourse study.
"""
import os
import pandas as pd

def main():
    os.makedirs("data", exist_ok=True)
    # Write empty file so downstream scripts don't error on missing file
    pd.DataFrame(columns=[
        "tweet_id", "hashtag_searched", "text", "likes",
        "retweets", "replies", "date", "author"
    ]).to_csv("data/raw_posts_twitter.csv", index=False)
    print("Twitter collection skipped (see script comments).")
    print("Analysis will proceed with Reddit data only.")

if __name__ == "__main__":
    main()
