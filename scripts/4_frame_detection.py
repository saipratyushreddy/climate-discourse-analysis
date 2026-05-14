import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import pandas as pd
from utils import load_data, save_data

FRAMES = {
    "URG": ["urgent", "crisis", "emergency", "tipping point", "catastrophe", "catastrophic",
            "dire", "imminent", "apocalypse", "existential", "running out of time", "alarm",
            "worse than expected", "point of no return", "code red"],
    "SOL": ["innovation", "renewable", "green jobs", "clean energy", "solar", "wind power",
            "electric vehicle", "battery", "carbon capture", "net zero", "transition",
            "solution", "technology", "invest in", "opportunity", "green new deal"],
    "ECO": ["cost", "jobs", "economy", "gdp", "profit", "expensive", "affordable",
            "investment", "market", "financial", "economic growth", "inflation",
            "energy price", "tax", "subsidy", "trade"],
    "SKP": ["hoax", "fake", "exaggerated", "not proven", "natural cycles", "alarmism",
            "conspiracy", "overblown", "junk science", "political agenda", "scam",
            "no evidence", "medieval warm period", "cooling", "cyclical"],
    "SCI": ["study", "research", "data", "findings", "peer-reviewed", "evidence",
            "scientists", "ipcc", "nasa", "noaa", "model", "temperature record",
            "co2", "ppm", "emissions data", "measurement", "journal"],
    "BLA": ["corporate greed", "fossil fuel", "oil company", "exxon", "bp", "shell",
            "government failure", "politicians", "lobbyist", "industry", "billionaire",
            "accountability", "responsibility", "lawsuit", "greenwashing"],
    "PER": ["recycle", "vegan", "plant-based", "electric car", "carbon footprint",
            "compost", "sustainable living", "reduce", "reuse", "individual action",
            "lifestyle", "diet", "fly less", "public transport"],
}

# Tie-breaking priority
PRIORITY = ["URG", "SOL", "SCI", "ECO", "BLA", "PER", "SKP"]


def detect_frames(text):
    if not isinstance(text, str):
        return "UNCLEAR", None, 0, []

    lower = text.lower()
    counts = {frame: sum(1 for kw in kws if kw in lower) for frame, kws in FRAMES.items()}
    matched_kws = {frame: [kw for kw in kws if kw in lower] for frame, kws in FRAMES.items()}

    max_count = max(counts.values())
    if max_count == 0:
        return "UNCLEAR", None, 0, []

    # Primary: highest count; break ties by PRIORITY order
    top_frames = [f for f in PRIORITY if counts[f] == max_count]
    primary = top_frames[0]

    # Secondary: next highest (different from primary)
    remaining = {f: c for f, c in counts.items() if f != primary and c > 0}
    secondary = max(remaining, key=lambda f: (remaining[f], -PRIORITY.index(f))) if remaining else None

    # Confidence score: proportion of matched keywords (capped at 100)
    total_keywords = sum(len(v) for v in FRAMES.values())
    score = min(100, round(max_count / total_keywords * 100 * 10))

    all_kws = [kw for kws in matched_kws.values() for kw in kws]
    return primary, secondary, score, all_kws


def main():
    df = load_data("data/analyzed_sentiment.csv")

    print("Detecting frames...")
    results = df["clean_text"].apply(detect_frames)
    df["primary_frame"] = results.apply(lambda r: r[0])
    df["secondary_frame"] = results.apply(lambda r: r[1])
    df["frame_match_score"] = results.apply(lambda r: r[2])
    df["frame_keywords_found"] = results.apply(lambda r: ", ".join(r[3]))

    save_data(df, "data/analyzed_frames.csv")

    print("\n--- Frame Distribution ---")
    dist = df["primary_frame"].value_counts(normalize=True).mul(100).round(1)
    for frame, pct in dist.items():
        bar = "█" * int(pct / 2)
        print(f"  {frame:8s} {bar} {pct:.1f}%")

    print("\n--- Frame × Subreddit (top combinations) ---")
    cross = df.groupby(["source", "primary_frame"]).size().unstack(fill_value=0)
    print(cross.to_string())


if __name__ == "__main__":
    main()
