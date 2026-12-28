#!/usr/bin/env python3
"""Trending topic finder for Hindi AI reels — free, no paid API.

Reads the latest reels of big Hindi AI creators through a local
Instagram data CLI, ranks them by comments + views per day since
posting, and prints a short markdown report. Related niche only:
AI tools, skill files, faceless Hindi reels, Claude / Muse / Gemini
topics.

Setup:
    export INSTAGRAM_ACCOUNT_ID="your-account-id"
    export INSTAGRAM_CLI="/path/to/instagram-cli"   # optional

Usage:
    python3 trending-topics.py [--days 7]
    python3 trending-topics.py --creators sachin.tech aiwith.om
"""
import argparse
import json
import os
import subprocess
import sys
from datetime import date, timedelta, datetime

ACCOUNT_ID = os.environ.get("INSTAGRAM_ACCOUNT_ID", "")
CLI = os.environ.get("INSTAGRAM_CLI", "instagram-cli")
DEFAULT_CREATORS = ["sachin.tech", "tech.munna.bhaiya", "aiwith.om"]


def fetch(username, since):
    cmd = [CLI, "posts", "--account-id", ACCOUNT_ID, "--username", username,
           "--since", since, "--limit", "12", "--post-types", "REEL"]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    except FileNotFoundError:
        print(f"WARN: CLI not found: {CLI}. Set INSTAGRAM_CLI to its path.",
              file=sys.stderr)
        return []
    if r.returncode != 0:
        print(f"WARN: {username} fetch failed: {r.stderr.strip()[:200]}",
              file=sys.stderr)
        return []
    try:
        data = json.loads(r.stdout)
    except json.JSONDecodeError:
        print(f"WARN: {username} bad JSON", file=sys.stderr)
        return []
    return [p for p in data.get("posts", []) if p.get("username") == username]


def main():
    ap = argparse.ArgumentParser(
        description="Rank fresh Hindi AI reels by views/comments per day.")
    ap.add_argument("--days", type=int, default=7,
                    help="kitne pichhle din ki reels dekhen (default 7)")
    ap.add_argument("--creators", nargs="+", default=DEFAULT_CREATORS,
                    help="creator usernames, bina @ ke")
    args = ap.parse_args()

    if not ACCOUNT_ID:
        print("INSTAGRAM_ACCOUNT_ID set karo, jaise:\n"
              '  export INSTAGRAM_ACCOUNT_ID="your-account-id"',
              file=sys.stderr)
        return 1

    since = (date.today() - timedelta(days=args.days)).isoformat()
    rows = []
    for user in args.creators:
        for p in fetch(user, since):
            created = (p.get("created_at") or "")[:10]
            try:
                age = max(1, (date.today()
                              - datetime.strptime(created, "%Y-%m-%d").date()).days)
            except ValueError:
                age = args.days
            comments = p.get("comments") or 0
            views = p.get("play_count")
            score = comments / age + (views / age / 1000 if views else 0)
            caption = (p.get("post_caption") or "").replace("\n", " ")[:110]
            rows.append({
                "user": user, "date": created, "comments": comments,
                "views": views, "score": round(score, 1),
                "url": p.get("url"), "caption": caption,
            })
    rows.sort(key=lambda r: r["score"], reverse=True)
    print(f"# Trending related reels (pichhle {args.days} din, "
          f"{date.today().isoformat()})")
    print()
    print("| Rank | Creator | Date | Views | Comments | Score/day | "
          "Topic (caption shuruaat) | Link |")
    print("|---|---|---|---|---|---|---|---|")
    for i, r in enumerate(rows[:15], 1):
        views = f"{r['views']:,}" if r["views"] else "n/a"
        print(f"| {i} | @{r['user']} | {r['date']} | {views} | "
              f"{r['comments']:,} | {r['score']} | {r['caption']} | {r['url']} |")
    print()
    print("Score = comments/day + views/day/1000. Views n/a matlab "
          "play_count chhupa hai, sirf comments gine.")
    print("Har topic ko Skyscraper 3 sawaal se parakho: number bada? "
          "ginti wala rule? naam wala character?")
    return 0


if __name__ == "__main__":
    sys.exit(main())
