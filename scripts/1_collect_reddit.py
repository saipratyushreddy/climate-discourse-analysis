import os
import time
import requests
import pandas as pd

# Reddit exposes public JSON endpoints — no API key needed
SUBREDDITS = [
    "climate",           # core climate discourse
    "environment",       # broader environmental discussion
    "science",           # science-focused posts
    "sustainability",    # solutions-oriented
    "ClimateChange",     # general climate change
    "RenewableEnergy",   # solutions/energy frame
    "collapse",          # urgency/doomer frame
    "climateskeptics",   # skepticism frame (important for balance)
]
POSTS_PER_SUBREDDIT = 150  # ~1,200 total
HEADERS = {"User-Agent": "ClimateResearch/1.0 (academic project)"}


def fetch_subreddit_posts(subreddit_name, target_count):
    """Fetch posts from a subreddit using Reddit's public JSON API."""
    print(f"Fetching from r/{subreddit_name}...")
    posts = []
    after = None  # pagination cursor

    while len(posts) < target_count:
        url = f"https://www.reddit.com/r/{subreddit_name}/hot.json?limit=100"
        if after:
            url += f"&after={after}"

        try:
            response = requests.get(url, headers=HEADERS, timeout=15)
            response.raise_for_status()
            data = response.json()
        except Exception as e:
            print(f"  -> Request error: {e}")
            break

        children = data.get("data", {}).get("children", [])
        if not children:
            break

        for child in children:
            post = child["data"]
            if post.get("stickied"):
                continue
            posts.append({
                "submission_id": post["id"],
                "subreddit": subreddit_name,
                "title": post.get("title", ""),
                "text": post.get("selftext", ""),
                "score": post.get("score", 0),
                "num_comments": post.get("num_comments", 0),
                "date": pd.to_datetime(post["created_utc"], unit="s").strftime("%Y-%m-%d"),
                "author": post.get("author", "[deleted]"),
                "url": post.get("url", ""),
            })

        after = data["data"].get("after")
        if not after:
            break  # no more pages

        time.sleep(1)  # respect Reddit's rate limit (1 req/sec)

    print(f"  -> {len(posts)} posts collected")
    return posts[:target_count]


def main():
    os.makedirs("data", exist_ok=True)
    all_posts = []

    for subreddit in SUBREDDITS:
        posts = fetch_subreddit_posts(subreddit, POSTS_PER_SUBREDDIT)
        all_posts.extend(posts)
        time.sleep(2)

    df = pd.DataFrame(all_posts)
    initial_count = len(df)
    df.drop_duplicates(subset="submission_id", inplace=True)
    dupes_removed = initial_count - len(df)

    output_path = "data/raw_posts_reddit.csv"
    df.to_csv(output_path, index=False)

    print(f"\nDone!")
    print(f"  Total posts collected : {initial_count}")
    print(f"  Duplicates removed    : {dupes_removed}")
    print(f"  Final count           : {len(df)}")
    print(f"  Saved to              : {output_path}")


if __name__ == "__main__":
    main()
