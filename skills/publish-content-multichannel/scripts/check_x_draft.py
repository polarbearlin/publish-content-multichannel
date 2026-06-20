#!/usr/bin/env python3
"""Check local X/Twitter post or thread drafts before browser handoff."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


URL_RE = re.compile(r"https?://\S+")


def weighted_length(text: str) -> int:
    """Approximate twitter-text weighting; URLs count as 23 characters."""
    total = 0
    cursor = 0
    for match in URL_RE.finditer(text):
        total += sum(1 if ord(ch) <= 0x10FF else 2 for ch in text[cursor : match.start()])
        total += 23
        cursor = match.end()
    total += sum(1 if ord(ch) <= 0x10FF else 2 for ch in text[cursor:])
    return total


def split_posts(content: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?m)^---\s*$", content)]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("draft", type=Path)
    parser.add_argument("--limit", type=int, default=280)
    parser.add_argument("--max-posts", type=int, default=20)
    args = parser.parse_args()

    try:
        content = args.draft.read_text(encoding="utf-8")
    except OSError as error:
        print(json.dumps({"valid": False, "error": str(error)}, ensure_ascii=False, indent=2))
        return 1

    posts = split_posts(content)
    errors: list[str] = []
    if not posts or any(not post for post in posts):
        errors.append("draft contains an empty post")
    if len(posts) > args.max_posts:
        errors.append(f"thread has {len(posts)} posts; maximum is {args.max_posts}")

    lengths = []
    for index, post in enumerate(posts, start=1):
        length = weighted_length(post)
        lengths.append(length)
        if length > args.limit:
            errors.append(f"post {index} is {length} weighted characters; limit is {args.limit}")

    result = {
        "valid": not errors,
        "posts": len(posts),
        "weighted_lengths": lengths,
        "limit": args.limit,
        "errors": errors,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
