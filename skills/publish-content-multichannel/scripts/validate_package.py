#!/usr/bin/env python3
"""Validate a portable multi-channel content package."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


ALLOWED_TARGETS = {
    "feishu": {"document", "skip"},
    "wechat": {"draft", "skip"},
    "x": {"local-draft", "browser-review", "skip"},
}


def fail(message: str) -> None:
    raise ValueError(message)


def safe_relative(base: Path, raw: str, label: str) -> Path:
    value = Path(raw)
    if value.is_absolute():
        fail(f"{label} must be relative: {raw}")
    resolved = (base / value).resolve()
    try:
        resolved.relative_to(base.resolve())
    except ValueError:
        fail(f"{label} escapes the package directory: {raw}")
    return resolved


def require_text(data: dict, key: str) -> str:
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        fail(f"{key} must be a non-empty string")
    return value.strip()


def validate(manifest: Path, stage: str) -> dict:
    data = json.loads(manifest.read_text(encoding="utf-8"))
    base = manifest.parent

    if data.get("version") != 1:
        fail("version must be 1")
    slug = require_text(data, "slug")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        fail("slug must use lowercase kebab-case")
    title = require_text(data, "title")
    require_text(data, "summary")
    require_text(data, "language")

    article_path = safe_relative(base, require_text(data, "article"), "article")
    if not article_path.is_file() or article_path.stat().st_size == 0:
        fail(f"article is missing or empty: {article_path}")

    images = data.get("images", [])
    if not isinstance(images, list):
        fail("images must be a list")
    for index, image in enumerate(images):
        if not isinstance(image, dict):
            fail(f"images[{index}] must be an object")
        image_path = safe_relative(base, require_text(image, "path"), f"images[{index}].path")
        if not image_path.is_file() or image_path.stat().st_size == 0:
            fail(f"image is missing or empty: {image_path}")
        if image.get("role") not in {"cover", "inline", "social"}:
            fail(f"images[{index}].role must be cover, inline, or social")
        require_text(image, "alt")

    targets = data.get("targets")
    if not isinstance(targets, dict):
        fail("targets must be an object")
    for name, allowed in ALLOWED_TARGETS.items():
        action = targets.get(name, "skip")
        if action not in allowed:
            fail(f"targets.{name} has unsupported action: {action}")
    if all(targets.get(name, "skip") == "skip" for name in ALLOWED_TARGETS):
        fail("at least one target must not be skip")

    outputs = data.get("outputs", {})
    if not isinstance(outputs, dict):
        fail("outputs must be an object")
    if stage == "ready":
        if targets.get("feishu") == "document":
            docx = safe_relative(base, require_text(outputs, "docx"), "outputs.docx")
            if not docx.is_file() or docx.stat().st_size == 0:
                fail(f"Feishu DOCX is missing or empty: {docx}")
        if targets.get("x") in {"local-draft", "browser-review"}:
            x_draft = safe_relative(base, require_text(outputs, "x_draft"), "outputs.x_draft")
            if not x_draft.is_file() or x_draft.stat().st_size == 0:
                fail(f"X draft is missing or empty: {x_draft}")

    return {
        "valid": True,
        "stage": stage,
        "slug": slug,
        "title": title,
        "article": str(article_path),
        "images": len(images),
        "targets": {name: targets.get(name, "skip") for name in ALLOWED_TARGETS},
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--stage", choices=("source", "ready"), default="source")
    args = parser.parse_args()
    try:
        result = validate(args.manifest.resolve(), args.stage)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(json.dumps({"valid": False, "error": str(error)}, ensure_ascii=False, indent=2))
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
