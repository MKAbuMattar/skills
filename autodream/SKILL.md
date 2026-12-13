---
name: autodream
version: 1.1.0
description: |
  Harvest replayable know-how from the current session into the file-based memory, then
  consolidate the whole store: prune superseded entries, merge duplicates, and re-verify
  stale claims against the real repos and cluster. Use this skill at the end of a working
  session, or whenever the user says "autodream", "consolidate memory", "save what we
  learned", "remember how we did this", "clean up my memory", "what's stale in memory",
  "make sure the next session knows this", or asks why a new session did not know
  something an old session figured out. Also use before the user compacts or clears
  context, or when a recalled memory turns out to contradict reality. Not for saving a
  single preference the user just stated (write that one entry directly) or for project
  docs like CLAUDE.md or a README.
license: MIT
compatibility: claude-code opencode
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - Bash
metadata:
  author: MKAbuMattar
---

# AutoDream

Three jobs, in order. **Orient** so you don't write a duplicate. **Harvest** so a cold
session can replay what this one worked out. **Consolidate** so the store stays honest:
memory that lies is worse than memory that is missing, because it gets trusted and acted
on.

Memory lives at `~/.claude/projects/<project-slug>/memory/`, one fact per file, plus
`MEMORY.md`, the index that loads into every new session. Frontmatter types are fixed:
`user | feedback | project | reference`. Playbooks are `reference` with a `playbook-`
filename prefix rather than a new type, because other tools read these four.

## Phase 0: Orient

List what exists and grep for the topics you are about to record. Updating a
near-duplicate beats adding one.

```bash
M=~/.claude/projects/<slug>/memory
find $M -name '*.md' -not -name MEMORY.md -printf '%f\n' | sort
for kw in <topic> <topic>; do printf '%-20s ' "$kw:"; grep -rli "$kw" $M/*.md | xargs -r -n1 basename | tr '\n' ' '; echo; done
```

## Phase 1: Harvest

Record only what a future session could not cheaply re-derive; nothing already plain
from the code, git history, or `CLAUDE.md`. Four things qualify:

1. **A procedure that worked:** the real command sequence, in order, plus the check that
   proved it. Not "bumped the chart" but the targeted plan, the apply, and the assertion.
2. **A trap, symptom first.** A future session searches by symptom: "plan reports
   `Invalid expression` pointing at a comment line" beats "escape dollar signs".
3. **A decision, plus why the alternative lost.** Otherwise the next session
   re-litigates it or silently picks the rejected option. Record that option as `Do NOT`.
4. **A correction the user made:** `feedback` type, with the why.

Playbook shape (`playbook-<slug>.md`, `type: reference`):

```markdown
---
name: playbook-<slug>
description: <one line: how to do X, and the trap that breaks it>
metadata:
  type: reference
---

**Goal:** <what this achieves>
**Preconditions:** <repo, branch, context, creds that must be true first>

1. <command>: <what it proves or changes>

**Verify:** <the check, with the expected output>
**Traps:** <symptom, cause, fix>
**Do NOT:** <the approach that looks right and fails, and why>
```

Then add one `MEMORY.md` line: `- [Title](file.md) - hook`. The hook is often all a
future session sees, so lead with the symptom or the task, never the tooling. "port 465
fails by hanging" is findable; "SMTP configuration notes" is not.

## Phase 2: Consolidate

Five passes over every file:

1. **Contradiction:** resolve by checking reality, not by preferring the newer file.
2. **Supersession:** rewrite to current state and say what it replaced; delete only if
   nothing of value remains.
3. **Duplication:** merge into the better-named entry, update `MEMORY.md`, repoint
   `[[links]]`.
4. **Staleness:** verify, per the gotchas below.
5. **Hygiene:** relative dates become absolute; dangling `[[links]]` get written or
   dropped; the index matches disk.

Index integrity is mechanical, so check it mechanically:

```bash
cd $M; T=$(mktemp -d)
find . -maxdepth 1 -name '*.md' -not -name MEMORY.md -printf '%f\n' | sort > $T/d
grep -oE '\]\([a-z0-9-]+\.md\)' MEMORY.md | tr -d '](' | sed 's/)//' | sort > $T/i
echo "unindexed: $(comm -23 $T/d $T/i | wc -l)  orphans: $(comm -13 $T/d $T/i | wc -l)"
```

A memory asserting that a file, flag, or constraint exists is a hypothesis. Check the
cheap ones: the path exists, the key is still in the file, the read-only query returns
it. Mark what you cannot verify as unverified rather than deleting it; delete only what
is demonstrably wrong or fully superseded. Memory is the user's notes: rewrite freely,
but every deletion and every corrected claim goes in the report.

## Gotchas

- **A negative grep often means the wrong target.** This skill's first run grepped
  `<network-infra-repo>` for a bug that lived in `<identity-infra-repo>` and nearly
  recorded a live defect as fixed. Verify in the repo the claim names, confirm you are
  in it, and print the searched path beside the result.
- **Derive counts and lists; don't restate them from recall.** The same run asserted
  "five SSO clients" from memory; parsing the values file confirmed the count but
  corrected which entry the fifth was.
- **Observed behaviour in memory beats a claim in skill or plugin docs.** Docs go stale
  silently. A memory had correctly recorded that pushing to `main` worked; two skill
  docs claimed it was protected; the docs were believed and a session of needless
  branch-and-PR ceremony followed. Trust the observation, note the conflict in the
  entry, and say so in the report.
- **No credential values in memory.** Record where a secret lives (secrets-manager entry
  name, Kubernetes Secret name), never the value, because memory files are plain text
  loaded into every session. Before finishing, grep for it:
  `grep -rlE '<key-pattern>|<known-secret-fragment>' $M/*.md && echo LEAK || echo clean`.
  A placeholder pattern that prints `clean` proves nothing.
- **A silently corrected memory teaches nothing.** When a claim proves false, fix the
  entry and name it in the report.

## Report

Counts of added, updated, merged, and deleted, then the section that matters most:
claims that turned out to be wrong, including your own from this run. If that section is
empty, say so: it means either a clean store or a shallow verification pass, and the
user should know which.

## Automation

A skill runs only when invoked; it cannot fire on its own at session end, and not every
hook event can reach the model. Load `references/automation.md` when the user wants
autodream to run or remind on its own. Edit the user's `settings.json` only when asked,
because hooks there run on every matching event in every project.
