# GitHub Activity CLI

A command-line tool that fetches a GitHub user's recent public activity using the [GitHub Events API](https://docs.github.com/en/rest/activity/events) and prints it in a readable format.

Built as part of [roadmap.sh's Backend Projects](https://roadmap.sh/projects/github-user-activity).

## Features

Fetches and displays recent activity, including:
- Pushes to repositories
- New repositories, branches, and tags created
- Repositories starred
- Issues opened, closed, or reopened

## Usage

```bash
python github_activity.py <username>
```

Example:
```bash
python github_activity.py torvalds
```

Sample output:
```
Pushed commits to torvalds/linux at 2026-08-11T15:08:39Z
Created branch main in git-Kanai/Task-Tracker at 2026-08-09T21:49:32Z
Starred octocat/Hello-World
Opened issue #8421 in kamranahmedse/developer-roadmap at 2026-08-11T15:08:39Z
```

## Requirements

- Python 3
- No external dependencies — uses only `urllib` and `json` from the standard library

## Notes

- GitHub's Events API no longer includes commit counts in `PushEvent` payloads (removed in a 2025 API change), so this tool reports the push itself without a commit count.
- If a user has no recent public activity, the API returns an empty list and no output is printed.

## Project Source

[roadmap.sh - GitHub User Activity](https://roadmap.sh/projects/github-user-activity)
