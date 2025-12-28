#!/usr/bin/env python3
"""Fetch a Reddit post using PRAW."""

import os
import praw

# Reddit API credentials - set these as environment variables
CLIENT_ID = os.environ.get("REDDIT_CLIENT_ID")
CLIENT_SECRET = os.environ.get("REDDIT_CLIENT_SECRET")
USER_AGENT = os.environ.get("REDDIT_USER_AGENT", "python:reddit-fetcher:v1.0 (by /u/yourusername)")

POST_URL = "https://www.reddit.com/r/singularity/comments/1pxoawf/paralyzing_complete_unsolvable_existential_anxiety/"


def fetch_post(url: str) -> dict:
    """Fetch a Reddit post by URL and return its content."""
    if not CLIENT_ID or not CLIENT_SECRET:
        raise ValueError(
            "Missing Reddit API credentials. Set REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET environment variables.\n"
            "Get credentials at: https://www.reddit.com/prefs/apps"
        )

    reddit = praw.Reddit(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        user_agent=USER_AGENT,
    )

    submission = reddit.submission(url=url)

    return {
        "title": submission.title,
        "author": str(submission.author),
        "selftext": submission.selftext,
        "score": submission.score,
        "url": submission.url,
        "created_utc": submission.created_utc,
        "num_comments": submission.num_comments,
    }


if __name__ == "__main__":
    try:
        post = fetch_post(POST_URL)
        print("=" * 80)
        print(f"Title: {post['title']}")
        print(f"Author: u/{post['author']}")
        print(f"Score: {post['score']} | Comments: {post['num_comments']}")
        print("=" * 80)
        print("\nPost Content:\n")
        print(post["selftext"] if post["selftext"] else "[No text content - link post]")
    except Exception as e:
        print(f"Error: {e}")
