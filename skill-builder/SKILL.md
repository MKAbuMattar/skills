---
name: skill-builder
version: 1.1.0
description: |
  Build, scaffold, or fix an Agent Skill (a folder with a SKILL.md, per agentskills.io).
  Use this skill whenever the user asks to create, write, author, or publish a skill:
  "build a skill for X", "make me a skill that does X", "turn this workflow into a
  skill", "write a SKILL.md", "scaffold a new skill", "why doesn't my skill trigger",
  "my SKILL.md is too long", "publish this on agentskills.io". Also use when the same
  kind of task has come up three times and is worth packaging. Covers the name and
  description, progressive disclosure into references/, bundled scripts and templates,
  validation, and trigger/output evals. Not for scrubbing org names or internal details
  out of a skill before publishing (use generic-by-design), and not for running or
  editing an existing skill's domain task.
license: MIT
compatibility: claude-code opencode
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - Bash
  - AskUserQuestion
metadata:
  author: MKAbuMattar
  requirements: >-
    Requires bash 4.0+ and `python3` (used by the validator for line/token counts).
    Generated skills target the open Agent Skills format
    (https://agentskills.io/specification).
---

# Skill Builder

Create Agent Skills that follow the [agentskills.io spec](https://agentskills.io/specification).
A good skill changes what the agent does: it carries knowledge the model lacks and pushes it
off its defaults. Everything else is tokens paid on every activation.

## When to use

- The user asks to create, scaffold, refactor, or publish a skill.
- A task chain ends in "and put it in a skill so I can reuse it".
- The auto-suggest hook (`scripts/task-tracker.py`) emits a reminder that a similar task has
  come up 3+ times.
- Self-monitor mode, below, spots the same pattern inside one conversation.

## Self-monitor mode

The hook only fires in sessions started after it was installed, because Claude Code reads
`settings.json` once per session. So while this skill is loaded, track recurrence yourself.

"Same kind of task" means the same artifact (script, Makefile, doc, migration) and the same
workflow shape. Three unrelated bug fixes are not a pattern; "write a script", "add a
script", "make a script" for the same job is. On the third such request, finish the task
first, then offer at the end of the reply:

> "This is the third time you've asked for [pattern]. Want me to package it as a skill? I'd
> run `bash skill-builder/scripts/new-skill.sh <name> "<description>"` and fill in the
> references from what we've used. Yes/no?"

Never create the skill without a yes. If declined, drop it unless a clearly new pattern
appears.

## Structure

```
<skill-name>/
├── SKILL.md          # frontmatter + slim body (target 200 lines / 5K tokens)
├── LICENSE           # MIT to match this repo
├── references/       # detail loaded on demand, each with a load trigger
├── assets/templates/ # copy-edit starting points
├── assets/examples/  # worked examples
└── scripts/          # validators, scaffolders, processors
```

A skill is a folder, not a file. The highest-leverage parts are often scripts: code the agent
runs instead of re-deriving, and checks that tell it when the output is right. Field rules
and naming: `references/spec.md`.

## Workflow

1. **Ground it in real material.** A completed task, its corrections, runbooks, incident
   notes, review comments. A skill generated from "best practices for X" restates what the
   model already knows. `references/best-practices.md` has the full rationale.
2. **Name it.** Kebab-case, 64 chars max, equal to the folder name.
3. **Write the description as a trigger.** It is the only text the agent sees when deciding
   to load the skill. List the casual phrasings users type, and add a short "Not for ..."
   where a sibling skill could falsely trigger. 1024 chars max. Load
   `references/description-optimization.md` to tune it.
4. **Scaffold.** `bash scripts/new-skill.sh <skill-name> "<description>"` writes the tree,
   a starter `SKILL.md`, and the `LICENSE`. Or copy `assets/templates/SKILL.template.md`
   (minimal) or `assets/templates/SKILL-full.template.md` (all sections).
5. **Write the body.** State the goal, why it matters, and what done looks like; let the
   model choose the steps. Number steps only where order is load-bearing. Spend the words on
   a Gotchas section. Use `assets/templates/reference.template.md` for reference files, and
   tell the agent when to load each one.
6. **Bundle resources.** Templates in `assets/templates/`, examples in `assets/examples/`,
   executables in `scripts/`. Python uses [PEP 723](https://peps.python.org/pep-0723/)
   inline deps so `uv run` needs no install. Load `references/scripts-guide.md` when
   writing a script.
7. **Validate.** `bash scripts/validate-skill.sh <skill-dir>` checks frontmatter, name,
   description length and phrasing, body size, license, and that every referenced file
   exists and every `references/*.md` is mentioned. Done at 100%.
8. **Eval before publishing.** 8-10 should-trigger and 8-10 near-miss should-not-trigger
   prompts (`references/description-optimization.md`); output quality with and without the
   skill (`references/eval.md`). Running each case in a fresh subagent keeps runs
   independent; do it when the harness offers subagents, not as a fixed rule.
9. **(Optional) Install the auto-suggest hook.** `bash scripts/install-hook.sh` wires
   `scripts/task-tracker.py` into `~/.claude/settings.json` as a `UserPromptSubmit` hook.
   Load `references/hooks.md` to tune or troubleshoot it.

## What to write, and what to leave out

- **Write gotchas.** Concrete corrections to mistakes the agent makes without being told.
  This is the highest-signal section; when you correct the agent, add the correction here.
- **Cut the obvious.** For each line ask "would the agent get this wrong without it?" Cut
  definitions, generic advice ("handle errors appropriately"), and anything a capable model
  does by default.
- **Explain, don't shout.** State each rule once, at normal volume, with its reason. ALL-CAPS
  MUST/NEVER/CRITICAL and "be extra careful" make the model over-apply a rule. A real hard
  boundary stays, phrased plainly with the why.
- **No verification rituals.** Skip "double-check your work" and per-step self-review: the
  model checks its own work, and the ritual costs tokens. Give one final check against
  concrete criteria, ideally a script, with a retry limit.
- **No scripted reasoning.** No "think step by step" or `<thinking>` scaffolds; built-in
  thinking covers it.
- **No mandated subagents.** Do not prescribe fixed specialist roles. Say when delegating
  helps (parallel independent work, a fresh context) and let the agent decide.
- **Defaults, not menus.** One recommended tool with an escape hatch beats a list of five.

## Available resources

- `assets/templates/SKILL.template.md`: minimal starting point.
- `assets/templates/SKILL-full.template.md`: every recommended section.
- `assets/templates/reference.template.md`: shape for `references/<topic>.md`.
- `assets/examples/roll-dice/`: the smallest useful skill.
- `scripts/new-skill.sh`: scaffolder for the folder tree, `SKILL.md`, and `LICENSE`.
- `scripts/validate-skill.sh`: spec-compliance checker.
- `scripts/task-tracker.py`: `UserPromptSubmit` hook that spots repeated tasks.
- `scripts/install-hook.sh`: idempotent installer for that hook (`--project` for local).
- `references/spec.md`: load when unsure of a frontmatter field, naming rule, or layout.
- `references/best-practices.md`: load when designing a skill from scratch or when one
  produces generic output.
- `references/description-optimization.md`: load when a skill triggers too rarely or too
  often, or before publishing.
- `references/eval.md`: load when measuring output quality (test cases, assertions, A/B).
- `references/scripts-guide.md`: load when bundling executables in `scripts/`.
- `references/hooks.md`: load when installing, tuning, or troubleshooting the hook.

## Gotchas

- **`name` must equal the folder name.** `pdf-tools/` with `name: pdf_tools` cannot be
  invoked; installers resolve by path.
- **A vague description never fires.** "Helps with X" loses to every sibling. Name user
  phrasings, including ones that never say the domain word.
- **Overlapping siblings steal triggers.** Two planning skills with similar descriptions
  fire on each other's queries. A one-line "Not for ..." on each fixes most of it.
- **Do not paste failed eval queries into the description.** That overfits; generalize to the
  category the query represents.
- **References without a load trigger are never read.** "See references/" is not a trigger;
  "Load the API-errors reference if the API returns non-200" is.
- **Bundled scripts must be non-interactive.** Agents run in non-TTY shells; a prompt hangs
  forever. Take input from flags, env vars, or stdin.
- **Body size is paid on every activation.** Over ~5K tokens, move detail to `references/`.
- **Scope is a coherent unit.** "Query database + format results" is one skill; adding
  "+ admin operations" makes it trigger imprecisely.
