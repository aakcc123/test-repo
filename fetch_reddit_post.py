#!/usr/bin/env python3
"""Fetch a Reddit post using PRAW."""

import os
import praw

# Reddit API credentials - set these as environment variables
CLIENT_ID = os.environ.get("REDDIT_CLIENT_ID")
CLIENT_SECRET = os.environ.get("REDDIT_CLIENT_SECRET")
USER_AGENT = os.environ.get("REDDIT_USER_AGENT", "python:reddit-fetcher:v1.0 (by /u/yourusername)")

POST_URL = "https://www.reddit.com/r/singularity/comments/1pxoawf/paralyzing_complete_unsolvable_existential_anxiety/"
DEFAULT_SUBREDDIT = "claudecode"


def get_reddit_client() -> praw.Reddit:
    """Create and return a Reddit client."""
    if not CLIENT_ID or not CLIENT_SECRET:
        raise ValueError(
            "Missing Reddit API credentials. Set REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET environment variables.\n"
            "Get credentials at: https://www.reddit.com/prefs/apps"
        )

    return praw.Reddit(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        user_agent=USER_AGENT,
    )


def fetch_top_posts(subreddit_name: str, limit: int = 20) -> list[dict]:
    """Fetch top posts from a subreddit."""
    reddit = get_reddit_client()
    subreddit = reddit.subreddit(subreddit_name)

    posts = []
    for submission in subreddit.top(limit=limit):
        posts.append({
            "title": submission.title,
            "author": str(submission.author),
            "selftext": submission.selftext[:200] + "..." if len(submission.selftext) > 200 else submission.selftext,
            "score": submission.score,
            "url": submission.url,
            "permalink": f"https://reddit.com{submission.permalink}",
            "created_utc": submission.created_utc,
            "num_comments": submission.num_comments,
        })

    return posts


def fetch_post(url: str) -> dict:
    """Fetch a Reddit post by URL and return its content."""
    reddit = get_reddit_client()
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
    import sys

    try:
        # Check for command line arguments
        if len(sys.argv) > 1 and sys.argv[1] == "--top":
            subreddit = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_SUBREDDIT
            limit = int(sys.argv[3]) if len(sys.argv) > 3 else 20

            print(f"Fetching top {limit} posts from r/{subreddit}...\n")
            posts = fetch_top_posts(subreddit, limit)

            for i, post in enumerate(posts, 1):
                print("=" * 80)
                print(f"#{i} | Score: {post['score']} | Comments: {post['num_comments']}")
                print(f"Title: {post['title']}")
                print(f"Author: u/{post['author']}")
                print(f"Link: {post['permalink']}")
                if post["selftext"]:
                    print(f"Preview: {post['selftext']}")
            print("=" * 80)
            print(f"\nFetched {len(posts)} posts from r/{subreddit}")
        else:
            # Original single post fetch behavior
            url = sys.argv[1] if len(sys.argv) > 1 else POST_URL
            post = fetch_post(url)
            print("=" * 80)
            print(f"Title: {post['title']}")
            print(f"Author: u/{post['author']}")
            print(f"Score: {post['score']} | Comments: {post['num_comments']}")
            print("=" * 80)
            print("\nPost Content:\n")
            print(post["selftext"] if post["selftext"] else "[No text content - link post]")
    except Exception as e:
        print(f"Error: {e}")
