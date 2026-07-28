#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.9"
# dependencies = ["pyyaml"]
# ///
"""Score each skill's description against its eval fixtures.

## What this measures, and what it does not

`skill-builder/references/description-optimization.md` prescribes running each
query through a real agent and computing a trigger rate. **This script cannot do
that**, because whether a model loads a skill is a semantic judgement no lexical
scorer reproduces. Reporting a number here as a "trigger rate" would be false
confidence of exactly the kind that let a broken fingerprint scanner print
"clean" for months.

What it does measure is **discrimination across this repo's actual corpus**: for
a given query, does the owning skill's description rank above its 22 siblings?
That catches the two failures the guide names, relative to the skills a real
agent is choosing between:

- a should-trigger query where the owner ranks low  -> description too narrow
- a should-not-trigger query where the owner ranks first -> too broad

This repo ships six near-identical "write me a script" skills, so sibling
collision is the concrete risk, and it is computable without a model.

Use `--emit` to print the queries for an actual agent run. That remains the real
eval; this is the cheap pre-filter that runs on every commit.

## Usage

    __SCRIPTS__/eval-descriptions.py                 # report, exit 0
    __SCRIPTS__/eval-descriptions.py --strict        # exit 1 on any failure
    __SCRIPTS__/eval-descriptions.py --skill qa      # one skill
    __SCRIPTS__/eval-descriptions.py --emit          # queries for a real run

Fixtures live in `__SCRIPTS__/fixtures/<skill>.json`, not inside the skill
directory, because a single-skill install copies only that directory and eval
data is repo tooling rather than shipped skill content.

## Exit codes
  0 — report printed (always, unless --strict and something failed)
  1 — --strict and at least one query failed, or a fixture is malformed
"""

from __future__ import annotations

import argparse
import json
import math
import pathlib
import re
import sys
from collections import Counter

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures"
STOPWORDS = frozenset("""
a an the and or but if then than that this these those with without for from into onto
of to in on at by as is are was were be been being do does did doing have has had
i me my we our you your it its they them their he she his her
can could should would will shall may might must
some any all both each few more most other such only own same so too very just now
what which who whom whose when where why how
use used using want wants wanted need needs needed make makes made get gets got
please help me okay ok thanks
""".split())


def tokenize(text: str) -> set[str]:
    """Lowercase unigrams plus adjacent bigrams, stopwords dropped.

    Bigrams matter because the signal is often a phrase: "shell script" and
    "terraform module" discriminate where "script" and "module" alone do not.
    """
    words = [w for w in re.findall(r"[a-z0-9+#.]+", text.lower()) if len(w) > 2]
    kept = [w for w in words if w not in STOPWORDS]
    bigrams = {f"{a} {b}" for a, b in zip(words, words[1:])
               if a not in STOPWORDS or b not in STOPWORDS}
    return set(kept) | bigrams


def load_skills() -> dict[str, set[str]]:
    """Map skill name -> tokens of its name and description."""
    skills: dict[str, set[str]] = {}
    for path in sorted(ROOT.glob("*/SKILL.md")):
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8").split("---\n")[1])
        except (IndexError, yaml.YAMLError):
            continue
        if not isinstance(data, dict):
            continue
        name = path.parent.name
        text = f"{name.replace('-', ' ')} {data.get('description') or ''}"
        skills[name] = tokenize(text)
    return skills


def build_idf(skills: dict[str, set[str]]) -> dict[str, float]:
    """Inverse document frequency over the descriptions.

    A token every script-developer skill shares ("script", "cli") carries almost
    no discriminating power and is weighted down accordingly. This is the whole
    reason a naive keyword count is misleading on this corpus.
    """
    total = len(skills)
    df = Counter(token for tokens in skills.values() for token in tokens)
    return {token: math.log(total / (1 + n)) + 1.0 for token, n in df.items()}


def rank(query: str, skills: dict[str, set[str]], idf: dict[str, float]) -> list[tuple[str, float]]:
    """Rank every skill for one query by IDF-weighted token coverage."""
    q_tokens = tokenize(query)
    weight = sum(idf.get(t, 1.0) for t in q_tokens) or 1.0
    scored = [
        (name, sum(idf.get(t, 1.0) for t in q_tokens & tokens) / weight)
        for name, tokens in skills.items()
    ]
    return sorted(scored, key=lambda pair: (-pair[1], pair[0]))


