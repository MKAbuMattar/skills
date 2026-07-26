# skills

Agent instructions for this repo live in **@AGENTS.md** — read it first. It covers what
this collection is, the layout, the frontmatter contract, the working commands (validate a
skill, scan for org fingerprints), and the hard rules (100% validator score, `name` matches
directory, one LICENSE per skill, clean conventional commits, don't commit local tooling).

## Authoring context

- **`skill-builder/SKILL.md`** — the authoring system: how to scaffold a spec-compliant
  skill, write a description that actually triggers, and split an oversized `SKILL.md` into
  `references/`. It is a skill in this repo, so it is both the tool and the style guide.
- **`generic-by-design/SKILL.md`** — the pre-publish pass: what counts as an
  organization-specific fingerprint and what to replace it with.

Keep this file thin: put durable instructions in `AGENTS.md`, not here.
