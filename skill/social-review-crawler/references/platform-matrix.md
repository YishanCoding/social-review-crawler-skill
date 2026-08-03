# Platform capability matrix

Read this before selecting a capture method.

| Platform | First method | Reliable coverage | Known gap | Browser fallback |
|---|---|---|---|---|
| Reddit | `reddit-search`, then `reddit-thread` | Posts and nested comments | Search sorting can change recall | Usually unnecessary |
| Twitter/X | `twitter-search` | Matching posts and post metadata | No complete reply-thread reader | Open selected posts and inspect replies |
| Facebook | `facebook-search` | Discovery indexes | May omit post bodies and comments | Use Facebook's recent-posts web search |
| Instagram | `instagram-search`, then `instagram-user` | Account discovery, recent posts, interaction counts | Search finds accounts rather than posts; no comment bodies; limited history | Scroll the profile/tagged gallery and open posts |
| TikTok | `tiktok-search` or `tiktok-user` | Videos and interaction counts | Comment bodies require UI; small accounts can return empty | Open each video, expand and scroll comments |
| YouTube | `youtube-search`, then `youtube-comments` | Video discovery and top-level comments | Replies and exact timestamps may be incomplete | Use the official Data API or same-origin browser requests |

## Coverage rules

- Treat search results as discovery, not proof of complete historical coverage.
- Record both requested and observed date ranges.
- Cross-check displayed comment/reply counts against captured counts.
- Mark relative dates as approximate.
- Stop on authentication errors and ask the user to log in locally. Never ask for credentials.
- On rate limiting, stop and report it. Do not rotate identities or bypass the limit.
