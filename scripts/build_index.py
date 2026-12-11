#!/usr/bin/env python3
"""Build or verify the MiniAGI-Skills index.json from skill frontmatter."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
INDEX = ROOT / "index.json"
REQUIRED = ("name", "description", "version", "author", "tags")


def parse_frontmatter(text: str, path: Path) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise SystemExit(f"{path}: missing frontmatter")
    end = text.find("\n---", 4)
    if end == -1:
        raise SystemExit(f"{path}: unterminated frontmatter")
    meta: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise SystemExit(f"{path}: invalid frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        meta[key.strip().lower()] = value.strip()
    for key in REQUIRED:
        if not meta.get(key):
            raise SystemExit(f"{path}: missing required frontmatter key {key!r}")
    try:
        meta["version"] = str(int(meta["version"]))
    except ValueError:
        raise SystemExit(f"{path}: version must be an integer")
    return meta


def build() -> dict:
    if not SKILLS_DIR.is_dir():
        raise SystemExit(f"missing skills directory: {SKILLS_DIR}")
    entries = []
    for directory in sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir()):
        slug = directory.name
        if not slug or slug.startswith("."):
            continue
        if not all(ch.islower() or ch.isdigit() or ch in "-_" for ch in slug):
            raise SystemExit(
                f"{directory}: slug must be lowercase letters, digits, '-' or '_'"
            )
        skill_file = directory / "SKILL.md"
        if not skill_file.is_file():
            raise SystemExit(f"{directory}: missing SKILL.md")
        text = skill_file.read_text(encoding="utf-8")
        meta = parse_frontmatter(text, skill_file)
        tags = [tag.strip() for tag in meta["tags"].split(",") if tag.strip()]
        entries.append(
            {
                "name": meta["name"],
                "slug": slug,
                "description": meta["description"],
                "author": meta["author"],
                "tags": tags,
                "version": int(meta["version"]),
                "dir": f"skills/{slug}",
                "files": ["SKILL.md"],
            }
        )
    if not entries:
        raise SystemExit("no skills found")
    return {"version": 1, "skills": entries}


def main() -> None:
    payload = json.dumps(build(), indent=2, ensure_ascii=False) + "\n"
    if "--check" in sys.argv[1:]:
        if not INDEX.is_file():
            raise SystemExit(f"missing {INDEX.name}; run scripts/build_index.py")
        current = INDEX.read_text(encoding="utf-8")
        if current != payload:
            raise SystemExit(
                f"{INDEX.name} is stale; run `python3 scripts/build_index.py`"
            )
        print(f"{INDEX.name} is up to date")
        return
    INDEX.write_text(payload, encoding="utf-8")
    count = len(json.loads(payload)["skills"])
    print(f"wrote {INDEX.name} with {count} skills")


if __name__ == "__main__":
    main()
