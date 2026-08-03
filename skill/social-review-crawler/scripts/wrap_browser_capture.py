#!/usr/bin/env python3
"""Wrap a browser-exported public-record list in the standard capture envelope."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib


PLATFORMS = {"reddit", "twitter", "facebook", "instagram", "tiktok", "youtube"}
SENSITIVE_KEY_PARTS = {"password", "cookie", "authorization", "access_token", "refresh_token", "session_storage"}


def reject_sensitive_keys(value, path: str = "$") -> None:
    if isinstance(value, dict):
        for key, child in value.items():
            lowered = str(key).lower()
            if any(part in lowered for part in SENSITIVE_KEY_PARTS):
                raise ValueError(f"sensitive key is not allowed at {path}.{key}")
            reject_sensitive_keys(child, f"{path}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            reject_sensitive_keys(child, f"{path}[{index}]")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--platform", required=True, choices=sorted(PLATFORMS))
    parser.add_argument("--operation", required=True, help="For example: instagram-browser-comments")
    parser.add_argument("--target", required=True, help="Public post, account, video, or search URL")
    parser.add_argument("--input", required=True, type=pathlib.Path, help="JSON list exported by the browser agent")
    parser.add_argument("--output", required=True, type=pathlib.Path)
    args = parser.parse_args()

    records = json.loads(args.input.read_text(encoding="utf-8"))
    if not isinstance(records, list) or not all(isinstance(item, dict) for item in records):
        raise ValueError("browser export must be a JSON list of objects")
    reject_sensitive_keys(records)

    envelope = {
        "schema_version": 1,
        "captured_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "platform": args.platform,
        "operation": args.operation,
        "target": args.target,
        "command": ["browser-assisted", args.operation],
        "records": records,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(envelope, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(records)} record(s) to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
