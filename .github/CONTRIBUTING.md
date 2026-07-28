# Contributing to skills

Thanks for helping improve the collection. Read **[`AGENTS.md`](../AGENTS.md)** first: it
covers the layout, the frontmatter contract, the working commands, and the hard rules.
Contributions that miss the contract will be asked to change before merge.

## What this repo is

A collection of **standalone Agent Skills** following the
[agentskills.io spec](https://agentskills.io/specification). Each top-level directory is one
self-contained skill, installable on its own:

```bash
npx skills@latest add MKAbuMattar/skills/<skill-name>
```

There is **no build, no stack, no runtime**. A skill is a `SKILL.md` plus optional
`references/`, `assets/`, `scripts/`, and an MIT `LICENSE`.

This is a *flat skills collection*, not a Claude Code plugin. There is no `.claude-plugin/`
manifest and no `/namespace:command` invocation. Please don't add one; it changes how every
skill installs.

## Ways to contribute

- **Sharpen an existing skill** — tighten a description that misfires, fix a wrong claim,
  move bloat out of a `SKILL.md` into `references/`.
- **Add a skill** — scaffold it, don't hand-roll the directory:

  ```bash
  bash skill-builder/scripts/new-skill.sh my-skill "Use this skill when ..."
  ```

- **Improve the tooling** — `skill-builder/scripts/`, `generic-by-design/scripts/`, or the
  repo gate in `__SCRIPTS__/`.

## The rules that get PRs rejected

1. **Ground it in real expertise.** A skill generated from "best practices for X" produces
   vague boilerplate that helps nobody. Extract from a task you actually completed, a real
   runbook, or a real incident. Concrete gotchas beat generic advice.
2. **`SKILL.md` stays under 200 lines.** Past that, move detail into `references/` and leave
   an explicit load trigger (`Load references/x.md when ...`). A file the agent is never told
   to load is dead weight. A body over ~5k tokens is read in full on every single invocation.
3. **The description is a trigger, not a summary.** It is the only thing an agent sees when
   deciding whether to load your skill. Write the phrasings a user actually types. It must
   contain "use this skill", "use when", or "whenever", and stay under 1024 characters.
4. **One skill, one directory, no cross-imports.** A skill must work when installed alone.
   Never reference a sibling skill by relative path; name it in prose instead.
5. **Generic by design.** No org names, internal hostnames, absolute home paths, or real
   vendor stacks asserted as "ours". Concrete patterns belong in the gitignored wordlists at
   `generic-by-design/scripts/data/`, never in prose.
6. **Every skill ships its own MIT `LICENSE`.** A single-skill install copies only that
   directory, so a missing licence means unlicensed code on someone's disk.

## Before you open a PR

Run the same gate CI runs. It takes about a second and needs only `bash` and
[`uv`](https://docs.astral.sh/uv/):

```bash
bash __SCRIPTS__/validate-all.sh          # every skill at 100%, every .sh parses
uv run __SCRIPTS__/check-frontmatter.py   # the frontmatter contract
uv run __SCRIPTS__/eval-descriptions.py   # does your description beat its siblings?
```

The last one is worth understanding if you are adding a skill. This repo ships six
near-identical "write me a script" skills, so the real risk is not that a description is
bad in isolation but that it loses to a sibling. Add fixtures at
`__SCRIPTS__/fixtures/<skill>.json` with should-trigger and should-not-trigger queries, and
make the negatives **near-misses** (a query that belongs to a sibling), not unrelated noise.

It is a lexical proxy, not a trigger rate. `--emit` prints the queries to run in a real
client, which is the only check that actually measures triggering.

Optionally install the hooks so this runs automatically:

```bash
uv tool install pre-commit
pre-commit install --hook-type pre-commit --hook-type commit-msg
```

The second `--hook-type` is not optional. Without it the Conventional Commits check installs
but never runs, which looks exactly like passing.

Then **load the skill in a real client and run a real task.** There is no build step, so this
is the only test that means anything. A skill that validates at 100% and never triggers is
still broken.

## Vendor and third-party skills

Skills for a third-party service are accepted when the dependency is stated plainly, but they
carry extra requirements:

- Declare the service in `metadata.requirements`, including that usage is subject to that
  provider's terms, pricing, and limits.
- Keep `metadata.author` as the real author, and ship that author's `LICENSE`.
- Never fabricate endpoints, response fields, pricing, or limits. If the public docs don't
  cover something, say it is unconfirmed.

Never vendor someone else's skill without its licence and explicit attribution. Prefer
pointing at the upstream marketplace instead.

## Commits and PRs

- **Conventional-commit** subject + body (`feat:`, `fix:`, `docs:`, `refactor:`, `ci:`).
- **No** `Co-Authored-By` trailer, **no** "Generated with Claude Code", **no** AI or
  assistant mention of any kind.
- **Bump the skill's `version`** when its content changes materially, and add a
  `CHANGELOG.md` entry.
- Keep PRs focused. Don't bundle unrelated changes.
- Don't commit local tooling: `.serena/`, `.claude/settings.local.json`, `.DS_Store`, and
  populated `generic-by-design/scripts/data/*.txt` wordlists are all git-ignored.

By contributing you agree your work is licensed under the repo's [MIT License](../LICENSE)
and that you follow the [Code of Conduct](CODE_OF_CONDUCT.md).
