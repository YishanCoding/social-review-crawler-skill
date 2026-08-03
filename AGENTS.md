# Agent instructions

## Mission

Use `skill/social-review-crawler` to collect authorized public social posts and comments into auditable local JSON.

## Mandatory start

1. Read `skill/social-review-crawler/SKILL.md` completely.
2. Read `skill/social-review-crawler/references/platform-matrix.md`.
3. Check `git status`; do not overwrite user work.
4. Run `command -v opencli`, `opencli doctor`, and `opencli auth status` locally. Do not save or quote authentication output.
5. Extract the target, platforms, date range, and acceptance criteria from the request. An explicit request to collect public content authorizes that read-only scope. If details are omitted, use all supported platforms, discover accounts/videos from the keyword, use visible available history, and report actual coverage rather than blocking.

## Hard boundaries

- Read-only operations only. Never comment, reply, like, follow, subscribe, message, save, or publish.
- Never ask for or handle passwords, cookies, tokens, browser-profile archives, session storage, or authentication headers.
- Never commit `captures/`, traces, screenshots containing private information, or `.env*` files.
- Do not bypass CAPTCHAs, access controls, rate limits, or platform restrictions.
- Use the user's own authenticated browser session. On missing authentication, ask the user to log in themselves.
- Stop after three failures with the same cause and report the blocker.
- Preserve raw data before normalization and do not fabricate missing timestamps, URLs, replies, or author information.

## Execution

Preview every command without `--execute`, verify that it is allow-listed and read-only, then run it with `--execute`. Use browser fallbacks only after reading `references/browser-fallbacks.md`.

Write output under `captures/`. Finish with per-platform counts, observed date ranges, comment/reply coverage, output paths, and explicit gaps.

When discovery returns multiple candidates, inspect up to 20 and continue with at most 10 whose official domain, verified account, bio, title, caption, or content context establishes relevance. Exclude ambiguous same-name entities and record why. For browser fallbacks, collect at most 100 visible comments per selected item by default and wrap the exported JSON with `scripts/wrap_browser_capture.py`.
