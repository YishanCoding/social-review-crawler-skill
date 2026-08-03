---
name: social-review-crawler
description: Collect public posts, reviews, comments, and replies from Reddit, Twitter/X, Facebook, Instagram, TikTok, and YouTube using a user's own local browser session, then save auditable JSON. Use when an agent is asked to monitor a brand or keyword across social platforms, capture comment threads, refresh a social-review dataset, or explain platform-specific coverage gaps without handling passwords, cookies, or tokens.
---

# Social Review Crawler

Collect public social feedback through read-only commands and browser-assisted fallbacks. Keep authentication on the user's machine and make every coverage gap explicit.

## Workflow

1. Read `references/platform-matrix.md` and choose the least invasive supported method.
2. Treat an explicit request to collect public content as authorization for that read-only scope. Ask before accessing private, restricted, or ambiguous targets.
3. Run local preflight checks without recording their output:

```bash
command -v opencli
opencli doctor
opencli auth status
```

4. Never request, print, copy, or commit passwords, cookies, session storage, access tokens, browser profiles, or trace archives.
5. Preview the exact read-only command first:

```bash
python3 scripts/capture.py reddit-search "example brand"
```

6. Execute only after confirming the printed command is read-only:

```bash
python3 scripts/capture.py reddit-search "example brand" --execute
```

7. Use browser fallbacks only where the platform matrix requires them. Read `references/browser-fallbacks.md` before browser work.
8. Wrap browser-exported public records in the same capture envelope:

```bash
python3 scripts/wrap_browser_capture.py --platform instagram --operation instagram-browser-comments --target "<public-post-url>" --input captures/browser-records.json --output captures/instagram-comments.json
```

9. Merge captures when needed:

```bash
python3 scripts/merge_captures.py captures/*.json --output captures/merged.json
```

10. Validate the JSON structure and report record counts, time coverage, failures, and known blind spots. Never describe a partial capture as complete.

## Operation selection

- Use `reddit-search` to discover posts and `reddit-thread` to capture a selected post plus nested comments.
- Use `twitter-search` for matching posts. Treat replies as uncovered unless separately verified in the browser.
- Use `facebook-search` only for discovery. It may return people, groups, or pages instead of post bodies; use the browser fallback for real posts.
- Use `instagram-search` to discover matching accounts, then `instagram-user` for recent posts from a selected account. It does not provide comment text; use the browser fallback.
- Use `tiktok-search` for keyword discovery and `tiktok-user` for a known account. Use the browser fallback for comment text.
- Use `youtube-search` to discover matching videos, then `youtube-comments` for top-level comments. Use the browser or the official YouTube Data API for complete replies and exact timestamps.

## Safety rules

- Stay read-only. Do not comment, reply, like, follow, save, subscribe, message, or publish.
- Store captures under `captures/`; this directory is gitignored.
- Do not enable trace retention in a public or shared workspace.
- Do not bypass access controls, CAPTCHAs, paywalls, rate limits, or platform restrictions.
- Stop after three failures with the same cause. Report the error and the next required user action.
- Treat relative dates as approximate and preserve the original displayed value.
- Remove personal data that is not necessary for the user's stated analysis before sharing results.

## Default selection rules

- When the user gives only a keyword, inspect up to 20 discovery results and continue with at most 10 clearly relevant candidates per platform.
- Prefer exact brand/account matches, then verified official accounts, then content whose title, caption, bio, or linked official domain confirms relevance.
- Exclude ambiguous same-name entities unless an official domain, account bio, or content context establishes ownership. Record exclusions and reasons.
- For each selected item, collect visible comments until the end of the thread or 100 comments, whichever comes first. If the displayed total is higher, report the captured/displayed counts and the cap.

## Output contract

`capture.py` writes an envelope containing `schema_version`, `captured_at`, `platform`, `operation`, `target`, `command`, and `records`. The command contains no credentials. See `references/schema.md` for details.

In the final report, state:

- exact operation and target;
- returned record count;
- observed date range;
- whether comments and replies were covered;
- authentication, rate-limit, or browser limitations;
- output path.
