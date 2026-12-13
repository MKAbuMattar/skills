---
name: pre-commit-setup
version: 1.1.0
description: |
  Set up cross-language pre-commit hooks for any git repository: auto-formatting,
  linting, type-checking, secret scanning, large-file detection, and Conventional Commit
  message checks. Detects which languages the repo uses (Node.js / TypeScript, Python,
  PHP, Java, Go, Rust, Ruby, Shell, generic) and wires the right hooks via the universal
  pre-commit framework, with an optional Husky + lint-staged + Prettier track for
  pure-Node repos. Use whenever the user wants to add pre-commit hooks, set up husky,
  install pre-commit, configure lint-staged, run formatting/linting/typecheck/tests on
  commit, scan for secrets at commit time, enforce conventional commits, or hits you with
  phrases like 'set up pre-commit', 'add husky', 'wire up commit hooks', 'block secrets at
  commit', 'make my repo lint on commit', or 'configure git hooks'. Not for CI pipeline checks or
  Terraform module scaffolding.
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

# Pre-commit setup

Wire commit-time checks into a git repo so a fresh `git commit` auto-formats and lints the
staged files, runs type checks where they are cheap, blocks secrets and large files,
validates the message format when the repo wants that, and fails with a readable error.
Target under ~10 seconds for a typical change; anything slower moves to pre-push or CI.

Default to the universal `pre-commit` framework. Use Husky + lint-staged only for a
pure-Node repo where the user asked for Husky by name. Leave a working config the user is
happy with alone unless asked, and show the diff before replacing an existing one.

## Workflow

1. **Confirm a git repo** (`git rev-parse --is-inside-work-tree`); if not, ask whether to
   `git init`.
2. **Detect languages** with `bash scripts/detect-languages.sh` (prints tags such as
   `node python shell`). Configure only what it finds.
3. **Pick the framework.** `pre-commit` by default and always for polyglot repos: load
   `references/pre-commit-framework.md`. Pure Node plus an explicit Husky ask: load
   `references/husky-track.md`.
4. **Pick hooks.** Per language, formatter + linter + type checker from
   `references/language-hooks.md`. Language-agnostic hygiene and one secret scanner from
   `references/universal-hooks.md`. A commit-msg hook from `references/commit-msg.md`
   only when the repo already uses Conventional Commits (`git log --oneline -20`), uses a
   release tool that needs them, or the user asked.
5. **Install**: `pre-commit install` plus `pre-commit install --hook-type commit-msg` if a
   commit-msg hook was added (`npx husky init` on the Husky track).
6. **Done check**: `pre-commit run --all-files` passes on the second run (the first run
   reformats existing files; warn the user before it). If it still fails after three
   rounds of fixes, stop and show the user the failing hooks rather than loosening them.
7. **Commit** the config with a Conventional message if the repo uses them, then tell the
   user what is now blocked and that `git commit --no-verify` is the emergency bypass.

## Available resources

- `references/pre-commit-framework.md`: install, `.pre-commit-config.yaml` syntax, stages,
  maintenance commands, common errors.
- `references/husky-track.md`: Node-only Husky + lint-staged + Prettier, plus the opt-in
  variant that runs typecheck and tests on every commit.
- `references/language-hooks.md`: formatter / linter / type-checker blocks for Node,
  Python, PHP, Java, Go, Rust, Ruby, Shell, Terraform.
- `references/universal-hooks.md`: whitespace, EOF, large files, merge markers,
  JSON/YAML/TOML validation, secret scanners.
- `references/commit-msg.md`: Conventional Commits via `commitlint`, `commitizen`,
  `conform`, or a regex hook.
- `assets/templates/pre-commit-config-multi-language.yaml`: every language; strip to what
  the repo uses.
- `assets/templates/pre-commit-config-minimal.yaml`: universal hooks only, for docs,
  infra, or unknown-language repos.
- `assets/templates/husky-pre-commit`, `assets/templates/lintstagedrc.json`,
  `assets/templates/prettierrc.json`: Husky track files.
- `assets/examples/full-example.md`: worked setup on a polyglot repo.
- `scripts/detect-languages.sh`: language detection, run before picking hooks.

## Gotchas

- **Husky fights polyglot repos.** lint-staged shells out to JS tooling and has no
  isolation for `mypy`, `phpstan`, `golangci-lint`; `pre-commit` gives each hook its own
  environment.
- **`pre-commit` is a Python tool that runs hooks for any language.** It installs via
  `pipx`, `brew`, or `pip`. Don't force it on a Node repo whose user asked for Husky.
- **Pin `rev:` to a tag**, never `main` or `HEAD`; floating refs break when upstream
  changes. `pre-commit autoupdate` bumps them, and can pull a breaking major, so rerun
  `--all-files` after it.
- **Type checkers are project-scoped.** `tsc`, `mypy`, PHPStan need the whole project, so
  per-file runs miss cross-file errors. Run them as a whole-project hook, usually on
  `pre-push`.
- **Full test suites don't belong in pre-commit.** They blow the time budget; put them in
  pre-push or CI unless the user opts into the heavyweight Husky variant.
- **`gitleaks` and `detect-secrets` are not interchangeable; pick one.** `detect-secrets`
  needs a `.secrets.baseline` and flags only new findings; `gitleaks` flags any match.
- **`core.hooksPath` set by an old Husky or org config** makes `pre-commit install`
  refuse. Unset it deliberately; don't work around it.
- **Fix failing hooks, don't bypass them.** `--no-verify` is for an emergency the user
  chooses, not for getting this setup to pass.
- **Custom hooks must run on Windows, macOS, and Linux.** Prefer a framework hook; if you
  write one, use POSIX shell or document the OS it needs.
- **The committed config is the source of truth.** Don't put hooks in local-only git
  config where the team can't review them.
