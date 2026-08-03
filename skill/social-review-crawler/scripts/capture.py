#!/usr/bin/env python3
"""Run one allow-listed, read-only opencli social capture."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import shutil
import subprocess
import sys


OPERATIONS = {
    "reddit-search": ("reddit", "search"),
    "reddit-thread": ("reddit", "read"),
    "twitter-search": ("twitter", "search"),
    "facebook-search": ("facebook", "search"),
    "instagram-search": ("instagram", "search"),
    "instagram-user": ("instagram", "user"),
    "tiktok-search": ("tiktok", "search"),
    "tiktok-user": ("tiktok", "user"),
    "youtube-comments": ("youtube", "comments"),
    "youtube-search": ("youtube", "search"),
}


def build_command(operation: str, target: str, limit: int) -> list[str]:
    platform, command = OPERATIONS[operation]
    argv = ["opencli", platform, command, target]
    if operation == "reddit-thread":
        argv += ["--limit", str(limit), "--depth", "6", "--replies", "20", "--expand-more", "true"]
    else:
        argv += ["--limit", str(limit)]
    return argv + ["--format", "json", "--window", "background"]


def default_output(operation: str) -> pathlib.Path:
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    return pathlib.Path("captures") / f"{operation}-{stamp}.json"


def parse_json_output(stdout: str):
    text = stdout.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError("opencli did not return valid JSON; no capture was written") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=sorted(OPERATIONS))
    parser.add_argument("target", help="Keyword, username, post URL/ID, or video URL/ID")
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--output", type=pathlib.Path)
    parser.add_argument("--execute", action="store_true", help="Execute after the default dry-run preview")
    args = parser.parse_args()

    if not 1 <= args.limit <= 100:
        parser.error("--limit must be between 1 and 100")

    argv = build_command(args.operation, args.target, args.limit)
    print("Read-only command:", json.dumps(argv, ensure_ascii=False))
    if not args.execute:
        print("Dry run only. Add --execute to run it.")
        return 0

    if not shutil.which("opencli"):
        print("error: opencli is not installed or not on PATH", file=sys.stderr)
        return 2

    result = subprocess.run(argv, text=True, capture_output=True, check=False)
    if result.returncode:
        print(result.stderr.strip() or "opencli failed", file=sys.stderr)
        return result.returncode

    try:
        records = parse_json_output(result.stdout)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 3

    platform, _ = OPERATIONS[args.operation]
    envelope = {
        "schema_version": 1,
        "captured_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "platform": platform,
        "operation": args.operation,
        "target": args.target,
        "command": argv,
        "records": records,
    }
    output = args.output or default_output(args.operation)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(envelope, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    count = len(records) if isinstance(records, list) else 1
    print(f"Wrote {count} record(s) to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
