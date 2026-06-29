#!/usr/bin/env python3
"""Validate that company cards include basic source metadata."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check source metadata in like-rich company cards.")
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    cards = json.loads(args.input.read_text())
    errors: list[str] = []
    for index, card in enumerate(cards, 1):
        label = card.get("ticker") or f"card {index}"
        sources = card.get("sources") or []
        if not sources:
            errors.append(f"{label}: missing sources")
            continue
        for source_index, source in enumerate(sources, 1):
            if not source.get("name"):
                errors.append(f"{label}: source {source_index} missing name")
            access_date = source.get("access_date")
            if access_date and not DATE_RE.match(access_date):
                errors.append(f"{label}: source {source_index} access_date must be YYYY-MM-DD")

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print("source metadata ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
