#!/usr/bin/env python3
"""Merge capture envelopes or raw JSON lists without filtering or deduplication."""

from __future__ import annotations

import argparse
import json
import pathlib


def extract(path: pathlib.Path) -> tuple[str | None, list[dict]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    platform = data.get("platform") if isinstance(data, dict) else None
    if isinstance(data, list):
        records = data
    elif isinstance(data, dict):
        records = data.get("records", data.get("reviews", []))
    else:
        raise ValueError(f"{path}: expected a JSON object or list")
    if not isinstance(records, list):
        raise ValueError(f"{path}: records/reviews must be a list")
    return platform, records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=pathlib.Path)
    parser.add_argument("--output", required=True, type=pathlib.Path)
    args = parser.parse_args()

    merged: list[dict] = []
    counts: dict[str, int] = {}
    for path in args.inputs:
        platform, records = extract(path)
        label = platform or path.stem
        counts[label] = counts.get(label, 0) + len(records)
        for item in records:
            if not isinstance(item, dict):
                raise ValueError(f"{path}: each record must be a JSON object")
            record = dict(item)
            if platform:
                record.setdefault("channel", platform)
            merged.append(record)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(merged, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(merged)} record(s) to {args.output}")
    for label, count in sorted(counts.items()):
        print(f"  {label}: {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
