#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.9"
# dependencies = ["pyyaml"]
# ///
"""Check every SKILL.md against the frontmatter contract in AGENTS.md.

The spec validator covers the agentskills.io shape. This covers the extra rules
this repo adds on top: the required key set, name matching the directory, and
the description defects that have actually shipped here before.

PEP 723 inline dependencies, so `uv run` needs no install step and no manifest.

Usage:
    __SCRIPTS__/check-frontmatter.py
    uv run __SCRIPTS__/check-frontmatter.py

Exit codes:
  0 — every skill satisfies the contract
  1 — at least one violation
"""

from __future__ import annotations

import pathlib
import re
import sys

import yaml

REQUIRED = ("name", "version", "description", "license", "compatibility", "allowed-tools")
MAX_DESCRIPTION = 1024


def check(path: pathlib.Path) -> list[str]:
    """Return every contract violation for one SKILL.md."""
    name = path.parent.name
    problems: list[str] = []

    try:
        raw = path.read_text(encoding="utf-8").split("---\n")[1]
        data = yaml.safe_load(raw)
    except (IndexError, yaml.YAMLError) as exc:
        return [f"{name}: frontmatter does not parse ({exc})"]

    if not isinstance(data, dict):
        return [f"{name}: frontmatter is not a mapping"]

    problems += [f"{name}: missing '{key}'" for key in REQUIRED if not data.get(key)]

    if data.get("name") != name:
        problems.append(f"{name}: name is {data.get('name')!r}, must match the directory")

    if not (path.parent / "LICENSE").is_file():
        problems.append(f"{name}: no LICENSE (a single-skill install copies only this dir)")

    description = data.get("description") or ""

    # A line break inside a hyphenated word survives into the literal block and
    # corrupts a trigger keyword. This shipped once, splitting `cross-platform`.
    if re.search(r"[A-Za-z0-9]-\n", description):
        broken = re.search(r"\S*[A-Za-z0-9]-\n\S*", description)
        problems.append(f"{name}: description splits a hyphenated word: {broken.group()!r}")

    collapsed = " ".join(description.split())
    if len(collapsed) > MAX_DESCRIPTION:
        problems.append(f"{name}: description is {len(collapsed)} chars (max {MAX_DESCRIPTION})")

    # The description is the only thing an agent sees when deciding to load a
    # skill, so it has to read as a trigger rather than a summary.
    if not re.search(r"\b(use this skill|use when|whenever)\b", collapsed, re.I):
        problems.append(f"{name}: description lacks trigger phrasing")

    return problems


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    paths = sorted(root.glob("*/SKILL.md"))

    if not paths:
        print(f"error: no skills found under {root}", file=sys.stderr)
        return 1

    problems = [p for path in paths for p in check(path)]

    if problems:
        print("\n".join(problems))
        print(f"---\n{len(problems)} violation(s) across {len(paths)} skills")
        return 1

    print(f"frontmatter contract OK ({len(paths)} skills)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
