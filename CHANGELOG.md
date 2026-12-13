# Changelog

All notable changes to this collection are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/).

Each skill carries its own `version` in its `SKILL.md` frontmatter, so this file is dated
rather than versioned at the repo level. A skill's own version bump is noted in its entry.

## [Unreleased]

### Changed

- **Every skill, tuned for current models.** SKILL.md text across the 23 skills fell from
  237 KB to 161 KB. Each skill drops verification rituals, ALL-CAPS boosters, scripted
  reasoning, mandatory subagents, and DO/DON'T lists that repeated each other, then ends on
  one concrete check with a retry limit. Gotchas sections lead, and every description names
  its neighbours with a "Not for" line.
- `skill-builder` teaches the same rules, and its scaffold and templates emit Gotchas and
  "Done when" sections. Bumped to 1.1.0.
- `deep-discovery` keeps its 100 questions out of the reply and no longer pushes the model
  to invent a flaw at question 50. `plan-interview`, `information-architecture` and
  `architecture-audit` state their boundaries with each other. Each bumped to 1.1.0.
- `humanizer` (1.2.0) no longer forces a minimum number of findings or invents sources.
  `ui-deslop` (2.1.0) merges its two procedures into one.
- `makefile-script-developer` now needs GNU Make 3.82 or later: `.SHELLFLAGS`, which it
  relies on, is ignored by the 3.81 that ships with macOS. Bumped to 1.1.0.

### Fixed

- `terraform-module-developer`: `validate-module.sh` no longer fails a module with the
  `tests/` directory the skill tells you to add.
- `linux-script-developer` and `makefile-script-developer`: `sed -i''` advice wrote a
  `file-e` backup on macOS; the file-processor template no longer dies on `((n++))` under
  `set -e` or loops forever on an unknown flag.
- `typescript-script-developer`: templates now pass `tsc --strict` and run under plain
  `node`. Both JS and TS entry guards work through an npm `bin` symlink.
- `golang-script-developer` checks the `Close` error on files it writes.
- `makefile-script-developer`: `run_with_log` logs its END line under `-e`.
- `pre-commit-setup` drops `npx husky add`, removed in Husky 9, and stops contradicting
  itself on Conventional Commits.
- `gitops-cd-developer` sync-policy advice matches its own references and templates.
- `interactive-deck-builder` points at discovery scripts that exist.
- `autodream` hook recipes: PreCompact output never reaches the model, and a Stop hook
  needs JSON output.

### Added