def load_fixture(path: pathlib.Path) -> list[dict]:
    """Read and validate one fixture file."""
    queries = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(queries, list):
        raise ValueError(f"{path.name}: top level must be a list")
    for i, item in enumerate(queries):
        if not isinstance(item, dict) or "query" not in item or "should_trigger" not in item:
            raise ValueError(f"{path.name}[{i}]: needs 'query' and 'should_trigger'")
        if not isinstance(item["should_trigger"], bool):
            raise ValueError(f"{path.name}[{i}]: 'should_trigger' must be a boolean")
    return queries


def evaluate(owner: str, queries: list[dict], skills: dict[str, set[str]],
             idf: dict[str, float], top_n: int) -> tuple[list[str], int]:
    """Return failure lines, plus a count of known proxy-blind cases.

    A fixture may set `"proxy_blind": true` when the deciding signal is semantic
    and no token scorer can see it. Those are reported separately instead of
    counted as failures: left in the failure list they would make the report cry
    wolf forever, and the fix would be to overfit the description to a query the
    guide explicitly says not to overfit to. They stay in the file so a real
    `--emit` run still exercises them.
    """
    failures = []
    blind = 0
    for item in queries:
        ranked = rank(item["query"], skills, idf)
        names = [name for name, _ in ranked]
        position = names.index(owner) + 1 if owner in names else len(names)
        winner, winner_score = ranked[0]
        snippet = item["query"][:58] + ("..." if len(item["query"]) > 58 else "")

        if item["should_trigger"]:
            problem = (f"under: rank {position}, '{winner}' won ({winner_score:.2f})"
                       if position > top_n else None)
        else:
            problem = "over:  ranked 1st when it should not" if position == 1 else None

        if problem is None:
            continue
        if item.get("proxy_blind"):
            blind += 1
        else:
            failures.append(f"{problem} | {snippet}")
    return failures, blind


def main() -> int:
    parser = argparse.ArgumentParser(description="Score skill descriptions against eval fixtures.")
    parser.add_argument("--skill", help="evaluate only this skill")
    parser.add_argument("--strict", action="store_true", help="exit 1 on any failure")
    parser.add_argument("--top-n", type=int, default=3,
                        help="a should-trigger query passes if the owner ranks within N (default 3)")
    parser.add_argument("--emit", action="store_true",
                        help="print queries for a real agent run instead of scoring")
    args = parser.parse_args()

    skills = load_skills()
    if not skills:
        print(f"error: no skills found under {ROOT}", file=sys.stderr)
        return 1

    paths = sorted(FIXTURES.glob("*.json"))
    if args.skill:
        paths = [p for p in paths if p.stem == args.skill]
        if not paths:
            print(f"error: no fixture at {FIXTURES}/{args.skill}.json", file=sys.stderr)
            return 1
    if not paths:
        print(f"no fixtures in {FIXTURES} — nothing to evaluate")
        return 0

    if args.emit:
        for path in paths:
            print(f"\n# {path.stem} — run each in a real client, note whether the skill loaded")
            for item in load_fixture(path):
                print(f"  [{'YES' if item['should_trigger'] else 'NO '}] {item['query']}")
        return 0

    idf = build_idf(skills)
    total_q = total_f = total_blind = 0
    covered = []

    for path in paths:
        owner = path.stem
        try:
            queries = load_fixture(path)
        except (ValueError, json.JSONDecodeError) as exc:
            print(f"FIXTURE ERROR {exc}", file=sys.stderr)
            return 1
        if owner not in skills:
            print(f"FIXTURE ERROR {path.name}: no skill directory named '{owner}'", file=sys.stderr)
            return 1

        failures, blind = evaluate(owner, queries, skills, idf, args.top_n)
        total_q += len(queries)
        total_f += len(failures)
        total_blind += blind
        covered.append(owner)

        status = "ok" if not failures else f"{len(failures)} weak"
        if blind:
            status += f" ({blind} proxy-blind)"
        print(f"{owner:<32} {len(queries):>2} queries  {status}")
        for line in failures:
            print(f"      {line}")

    uncovered = sorted(set(skills) - set(covered))
    print("---")
    print(f"{total_q - total_f - total_blind}/{total_q - total_blind} scoreable queries "
          f"discriminated across {len(covered)} skills"
          + (f" ({total_blind} proxy-blind, excluded)" if total_blind else ""))
    if uncovered:
        print(f"no fixtures yet ({len(uncovered)}): {', '.join(uncovered)}")
    print("Lexical proxy only. A real trigger check needs --emit and a live client.")

    return 1 if (args.strict and total_f) else 0


if __name__ == "__main__":
    sys.exit(main())
