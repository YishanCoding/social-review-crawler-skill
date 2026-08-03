# Browser-assisted fallbacks

Use only a browser session already authenticated by the user. Do not inspect or export authentication storage.

Export visible public records as a JSON list of objects, with fields such as `author`, `body`, `displayed_time`, `url`, `parent_url`, and `engagement`. Save the temporary list under `captures/`, then run `scripts/wrap_browser_capture.py` to create the standard envelope. The wrapper rejects fields whose names indicate passwords, cookies, authorization data, access/refresh tokens, or session storage.

Unless the user specifies another acceptance criterion, collect up to 100 visible comments per selected item and report both captured and displayed totals when they differ.

## Facebook posts

Open the normal Facebook search UI and select the recent-posts filter. Collect only visible public post text, author, displayed time, URL, and visible engagement. Timestamp text may be obfuscated in extracted HTML; preserve the displayed value and mark it approximate rather than inventing a calendar date.

## Instagram comments and history

Open the target account or tagged gallery. Use real viewport scrolling when programmatic scrolling fails to trigger lazy loading. Because old items can be virtualized out of the DOM, collect visible post URLs after every scroll. Open selected posts and capture visible comment bodies. Stop at the real page footer or an explicit platform limit.

## TikTok comments

Open each selected video, activate the comment panel, and scroll inside that panel until no new comments load. Compare the number captured with the displayed comment count and report any difference.

## Twitter/X replies

Open selected posts and expand visible replies. Do not claim full thread coverage when the platform hides, ranks, or truncates replies.

## YouTube replies

Prefer the official YouTube Data API when the user has configured their own API key outside the repository. Otherwise, an agent with browser JavaScript capability may use the page's same-origin `/youtubei/v1/next` continuation flow:

1. Read the page-provided Innertube API key and context in memory only.
2. Locate the main comment-feed continuation token in page data.
3. POST the continuation to `/youtubei/v1/next` from the YouTube page origin.
4. Parse comment entities and follow each reply continuation.
5. Save only public comment fields; never save the API key, request headers, cookies, or browser storage.

Continuation endpoints and response shapes change. If parsing fails, stop and report the unsupported shape instead of guessing.
