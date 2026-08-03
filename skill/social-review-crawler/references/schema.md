# Capture schema

Each `capture.py` output is a JSON object:

```json
{
  "schema_version": 1,
  "captured_at": "2026-01-01T00:00:00+00:00",
  "platform": "reddit",
  "operation": "reddit-search",
  "target": "example brand",
  "command": ["opencli", "reddit", "search", "example brand"],
  "records": []
}
```

Platform record fields remain raw because upstream adapters expose different schemas. Preserve raw values first. Normalize only in a downstream copy.

Never add passwords, cookies, authorization headers, local browser-profile paths, session identifiers, or retained traces to the envelope.

For browser-assisted collection, first save a temporary JSON list of public records and wrap it with `scripts/wrap_browser_capture.py`. Use a `command` value such as `["browser-assisted", "instagram-browser-comments"]`; do not record browser request headers or internal session data.
