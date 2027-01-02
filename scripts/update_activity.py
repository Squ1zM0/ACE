#!/usr/bin/env python3
"""Generate assets/activity.svg from live GitHub repo stats.

Runs in GitHub Actions (daily + on push). Uses only the standard
library and the workflow's GITHUB_TOKEN. Safe with no token: falls
back to public API, then to zeros rather than failing the workflow.
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

REPO = os.environ.get("GITHUB_REPOSITORY", "Squ1zM0/ACE")
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "activity.svg")


def api(path):
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={"Accept": "application/vnd.github+json",
                 "User-Agent": "ace-readme-alive"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def main():
    stars = forks = issues = 0
    last = "—"
    try:
        repo = api(f"/repos/{REPO}")
        stars = repo.get("stargazers_count", 0)
        forks = repo.get("forks_count", 0)
        issues = repo.get("open_issues_count", 0)
        pushed = repo.get("pushed_at", "")
        if pushed:
            last = datetime.fromisoformat(pushed.replace("Z", "+00:00")).strftime("%Y-%m-%d")
    except Exception as exc:  # never break the README over stats
        print(f"stats fallback: {exc}")

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    sys.path.insert(0, os.path.dirname(__file__))
    from build_panels import activity
    svg = activity(stars, forks, issues, last, now)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {OUT}: stars={stars} forks={forks} issues={issues}")


if __name__ == "__main__":
    main()
