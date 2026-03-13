#!/usr/bin/env python3
"""Fetch development activity from GitHub API for a repository."""
import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone

import requests

GITHUB_BASE = "https://api.github.com"
TIMEOUT = 10


def get_headers():
    """Build headers with optional auth token."""
    headers = {"Accept": "application/vnd.github.v3+json"}
    token = os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"token {token}"
    return headers


def fetch_repo_info(owner, repo, headers):
    """Fetch basic repository info."""
    resp = requests.get(
        f"{GITHUB_BASE}/repos/{owner}/{repo}",
        headers=headers,
        timeout=TIMEOUT,
    )
    resp.raise_for_status()
    raw = resp.json()
    return {
        "full_name": raw.get("full_name"),
        "description": raw.get("description"),
        "stars": raw.get("stargazers_count", 0),
        "forks": raw.get("forks_count", 0),
        "open_issues": raw.get("open_issues_count", 0),
        "updated_at": raw.get("updated_at"),
        "language": raw.get("language"),
    }


def fetch_commits_30d(owner, repo, headers):
    """Fetch commit count and last commit date for past 30 days."""
    since = (datetime.now(timezone.utc) - timedelta(days=30)).isoformat() + "Z"
    commits = []
    page = 1

    while page <= 5:  # Cap at 500 commits to stay within rate limits
        resp = requests.get(
            f"{GITHUB_BASE}/repos/{owner}/{repo}/commits",
            params={"since": since, "per_page": 100, "page": page},
            headers=headers,
            timeout=TIMEOUT,
        )
        resp.raise_for_status()
        batch = resp.json()
        if not batch:
            break
        commits.extend(batch)
        if len(batch) < 100:
            break
        page += 1

    last_commit_date = None
    if commits:
        last_commit_date = (
            commits[0].get("commit", {}).get("author", {}).get("date")
        )

    return {
        "commit_count_30d": len(commits),
        "last_commit_date": last_commit_date,
    }


def fetch_contributors(owner, repo, headers):
    """Fetch contributor count and top contributors."""
    resp = requests.get(
        f"{GITHUB_BASE}/repos/{owner}/{repo}/contributors",
        params={"per_page": 100},
        headers=headers,
        timeout=TIMEOUT,
    )
    resp.raise_for_status()
    contribs = resp.json()

    if not isinstance(contribs, list):
        return {"contributor_count": 0, "top_contributors": []}

    top5 = [
        {
            "login": c.get("login", ""),
            "contributions": c.get("contributions", 0),
        }
        for c in contribs[:5]
    ]

    return {
        "contributor_count": len(contribs),
        "top_contributors": top5,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Fetch development activity from GitHub for a repository."
    )
    parser.add_argument(
        "repo", help="Repository in owner/repo format (e.g., aave/aave-v3-core)"
    )
    parser.add_argument(
        "--output", default="output/", help="Output directory (default: output/)"
    )
    args = parser.parse_args()

    # Validate format
    parts = args.repo.split("/")
    if len(parts) != 2 or not parts[0] or not parts[1]:
        print("Error: Repo must be in owner/repo format", file=sys.stderr)
        sys.exit(1)

    owner, repo = parts
    headers = get_headers()

    try:
        # Fetch repo info
        info = fetch_repo_info(owner, repo, headers)
        print(f"Repo: {info['full_name']} ({info['stars']} stars)")

        # Fetch commits
        commits = fetch_commits_30d(owner, repo, headers)
        print(f"Commits (30d): {commits['commit_count_30d']}")

        # Fetch contributors
        contribs = fetch_contributors(owner, repo, headers)
        print(f"Contributors: {contribs['contributor_count']}")

        # Combine results
        data = {
            **info,
            **commits,
            **contribs,
            "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "source": "github",
        }

        # Save output
        os.makedirs(args.output, exist_ok=True)
        output_path = os.path.join(args.output, f"github_{repo}.json")
        with open(output_path, "w") as f:
            json.dump(data, f, indent=2)
        print(f"Saved: {output_path}")

    except requests.exceptions.Timeout:
        print("Error: GitHub API request timed out", file=sys.stderr)
        sys.exit(1)
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            print(f"Error: Repository '{args.repo}' not found", file=sys.stderr)
        elif e.response.status_code == 403:
            print("Error: GitHub API rate limit exceeded. Set GH_TOKEN env var.", file=sys.stderr)
        else:
            print(f"Error: GitHub API returned {e.response.status_code}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
