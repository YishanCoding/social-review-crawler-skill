<img src=".github/icon.png" alt="项目图标" width="96">

# Social Review Crawler Skill

An agent-ready, read-only workflow for collecting public posts and comments from Reddit, Twitter/X, Facebook, Instagram, TikTok, and YouTube.

The repository contains no accounts, passwords, cookies, tokens, browser profiles, or captured user data. Authentication stays inside each user's own local browser session.

## Give this repository to an agent

Send the agent this repository URL and say:

> Install or load the `social-review-crawler` skill from `skill/social-review-crawler`, then collect public comments for `<keyword or account>`. Keep authentication local, remain read-only, save outputs under `captures/`, and report coverage gaps.

The agent must read [AGENTS.md](AGENTS.md) and the skill's [SKILL.md](skill/social-review-crawler/SKILL.md) before running anything.

## Requirements

- Python 3.10+
- Chrome or Chromium with the user's own logged-in sessions
- [`opencli`](https://github.com/jackwener/opencli) and its browser bridge
- An agent with browser-control capability for platform fallbacks

## Local example

```bash
python3 skill/social-review-crawler/scripts/capture.py reddit-search "example brand"
python3 skill/social-review-crawler/scripts/capture.py reddit-search "example brand" --execute
python3 skill/social-review-crawler/scripts/merge_captures.py captures/*.json --output captures/merged.json
```

The first command is a dry run. Only `--execute` runs the read-only platform request.

Browser-assisted results can be converted to the same envelope with `wrap_browser_capture.py`; see the skill instructions for the required fields and safety checks.

## Limits

No single public interface reliably returns complete comment trees for every supported platform. The skill reports these differences rather than presenting partial results as complete. Follow each platform's terms and only collect content you are authorized to access.