- **Description eval harness** (roadmap #4). `__SCRIPTS__/eval-descriptions.py` scores each
  skill's description against fixtures in `__SCRIPTS__/fixtures/<skill>.json`, reporting
  where a skill loses to one of its 22 siblings. Fixtures for the six script-developer
  skills plus the `humanizer` / `ui-deslop` pair, 96 queries with near-miss negatives.

  It is deliberately a **lexical proxy, not a trigger rate**: whether a model loads a skill
  is semantic and no token scorer reproduces it. `--emit` prints the queries for a real
  client run, which remains the actual check. Advisory in CI for the same reason, since
  gating on it would invite tuning descriptions to satisfy a scorer.

### Fixed

- **`linux-script-developer` under-triggered on its own canonical use case.** A query for a
  deploy script ranked it 7th, behind `makefile-script-developer`, because its description
  was the thinnest of the six script skills (573 chars) and named "deployment script"
  without the surrounding category. It now covers server and deployment automation
  explicitly: releases and rollbacks, service restarts and health checks, cron jobs, log
  rotation, backup and restore, file sync, and box bootstrap. Bumped to 1.1.0.
- **`humanizer` had no scope boundary against visual design.** `ui-deslop` did not exist
  when it was written, so nothing in the description said "prose". It now names the artifacts
  it works on (essays, articles, drafts, documentation, emails, copy). Bumped to 1.1.0.

  Worth recording how this was fixed, because the first attempt made it worse: adding "for a
  UI, use the ui-deslop skill instead" injected that sibling's keywords into the description
  and pushed a design query *further* toward `humanizer`. Tightening the positive scope works
  where a "use X instead" pointer backfires.

- Misplaced comment in `.pre-commit-config.yaml` that labelled the blocking frontmatter check
  as "advisory only".

- Community health files: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, a pull
  request template, and issue forms for bug reports, trigger problems, and skill proposals.
  The trigger-problem form exists because the `description` carries the entire triggering
  burden, and a report of the exact wording that failed is the only way to improve one.
- This changelog and `ROADMAP.md`.

## 2026-07-27

### Added

- **`teacher-mode`** — explains like a mentor rather than an answer service. Classifies
  intent silently, answers conceptual questions in full, and on a concrete coding task
  withholds the working solution behind a six-rung hint ladder until the learner attempts it.
  Calibrated against the expertise reversal effect, so scaffolding fades instead of applying
  one fixed level, and it documents where practice backfires rather than recommending it
  unconditionally. Sources cited in `references/`.
- **Validation gate and CI.** `__SCRIPTS__/validate-all.sh` validates every skill and
  syntax-checks every bundled shell script; `__SCRIPTS__/check-frontmatter.py` enforces the
  frontmatter contract. `.github/workflows/validate.yml` runs both on every pull request, and
  `.pre-commit-config.yaml` runs the same scripts locally. CI and the hook call the same
  code, so a local pass and a green CI run cannot drift apart.

  Until now nothing enforced the "every skill scores 100%" rule that `AGENTS.md` has always
  stated. Two pull requests merged with zero automated checks, and a skill reached `main` at
  92% before anyone noticed.

### Changed

- Python tooling standardised on `uv` with [PEP 723](https://peps.python.org/pep-0723/)
  inline dependencies, matching the convention `skill-builder` already documented. CI no
  longer depends on the runner image happening to ship PyYAML.

## 2026-07-26

### Added

- **`autodream`** — harvests replayable know-how from a session into file-based memory, then
  consolidates the store. The half that earns its keep is the verification discipline: a
  memory asserting a file or flag exists is a hypothesis, and a negative grep means "wrong
  target" at least as often as "claim is false".
- **`ui-deslop`** — the visual counterpart to `humanizer`. 22 catalogued AI design tells,
  plus GUARDRAILS for telling decorative from load-bearing before deleting anything.
- **`xquik-x-data`** — X/Twitter data workflows through Xquik. Contributed by @kriptoburak
  and maintained by Xquik. First third-party service skill in the collection.
- `AGENTS.md` and `CLAUDE.md` recording the layout, frontmatter contract, and hard rules.
- Committed `*.txt.example` wordlist templates for the fingerprint scanner, so every category
  is enablable without committing real org names.

### Fixed

- **`validate-skill.sh` truncated skill bodies.** It treated every `---` line as a
  frontmatter fence, so any `SKILL.md` containing a horizontal rule or a nested YAML example
  was measured only as far as that line. `ui-deslop` reported 28 body lines instead of 498
  and scored 100% while being well over the size limit.
- **`scan-fingerprints.sh` reported clean scans without scanning.** Two independent
  false-clean paths in a tool whose entire job is catching leaks:
  - A missing wordlist made a category return silently, so 5 of 10 never ran while the
    summary still printed "no fingerprints detected". Skipped categories are now listed and
    withhold the clean verdict.
  - Single-file targets were emitted as newline-separated text to `xargs -0`, which read them
    as one malformed filename. The documented `scan-fingerprints.sh <file>` usage had never
    matched anything.
- **Hyphenated words split across lines in normalized descriptions.** Wrapping with
  `textwrap` defaults broke on hyphens, and inside a `description: |` literal block the
  newline is preserved. Five skills shipped trigger text containing `cross-\nplatform`,
  `stack-\nspecific`, `pure-\nNode`, `live-\ndata`, `hover-\nlift`, and `fade-\nup`. Those are
  matching keywords, so the break degraded the text that decides when a skill loads. CI now
  checks for this specifically.

### Changed

- **Frontmatter normalized to one contract across every skill**: `name`, `version`,
  block-scalar `description`, `license`, `compatibility`, `allowed-tools`, `metadata`.
  `compatibility` now means client support; the prose runtime values it used to hold moved to
  `metadata.requirements` rather than being dropped. `allowed-tools` lists only what each
  skill's body actually uses.
- `ui-deslop` split into `references/patterns.md` and `references/audit-recipes.md`, bringing
  `SKILL.md` from 498 body lines to 159.
- `metadata.author` casing canonicalised; third-party authors pass through unchanged.
